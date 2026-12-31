"""Tie each physical rerun to its actual RTL, synthesis, seed and two corner reports."""
import json
import re

from . import adapter12, directory12, directory13, host_probe, sense_probe, overlay12, overlay13, overlay14, overlay15, overlay16, overlay17, overlay18, overlay19
from .eco11 import TAGS, MODELS
from .history import ROOT, canonical, require, sha

EVIDENCE = ROOT/'wiki/evidence/eco12'
ARCHIVE = 'gds-eco12-evidence'
DESIGNS = {'baseline','data','drain','syncdata'}


def receipt(member,name, archive=ARCHIVE):
    raw = (EVIDENCE/name).read_bytes()
    require(sha(raw)==member(archive,'evidence/'+name.split('/')[-1]), 'Changed ECO12 evidence '+name)
    return json.loads(raw)


def populate(db, add, member, ids, version, build, load_runs):
    raw = (EVIDENCE/'worktree.json').read_bytes()
    require(sha(raw)=='982c268cfa10c3ed8852a0a23f6281a60372734067f63a87b3d642fba6c250ac',
            'Unverified ECO12 checkout')
    obs = json.loads(raw)
    files = dict(db.execute("SELECT path,sha256 FROM eng_parent_checkout_file WHERE capture='ECO11'"))
    require(len(files)==28 and obs['files']==files,'Unexpected local RTL delta')
    add('eng_parent_checkout','ECO12',obs['observed'],obs['base_commit'],sha(canonical(files).encode()))
    for name,digest in sorted(files.items()):
        add('eng_parent_checkout_file','ECO12',name,digest)

    extended = (EVIDENCE/'extended.json').read_bytes()
    require(sha(extended)=='ab76feeb7cc63a086ef286ecee8b4a3293d0dd5dffab41922d4daff4ecd29635',
            'Changed extended checkout')
    bundle = json.loads(extended)
    extra = bundle['files']
    require(bundle['base_commit']==obs['base_commit'] and not bundle['missing'] and len(extra)==43
            and all(extra.get(path)==digest for path,digest in files.items()),
            'Extended checkout does not reproduce the 28 inputs')
    add('eng_parent_checkout','ECO12-full',bundle['observed'],bundle['base_commit'],sha(canonical(extra).encode()))
    for name,digest in sorted(extra.items()):
        add('eng_parent_checkout_file','ECO12-full',name,digest)

    host_probe.populate(add,member,version,build)
    adapter12.populate(db,add,member)
    directory12.populate(db,add,member,ids,version,build)
    directory13.populate(db,add,member,ids,version,build)
    sense_probe.populate(db,add,member,ids,version,build)
    for current,control,reason in (
        ('eco12-dir-host','eco12-dir-sync','host retry RTL'),
        ('eco12-dir-local','eco12-dir-sync','local directory and plane RTL'),
        ('eco12-dir-drive','eco12-dir-host','buffer drive strength'),
        ('eco13-dir-sense','eco12-dir-host','one-hot sense selector'),
        ('kv260-sync','kv260-retry','synchronized read plane'),
        ('kv260-host','kv260-sync','host retry RTL'),
        ('kv260-sense','kv260-sense-dsp','disable DSP inference for the checker row stimulus'),
    ):
        add('eng_build_control',current,control,reason)
    overlay12.populate(db,add,member)
    overlay13.populate(db,add,member)
    overlay14.populate(db,add,member)
    overlay15.populate(db,add,member)
    overlay16.populate(db,add,member)
    overlay17.populate(db,add,member)
    overlay18.populate(db,add,member)
    overlay19.populate(db,add,member)
    models = {label:dict(block=block,macros=macros,netlist=netlist,synth=synth)
              for label,block,macros,netlist,synth in db.execute("""
        SELECT v.label,m.block,m.macros,n.sha256,s.sha256 FROM eng_parent_model m
        JOIN rtl_version v ON v.id=m.version
        JOIN eng_member n ON n.archive=m.archive AND n.path=m.netlist
        JOIN eng_member s ON s.archive=m.archive AND s.path=m.synth_script""")}
    previous = json.loads((EVIDENCE.parent/'eco11/runs.json').read_bytes())
    platform = receipt(member,'platform.json')
    require(platform==json.loads((EVIDENCE.parent/'eco11/platform.json').read_bytes()),'New platform')
    runs = receipt(member,'runs.json')
    links = receipt(member,'links.json')
    power = receipt(member,'power.json')
    require(set(links)=={arm+'/'+tag for arm in ('libaware','resize') for tag in DESIGNS}
            and len(runs)==8 and {r['prefix'][5:-1] for r in runs}==set(links)
            and len({r['recipe'] for r in runs})==4, 'Missing ECO12 placement or resize run')
    ingest(db,add,member,ids,build,load_runs,models,platform,previous,runs,links,power)

    for arm in ('spread','negotiate'):
        load_followup(db,add,member,ids,build,load_runs,models,platform,previous+runs,arm)


def load_followup(db,add,member,ids,build,load_runs,models,platform,previous,arm):
    archive = 'gds-eco12-'+arm+'-evidence'
    def read(name):
        return receipt(member,arm+'/'+name+'.json',archive)
    runs = read('runs')
    links = read('links') if arm=='spread' else {}
    designs = DESIGNS if arm=='spread' else DESIGNS-{'baseline'}
    expected = {arm+'/'+tag for tag in designs}
    require(len(runs)==len(designs) and {r['prefix'][5:-1] for r in runs}==expected
            and len({r['recipe'] for r in runs})==(2 if 'baseline' in designs else 1) and read('platform')==platform
            and (set(links)==expected if arm=='spread' else not links),'Incomplete run matrix '+arm)
    ingest(db,add,member,ids,build,load_runs,models,platform,previous,runs,links,read('power'))


def ingest(db,add,member,ids,build,load_runs,models,platform,previous,runs,links,power):
    lookup = load_runs(add,member,build,ids,models,sha(canonical(platform).encode()),links,runs,earlier=previous)
    require({r['prefix']+c['power'] for r in runs for c in r['corners']}==set(power),
            'Power reports differ from STA coverage')
    for r in runs:
        physical(db,add,member,lookup,r,models[r['model']],links)
        for c in r['corners']:
            path = r['prefix']+c['power']
            text = power[path]
            digest = sha(text.encode())
            total, = [line for line in text.splitlines() if line.startswith('Total ')]
            require(digest==member(r['archive'],path) and abs(float(total.split()[4])*1000-c['mw'])<1e-6,
                    'Unverified power '+path)
            warnings = re.findall(r'^\[WARNING ([^\]]+)\]',text,re.MULTILINE)
            add('eng_parent_power_report',r['id'],c['corner'],'global route','vectorless',c['mw'],
                ', '.join(warnings) or None,r['archive'],path,digest)


def physical(db,add,member,lookup,r,model,links):
    key,arm,tag = r['id'],r['arm'],r['prefix'].split('/')[-2]
    arc,p,flow,place = r['archive'],r['prefix'],r['flow'],r['placement']
    fresh = arm=='libaware'
    spread = arm=='spread'
    resize = arm in ('resize','spread')
    seed = ('trunk' if tag=='baseline' else 'combo')+'-'+tag
    ref = 'eco10-wide-baseline' if fresh and tag=='baseline' else 'eco11-'+seed
    restart = ref
    if spread:
        ref = 'eco12-resize-'+tag
    stage = None if fresh else ('branched' if resize else 'cts')
    require(arm in ('libaware','resize','spread','negotiate') and tag in DESIGNS and r['batch']=='eco12'
            and r['model']==TAGS[tag] and key=='eco12-'+arm+'-'+tag and arc=='gds-'+key
            and p=='runs/'+arm+'/'+tag+'/' and r['parent_stage']==stage
            and r['parent']==(None if fresh else restart) and flow['hop']==(120 if resize else 0)
            and flow['threads']==(3 if fresh else 2) and flow['extra_iterations']==(12 if arm=='negotiate' else 0),
            'Unexpected physical policy '+key)
    if not fresh:
        require(flow['placement_recipe']==lookup[restart]['recipe'],'Wrong restart policy '+key)
    controls=db.execute("""SELECT floorplan_sha256,moved_macros,b.netlist_sha256,b.version=h.version,
                           b.std_cells,h.std_cells FROM eng_parent_placement f
                           JOIN eng_parent_history b USING(build) JOIN eng_parent_history h ON h.build=?
                           WHERE f.build=?""",(key,ref)).fetchone()
    require(controls and controls[2]==model['netlist'] and controls[3], 'Control changed RTL '+key)
    floor,moved = controls[:2]
    inputs = place['inputs']
    root = 'variants/'+tag+'/'
    require(member(MODELS,root+'locked.v')==model['netlist']
            and place['manifest']==member(arc,p+'inputs.sha256')
            and flow['input_set']==sha(canonical(inputs).encode()),'Wrong physical manifest '+key)
    for name,digest in inputs.items():
        if name.startswith('spread/') and spread:
            expected = member('gds-eco12-spread-evidence',name)
        elif name.startswith(('fresh/','recipe/')):
            expected = member(ARCHIVE,name if fresh else 'parent/'+name)
        else:
            path = name.replace('models/','variants/',1) if name.startswith('models/common/') else root+name
            expected = member(MODELS,path)
        require(digest==expected,'Unverified implementation input '+name)
    if fresh:
        layout, = [v for n,v in inputs.items() if n.endswith('/placement.tcl')]
        libs = r['libraries']
        require(layout==floor and len(libs)==(6 if tag=='baseline' else 4)
                and {n for n in inputs if n.endswith('_SS.lib')}=={'models/'+m+'_SS.lib' for m in libs},
                'Placement or macro library coverage changed '+key)
        for master,lib in sorted(libs.items()):
            path = 'models/'+master+'_SS.lib'
            require(lib['sha256']==inputs[path] and min(lib['setup'],lib['ctoq'],lib['pins'])>0,
                    'Untimed macro '+master)
            add('eng_parent_macro_timing',key,master,lib['setup'],lib['ctoq'],lib['pins'],MODELS,root+path)
    else:
        require(not r['libraries'],'Unexpected placement pass '+key)

    grid = place['grid']
    steps = r['steps']
    stages = ['placed','branched','cts'] if fresh else (['resized','cts'] if resize else [])
    require(len(stages)==len(place['moves']) and grid==({'VDD':'OK','VSS':'OK'} if stages else {}),
            'Grid or displacement record changed '+key)
    for name,(count,mean,peak) in zip(stages,place['moves']):
        require(steps[name]['instances']==count+model['macros'],'Wrong legalization count '+key)
        add('eng_parent_displacement',key,name,count,mean,peak)
    add('eng_parent_placement',key,ref,place['manifest'],floor,moved,0,None,grid.get('VDD'),grid.get('VSS'))
    mapped, = db.execute("""SELECT s.build FROM eng_parent_synthesis s JOIN rtl_build b ON b.version=s.version
                            WHERE b.build=? AND s.netlist_sha256=?""",(key,model['netlist'])).fetchall()
    add('eng_parent_inputs',key,mapped[0],place['manifest'],floor,moved,
        (64 if tag=='baseline' else 16) if fresh else None,grid.get('VDD'),grid.get('VSS'))
    if stages:
        proof=links[arm+'/'+tag]
        a,b=proof['before'],proof['after']
        source=steps['placed'] if fresh else lookup[restart]['steps']['branched']
        output=steps[proof['stage']]
        require(proof['stage']==('branched' if fresh else 'resized')
                and a['sha256']==source['def'] and b['sha256']==output['def']
                and all(a[k]==b[k] for k in ('signals','terminals','digest'))
                and b['buffers']==proof['inserted']==sum(proof['inserted_masters'].values())
                ==output['instances']-source['instances']
                and proof['changed_masters']==sum(proof['master_pairs'].values())
                and (proof['changed_masters']>0)==resize,'Changed function or terminal set '+key)
        if spread:
            prior = db.execute("""SELECT c.endpoints_sha256,r.inserted,r.changed_cells FROM eng_parent_repair r
                               JOIN eng_parent_connectivity c USING(build) WHERE r.build=?""",(ref,)).fetchone()
            x = r['spread']
            require(tuple(prior)==(b['digest'],b['buffers'],proof['changed_masters'])
                    and 0<x['moved']<=x['cells']==place['moves'][0][0]
                    and 0<x['hb']<=x['repeaters']<=x['cells'],'Changed repaired netlist '+key)
            add('eng_parent_spread',key,x['cells'],x['moved'],x['repeaters'],x['hb'],arc,
                p+'spread/net.txt',p+'spread/place.txt')
        if resize:
            add('eng_parent_connectivity',key,b['buffers'],b['signals'],b['terminals'],b['digest'])
        add('eng_parent_repair',key,proof['stage'],proof['changed_masters'],b['buffers'],
            a['sha256'],b['sha256'],'gds-eco12-spread-evidence' if spread else ARCHIVE,'evidence/links.json')
    else:
        require(set(steps)=={'guides'} and controls[4]==controls[5],'CTS restart changed cell count')
    for c in r['corners']:
        loc=p+('ff/' if c['corner']=='FF' else '')
        timing = db.execute("""SELECT constraints_sha256 FROM eng_parent_estimate
                               WHERE build=? AND corner=?""",(ref,c['corner'])).fetchone()
        require(timing and timing[0]==c['normalized_sdc'],'Constraint change invalidates comparison '+key)
        require(member(arc,loc+'run.rc')==sha(b'0\n'),'Failed route or timing analysis '+key)
        add('eng_parent_timing_path',key,c['corner'],c['from_pin'],c['to_pin'],c['setup_tns'],
            c['hold_tns'],c['recovery_ps'],arc,loc+'paths-max.rpt',loc+'paths-min.rpt')
