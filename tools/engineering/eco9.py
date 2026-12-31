"""Load comparisons on the frozen ECO8 boundary. Keep the original GDS attribution."""
import json
import re
from pathlib import Path

from .history import ENG, ROOT, canonical, manifest, require, sha
from .runner import bank_compare

EVIDENCE = ROOT/'wiki/evidence/eco9'
RTL = ENG/'gds/eco9'
CHECKS = 'gds-eco9-evidence'
TEST = 'gds-eco9-regression'
BOARD = 'gds-eco9-fpga'


def populate(db,add,member,ids,version,build,load_runs):
    def receipt(name,arc=CHECKS,path=None):
        raw=(EVIDENCE/name).read_bytes()
        require(sha(raw)==member(arc,path or 'evidence/'+name),'Evidence changed '+name)
        return json.loads(raw) if name.endswith('.json') else raw

    models=receipt('models.json')
    for key,m in models.items():
        block,arc,p=m['block'],m['archive'],m['prefix']
        if key in ('eco8-read','eco8-data'):
            old=db.execute("""SELECT DISTINCT netlist_sha256,mapped_cells,period_ps FROM eng_parent_history
                              WHERE version=?""",(ids[key],)).fetchall()
            require([tuple(row) for row in old]==[(m['netlist'],m['mapped'],m['period_ps'])],
                    'Control is a different netlist '+key)
            continue
        require(key in ('eco9-reset','eco9-lanes') and m['releases']==6 and
                m['taps']==(768 if key=='eco9-lanes' else 0),'Regional cell count changed')
        files=receipt(key+'.json',arc,p+'rtl.json')
        for name,h in files.items():
            require(h==member(arc,p+'src/'+Path(name).name),'Unpinned parent input '+name)
        for field,name in [('synth','synth.ys'),('synth_log','synth.log'),('netlist','locked.v'),('buffer','buffer.sv')]:
            require(member(arc,p+name)==m[field],'Unpinned synthesis '+key)
        for name in m['changes']:
            require(sha((RTL/Path(name).name).read_bytes())==files[name],'Different published RTL '+name)
        files['technology/buffer.sv']=m['buffer']
        prev=ids['eco8-read']
        uid=ids[key]=version(key,files,'parent synthesis inputs / '+block,
                            'Experimental regional release'+(' and segmented mask' if key=='eco9-lanes' else ''))
        add('eng_parent_model',uid,block,key.upper(),prev,arc,p+'rtl.json',p+'synth.ys',
            p+'synth.log',p+'locked.v',m['mapped'],m['macros'],m['pins'],m['period_ps'])
        delta={r[0] for r in db.execute('SELECT path FROM eng_parent_change WHERE version=?',(uid,))}
        require(delta==set(m['changes']),'Wrong source delta '+key)
        db.execute('INSERT INTO rtl_requirement SELECT ?,requirement,basis FROM rtl_requirement WHERE version=?',
                   (uid,prev))

    runs=receipt('runs.json')
    platform=sha(canonical(receipt('platform.json')).encode())
    require(len(runs)==16 and len({r['recipe'] for r in runs})==8,'Missing P&R arm')
    load_runs(add,member,build,ids,models,platform,receipt('links.json'),runs)
    for r in runs:
        for c in r['corners']:
            prefix=r['prefix']+('ff/' if c['corner']=='FF' else '')
            add('eng_parent_timing_path',r['id'],c['corner'],c['from_pin'],c['to_pin'],c['setup_tns'],
                c['hold_tns'],c['recovery_ps'],r['archive'],prefix+'paths-max.rpt',prefix+'paths-min.rpt')
    regressions(db,add,member,receipt,ids)
    probe(add,member,receipt,ids,version,build)


def regressions(db,add,member,receipt,ids):
    for name in ('ref.py','check_retry.py'):
        path='tests/'+('final-ref.py' if name=='ref.py' else name)
        raw=(RTL/name).read_bytes()
        # The original directed test driver has a final empty line.
        archived=raw+b'\n' if name=='check_retry.py' else raw
        require(sha(archived)==member(TEST,path),'Wrong reference checker')
    seen={}
    for r in receipt('regression.json'):
        uid=ids[r['version']]
        for name,digest in db.execute("SELECT path,sha256 FROM rtl_file WHERE version=? AND path LIKE 'rtl/%'",(uid,)):
            folder=r['folder'] if name.endswith(('hbf_rd_core.sv','hbf_rd_fill.sv')) else 'test-baseline'
            require(member(TEST,folder+'/'+name)==digest,'Simulation RTL mismatch '+name)
        if r['prior']:
            earlier=seen[r['prior']]
            require(all(earlier[k]==r[k] for k in ('version','command')) and
                    earlier['checker']!=r['checker'],'Wrong reference replay')
        require(r['passed']+len(r['failed'])==30,'Incomplete suite')
        add('eng_parent_regression',r['id'],uid,r['command'],member(TEST,r['checker']),r['passed'],
            len(r['failed']),r['prior'],TEST,r['log'],r['result'],r['trace'],r['nand'])
        if r['prior'] and not r['failed']:
            tag='128 planes' if 'PL_LG=7' in r['command'] else '32 planes'
            add('eng_parent_check',uid,'ECO9 simulation / '+tag,r['command'],r['passed'],'tests',None,TEST,r['result'])
        if 'PL_LG=5' in r['command']:
            add('eng_parent_regression_scope',r['id'],'nand/N30','Invalidation during host retry, seed 909')
        seen[r['id']]=r


def probe(add,member,receipt,ids,version,build):
    job=receipt('kv260.json',BOARD,'KV-015/job.json')
    raw=receipt('board.log',BOARD,'KV-015/run.log')
    ref=sha(receipt('xsim.log',BOARD,'out/banks/xsim/cases.log'))
    key='kv260-region'
    require(job['build']==key and job['state']=='pass' and job['seeds']==512 and job['check_steps']==32768
            and sha(raw)==job['log_sha256'] and ref==job['reference_sha256']==member(BOARD,'tests/oracle.log')
            and bank_compare(raw,key)==job['vectors_sha256']==member(BOARD,'banks/package/vectors.txt')
            and all(member(BOARD,'banks/'+k+'/cases.log')==ref for k in ('cells','portable')),
            'Board or simulation mismatch')
    package=manifest((ENG/'records/board/kv260-region.sha256').read_text())
    for name,h in package.items():
        require(h==member(BOARD,'banks/package/'+name),'Package mismatch '+name)
    require(package['kv260-hbf-probe.bit.bin']==job['input_sha256'],'Image mismatch')
    f=receipt('fpga.json')
    for name,h in f['reports'].items():
        require(h==member(BOARD,'out/banks/results/fpga_banks/out/'+name+'.rpt'),'Different report '+name)
    require(min(f['wns_ns'],f['whs_ns'])>=0 and
            all(f[n]==0 for n in ('routing_errors','drc','setup_failing','hold_failing')),'FPGA timing or route')
    pieces=[]
    for file,module in [('rd_core','rd_own'),('rd_core','rd_reset'),('scr','scr'),('rd_fill','rd_mask')]:
        text=(RTL/('hbf_'+file+'.sv')).read_text()
        pieces.append(re.search('module hbf_'+module+' .*?endmodule',text,re.S)[0])
    require(sha(('\n\n'.join(pieces)+'\n').encode())==member(BOARD,'banks/stages/banks/banks.sv'),
            'Probe source differs')
    for name in ('probe.sv','check.sv'):
        require(sha((RTL/name).read_bytes())==member(BOARD,'banks/fpga/'+name),'Different probe harness')
    paths=['stages/banks/banks.sv','fpga/probe.sv','fpga/kv260_probe.v']
    files={n:member(BOARD,'banks/'+n) for n in paths}
    uid=version('eco9-region-probe',files,'KV260 region probe','Six release signals and one mask generator')
    for req in ('need/read_status','need/rate','need/channels'):
        add('rtl_requirement',uid,req,'component context only')
    build(key,uid,'hbf_rd_reset_mask','FPGA','regional release and mask',
          dict(package=package,tcl=member(BOARD,'banks/fpga/build.tcl')),job['input_sha256'],BOARD)
    add('eng_attempt','KV-015',key,job['job'],job['started'],job['ended'],job['state'],job['input_sha256'],
        job['vectors_sha256'],'wiki/evidence/eco9/board.log',job['log_sha256'],job['restored'],
        '512 seeds, 32,768 checks. Component test only. No channel traffic or signoff credit.')
    for name,scope in [('eco9-reset','Six release outputs only'),('eco9-lanes','Six release outputs and 512 mask bits')]:
        add('eng_parent_check',ids[name],'KV260',scope,32768,'check steps','KV-015',BOARD,'KV-015/run.log')
