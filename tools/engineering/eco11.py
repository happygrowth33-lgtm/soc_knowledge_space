"""Join the ECO11 RTL cuts, simulations, board failures and physical checkpoints."""
import json
import re

from .history import ROOT, canonical, require, sha
from . import synthesis11, regression11, sync_probe, overlay11, adapter11

EVIDENCE = ROOT/'wiki/evidence/eco11'
MODELS = 'gds-eco11-models'
TAGS = {'syncread':'eco7-read', 'syncdata':'eco11-data', 'syncadapter':'eco11-adapter',
        'data':'eco8-data', 'drain':'eco11-drain', 'baseline':'eco8-read', 'reset':'eco9-reset'}


def populate(db, add, member, ids, version, build, load_runs):
    def receipt(name, archive='gds-eco11-evidence', path=None):
        raw = (EVIDENCE/name).read_bytes()
        require(sha(raw)==member(archive,path or 'evidence/'+name),'Changed ECO11 receipt '+name)
        return json.loads(raw)

    models = synthesis11.populate(db,add,member,ids,version)
    regression11.populate(db,add,member,ids,version)
    from .retry_isolation import populate as isolate
    isolate(add,member,ids,version)
    stress(add,member,ids,receipt)
    sync_probe.populate(add,member,version,build)
    overlay11.populate(db,add,member)

    obs = receipt('worktree.json')
    previous = dict(db.execute("SELECT path,sha256 FROM eng_parent_checkout_file WHERE capture='ECO10'"))
    current = obs['files']
    change = 'rtl/hbf/hbf_wr_pln.sv'
    require(previous.keys()==current.keys() and {n for n in previous if previous[n]!=current[n]}=={change}
            and current[change]==sha((ROOT/'engineering/gds/eco11/hbf_wr_pln.sv').read_bytes()),
            'Unexpected checkout delta')
    add('eng_parent_checkout','ECO11',obs['observed'],obs['base_commit'],sha(canonical(current).encode()))
    for path,digest in sorted(current.items()):
        add('eng_parent_checkout_file','ECO11',path,digest)

    earlier = json.loads((EVIDENCE.parent/'eco10/runs.json').read_bytes())
    platform = receipt('platform.json')
    require(platform==json.loads((EVIDENCE.parent/'eco10/platform.json').read_bytes()),'Platform mismatch')
    runs = receipt('runs.json')
    links = receipt('links.json')
    require(len(runs)==18 and len(links)==17 and len({r['recipe'] for r in runs})==13,
            'Incomplete ECO11 physical batch')
    lookup = load_runs(add,member,build,ids,models,sha(canonical(platform).encode()),links,runs,earlier=earlier)
    for r in runs:
        physical(db,add,member,lookup,r,models[r['model']])
    extraction(add,member,lookup['eco11-adapter-syncadapter'],receipt('extraction.json'))
    adapter11.populate(db,add,member)
    power_reports(db,add,member,json.loads((EVIDENCE/'power.json').read_text()))


def power_reports(db,add,member,reports):
    """Verify the original reports, including warnings absent from numeric summaries."""
    rows = db.execute("""SELECT build,corner,'global route',archive,power,power_mw
                         FROM eng_parent_estimate WHERE build LIKE 'eco11-%'
                         UNION ALL
                         SELECT build,corner,'extracted',archive,replace(spef,'routed.spef','power.rpt'),power_mw
                         FROM eng_adapter_extraction WHERE build LIKE 'eco11-%'
                         ORDER BY build,corner,3""").fetchall()
    require(len(rows)==len(reports)==38 and {row[4] for row in rows}==set(reports),
            'Incomplete ECO11 power reports')
    for build_id,corner,stage,archive,path,mw in rows:
        report=reports[path]
        digest=sha(report.encode())
        require(digest==member(archive,path),'Unverified power report '+path)
        total,=[line for line in report.splitlines() if line.startswith('Total ')]
        require(abs(float(total.split()[4])*1000-mw)<1e-6,'Power total mismatch '+path)
        warnings=re.findall(r'^\[WARNING ([^\]]+)\]',report,re.MULTILINE)
        add('eng_parent_power_report',build_id,corner,stage,'vectorless',mw,
            ', '.join(warnings) or None,archive,path,digest)


def stress(add,member,ids,receipt):
    arc='gds-eco11-stress'
    record=receipt('stress.json',arc,'stress/summary.json')
    original=json.loads((EVIDENCE/'sim_inputs.json').read_bytes())['drain2.json']['drain2-write']
    require(record['source_sha256']==original['files']['rtl/hbf/hbf_wr_pln.sv']
            and record['checker_sha256']==original['files']['tb/hbf_wr/ref_wr.py']
            and record['executable_sha256']==original['executable_sha256']
            and record['jobs_sha256']==member(arc,'stress/jobs.json'), 'Stress build differs')
    require([r['seed'] for r in record['runs']]==[3,4,5,6],'Missing drain replay')
    for r in record['runs']:
        root='stress/runs/'+r['name']+'/'
        for name,h in r['evidence'].items():
            require(h==member(arc,root+name),'Unverified additional seed '+name)
        require(r['summary_sha256']==member(arc,root+'summary.json') and r['passed']==46
                and not r['failed'] and 0<=r['overhead']<=200 and r['evidence']['run.rc']==sha(b'0\n'),
                'Incomplete write regression')
        add('eng_eco11_stress','eco11-'+r['name'],ids['eco11-sim-drain-write'],r['seed'],r['passed'],
            len(r['failed']),r['overhead'],200,record['executable_sha256'],arc,root+'run.log',root+r['xml'])


def physical(db,add,member,lookup,r,model):
    key,arm,tag=r['id'],r['arm'],r['prefix'].split('/')[-2]
    require(key=='eco11-'+arm+'-'+tag and r['batch']=='eco11' and r['model']==TAGS[tag],
            'Wrong trial identity '+key)
    p=r['placement']
    inputs=p['inputs']
    prefix='variants/'+tag+'/'
    require(member(MODELS,prefix+'locked.v')==model['netlist'] and
            p['manifest']==member(r['archive'],r['prefix']+'inputs.sha256') and
            sha(canonical(inputs).encode())==r['flow']['input_set'], 'Unverified implementation inputs '+key)
    for name,digest in inputs.items():
        path='variants/'+name[3:] if name.startswith('../common/') else (
            name if name.startswith('recipes/') else prefix+name)
        require(member(MODELS,path)==digest,'Bad recipe member '+path)
    floor,=[v for n,v in inputs.items() if n.endswith('placement.tcl')]
    grid=p['grid']
    moved={'wide':16,'lane':8,'strip':8,'combo':8}.get(arm,0)
    reference=r['parent']
    if reference:
        prior=lookup[reference]
        require(r['parent_stage']=='placed' and r['flow']['placement_recipe']==prior['recipe']
                and r['parent_hash']==member(prior['archive'],prior['prefix']+'placed.odb'),
                'Checkpoint provenance differs '+key)
        # The live restart reads its macro locations from the ODB, not the unused TCL default.
        floor,moved=db.execute('SELECT floorplan_sha256,moved_macros FROM eng_parent_placement WHERE build=?',
                               (reference,)).fetchone()
    elif tag in ('syncdata','drain','data'):
        reference=('eco10-' if tag=='data' else 'eco11-')+'tile-'+tag
    elif tag=='syncread':
        reference='eco11-lane-syncread'
    if reference and reference!=key:
        ref=lookup[reference]
        require(ref['model']==r['model'], 'Physical reference changed RTL')
        add('eng_parent_placement',key,reference,p['manifest'],floor,moved,0,None,grid.get('VDD'),grid.get('VSS'))
    if arm!='adapter':
        proof=r['steps']
        stages=['branched','cts'] if r['parent'] else ['placed','branched','cts']
        require(len(stages)==len(p['moves']) and (grid=={'VDD':'OK','VSS':'OK'} if arm!='tile' else not grid),
                'Missing stage evidence '+key)
        for stage,(n,mean,maximum) in zip(stages,p['moves']):
            require(n+model['macros']==proof[stage]['instances'],'Displacement count '+key)
            add('eng_parent_displacement',key,stage,n,mean,maximum)
    mapped=db.execute("""SELECT m.build FROM eng_parent_synthesis m JOIN rtl_build b ON b.version=m.version
                         WHERE b.build=? AND m.netlist_sha256=?""",(key,model['netlist'])).fetchone()
    require(mapped or tag=='reset', 'Missing synthesis replay '+key)
    threshold={'fan16':16,'combo':16,'fan24':24,'tile':64,'strip':64,'wide':64,'lane':64}.get(arm)
    add('eng_parent_inputs',key,mapped[0] if mapped else None,p['manifest'],floor,moved,threshold,
        grid.get('VDD'),grid.get('VSS'))
    for c in r['corners']:
        loc=r['prefix']+('ff/' if c['corner']=='FF' else '')
        add('eng_parent_timing_path',key,c['corner'],c['from_pin'],c['to_pin'],c['setup_tns'],
            c['hold_tns'],c['recovery_ps'],r['archive'],loc+'paths-max.rpt',loc+'paths-min.rpt')


def extraction(add,member,run,results):
    arc=run['archive']
    require(run['metrics']['overflow']==0 and set(results)=={'SS','FF'},'Missing adapter route')
    for corner,folder in (('SS','detail'),('FF','fast')):
        prefix=run['prefix']+folder+'/'
        x=results[corner]
        require(x['log']==member(arc,prefix+'run.log') and x['spef']==member(arc,prefix+'routed.spef')
                and member(arc,prefix+'run.rc')==sha(b'0\n')
                and x['connected']==1 and x['markers'][-1]==0 and x['vdd']==x['vss']=='OK',
                'Adapter extraction incomplete')
        for n,h in x['reports'].items():
            require(member(arc,prefix+n)==h,'Adapter report mismatch '+n)
        add('eng_adapter_extraction',run['id'],corner,x['setup_ps'],x['hold_ps'],x['power_mw'],
            x['violations'],x['connected'],arc,prefix+'routed.spef',prefix+'run.log',x['vdd'],x['vss'],
            x['markers'][-1])
