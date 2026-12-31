"""Bind the ECO11 synthesis matrix to versioned source manifests and archived outputs."""
import json
from pathlib import Path

from .history import ROOT, require, sha

ARC = 'gds-eco11-synthesis'
EVIDENCE = ROOT/'wiki/evidence'
BLOCKS = {'read':'hbf_rd_core', 'data':'hbf_dat', 'adapter':'ucie_adapter_wrap',
          'directory':'hbf_rd_dir', 'plane0':'hbf_rd_plane', 'plane1':'hbf_rd_plane'}
PARENTS = {'sdd/read':'eco7-read', 'worktree/read':'eco8-read',
           'sdd/data':'eco11-data', 'worktree/data':'eco8-data', 'repair/data':'eco11-repair',
           'single/data':'eco11-single', 'drain/data':'eco11-drain',
           'sdd/adapter':'eco11-adapter', 'worktree/adapter':'eco7-adapter'}
PREVIOUS = {'eco11-data':'eco8-data','eco11-repair':'eco8-data',
            'eco11-single':'eco8-data','eco11-drain':'eco8-data','eco11-adapter':'eco7-adapter'}
NOTES = {
    'eco11-data':'Synchronized design adbdae87 under the ECO8 memory boundary.',
    'eco11-repair':'Two-plane reservation experiment failed a second seed. No qualification credit.',
    'eco11-single':'Single-plane reservation experiment failed the throughput test.',
    'eco11-drain':'Second reservation waits for directory retirement. See the write regression results.',
    'eco11-adapter':'Package from adbdae87 with the ECO7 RX implementation and memory declarations.'
}


def checked_matrix(member):
    def evidence(name,path):
        raw=(EVIDENCE/'eco11'/name).read_bytes()
        require(sha(raw)==member(ARC,'mapped/'+path),'Synthesis evidence changed '+name)
        return json.loads(raw)

    tools=evidence('synthesis-tools.json','tools.json')
    require(len(tools['libraries'])==5 and tools['yosys'].startswith('Yosys 0.64 '),'Wrong synthesis platform')
    rows=evidence('synthesis.json','comparison.json')
    expected=set(PARENTS)|{'rtl/sdd/adapter','rtl/worktree/adapter'}
    expected.update(s+'/'+k for s in ('sdd','worktree','slice0') for k in ('directory','plane0','plane1'))
    require(set(rows)==expected,'Missing synthesis result')
    old={s:json.loads((EVIDENCE/'eco10'/(s+'.json')).read_bytes())['files'] for s in ('sdd','worktree')}
    for key,r in rows.items():
        source,kind=key.rsplit('/',1)
        p='mapped/'+key+'/'
        def check(path,digest):
            require(member(ARC,p+path)==digest,'Bad synthesis input or product '+p+path)
        check('synth.ys',r['recipe'])
        check('synth.log',r['synth_log'])
        check('synth.rc',sha(b'0\n'))
        check('mapped.v',r['mapped'])
        if 'linked' in r:check('locked.v',r['linked'])
        if 'buffer' in r:check('buffer.sv',r['buffer'])
        check('rtl.json',r['rtl_manifest'])
        require(r['rtl_manifest']==sha((json.dumps(r['rtl'],sort_keys=True,indent=2)+'\n').encode()),
                'Mismatched synthesis manifest '+key)
        for name,digest in r['rtl'].items():
            check('src/'+Path(name).name,digest)
            captured=old.get(source.split('/')[-1],{})
            if name in captured:require(captured[name]==digest,'Source observation changed '+name)
        for name,digest in r.get('physical',{}).items():check(name,digest)
        ref=rows['worktree/'+kind]
        for field in ('pins','ports','physical','macros','macro_count','recipe','period_ps'):
            require(r.get(field)==ref.get(field),'Changed synthesis boundary '+key+' '+field)
        if kind in ('plane0','plane1'):
            parent=rows[source+'/directory']['rtl']
            require(all(parent[n]==v for n,v in r['rtl'].items()),'Wrong plane version')
    require(rows['slice0/directory']['mapped']==member('gds-slice0-fit','synth/mapped.v'),
            'Routed directory digest differs')
    require(rows['sdd/adapter']['rtl']['gds-evtbnd-bank/synth/src/ucie_adapter_rx.sv']==
            rows['worktree/adapter']['rtl']['gds-evtbnd-bank/synth/src/ucie_adapter_rx.sv'],
            'Physical RX changed in package experiment')
    # The simulation boundary is larger than the synthesized parent. Verify every
    # RTL file inside each shared cut, leaving wrappers and the testbench distinct.
    inputs=json.loads((EVIDENCE/'eco11/sim_inputs.json').read_bytes())
    jobs={k:v for batch in inputs.values() for k,v in batch.items()}
    for source in ('worktree','sdd','drain','repair','single'):
        case='local' if source=='worktree' else source
        for kind in (('read','data','directory') if source in ('worktree','sdd') else ('data',)):
            key=source+'/'+kind
            actual=jobs[case+('-write' if kind=='data' else '-read')]['files']
            scope={p:v for p,v in rows[key]['rtl'].items() if p.startswith('rtl/')}
            require(len(scope)=={'read':7,'data':17,'directory':5}[kind]
                    and all(actual.get(p)==v for p,v in scope.items()),'Simulation cut differs '+key)
    return rows


def populate(db,add,member,ids,version):
    rows=checked_matrix(member)
    models={}
    for name in ('eco8','eco9'):
        models.update(json.loads((EVIDENCE/name/'models.json').read_bytes()))
    by_path={}
    for key,label in PARENTS.items():
        r=rows[key]
        kind=key.split('/')[-1]
        block=BLOCKS[kind]
        p='mapped/'+key+'/'
        files=r['rtl'].copy()
        if 'buffer' in r and label!='eco7-read':
            files['technology/buffer.sv']=r['buffer']
        if label in PREVIOUS:
            prev=ids[PREVIOUS[label]]
            uid=ids[label]=version(label,files,'parent synthesis inputs / '+block,NOTES[label])
            add('eng_parent_model',uid,block,label.upper(),prev,ARC,p+'rtl.json',p+'synth.ys',p+'synth.log',
                p+'locked.v',r['logic'],r['macro_count'],r['pins'],r['period_ps'])
            delta={n for n, in db.execute('SELECT path FROM eng_parent_change WHERE version=?',(uid,))}
            require(delta==set(r['changed']) and delta,'Wrong source delta '+key)
            db.execute('INSERT INTO rtl_requirement SELECT ?,requirement,basis FROM rtl_requirement WHERE version=?',
                       (uid,prev))
        else:
            uid=ids[label]
            old=models[label]
            require(old['netlist']==r['linked'] and old['mapped']==r['logic']
                    and old['macros']==r['macro_count'] and old['pins']==r['pins']
                    and old['period_ps']==r['period_ps'],'Different linked parent '+label)
            require(files==dict(db.execute('SELECT path,sha256 FROM rtl_file WHERE version=?',(uid,))),
                    'Parent source mismatch '+key)
        by_path[key]=uid
        # ECO7 read has the same RTL bytes and linked netlist. Record the actual replay
        # script, which declares an unused bank-buffer primitive, on this batch of runs.
        models[label]=dict(archive=ARC,prefix=p,block=block,netlist=r['linked'],mapped=r['logic'],
                           macros=r['macro_count'],pins=r['pins'],period_ps=r['period_ps'],
                           synth=r['recipe'],synth_log=r['synth_log'],changes=r['changed'],buffer=r.get('buffer'))
    for source in ('worktree','sdd','slice0'):
        for kind in ('directory','plane0'):
            key=source+'/'+kind
            display='plane' if kind=='plane0' else kind
            label='eco11-'+display+'-'+source
            uid=version(label,rows[key]['rtl'],'read child synthesis / '+display,
                        'Separate child mapping. Only the matching slice0 directory is in the reference stream.')
            by_path[key]=uid
            if kind=='plane0':by_path[source+'/plane1']=uid
            for req in ('need/read_status','need/retry','nand/N30'):
                add('rtl_requirement',uid,req,'child synthesis context')
        if source!='slice0':
            key='rtl/'+source+'/adapter'
            uid=version('eco11-raw-'+source,rows[key]['rtl'],'adapter synthesis / source receiver',
                        'RTL adapter receiver, outside the physical implementation experiment.')
            by_path[key]=uid
            db.execute('INSERT INTO rtl_requirement SELECT ?,requirement,basis FROM rtl_requirement WHERE version=?',
                       (uid,ids['eco7-adapter']))
    for key,r in sorted(rows.items()):
        source,kind=key.rsplit('/',1)
        uid=by_path[key]
        add('eng_parent_synthesis','eco11-map-'+key.replace('/','-'),uid,BLOCKS[kind],source.replace('/','-'),
            ARC,'mapped/'+key+'/',r['recipe'],r.get('linked',r['mapped']),r['logic'],r['macro_count'],
            r['pins'],r['standard_cell_area_um2'],r['period_ps'])
    return models
