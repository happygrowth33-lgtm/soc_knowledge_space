"""Bind one-hot sense arbitration to the host control and its own implementation and check results."""
import json
from pathlib import Path

from . import directory12
from .history import ROOT, require, sha

KEY = 'eco13-dir-sense'
ARC = 'gds-'+KEY
HOST = 'eco12-dir-host'
PREV = 'gds-'+HOST
SUMMARY = 'evidence/summary.json'
EVIDENCE = ROOT/'wiki/evidence/eco13/directory/sense.json'
SOURCE = ROOT/'engineering/gds/eco13/sense'
DIRECTORY = 'rtl/hbf/hbf_rd_dir.sv'
GROUPS = {'np_idle','np_idle[7]','np_data','wr_busy','lr_void'}


def formatted(data):
    return sha((json.dumps(data,indent=2,sort_keys=True)+'\n').encode())


def verify_rtl(add, member, row):
    formal = row['formal']
    require(formal['selector_inputs'] == 98 and formal['passed']
            and member(ARC,'formal/proof.rc') == sha(b'0\n')
            and member(ARC,'formal/miter.sv') == sha((SOURCE/'miter.sv').read_bytes())
            and member(ARC,'methods/sense.patch') == sha((SOURCE/'sense.patch').read_bytes()),
            'Unverified selector comparison')
    require(set(formal['hashes']) == {'formal/'+n for n in ('proof.rc','proof.log','miter.sv','prove.ys','prove.py')},
            'Incomplete proof artifacts')
    for path,digest in formal['hashes'].items():
        require(member(ARC,path) == digest, 'Proof input or output changed '+path)
    for kind,original in [('directed','methods/directed.sv'),('controller','bench/probe.sv')]:
        test = row['rtl'][kind]
        prefix = 'rtl/'+kind+'/'
        require(test['kind'] == kind and test['mode'] == 'RTL' and '--assert' in test['flags']
                and (test['PL_LG'],test['NP_Q'],test['LAT_Q']) == (7,0,0)
                and test['bench'] == member(ARC,original)
                and member(ARC,prefix+'result.json') == formatted(test)
                and member(ARC,prefix+'compile.rc') == sha(b'0\n'), 'Wrong RTL test '+kind)
        for source,digest in test['sources'].items():
            path = source.replace('map/sense/src/','synth/src/')
            require(member(ARC,path) == digest, 'RTL replay input mismatch '+path)
        for name,digest in row['mapping']['sources'].items():
            require(test['sources'].get('map/sense/src/'+Path(name).name) == digest, 'RTL test used different sources')
    directed, control = row['rtl']['directed'], row['rtl']['controller']
    require((directed['cases'],directed['senses'],directed['mismatches'],directed['unknowns']) == (128,256,0,0)
            and directed['log'] == member(ARC,'rtl/directed/run.log')
            and member(ARC,'rtl/directed/run.rc') == sha(b'0\n'), 'RTL invalidation result changed')
    require((control['seeds'],control['completed_reads'],control['cycles']) == (512,32768,169677)
            and control['reference'] == member(ARC,'bench/reference.hex')
            and len(control['groups']) == 8, 'RTL controller workload incomplete')
    add('eng_directory_equivalence',KEY,HOST,ARC,'formal/proof.log','formal/miter.sv','methods/sense.patch',
        formal['selector_inputs'],directed['cases'],control['seeds'],control['completed_reads'],control['cycles'])


def verify_controller(add, member, row):
    gate, rtl = row['controller'], row['rtl']['controller']
    require(gate['logic'] == row['gate']['logic_sha256'] and gate['reference'] == rtl['reference']
            and gate['reference'] == member(directory12.PRIOR,'reference.hex')
            and formatted(gate) == member(ARC,'controller/replay.json')
            and len(gate['groups']) == 8 and gate['variant'] == 'sense', 'Wrong gate workload')
    for name in ('gate_tb.sv','probe.sv','cells.v','ff.v'):
        current = ('methods/' if name in ('cells.v','ff.v') else 'bench/')+name
        require(member(ARC,current) == member(directory12.PRIOR,'bench/'+name), 'Controller bench changed')
    for i,(a,b) in enumerate(zip(gate['groups'],rtl['groups'])):
        stage = 'controller/'+str(i)+'/'
        sim = 'rtl/'+stage
        earlier = 'replay/'+str(i)+'/'
        require(a['group'] == b['batch'] == i and a['vectors'] == b['vectors']
                == member(ARC,stage+'vectors.hex') == member(ARC,sim+'vectors.hex')
                == member(directory12.PRIOR,earlier+'vectors.hex')
                and member(ARC,stage+'run.log') == a['log'] and member(ARC,sim+'run.log') == b['log']
                and member(ARC,stage+'run.rc') == member(ARC,sim+'run.rc') == sha(b'0\n')
                and a['compared'] == member(ARC,stage+'compared.log') == member(directory12.PRIOR,earlier+'run.log')
                and a['passed'] and a['seeds'] == 64 and a['cycles'] == b['cycles'], 'Gate controller batch changed')
        add('eng_directory_controller',KEY,i,64,4096,a['cycles'],1,ARC,stage+'vectors.hex',stage+'run.log',SUMMARY)
    require(gate['passed'] and gate['seeds'] == 512
            and sum(g['cycles'] for g in gate['groups']) == gate['cycles'] == rtl['cycles'],
            'Controller replay did not match')


def verify_inputs(add, member, row):
    prior = row['control']
    require(prior['build'] == HOST and prior['archive'] == PREV
            and member(ARC,'control/comparison.json') == formatted(prior)
            and member(ARC,'prior/physical.json') == formatted(prior['inputs']), 'Wrong host timing control')
    require(set(prior['inputs']) == {'run.tcl','ss/routed.odb','ss/routed.spef','ff/routed.spef',
                                    'ss/route.log','ff/route.log'}, 'Missing prior extraction input')
    for name,digest in prior['inputs'].items():
        require(digest == member(PREV,'route/'+name),'Recheck used a different host input')
    for key,root,experiment in [(HOST,'control/',prior),(KEY,'route/',row)]:
        measurements = experiment['targeted']
        require(len(measurements) == 2 and {r['corner'] for r in measurements} == {'SS','FF'}, 'Missing path corner')
        for r in measurements:
            corner = r['corner']
            prefix = root+'inputs/'+corner.lower()+'/'
            require(len(r['paths']) == 5 and {p['port_group'] for p in r['paths']} == GROUPS
                    and member(ARC,prefix+'run.rc') == sha(b'0\n'), 'Incomplete input check')
            for name,digest in r['reports'].items():
                require(member(ARC,prefix+name) == digest,'Changed path report '+name)
            for p in r['paths']:
                port = p['port_group']
                require((p['start'] == port or p['start'].startswith(port+'[')) and p['file'] in r['reports'],
                        'Wrong path group')
                add('eng_directory_input_path',key,corner,port,p['start'],p['end'],p['setup_ps'],ARC,prefix+p['file'])


def populate(db,add,member,ids,version,build):
    raw = EVIDENCE.read_bytes()
    require(sha(raw) == member(ARC,SUMMARY),'Changed sense directory report')
    row = json.loads(raw)
    require(row['build'] == KEY and row['variant'] == 'sense', 'Wrong directory variant')
    before = ids[HOST]
    old = dict(db.execute('SELECT path,sha256 FROM rtl_file WHERE version=?',(before,)))
    mapping,route,stream = row['mapping'],row['route'],row['stream']
    files = mapping['sources']
    require(old.keys() == files.keys() and {p for p in old if old[p] != files[p]} == {DIRECTORY}
            and old[DIRECTORY] == member(ARC,'prior/hbf_rd_dir.sv')
            and files[DIRECTORY] == sha((SOURCE/'hbf_rd_dir.sv').read_bytes()),'Unexpected source delta')
    for name,digest in files.items():
        require(member(ARC,'synth/src/'+Path(name).name) == digest,'Unverified source '+name)
    require(member(ARC,'synth/map.json') == formatted(mapping) and member(ARC,'synth/rtl.json') == formatted(files)
            and mapping['recipe'] == member(ARC,'synth/synth.ys') == member(PREV,'synth/synth.ys')
            and mapping['synth_log'] == member(ARC,'synth/synth.log') and member(ARC,'synth/synth.rc') == sha(b'0\n')
            and mapping['netlist'] == member(ARC,'route/ss/mapped.v') == member(ARC,'synth/mapped.v')
            and mapping['netlist'] != member(PREV,'synth/mapped.v'), 'Different synthesis input or output')
    for name,digest in row['methods'].items():
        require(member(ARC,name) == digest, 'Unverified method '+name)
        if name.startswith('platform/') or name in ('methods/prior.json','methods/directed.sv','methods/fit.py'):
            require(member(PREV,name) == digest, 'Different control setup '+name)
    for name,digest in route['reports'].items():
        require(member(ARC,'route/'+name) == digest, 'Unverified route product '+name)
    require(member(ARC,'route/routing.lef') == member(PREV,'route/routing.lef')
            and stream['gds_sha256'] == member(ARC,directory12.SLOT)
            and stream['def_sha256'] == member(ARC,'route/ss/routed.def')
            and stream['top'] == 'hbf_rd_dir' and stream['status'] == 'pass'
            and stream['pins'] == stream['matched_labels'] == 398 and stream['bounds_um'] == [[0,0],[86.4,86.4]],
            'Incompatible stream or routing boundary')
    pins = json.loads((directory12.EVIDENCE/'eco7/slot.json').read_bytes())
    fit, conn, deck = row['compatibility'],row['connectivity'],row['public_deck']
    require(fit['prior_gds'] == pins['sha256'] and fit['same_boundary'] and fit['signal_matches'] == 396
            and fit['rail_matches'] == {'VDD':32,'VSS':32} and conn['ports'] == 396
            and formatted(dict(pins,sha256=stream['gds_sha256'])) == member(ARC,'layout/pincheck.json')
            and deck['violations'] == sum(deck['by_rule'].values()), 'Incomplete physical checks')
    uid = ids[KEY] = version('eco13-directory-sense',files,'read child synthesis / directory',
        'Standalone one-hot sense arbitration experiment. Retains the host retry plane and binary output tag.')
    db.execute('INSERT INTO rtl_requirement SELECT ?,requirement,basis FROM rtl_requirement WHERE version=?',(uid,before))
    cfg = dict(top='hbf_rd_dir',prior=directory12.PRIOR,reference=HOST,period_ps=900,threads=6,
               flow=route['reports']['run.tcl'],mapped_sha256=mapping['netlist'],recipe=mapping['recipe'],
               openroad=row['openroad'],routing_lef=route['reports']['routing.lef'],
               methods={n:h for n,h in row['methods'].items() if n.startswith(('platform/','methods/'))})
    build(KEY,uid,'hbf_rd_dir','GDS','sense',cfg,stream['gds_sha256'],ARC)
    add('eng_parent_synthesis',KEY,uid,'hbf_rd_dir','sense',ARC,'synth/',mapping['recipe'],mapping['netlist'],
        mapping['cells'],0,396,row['mapped_area_um2'],900)
    add('eng_layout',KEY,member(ARC,'route/ss/routed.v'),member(ARC,'route/ss/routed.spef'))
    add('eng_directory_route',KEY,'sense',directory12.PRIOR,before,ARC,SUMMARY,directory12.SLOT,mapping['netlist'],
        stream['gds_sha256'],mapping['cells'],stream['components'],stream['fillers'],stream['taps'],
        route['area_um2'],route['wire_um'],396,64,1,route['drc'],int(conn['clean']),
        deck['rules_checked'],deck['violations'],deck['wires'])
    directory12.register_timing(add,member,KEY,ARC,row)
    directory12.register_replay(add,member,KEY,ARC,row)
    verify_rtl(add,member,row)
    verify_controller(add,member,row)
    verify_inputs(add,member,row)
