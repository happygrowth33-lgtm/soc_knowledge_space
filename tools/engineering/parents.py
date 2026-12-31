"""Trace parent RTL through synthesis, independent P&R trials, FPGA samples and the candidate stream."""
import json
import re
from pathlib import Path
from .history import ROOT, ENG, build_identity, canonical, manifest, require, rtl_identity, sha
from .runner import bank_compare
from .revision import revisions

EVIDENCE = ROOT/'wiki/evidence/eco8'
MODEL = 'gds-eco8-models'
CHECKS = 'gds-eco8-evidence'
BOARD = 'gds-eco8-fpga'
ASSEMBLY = 'gds-eco8-assembly'


def populate(db, add, member):
    snapshot=db.execute("SELECT id FROM rtl_version WHERE base_commit=? AND origin='commit'",
                        (revisions()[-1]['commit'],)).fetchone()[0]

    def receipt(name, arc=CHECKS, source=None):
        data = (EVIDENCE/name).read_bytes()
        require(sha(data)==member(arc, source or 'evidence/'+name), 'Evidence changed '+name)
        return json.loads(data) if name.endswith('.json') else data

    def version(label, files, scope, notes):
        uid, tree = rtl_identity(files,scope,None)
        add('rtl_version',uid,label,'variant',None,scope,tree,notes)
        for path,digest in sorted(files.items()):
            add('rtl_file',uid,path,digest)
        add('eng_parent_reference',uid,snapshot)
        return uid

    def build(key, uid, block, stage, variant, config, artifact, arc):
        add('eng_build',key,block,stage,variant,None,'archived output',artifact)
        changed,missing=db.execute('SELECT changed_inputs,outside_snapshot FROM eng_parent_review WHERE version=?',
                                   (uid,)).fetchone()
        status='different' if changed else ('unknown' if missing else 'matches listed inputs')
        add('rtl_build',key,uid,build_identity(uid,block,stage,config,artifact),canonical(config),status)
        add('eng_storage_link',key,arc,'originals')
        db.execute('INSERT INTO eng_build_scope SELECT ?,requirement FROM rtl_requirement WHERE version=?',(key,uid))

    models = receipt('models.json')
    platform = sha(canonical(receipt('platform.json')).encode())
    ids = {}
    for key,m in sorted(models.items()):
        gen, tag = key.split('-')
        arc,prefix = m['archive'],m['prefix']
        files = receipt(key+'.json',arc,prefix+'rtl.json')
        for path,h in files.items():
            require(h==member(arc,prefix+'src/'+Path(path).name),'Unpinned parent file '+path)
        for field,path in [('synth','synth.ys'),('synth_log','synth.log'),('netlist','locked.v')]:
            require(member(arc,prefix+path)==m[field],'Unpinned synthesis '+key)
        block = m['block']
        prev = ids.get('eco7-'+tag)
        if prev:
            require(m['buffer']==member(arc,prefix+'buffer.sv'),'Missing bank primitive declaration')
            require(sha((ENG/'gds/eco8/buffer.sv').read_bytes())==m['buffer'],'Changed cell declaration')
            files['technology/buffer.sv']=m['buffer']
            require(len(m['changes'])==2,'Unexpected change set '+key)
            for path in m['changes']:
                require(files[path]==member('gds-eco8-regression','regression/'+path),
                        'Regression source mismatch '+path)
                require(sha((ENG/'gds/eco8'/Path(path).name).read_bytes())==files[path],
                        'Published RTL mismatch '+path)
        else:
            old = db.execute("""SELECT netlist_sha256,mapped_cells,signal_pins FROM eng_parent_stage
                                 WHERE revision='ECO7' AND block=?""",(block,)).fetchone()
            require(gen=='eco7' and tuple(old)==(m['netlist'],m['mapped'],m['pins']),'Wrong historical RTL '+key)
        uid = ids[key] = version(key,files,'parent synthesis inputs / '+block,
            'Frozen source manifest, including RAM or child declarations. Use the synthesis recipe for defines.')
        add('eng_parent_model',uid,block,gen.upper(),prev,arc,prefix+'rtl.json',prefix+'synth.ys',
            prefix+'synth.log',prefix+'locked.v',m['mapped'],m['macros'],m['pins'],m['period_ps'])
        if prev:
            changed={r[0] for r in db.execute('SELECT path FROM eng_parent_change WHERE version=?',(uid,))}
            require(changed==set(m['changes'])|{'technology/buffer.sv'},'Unexpected parent delta '+key)
        # Source anchors and integration scope describe impact, never a test verdict.
        scope={'adapter':['UCIE-HDR','UCIE-CRC','UCIE-CANCEL','ucie/1014','ucie/999_2'],
               'read':['need/read_status','need/retry','need/rate','need/channels'],
               'data':['need/rate','need/channels','NAND-BW-02','NAND-BW-03','nand/N29']}[tag]
        for req in scope:
            add('rtl_requirement',uid,req,'parent integration context')
        db.execute("""INSERT OR IGNORE INTO rtl_requirement SELECT DISTINCT ?,a.requirement,'source anchor'
                   FROM ma_rtl a JOIN rtl_file f ON a.path=f.path WHERE f.version=?""",(uid,uid))

    links=receipt('links.json')
    runs=receipt('runs.json')
    lookup=load_runs(add,member,build,ids,models,platform,links,runs)
    verify_board(add,member,receipt,version,build,ids)
    verify_layout(db,add,member,receipt,ids,lookup)
    from .eco9 import populate as load_eco9
    load_eco9(db,add,member,ids,version,build,load_runs)
    from .eco10 import populate as load_eco10
    load_eco10(db,add,member,ids,version,build,load_runs)
    from .eco11 import populate as load_eco11
    load_eco11(db,add,member,ids,version,build,load_runs)
    from .eco12 import populate as load_eco12
    load_eco12(db,add,member,ids,version,build,load_runs)


def load_runs(add,member,build,ids,models,platform,links,runs,*,earlier=()):
    lookup={r['id']:r for r in (*earlier,*runs)}
    require(len(lookup)==len(earlier)+len(runs),'Duplicate parent build')
    def order(r):
        return (r['batch'], {None:0,'placed':1,'branched':2,'cts':3}[r['parent_stage']],r['id'])
    for r in sorted(runs,key=order):
        key,arc,p,flow=r['id'],r['archive'],r['prefix'],r['flow']
        uid=ids[r['model']]
        m=models[r['model']]
        require(sha(canonical(flow).encode())==r['recipe'] and flow['platform']==platform
                and flow['block']==m['block'],'Recipe mismatch '+key)
        if r.get('replay_of'):
            prior=lookup[r['replay_of']]
            require(prior['batch']=='initial' and r['batch']=='rerun'
                    and all(prior[n]==r[n] for n in ('model','recipe','metrics','corners','fanout')),
                    'Replay differs '+key)
        if r['parent']:
            before=lookup[r['parent']]
            expected=before['steps'][r['parent_stage']]['odb']
            same_batch=before['batch']==r['batch']
            linked_batch=(before['batch'],r['batch'],r['parent_stage']) in {
                ('eco10','eco11','placed'),('eco11','eco12','branched'),('eco11','eco12','cts')}
            require(before['model']==r['model'] and (same_batch or linked_batch)
                    and r['parent_hash']==expected,'Restart mismatch '+key)
        config=dict(flow=flow,netlist=m['netlist'],synthesis=m['synth'],tool=r['tool'],
                    restart=r['parent_hash'],batch=r['batch'],attempt=key)
        build(key,uid,m['block'],'global route',r['arm'],config,member(arc,p+'run.log'),arc)
        metrics=r['metrics']
        require(metrics['std_cells']+m['macros']==r['steps']['guides']['instances'],'Wrong cell count')
        stored=bool(r['steps']['guides']['odb'])
        require(stored or r['batch']=='initial','Missing replay checkpoint')
        add('eng_parent_run',key,r['batch'],r['arm'],r['recipe'],r.get('replay_of'),r['parent'],r['parent_stage'],
            r['parent_hash'],flow['density'],flow['buffering'],flow['cluster'],flow['extra_iterations'],r['tool'],
            metrics['std_cells'],r['control'],r['fanout'],metrics['nets'],metrics['wire_um'],metrics['overflow'],
            arc,p+'run.log',p+'guides.odb' if stored else None,p+'guides.def' if stored else None)
        for stage,step in r['steps'].items():
            for ext in ['odb','def']:
                if stored:
                    require(step[ext]==member(arc,p+stage+'.'+ext),'Wrong checkpoint '+key)
            add('eng_parent_step',key,stage,step['timestamp'],step['instances'],arc,
                p+stage+'.odb' if stored else None,p+stage+'.def' if stored else None)
        require({c['corner'] for c in r['corners']}=={'SS','FF'},'Missing corner '+key)
        for c in r['corners']:
            require(c['normalized_sdc']==flow['sdc' if c['corner']=='SS' else 'ff_sdc'],'SDC mismatch')
            add('eng_parent_estimate',key,c['corner'],c['setup_ps'],c['hold_ps'],c['electrical'],c['mw'],
                c['io_latency_ps'],c['normalized_sdc'],arc,*(p+c[n] for n in ('log','sdc','setup','hold','checks','power')))
        if 'branched' in r['steps']:
            if r['batch'] in ('eco9','eco10','eco11','eco12'):
                proof=links['/'.join(p.strip('/').split('/')[-2:])]
                origin=lookup[r['parent']] if r['parent'] else r
                end='span' if r['arm']=='span' else 'branched'
                require(proof['stage']==end,'Wrong stage for endpoint check '+key)
            else:
                proof=links[r['arm']+'/'+r['model'].split('-')[1]]
                origin,end=before,'branched'
            a,b=proof['before'],proof['after']
            require(a['sha256']==origin['steps']['placed']['def'] and b['sha256']==r['steps'][end]['def']
                    and all(a[n]==b[n] for n in ('signals','terminals','digest')) and b['buffers']>0,
                    'Connectivity differs '+key)
            add('eng_parent_connectivity',key,b['buffers'],b['signals'],b['terminals'],b['digest'])
    return lookup


def verify_board(add,member,receipt,version,build,ids):
    job=receipt('kv260.json',BOARD,'KV-014/job.json')
    raw=receipt('board.log',BOARD,'KV-014/run.log')
    vectors=receipt('xsim.log',BOARD,'out/banks/xsim/cases.log')
    digest=sha(vectors)
    require(job['state']=='pass' and job['seeds']==512 and job['capture_steps']==32768
            and sha(raw)==job['log_sha256'] and digest==job['reference_sha256']
            and bank_compare(raw)==job['vectors_sha256']==member(BOARD,'banks/package/vectors.txt')
            and all(member(BOARD,'banks/'+k+'/cases.log')==digest for k in ('cells','portable')),
            'Missing cross-simulator or board evidence')
    package=manifest((ENG/'records/board/kv260-banks.sha256').read_text())
    for name,h in package.items():
        require(h==member(BOARD,'banks/package/'+name),'Wrong board package')
    require(package['kv260-hbf-probe.bit.bin']==job['input_sha256'],'Board image mismatch')
    implementation=receipt('fpga.json')
    for name,h in implementation['reports'].items():
        require(h==member(BOARD,'out/banks/results/fpga_banks/out/'+name+'.rpt'),'Wrong implementation report')
    require(min(implementation['wns_ns'],implementation['whs_ns'])>=0 and
            all(implementation[n]==0 for n in ('routing_errors','drc','setup_failing','hold_failing')),
            'FPGA implementation failed')
    source=ENG/'gds/eco8'
    snippets=[]
    for name in ('hbf_rd_fill','hbf_rd_xbar','hbf_cmd','hbf_wr_dat'):
        text=(source/(name+'.sv')).read_text()
        snippets.append(re.search(r'module hbf_\w+_capture .*?endmodule',text,re.S)[0])
    require(sha(('\n\n'.join(snippets)+'\n').encode())==member(BOARD,'banks/stages/banks/banks.sv'),
            'Probe uses a different register implementation')
    for name in ('probe.sv','check.sv'):
        require(sha((source/name).read_bytes())==member(BOARD,'banks/fpga/'+name),'Different FPGA harness')
    paths=['stages/banks/banks.sv','fpga/probe.sv','fpga/kv260_probe.v']
    files={n:member(BOARD,'banks/'+n) for n in paths}
    uid=version('eco8-capture-probe',files,'KV260 register probe','Four capture primitives, independent reference and GPIO wrapper')
    for req in ('need/read_status','need/rate','need/channels','need/nand_cmd'):
        add('rtl_requirement',uid,req,'component context only')
    build(job['build'],uid,'hbf_capture','FPGA','register comparison',
          dict(package=package,tcl=member(BOARD,'banks/fpga/build.tcl')),job['input_sha256'],BOARD)
    add('eng_attempt','KV-014',job['build'],job['job'],job['started'],job['ended'],job['state'],
        job['input_sha256'],job['vectors_sha256'],'wiki/evidence/eco8/board.log',job['log_sha256'],
        job['restored'],'512 seeds, 32,768 register capture steps. No channel reads or ASIC timing credit.')
    for tag,n,file in [('read',30,'hbf_read_tests.json'),('data',46,'hbf_wr_tests.json')]:
        uid=ids['eco8-'+tag]
        source='regression/results/'+file
        summary=receipt(file,'gds-eco8-regression',source)
        result,=summary.values()
        require(result['passed']==n and not result['failed'],'Failed regression '+tag)
        add('eng_parent_check',uid,'Verilator + cocotb',next(iter(summary)),n,'tests',None,'gds-eco8-regression',source)
        signal='NQ and crossbar' if tag=='read' else 'NI and data memory'
        add('eng_parent_check',uid,'KV260',signal+' register primitives only',32768,'capture steps',
            'KV-014',BOARD,'KV-014/run.log')


def verify_layout(db,add,member,receipt,ids,runs):
    a=receipt('assembly.json',ASSEMBLY,'delivery/assembly.json')
    b=receipt('independent.json',ASSEMBLY,'delivery/independent.json')
    receipt('contacts.json',ASSEMBLY,'delivery/contacts.json')
    path='delivery/'+a['file']
    require(a['sha256']==member(ASSEMBLY,path)==b['sha256'] and b['status']=='pass'
            and a['channels']==b['channels']==16 and a['signal_pins']==b['pins']==19879
            and a['unresolved']==b['unresolved']==0 and a['directory_sha256']==b['directory_sha256']
            and not a['fully_routed'] and not a['signoff'] and a['remaining']==40895,'Bad stream scope')
    add('eng_candidate_layout','ECO8','ECO7',ASSEMBLY,path,a['channels'],a['signal_pins'],a['remaining'],0,0)
    for part in a['parents']:
        tag=part['tag']
        if tag=='adapter':
            uid,run=ids['eco7-adapter'],None
            ref=db.execute("""SELECT def_sha256,layout_sha256 FROM eng_parent_status WHERE revision='ECO7'
                               AND block='ucie_adapter_wrap'""").fetchone()
            require(tuple(ref)==(part['source_def'],part['sha256']),'Adapter changed')
        else:
            run='eco8-rerun-branch20-banks-'+tag
            uid=ids[runs[run]['model']]
            require(part['source_def']==runs[run]['steps']['cts']['def'] and part['stage']=='cts'
                    and part['sha256']==member(ASSEMBLY,'layers/'+tag+'.gds.gz'),'Layout source mismatch')
        add('eng_candidate_parent','ECO8',uid,run,part['stage'],part['source_def'])
