"""Map all level-2 parents with the project memories and the existing read sub-block ports."""
from pathlib import Path as P
import hashlib,difflib,json,concurrent.futures as cf,subprocess as sp,re,shutil,sys
root=P('../..')
unit=P('s8/macro')
def h(s):return [root/('rtl/hbf/'+v+'.sv') for v in s.split()]
tops={'adapter':'ucie_adapter_wrap','data':'hbf_dat','read':'hbf_rd_core'}
def sources(tag):
    if tag=='adapter':
        return [root/('rtl/ucie/ucie_adapter'+f+'.sv') for f in ['_pkg','_tx','_rx','_sb','_lsm','','_wrap']]+[root/'lay/host/rams_adapter/rams.sv']
    if tag=='data':
        return h('hbf_pkg hbf_mgt_pkg hbf_wr_pkg')+[root/'rtl/hbf_ecc/bch_code_pkg.sv',root/'rtl/hbf_ecc/bch_enc.sv']+h('hbf_boot_pkg hbf_fifo hbf_rr hbf_scr hbf_way hbf_wr_pln hbf_wr_ld hbf_wr_fw hbf_wr_dat hbf_cmd hbf_boot_dat hbf_dat')+[root/'lay/write/rams/rams.sv']
    if tag=='read':return h('hbf_pkg hbf_rr hbf_scr hbf_rd_xbar hbf_rd_sense hbf_rd_fill hbf_rd_core')+[root/'lay/read/rams/rams.sv']
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def run(k):
    d=unit/k
    top=tops[k]
    (d/'src').mkdir(exist_ok=True,parents=True)
    period=950 if k=='adapter' else 1000
    if not (d/'lib').exists():(d/'lib').symlink_to(P('stage/flow/lib').resolve())
    src=sources(k)
    paths={p.name:str(p.relative_to(root)) for p in src}
    for f in src:
        if f.name=='ucie_adapter_rx.sv':
            f=P('stage/new/evtbnd/src')/f.name
            paths[f.name]='gds-evtbnd-bank/synth/src/'+f.name
        if f.name=='ucie_adapter_pkg.sv':assert sha(f)==sha(P('stage/new/evtbnd/src')/f.name)
        shutil.copyfile(f,d/'src'/f.name)
    if k=='read':
        headers=[]
        for f in h('hbf_rd_dir hbf_rd_port hbf_ecc_dec'):
            s=f.read_text()
            part=s[s.index('module '+f.stem):s.index('\n);')+3]
            part=re.sub(r'(parameter bit\s+(?:NP_Q|LAT_Q)\s*=\s*)1',r'\g<1>0',part)
            headers.append('(* blackbox *) '+part+'\nendmodule\n')
        (d/'src/children.sv').write_text('\n'.join(headers))
        paths['children.sv']='header-only/children.sv'
    (d/'rtl.json').write_text(json.dumps({v:sha(d/'src'/f) for f,v in paths.items()},indent=2)+'\n')
    ys=P('stage/new/tileq/synth.ys').read_text().replace('hbf_rd_dir',top).replace('-D 900','-D '+str(period)).splitlines()
    ys[0]='read_slang --top '+top+' --unroll-limit=300000 --allow-use-before-declare --ignore-timing -DSYNTHESIS '+('-G CNT_W=32 ' if k=='adapter' else '')+' '.join('src/'+name for name in paths)
    ys.insert(1,'hierarchy -check -top '+top)
    ys.insert(-1,'write_json mapped.json')
    (d/'synth.ys').write_text('\n'.join(ys)+'\n')
    with (d/'synth.log').open('w') as log:
        rc=sp.call(['yosys','-Q','-m',str(P.home()/'.local/src/yosys-slang/build/slang.so'),'-s','synth.ys'],cwd=d,stdout=log,stderr=sp.STDOUT)
    (d/'synth.rc').write_text(str(rc)+'\n')
    print(k,rc,flush=True)
if __name__=='__main__':
    with cf.ThreadPoolExecutor(3) as pool:list(pool.map(run,sys.argv[1:] or list(tops)))
