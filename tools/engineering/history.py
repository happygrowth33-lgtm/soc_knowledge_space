"""Project immutable evidence into the same database as requirements and MA plans."""
from pathlib import Path
import hashlib
import json
import re
import sqlite3
from . import runner

ROOT=Path(__file__).resolve().parents[2]
ENG=ROOT/'engineering'
SCHEMA=ROOT/'db/engineering.sql'
CLOUD='runs/2026-12-30-cloud/'
RETRY='runs/2026-12-29-retry/'
KB='04982358a2bc5ebf50926eb9641e8d5dc413f134'
DESIGN='6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2'
CATALOG='a452deb45874980e2ab075f72d50d03c34ac5393'

def require(test,msg):
    if not test:
        raise ValueError(msg)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'))

def load(name):
    return json.loads((ENG/name).read_text())

def sources():
    return [SCHEMA,*sorted(ENG.rglob('*.json')),*sorted(ENG.rglob('*.log')),
            *sorted((ROOT/'tools/engineering').glob('*.py'))]

def populate(db):
    previous=db.row_factory
    try:
        db.row_factory=sqlite3.Row
        db.executescript(SCHEMA.read_text())
        insert_records(db)
    finally:
        db.row_factory=previous

def insert_records(db):
    from .revision import revisions
    archive=load('inputs/design.json')
    archive['snapshots']=revisions()
    def add(table,*items):
        sql='INSERT INTO '+table+' VALUES ('+','.join('?' for _ in items)+')'
        db.execute(sql,items)
    def source(key,path,design=False):
        if design:
            saved=archive['reports'][path]
            add('eng_source',key,'Anthropic_concept_to_gds',DESIGN,path,saved['sha256'])
            return saved.get('values')
        data=(ROOT/path).read_bytes()
        revision=KB if path.startswith('runs/') else CATALOG
        add('eng_source',key,'soc_knowledge_space',revision,path,sha(data))
        return data.decode()
    def val(table_id):
        return db.execute('SELECT * FROM experiment WHERE id=?',(table_id,)).fetchone()
    def numeric(s):
        return int(s.replace(',','')) if s else None

    # Restore counts from the source JSON using exact block, run and stage keys.
    design=json.loads(source('layout-catalog','data/design.json'))
    for item in design['layout'].values():
        target=db.execute('SELECT id FROM pnr WHERE block=? AND run=? AND stage=?',
                          (item['block'],item['run'],item['stage'])).fetchone()
        require(target,item['block'])
        add('eng_original_layout',target[0],numeric(item['cells']),numeric(item['macros']),'layout-catalog')

    # A focused RTL patch, before and after fingerprints, two tests and their observed results.
    inputs=json.loads(source('retry-inputs',RETRY+'inputs.json'))
    require(inputs['base']==DESIGN,'Unexpected design base')
    source('retry-fix',RETRY+'host-retry.patch')
    source('retry-report',RETRY+'README.md')
    for bid,label,plane_hash,log,status in [
        ('plane-before','Before focused patch',inputs['before'],'red_same','failed'),
        ('plane-after','After focused patch',inputs['files']['rtl/hbf/hbf_rd_plane.sv'],'move_final','passed')]:
        add('eng_build',bid,'hbf_rd_plane','rtl',label,'retry-inputs','focused RTL file',plane_hash)
        text=source(log,RETRY+'sim/'+log+'.log')
        for test in ['host_repeats','host_new_data']:
            seen=re.findall(r'test_hbf_top_move\.'+test+r' (failed|passed)\b',text)
            require(seen==[status],(log,test,seen))
            add('eng_observation',bid,test,'Verilator seed 1','pass' if status=='passed' else 'fail',
                'Host retry with a replacement page',log,None)

    # The same RTL code can produce different routed databases. Use actual artifact digests.
    source('repair-recipe',CLOUD+'cloud/repairs/eco.sh')
    source('repair-parent',CLOUD+'cloud/repairs/launch.sh')
    source('cloud-report',CLOUD+'README.md')
    trials=db.execute("SELECT * FROM physical_trial WHERE name GLOB 'cloud_*_ss' ORDER BY name").fetchall()
    require(len(trials)==12,'Expected twelve directory layouts')
    for trial in trials:
        variant=trial['name'][6:-3]
        build='route-'+variant
        manifest=source(build,CLOUD+'asap7/'+variant+'/ss/manifest.sha256')
        hashes={r.split()[1]:r.split()[0] for r in manifest.splitlines()}
        add('eng_build',build,trial['block'],'routed',variant,build,'routed DEF',hashes['routed.def'])
        add('eng_layout',build,hashes['routed.v'],hashes['routed.spef'])
        for corner in ['ss','ff']:
            tid='cloud_'+variant+'_'+corner
            row=db.execute('SELECT * FROM physical_trial WHERE name=?',(tid,)).fetchone()
            require(row['period_ps']==900 and row['block']==trial['block'] and row['corner']==corner.upper(),tid)
            log=source(tid,row['report'])
            add('eng_corner',build,tid,tid)
            if corner=='ss':
                count=int(re.findall(r'#scanned instances\s+= (\d+)',log)[-1])
                area,util=re.findall(r'Design area (\S+) um\^2 (\S+)% utilization',log)[-1]
                require(float(area)==trial['area_um2'],tid)
                add('eng_route_size',build,count,float(util),tid)
        x=val('CLOUD-GL-'+variant.replace('_','-').upper())
        proof=source('gate-'+variant,x['log'])
        require(x['total']==x['passed']==32768 and 'GATE_PASS seeds=512 completions=32768' in proof,variant)
        add('eng_observation',build,'gate replay','512 shared seeds','pass',
            'Zero-delay function only','gate-'+variant,x['id'])

    for record in json.loads((ENG/'records/changes.json').read_text()):
        add('eng_eco',*(record[k] for k in ['id','kind','block','before','after','cause','summary','risk','artifact']),None)
        for req,relation in record['requirements'].items():
            if relation=='regression':
                for key in ('before','after'):
                    row=db.execute('''SELECT 1 FROM experiment_link l JOIN eng_observation o
                                    ON o.experiment=l.experiment WHERE o.build=? AND l.requirement=?''',
                                   (record[key],req)).fetchone()
                    require(row,req)
            add('eng_impact',record['id'],req,relation)
        ll=record['lesson']
        add('eng_lesson',ll['id'],record['id'],*(ll[k] for k in
            ['applies','symptom','cause','prevention','guard','source']),'draft')

    # The archive includes a power report but no identity for the exact synthesized netlist.
    # The pinned source revision locates the report. It is not a claim about which RTL produced it.
    report=source('ecc-power','results/ecc_power.json',True)
    activity=source('ecc-toggles','results/ecc_hold.json',True)
    source('ecc-method','tb/hbf_ecc/power.py',True)
    source('ecc-power-tcl','tb/hbf_ecc/power.tcl',True)
    source('ecc-notes','docs/notes/notes_ecc.md',True)
    add('eng_build','decoder-archive','bch_dec','synthesis','Archived ECC estimate','ecc-power',
        'synthesized netlist unavailable',None)
    path='rtl/hbf/hbf_ecc_dec.sv'
    source('decoder-parent',path,True)
    line=db.execute('select line from source_line where requirement=? and path=?',('need/ecc',path)).fetchone()[0]
    require(archive['reports'][path]['instance_line']==line,'Check decoder scope')
    add('eng_component_scope','decoder-archive','need/ecc','hbf_ecc_dec','u_dec','decoder-parent',line,
        'Child decoder only. Historical estimate, no parent or SoC power credit.')
    for key,r in report.items():
        idle=key=='idle'
        if idle:
            mode='idle'
            context='ecc-idle'
            ber=None
            cycles=None
        else:
            mode,rate=key.split('_p')
            context='ecc-ber-'+rate
            ber=float(rate)
            cycles=activity[key]['n_cyc']
        rate=r['words_per_cycle']
        require(rate==(0 if idle else 0.75),key)
        if not db.execute('SELECT 1 FROM eng_power_context WHERE id=?',(context,)).fetchone():
            add('eng_power_context',context,'decoder-archive','OpenSTA estimate','ASAP7','TT',
                None,None,1000000000,'idle' if idle else 'read',ber,rate,64,
                'Quiescent data' if idle else 'RTL register group toggles, propagated in OpenSTA',
                None if idle else 'ecc-toggles',0,0,0,'ecc-method')
        powers=[r[n+'_w'] for n in ('internal','switching','leakage','total')]
        require(abs(sum(powers[:3])-powers[-1])<0.000002,'Power sum outside source rounding')
        if not idle:
            require(abs(r['pj_per_word']-1000*powers[-1]/rate)<1e-6,key)
        add('eng_power_sample',context,mode,'ecc-power',key,*powers,cycles)

    add_versions(db,add,archive)
    load_archive(db,add)
    attach_scope(db,add,archive["snapshots"][-1]["files"])
    load_jobs(db,add)
    load_review(db,add)
    from .streamout import populate as load_streams
    load_streams(db,add)
    from .closure import populate as load_closure
    load_closure(db,add)
    from .recheck import populate as load_rechecks
    load_rechecks(db,add)

def manifest(data):
    return {line.split()[1]:line.split()[0] for line in data.splitlines() if line.strip()}

def rtl_identity(files,scope,base):
    """Source-only digest is separate from revision identity and implementation recipe."""
    require(all(re.fullmatch('[a-f0-9]{64}',h) for h in files.values()),'Bad source hash')
    tree=sha(canonical(files).encode()) if files else None
    key=sha(canonical([base,scope,tree]).encode())
    return 'rtl-'+key[:16],tree

def build_identity(ver,block,stage,config,artifact):
    return sha(canonical([ver,block,stage,config,artifact]).encode())

def add_versions(db,add,archive):
    snapshots=archive['snapshots']
    current=snapshots[-1]['files']
    ids={}
    inputs={}
    def register(label,files,scope,base,note,origin='variant'):
        uid,tree=rtl_identity(files,scope,base)
        add('rtl_version',uid,label,origin,base,scope,tree,note)
        for path,h in sorted(files.items()):
            add('rtl_file',uid,path,h)
        ids[label]=uid
        inputs[label]=files
        return uid
    for i,s in enumerate(snapshots):
        files=s['files']
        uid=register('Review' if i==0 else 'Snapshot '+s['commit'][:8],files,'rtl tree',s['commit'],
                     'Committed files. A source anchor does not establish test coverage.','commit')
        db.execute("""INSERT INTO rtl_requirement SELECT DISTINCT ?,m.requirement,'source anchor'
                      FROM ma_rtl m JOIN rtl_file f ON f.version=? AND m.path=f.path""",(uid,uid))
    def attach(bid,label,config):
        b=db.execute('SELECT * FROM eng_build WHERE id=?',(bid,)).fetchone()
        files=inputs[label]
        status='unknown' if not files else ('matches listed inputs' if all(
            current.get(f)==d for f,d in files.items()) else 'different')
        build_hash=build_identity(ids[label],b['block'],b['stage'],config,b['digest'])
        add('rtl_build',bid,ids[label],build_hash,canonical(config),status)
    def source(key,path):
        add('eng_source',key,'soc_knowledge_space',KB,path,sha((ROOT/path).read_bytes()))
    for bid in ['plane-before','plane-after']:
        h=db.execute('SELECT digest FROM eng_build WHERE id=?',(bid,)).fetchone()[0]
        uid=register(bid,{'rtl/hbf/hbf_rd_plane.sv':h},'focused file',DESIGN,'Compare the retry patch in the archived fixture.')
        attach(bid,bid,{'fixture':'2026-12-29-retry','test':'host rewrites','simulator':'Verilator 5.054'})
        db.execute("INSERT INTO rtl_requirement SELECT ?,requirement,relation FROM eng_impact WHERE eco='F-01'",(uid,))
    register('ECC archive',{},'bch_dec',None,'Exact RTL and netlist identity missing. Preserve the estimate only.','unknown')
    attach('decoder-archive','ECC archive',{'method':'OpenSTA','frequency_hz':1000000000,'corner':'TT'})
    add('rtl_requirement',ids['ECC archive'],'need/ecc','component only')
    names={'onehot':'onehot','predecode':'predecode','fill':'fill','both':'sources'}
    def dut(path):
        return {'rtl/hbf/'+k:v for k,v in manifest((ROOT/path).read_text()).items()
                if k.startswith('hbf_') and k.endswith('.sv') and '_reference' not in k}
    for label,stem in names.items():
        path=CLOUD+'sim/'+stem+'.sha256'
        files=dut(path)
        require(len(files)==5,'Expected five design files')
        uid=register(label,files,'directory closure',DESIGN,'Five RTL inputs. Testbench, flow and netlist are tracked separately.')
        if label=='onehot':
            require(files==dut('runs/2026-12-30-directory/sim/sources.sha256'),'Reference changed')
        source('rtl-'+label,path)
        add('eng_build','sim-'+label,'hbf_rd_dir','rtl simulation',label,'rtl-'+label,
            'simulation manifest',sha((ROOT/path).read_bytes()))
        experiment={'onehot':'DIR-XSIM','predecode':'CLOUD-PREDECODE','fill':'CLOUD-FILL','both':'CLOUD-XSIM'}[label]
        row=db.execute('SELECT id,log FROM experiment WHERE id=?',(experiment,)).fetchone()
        require(row,experiment)
        source('xsim-'+label,row['log'])
        add('eng_observation','sim-'+label,'RTL comparison',('64 seeds' if label=='onehot' else '512 seeds'),
            'pass','Cycle comparison','xsim-'+label,row['id'])
        attach('sim-'+label,label,{'suite':row['log'],'simulator':'XSim','PL_LG':7,'NP_Q':0,'LAT_Q':0})
    for label in ['predecode','fill','both']:
        changed={f.rsplit('/',1)[-1] for f,h in inputs[label].items() if inputs['onehot'].get(f)!=h}
        expected={'predecode':{'hbf_rd_dir.sv'},'fill':{'hbf_rd_plane.sv'}}
        require(changed==expected.get(label,{'hbf_rd_plane.sv','hbf_rd_dir.sv'}),label)
    library=manifest((ROOT/CLOUD/'cloud/INPUTS.sha256').read_text())
    for row in db.execute('SELECT * FROM eng_route_summary ORDER BY id'):
        name=row['variant']
        label=name.removeprefix('local_').removesuffix('_timing').removesuffix('_cluster')
        label={'cluster':'both','pre':'predecode'}.get(label,label)
        flow=ROOT/CLOUD/'asap7'/name
        cfg={'profile':'ASAP7','period_ps':900,'placement':name,'corners':['SS','FF'],
             'flow':sha((flow/'run.tcl').read_bytes()),'SDC':library['./flow/hbf_rd_dir.sdc'],
             'mapped_netlist':library['./maps/'+label+'.v'],'PL_LG':7,'NP_Q':0,'LAT_Q':0,
             'kit':sha(canonical({k:h for k,h in library.items() if k.startswith('./flow/')}).encode())}
        if (flow/'focus.tcl').is_file():
            cfg['repair']=sha((flow/'focus.tcl').read_bytes())
        attach(row['id'],label,cfg)
    require(dut(CLOUD+'fpga/inputs.sha256')==inputs['both'],'Board source mismatch')
    source('board-inputs',CLOUD+'fpga/inputs.sha256')
    source('board-log',CLOUD+'fpga/board.log')
    probe=db.execute("SELECT * FROM fpga_run WHERE id='K26-STRESS'").fetchone()
    add('eng_build','kv260-stress','hbf_rd_dir','FPGA','K26-STRESS','board-inputs','bitstream',probe['bitstream_sha256'])
    attach('kv260-stress','both',{'board':'KV260 revB','frequency_hz':100000000,
        'manifest':sha((ROOT/CLOUD/'fpga/inputs.sha256').read_bytes())})
    add('eng_observation','kv260-stress','hardware','512 shared seeds','pass','Modeled flash','board-log','CLOUD-BOARD')
    for probe_id in ('K26-GRANT','K26-RETRY'):
        row=db.execute('SELECT * FROM fpga_run WHERE id=?',(probe_id,)).fetchone()
        source(probe_id,row['board_log'])
        add('eng_build',probe_id,'hbf_rd_dir' if probe_id=='K26-GRANT' else 'hbf_rd_plane','FPGA',
            probe_id,probe_id,'bitstream',row['bitstream_sha256'])
        if probe_id=='K26-RETRY':
            register('Retry probe',{},'retry and Format 6',None,'Bitstream known. Full RTL list not established.','unknown')
        attach(probe_id,'onehot' if probe_id=='K26-GRANT' else 'Retry probe',{'board':'KV260 revB','probe':probe_id})
        db.execute("""INSERT OR IGNORE INTO rtl_requirement SELECT b.version,c.requirement,'earlier probe'
                    FROM fpga_case c JOIN rtl_build b ON b.build=c.probe WHERE c.probe=?""",(probe_id,))
    db.execute("""INSERT OR IGNORE INTO rtl_requirement
               SELECT b.version,l.requirement,'experiment link' FROM rtl_build b JOIN eng_observation o ON o.build=b.build
               JOIN experiment_link l ON l.experiment=o.experiment ORDER BY b.version,l.requirement""")
    cov=load('inputs/coverage.json')
    require(cov['sources_sha256']==sha((ROOT/CLOUD/'sim/sources.sha256').read_bytes()),'Coverage input mismatch')
    add('eng_build','coverage-both','hbf_rd_dir','RTL coverage','both','rtl-both','coverage database',cov['coverage_sha256'])
    attach('coverage-both','both',{'tool':cov['tool'],'assertions':True,'seeds':cov['seed_count']})
    for row in cov['points']:
        add('eng_coverage_point','coverage-both',*row)


def catalogs():
    from .archive import name_check
    for path in [ENG/'inputs/archive.json',*sorted((ENG/'records/archives').glob('*.json'))]:
        relative=name_check(path.relative_to(ROOT).as_posix())
        for rec in json.loads(path.read_text()):
            name_check(rec['label'])
            yield dict(rec,catalog=relative)


def load_archive(db,add):
    from .archive import name_check
    for rec in catalogs():
        label,sha256=rec['label'],rec['sha256']
        require(re.fullmatch('[a-f0-9]{64}',sha256) and rec['generation'].isdigit()
                and rec['key']=='v10/sha256/'+sha256+'.tar.gz','Invalid object receipt')
        add('eng_archive',label,rec['key'],sha256,rec['bytes'],rec['generation'],rec['md5'])
        for path,size,h in rec['members']:
            add('eng_member',label,name_check(path),size,h)
    for b in db.execute('SELECT * FROM eng_build ORDER BY id'):
        key=b['id']
        if key.startswith('route-'):
            label=key
            net=db.execute('SELECT netlist_sha256,spef_sha256 FROM eng_layout WHERE build=?',(key,)).fetchone()
            expected={'ss/routed.def':b['digest'],'ss/routed.v':net[0],'ss/routed.spef':net[1]}
            add('eng_storage_link',key,'synthesis','mapped netlists')
        elif key=='kv260-stress':
            label,expected='kv260-impl',{'kv260-hbf-probe.bit.bin':b['digest']}
        elif key=='coverage-both':
            label,expected='coverage',{'merged.dat':b['digest']}
        else:
            continue
        for path,h in expected.items():
            require(db.execute('SELECT 1 FROM eng_member WHERE archive=? AND path=? AND sha256=?',
                               (label,path,h)).fetchone(),'Archive mismatch '+label+' '+path)
        add('eng_storage_link',key,label,'originals')
    for name,path in db.execute('SELECT name,report FROM physical_trial ORDER BY name'):
        if name.startswith('cloud_'):
            obj='route-'+name[6:-3]
            member=name[-2:]+'/route.log'
        else:
            obj='directory' if '2026-12-30-directory/' in path else 'retry'
            member=name+'/route.log'
        require(db.execute('SELECT 1 FROM eng_member WHERE archive=? AND path=?',(obj,member)).fetchone(),
                'Missing raw route log '+name)
        add('eng_trial_archive',name,obj,member)

def load_jobs(db,add):
    for p in sorted((ENG/'records/jobs').glob('*/job.json')):
        require(re.fullmatch('[a-zA-Z0-9_-]+',p.parent.name),'Invalid attempt ID')
        r=json.loads(p.read_text())
        require(r['job'] in ('kv260','gate'),'Unknown job')
        if r['state']=='pass':
            require(r['restored']==('TERMINATED' if r['job']=='gate' else 'k26-starter-kits.bit.bin operating') or
                    (r['job']=='gate' and r['restored']=='RUNNING (unchanged)'), 'Unexpected final state')
        if r['job']=='kv260':
            board={'kv260-stress':'K26-STRESS','kv260-reset':'K26-RESET','kv260-direct':'K26-DIRECT',
                   'kv260-tile':'K26-TILE','kv260-tileq':'K26-TILEQ',
                   'kv260-duoq':'K26-DUOQ','kv260-tagq':'K26-TAGQ','kv260-evtbnd':'K26-EVTBND',
                   'kv260-capq':'K26-CAPQ','kv260-pick0':'K26-PICK0',
                   'kv260-sliceq':'K26-SLICEQ','kv260-slice0':'K26-SLICE0'}.get(r['build'])
            require(board,'Unknown probe')
            expected=db.execute("SELECT bitstream_sha256 FROM fpga_run WHERE id=?",(board,)).fetchone()[0]
            require(expected==db.execute('SELECT digest FROM eng_build WHERE id=?',(r['build'],)).fetchone()[0],
                    'Board and build identify different bitstreams')
            if board in ('K26-RESET','K26-DIRECT','K26-TILE','K26-TILEQ','K26-DUOQ','K26-TAGQ','K26-EVTBND','K26-CAPQ','K26-PICK0'):
                require(manifest((ENG/'records/board'/(r['build']+'.sha256')).read_text())['kv260-hbf-probe.bit.bin']==expected,
                        'Board package mismatch')
        else:
            expected=db.execute('SELECT netlist_sha256 FROM eng_layout WHERE build=?',(r['build'],)).fetchone()[0]
        require(r['input_sha256']==expected and r['reference_sha256']==sha(runner.reference(r['build']).read_bytes()),
                'Mismatched run version')
        log=None
        if r['state']=='pass':
            raw=(p.parent/'run.log').read_bytes()
            require(sha(raw)==r['log_sha256'] and runner.compare(raw,r['job']=='kv260',r['build'])==r['vectors_sha256'],
                    'Invalid job result')
            if r['build']=='kv260-evtbnd':
                require((r['seeds'],r['cycles'],r['pins'],r['injected'],r['detected'])==(8,512,2075,8,8),
                        'Incorrect RX totals')
            else:
                require(r['seeds']==512 and r['reads']==32768,'Incorrect totals')
            log=str((p.parent/'run.log').relative_to(ROOT))
        add('eng_attempt',p.parent.name,r['build'],r['job'],r['started'],r['ended'],r['state'],
            r['input_sha256'],r.get('vectors_sha256'),log,r.get('log_sha256'),r.get('restored'),
            r.get('reason','512 RX cycles and eight negative controls' if r['build']=='kv260-evtbnd'
                  else '512 vectors matched the pinned reference'))
    for row in load('records/decisions.json'):
        add('eng_decision',*(row[k] for k in ('eco','build','scope','outcome','reviewer','reviewed_utc',
                                                'rationale','source','expires_utc')))

def load_review(db,add):
    for row in load('records/issues.json'):
        add('eng_issue',row['id'],row['eco'],row['description'],row['state'],row['owner'])
    for row in load('policies/power_budgets.json'):
        add('eng_power_budget',*(row[k] for k in ('id','context','mode','requirement','limit_w','approved_by','source')))
    for x in db.execute('SELECT eco,test,before_result,after_result,after_source FROM eng_change_checks'):
        target=db.execute('SELECT after_id FROM eng_eco WHERE id=?',(x['eco'],)).fetchone()[0]
        ok=x['after_result']=='pass' and (x['eco']!='F-01' or x['before_result']=='fail')
        add('eng_gate',x['eco'],target,x['test'],'pass' if ok else 'fail',x['after_source'])
    for r in db.execute('SELECT * FROM eng_route_delta ORDER BY corner'):
        for metric,ok in [('setup',r['after_setup_ps']>=0),('hold',r['after_hold_ps']>=0),
                          ('electrical',r['after_electrical']==0),('DRC',r['after_drc']==0)]:
            add('eng_gate',r['eco'],'route-local_both',metric+' '+r['corner'],
                'pass' if ok else 'fail',r['after_trial'])
    for policy in load('policies/review.json'):
        add('eng_gate',policy['eco'],policy['build'],policy['check'],'pending',policy['reason'])

def check(db):
    for p in ENG.rglob('*.log'):
        require(p.stat().st_size<=1024*1024,'Archive large logs and publish a receipt: '+p.name)
    for sql,n in [
        ('SELECT count(*) FROM eng_release_trace',262),('SELECT count(*) FROM eng_power',5),
        ('SELECT count(*) FROM eng_original_layout',53),('SELECT count(cells) FROM eng_original_layout',52),
        ('SELECT count(*) FROM eng_route_summary WHERE corner_count=2',12),
        ('SELECT count(*) FROM eng_trial_archive',46),
        ('SELECT count(*) FROM eng_route_delta',2),
        ('SELECT count(*) FROM eng_coverage',4),
        ('SELECT count(*) FROM eng_build b LEFT JOIN rtl_build r ON b.id=r.build WHERE r.build IS NULL',0),
        ('SELECT count(*) FROM eng_coverage_point WHERE metric="assertion_activation"',11),
        ('SELECT count(*) FROM eng_release_trace WHERE plans IS NULL',0)]:
        require(db.execute(sql).fetchone()[0]==n,'Unexpected engineering data: '+sql)


def attach_scope(db,add,current):
    from .ledger import register
    db.executescript("""
        INSERT OR IGNORE INTO eng_build_scope
        SELECT o.build,l.requirement FROM eng_observation o JOIN experiment_link l ON o.experiment=l.experiment;
        INSERT OR IGNORE INTO eng_build_scope
        SELECT b.build,r.requirement FROM rtl_build b JOIN rtl_requirement r ON b.version=r.version
        WHERE b.build IN ('plane-before','plane-after','coverage-both','decoder-archive');
        INSERT OR IGNORE INTO eng_build_scope
        SELECT probe,requirement FROM fpga_case WHERE probe IN ('K26-GRANT','K26-RETRY');
    """)
    for label,row in load('inputs/synthesis.json').items():
        uid=db.execute('SELECT id FROM rtl_version WHERE label=?',(label,)).fetchone()[0]
        for filename,field in [('synth.log','log_sha256'),('mapped.v','mapped_sha256')]:
            require(db.execute("SELECT 1 FROM eng_member WHERE archive='synthesis' AND path=? AND sha256=?",
                  (label+'/'+filename,row[field])).fetchone(),'Synthesis archive differs')
        add('eng_synthesis',uid,row['cells'],row['area_um2'],row['mapped_sha256'],row['log_sha256'])
    register(db,add,current)
