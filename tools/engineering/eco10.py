"""Import independent physical trials and the separate metal-only revision."""
import json
from .history import ROOT, canonical, require, sha
from . import retry

BASE = ROOT/'wiki/evidence'
MODELS = 'gds-eco10-models'
LAYOUT = 'gds-eco10-assembly'


def populate(db, add, member, ids, version, build, load_runs):
    def receipt(name, archive='gds-eco10-evidence', folder='evidence'):
        raw = (BASE/'eco10'/name).read_bytes()
        path = folder+'/'+name if folder else name
        require(sha(raw) == member(archive, path), 'Evidence changed '+name)
        return json.loads(raw)

    runs = receipt('runs.json')
    floors = receipt('floor.json', MODELS, '')
    platform = receipt('platform.json')
    models = json.loads((BASE/'eco9/models.json').read_bytes())
    require(platform == json.loads((BASE/'eco9/platform.json').read_bytes()), 'Different tool or library set')
    tags = {'baseline':'eco8-read', 'reset':'eco9-reset', 'data':'eco8-data'}
    expected = {(a,t) for a in ('tile','settle','relax') for t in tags}
    expected.update((a,t) for a in ('lane','wide','clean','rail') for t in ('baseline','reset'))
    expected.add(('iterate','data'))
    require(len(runs)==len(expected)==18 and len({r['recipe'] for r in runs})==11, 'Incomplete ECO10 matrix')
    links = receipt('links.json')
    require(len(links)==17, 'Missing endpoint comparisons')
    load_runs(add,member,build,ids,models,sha(canonical(platform).encode()),links,runs)
    for r in runs:
        key, arm, tag = r['id'], r['arm'], r['prefix'].split('/')[-2]
        require((arm,tag) in expected and r['model']==tags[tag] and r['batch']=='eco10'
                and key=='eco10-'+arm+'-'+tag and r['prefix']=='runs/'+arm+'/'+tag+'/', 'Bad input identity')
        expected.remove((arm,tag))
        model = models[r['model']]
        prefix = 'variants/'+tag+'/'
        control = r['parent'] or 'eco9-control-'+tag
        ref = db.execute('SELECT version,netlist_sha256,period_ps FROM eng_parent_history WHERE build=?',
                         (control,)).fetchone()
        require(ref and tuple(ref)==(ids[r['model']],model['netlist'],1000)
                and model['netlist']==member(MODELS,prefix+'locked.v'), 'Changed P&R input '+key)
        p = r['placement']
        inputs = p['inputs']
        require(p['manifest']==member(r['archive'],r['prefix']+'inputs.sha256')
                and sha(canonical(inputs).encode())==r['flow']['input_set'], 'Bad physical inputs '+key)
        for name, digest in inputs.items():
            if name.startswith('../common/'):
                path = 'variants/'+name[3:]
            else:
                path = name if name.startswith('recipes/') else prefix+name
            require(digest==member(MODELS,path), 'Input changed '+path)
        floor_hash, = [d for n,d in inputs.items() if n.endswith('placement.tcl')]
        moved = 0
        if tag!='data':
            floor = floors[{'rail':'wide','lane':'lane','wide':'wide'}.get(arm,'baseline')]
            require(floor_hash==floor['digest'] and not floor['geometry_errors'], 'Floorplan changed')
            moved = floor['moved']
        grid = p['grid']
        checked = arm in ('lane','wide','clean','rail')
        cropped = arm in ('clean','rail')
        require(grid==({'VDD':'OK','VSS':'OK'} if checked else {}) and
                p['rows']==(floors['baseline']['checked_row_segments'] if cropped else None), 'Grid result changed')
        add('eng_parent_placement',key,control,p['manifest'],floor_hash,moved,int(cropped),p['rows'],
            grid.get('VDD'),grid.get('VSS'))
        restart = arm=='iterate'
        require((r['parent'],r['parent_stage']) == (('eco10-tile-data','cts') if restart else (None,None)),
                'Incorrect restart '+key)
        stages = () if restart else ('placed','branched','cts')
        require(len(stages)==len(p['moves']) and set(r['steps'])==(
            {'guides'} if restart else {'floor','global','guides',*stages}), 'Incomplete stage history')
        for stage,(count,mean,peak) in zip(stages,p['moves']):
            require(count+model['macros']==r['steps'][stage]['instances'], 'Wrong legalizer count')
            add('eng_parent_displacement',key,stage,count,mean,peak)
        for c in r['corners']:
            loc = r['prefix']+('ff/' if c['corner']=='FF' else '')
            add('eng_parent_timing_path',key,c['corner'],c['from_pin'],c['to_pin'],c['setup_tns'],
                c['hold_tns'],c['recovery_ps'],r['archive'],loc+'paths-max.rpt',loc+'paths-min.rpt')
    overlay(add,member,receipt)
    retry.populate(add,member,version,build)
    checkout(db,add)


def checkout(db,add):
    sources = [
        ('ECO10','worktree.json','30dbb687eeb8e7b5817429f0cd45def1a115c16fdd7fc635640a813cc123a348'),
        ('SDD-adbdae87','sdd.json','6d8f51498a9d286bda241be441b3f4a79113cc7418c01d4ebc6e6b07e837c458'),
    ]
    paths = {r[0] for r in db.execute("""SELECT DISTINCT path FROM rtl_file JOIN eng_parent_reference
                                       USING(version) WHERE path LIKE 'rtl/%'""")}
    for name,filename,expected in sources:
        raw = (BASE/'eco10'/filename).read_bytes()
        require(sha(raw)==expected, 'RTL observation changed '+name)
        capture = json.loads(raw)
        files = capture['files']
        require(set(files)<=paths and len(files)==28, 'Invalid checkout comparison')
        add('eng_parent_checkout',name,capture['observed'],capture['base_commit'],sha(canonical(files).encode()))
        for path,digest in sorted(files.items()):
            add('eng_parent_checkout_file',name,path,digest)


def overlay(add,member,receipt):
    a,b,c = (receipt(f+'.json',LAYOUT,'delivery') for f in ('assembly','independent','contacts'))
    s,t = (receipt(f+'.json',LAYOUT,'channel/final') for f in ('summary','tips'))
    old = json.loads((BASE/'eco8/assembly.json').read_bytes())
    path = 'delivery/'+a['file']
    require(a['base']==old['sha256'] and a['parents']==old['parents'] and
            a['sha256']==b['sha256']==member(LAYOUT,path) and a['top']==b['top']==old['top']
            and a['cells']==b['cells']==old['cells']+1 and a['channels']==b['channels']==16
            and a['signal_pins']==b['pins']==19879 and a['unresolved']==b['unresolved']==0
            and a['directory_sha256']==b['directory_sha256']==old['directory_sha256']
            and a['directory_positions']==b['directory_positions']==64 and b['status']=='pass'
            and not a['fully_routed'] and not a['signoff'], 'Invalid metal revision')
    require(s['source_def']==member('gds-eco6-channel','run/facing/channel/detailDirect/routed.def')
            and s['sha256']==a['def_sha256']==c['def_sha256']==member(LAYOUT,'channel/final/routed.def')
            and a['additions_sha256']==c['additions_sha256']==s['additions_sha256']==t['additions_sha256']
            ==member(LAYOUT,'channel/final/additions.json'), 'Upper wire sources changed')
    require(a['overlay_xor_dbu2']==0 and sum(a['boxes'].values())==b['overlay_boxes']
            and a['added_vias']==b['overlay_vias']==s['via45'] and s['restores_exact_def']
            and set(s['checks'])=={'30','40','45','50'}
            and all(all(layer[n]==0 for n in ('self_markers','existing_markers','missing_dbu2',
                    'extra_dbu2','overlap_dbu2')) for layer in s['checks'].values())
            and all(t[n]==0 for n in ('40_notch','40_space','50_notch','50_space')), 'Geometry changed')
    require(a['upper_nets']==s['total']==54008 and a['drawn']==s['drawn']==c['nets']==b['upper_drawn']
            and a['remaining']==s['remaining']==b['upper_open']==c['open_per_channel']==old['remaining']-a['added']
            and a['added']==s['additional']==c['new']==sum(c['new_by_interface'].values())
            and a['drawn']==c['retained']+a['added'] and s['endpoint_checks']==2*a['added'], 'Bad coverage')
    add('eng_upper_revision','ECO10','ECO8',a['top'],LAYOUT,path,a['sha256'],a['base'],a['def_sha256'],
        a['additions_sha256'],a['channels'],s['total'],a['added'],a['drawn'],a['remaining'],c['pins'],
        a['added_vias'],s['additional_wire_length_um'],0,0)
    for interface,count in sorted(c['new_by_interface'].items()):
        add('eng_upper_pair','ECO10',interface,count)
