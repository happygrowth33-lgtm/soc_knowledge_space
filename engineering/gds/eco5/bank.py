"""Protect the D pins nearest the hold limit after rerouting, then route and extract again."""
from pathlib import Path
import os,sys,subprocess as sp,time,json,hashlib,re
name=sys.argv[1]
_,recipe=name.split('-')
steps,dx,count={'bank':(3,810,5),'row':(3,-1080,8),'bank4':(4,540,6)}[recipe]
pins=['_34794_','_33154_','_34471_','_34841_','_33846_','_33058_','_33926_','_33185_'][:count]
root=Path('stage').resolve()
parent=root/'runs/evtbnd-edge'
d=root/'runs'/name
d.mkdir(exist_ok=True)
old=json.loads((parent/'completed.json').read_text())
ff=(parent/'ff/hold.rpt').read_text()
assert ff.count('VIOLATED')==1 and '_34794_/D' in ff and 'r_pl_data[369]' in ff
(d/'routing.lef').write_bytes((parent/'routing.lef').read_bytes())
text=(parent/'run.tcl').read_text()
start=text.index('    global_route -congestion_iterations 40 -verbose')
end=text.index('    detailed_route -via_in_pin',start)
text=text[:start]+"""    set bl [ord::get_db_block]
    foreach endpoint {@LIST@} {
    set sink [$bl findInst $endpoint]
    set target [$sink findITerm D]
    set net [$target getNet]
    set m [[ord::get_db] findMaster HB@S@xp67_ASAP7_75t_R]
    set hb [odb::dbInst_create $bl $m fix_ff_$endpoint]
    set stub [odb::dbNet_create $bl delayed_$endpoint]
    $target disconnect
    $target connect $stub
    [$hb findITerm A] connect $net
    [$hb findITerm Y] connect $stub
    lassign [$sink getLocation] sx sy
    $hb setLocation [expr {$sx + (@X@)}] $sy
    $hb setPlacementStatus PLACED
    }
    global_connect
    detailed_placement
    check_placement -verbose
    global_route -congestion_iterations 40 -guide_file route.guide -verbose
    write_db eco.odb
""".replace('@LIST@',' '.join(pins)).replace('@S@',str(steps)).replace('@X@',str(dx))+text[end:]
(d/'run.tcl').write_text(text)
flow=root/'flow'
start=time.time()
for c in ('ss','ff'):
    p=d/c;p.mkdir(exist_ok=True)
    lib=(flow/'lib' if c=='ss' else Path('s3/ff').resolve())
    if not (p/'lib').exists():(p/'lib').symlink_to(lib)
    if c=='ff' and not (p/'routed.odb').exists():(p/'routed.odb').symlink_to('../ss/routed.odb')
    env=dict(os.environ,ASAP7=str(flow/'kit'),FLOW=str(flow),TOP=old['top'],EXTRACT='1',PREBUFFER='1',
             HOLD_PS=str(old['hold_pre']),SDC=str(flow/'ucie_adapter_rx.sdc'),
             RESUME='../../evtbnd-edge/ss/eco.odb' if c=='ss' else 'routed.odb')
    with (p/'route.log').open('w') as log:
        ret=sp.run([env['OPENROAD'],'-no_init','-exit','../run.tcl'],env=env,cwd=p,stdout=log,stderr=sp.STDOUT,timeout=1500)
    lines=(p/'route.log').read_text()
    print(c,ret.returncode,[x for x in lines.splitlines() if x.startswith(('worst slack','[ERROR','ROUTED'))],flush=True)
    assert ret.returncode==0 and 'ROUTED 1' in lines
old.update(started=start,ended=time.time(),name=name,checkpoint='evtbnd-edge',source_odb_sha256=hashlib.sha256((parent/'ss/eco.odb').read_bytes()).hexdigest())
(d/'completed.json').write_text(json.dumps(old,indent=2)+'\n')
