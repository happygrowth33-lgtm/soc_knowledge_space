"""Import immutable design reports from Git objects. No checkout or EDA tools needed."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'physical' / 'reports.json'
REV = '0b531130a97d41810705c6c79a2b1548ed535fce'
STAGES = 'tools/block_status/stages.json'
FLOOR = 'results/floorplan_check.json'
PHASES = ('1_synth', '2_1_floorplan', '3_5_place_dp', '4_1_cts', '5_1_grt', '5_2_route', '6_report')


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def capture(repo, revision=REV):
    def git(*cmd):
        return subprocess.check_output(['git','-C',repo,*cmd])

    require(re.fullmatch('[0-9a-f]{40}', revision), 'Use a full design commit ID')
    tree = {name:meta.split()[2] for line in git('ls-tree','-r',revision).decode().splitlines()
            for meta,name in [line.split('\t',1)]}
    manifest = {}

    def data(path):
        manifest[path] = tree[path]
        return git('cat-file','blob',tree[path])

    def load(path):
        return json.loads(data(path))

    policy = json.loads((ROOT/'physical/scope.json').read_text())
    for path in ('README.md','docs/design/layout.md','docs/design/soc.md','docs/parts/gds_section.md',
                 'flow/npu_places.py','gds/README.md','lay/link/rams/rams.sv'):
        manifest[path] = tree[path]
    require(b'two compute dies, 8 HBM4 and 4 HBF stacks' in data('README.md'), 'Check package configuration')
    require(load('flow/plan/npu_die.json')['die']==policy['dies']['compute'][2:4], 'Check compute outline')
    require(b'10,975 x 16,000 um' in data('docs/design/layout.md'), 'Check base outline')
    catalog = {r['key']:r for r in load(STAGES)}
    floor = load(FLOOR)
    require(set(catalog) == {x['key'] for x in floor['blocks']}, 'Disjoint layout snapshots')
    layouts = load('flow/plan/layouts.json')
    results = []
    for row in floor['blocks']:
        key = row['key']
        r = catalog[key]
        run = r['run']
        root = 'results/layout_runs/'+run+'/'
        record = {f:r.get(f) for f in ('key','module','run','stage','what','cells','macros','drc',
                                       'die_um2','util','aim_ps','mhz','quick_mhz','mw','after','note')}
        record.update(count=row['count'], floor_run=row['run'], remarks=row['remarks'],
                      reports=[], corners=[], sources=[], children={})
        for phase in PHASES:
            path = root+phase+'.json'
            if path not in tree:
                continue
            raw = load(path)
            def metric(suffix):
                return next((v for k,v in reversed(list(raw.items())) if k.endswith('__'+suffix)),None)
            values = [metric(k) for k in ('design__instance__count__stdcell','design__instance__count__macros',
                'design__instance__area__stdcell','design__instance__area__macros','design__die__area',
                'design__instance__utilization','timing__setup__ws','timing__hold__ws','timing__setup__tns',
                'timing__hold__tns','power__total','route__drc_errors')]
            if any(v is not None for v in values):
                record['reports'].append([phase,path,*values])
        last = next((z for z in reversed(record['reports']) if z[2] is not None),None)
        if last is None:
            require(key=='hbm_ctrl_ram', 'No size report for '+run)
            last = ['catalog_cts',STAGES,r['cells'],r['macros'],None,None,r['die_um2'],r['util'],
                    r['setup_ps'],r['hold_ps'],None,None,None,None]
            record['reports'].append(last)
        if r['cells'] is not None:
            require(r['cells']==last[2] and r['macros']==last[3], 'Review latest size for '+run)
        else:
            require(key=='npu_strip' and last[2]==0 and last[3]==15, 'Review missing cell count')
        record['size_phase'] = last[0]
        if key in layouts:
            record['children'] = dict(Counter(x[1] for x in layouts[key].get('inside',[])))
        if key=='pe_group_fp4':
            record['children'] = {'pe_row_fp4':32}
            manifest['flow/pe_group_fp4_macros.tcl'] = tree['flow/pe_group_fp4_macros.tcl']
        sign = r.get('sign') or {}
        for corner in ('TT','SS','FF'):
            vals = [sign.get(k+'_'+corner) for k in ('setup_wns_ps','hold_wns_ps','fmax_mhz',
                         'power_busy_mw','power_idle_mw','power_full_memories_mw','check_ps')]
            if any(v is not None for v in vals):
                record['corners'].append([corner,*vals])
        src = root+'sources.json'
        if src in tree:
            for path,expected in sorted(load(src).items()):
                current = sha256(data(path)).hexdigest() if path in tree else None
                record['sources'].append([path,expected,current])
        # A same-name GDS is an artifact, not proof that this run was signed off.
        for name in (key, r['module'], key.replace('band0','band_even').replace('band1','band_odd')):
            path='gds/'+name+'_7nm_asap7.gds.gz'
            if path in tree:
                record['gds'] = path
                manifest[path] = tree[path]
                break
        results.append(record)
    rams = load('results/hbf_top_rams.json')
    require(round(sum(a['count']*a['words']*a['bits'] for a in rams['rams'])/1024) == rams['kibit_per_channel'],
            'HBF memory size mismatch')
    # Verify NPU RAM counts and dimensions against placement tables and LEFs.
    for key,(library,*shapes) in policy['memory_shapes'].items():
        r = next(b for b in results if b['key']==key)
        n = sum(m for m,_,_ in shapes)
        require(n+sum(r['children'].values())==r['macros'], 'RAM count mismatch '+key)
        area = 0
        for number,words,width in shapes:
            path=f'lay/{library}/ram2p_{words}x{width}.lef'
            w,h = re.search(r'SIZE\s+([\d.]+)\s+BY\s+([\d.]+)',data(path).decode()).groups()
            area += number*float(w)*float(h)
        # Mixed macros include non-RAM children. Only compare pure RAM footprints here.
        if not r['children'] and key!='hbm_ctrl_ram':
            actual = next(z[5] for z in r['reports'] if z[0]==r['size_phase'])
            require(abs(actual-area)<max(0.5,actual*0.0001), f'{key}: RAM area {area} != {actual}')
    return dict(revision=revision, files=manifest, blocks=results, gaps=floor['new'], rams=rams['rams'])


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('repo')
    cli.add_argument('--revision',default=REV)
    cli.add_argument('--check',action='store_true')
    args = cli.parse_args()
    report = capture(args.repo,args.revision)
    text = json.dumps(report,indent=1,ensure_ascii=False,sort_keys=True)+'\n'
    if args.check:
        require(OUT.read_text()==text,'Stale design snapshot')
    else:
        OUT.write_text(text)
    print(len(report['blocks']), 'layouts,',len(report['files']),'source objects')
