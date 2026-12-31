from pathlib import Path
import os,sys,subprocess as sp,time,json,hashlib
name=sys.argv[1]
base,recipe=name.split('-')
parent,top,size,period=('rx128','ucie_adapter_rx',139,1000) if base.startswith('evt') else (('read_q','hbf_rd_dir',96,900) if base in ('read_q','tileq','treeq','duoq','tagq','pick0','cap0','capq','pickq','slice0','sliceq') else ('reset','probe',97,900))
src=Path('sources')/(parent+'-guard-p2via')
root=Path('stage').resolve()
d=root/'runs'/name
d.mkdir()
flow=root/'flow'
text=(src/'run.tcl').read_text()
assert f'set clk_period {period}' in text
(d/'routing.lef').write_bytes((src/'routing.lef').read_bytes())
# Keep all interface delays and target clocks identical to their parents.
before=10 if parent=='rx128' else 24
guard=58 if parent=='rx128' else 26
if recipe in ('near','dense','boost','compact','wire'):
    text=text.replace('repair_design -slew_margin 24 -cap_margin 20','repair_design -slew_margin 40 -cap_margin 30 -max_wire_length 42')
    text=text.replace('repair_design -slew_margin 15 -cap_margin 15','repair_design -slew_margin 30 -cap_margin 20 -max_wire_length 55')
    if recipe=='dense':text=text.replace('-density 0.59','-density 0.66')
    if recipe in ('boost','compact'):
        text=text.replace('    global_placement -timing_driven','    set_max_fanout 28 [current_design]\n    global_placement -timing_driven')
        text=text.replace('repair_timing -setup -setup_margin 25 -max_passes 5','repair_timing -setup -setup_margin 70 -max_passes 12')
    if recipe=='wire':
        text=text.replace('max_wire_length 42','max_wire_length 28').replace('40 -cap_margin 30','48 -cap_margin 36')
    if recipe=='compact':
        text=text.replace('-pad_left 1 -pad_right 1','-pad_left 0 -pad_right 1')
elif recipe in ('clock','fast','port'):
    text=text.replace('        buffer_ports\n','        buffer_ports -inputs\n')
    text=text.replace('repair_design -slew_margin 24 -cap_margin 20','repair_design -slew_margin 36 -cap_margin 25')
    if recipe!='port':
        text=text.replace('-buf_list {BUFx4_ASAP7_75t_R BUFx8_ASAP7_75t_R} -sink_clustering_enable',
            '-buf_list {BUFx16f_ASAP7_75t_R} -sink_clustering_enable -sink_clustering_size 25 -sink_clustering_max_diameter 20 -distance_between_buffers 40')
        text=text.replace('-root_buf BUFx8_ASAP7_75t_R','-root_buf BUFx16f_ASAP7_75t_R')
    if recipe=='fast':
        text=text.replace('-density 0.59','-density 0.64')
elif recipe in ('core','fit'):
    size=86.4
    text=text.replace('96 96}', '86.4 86.4}').replace('94.92 94.92}', '85.32 85.32}').replace('-density 0.59','-density 0.69')
    if recipe=='fit':
        text=text.replace('place_pins -hor_layers M4 -ver_layers M5',Path('scripts/locked.tcl').read_text())
        assert text.count('fixport {')==397
        text=text.replace('-signal M2-M7 -clock M4-M7','-signal M2-M5 -clock M4-M5').replace('adjustment M2-M7 0.3','adjustment M2-M5 0.08')
        text=text.replace('-hold_margin 12','-hold_margin 30')
else:assert recipe=='base'
if parent=='rx128':
    guard={'fast':50,'near':54,'boost':58,'wire':50,'compact':56}.get(recipe,58)
    text=text.replace('hold_margin 58','hold_margin '+str(guard))
elif parent=='reset':
    guard=18 if recipe=='near' else 12
    text=text.replace('hold_margin 12','hold_margin '+str(guard))
else:
    guard=25 if recipe!='near' else 20
    text=text.replace('hold_margin 12','hold_margin '+str(guard))
text=text.replace('group_path_count 6','group_path_count 12')
(d/'run.tcl').write_text(text)
env=dict(os.environ,ASAP7=str(flow/'kit'),FLOW=str(flow),TOP=top,EXTRACT='1',PREBUFFER='1',HOLD_PS=str(before),SDC=str(flow/(top+'.sdc')))
env.pop('RESUME',None)
start=time.time()
for c in ('ss','ff'):
    p=d/c;p.mkdir()
    (p/'lib').symlink_to(flow/'lib' if c=='ss' else Path('s3/ff').resolve())
    if c=='ss':(p/'mapped.v').symlink_to((root/'new'/base/'mapped.v').resolve())
    else:
        env['RESUME']='routed.odb'
        (p/'routed.odb').symlink_to('../ss/routed.odb')
    with (p/'route.log').open('w') as log:
        ret=sp.run([env['OPENROAD'],'-no_init','-exit','../run.tcl'],env=env,cwd=p,stdout=log,stderr=sp.STDOUT,timeout=1700)
    s=(p/'route.log').read_text()
    print(name,c,ret.returncode,round(time.time()-start),[l for l in s.splitlines() if l.startswith(('GRID ','worst slack','ROUTED','[ERROR'))][-6:],flush=True)
    assert ret.returncode==0 and 'ROUTED 1' in s
(d/'completed.json').write_text(json.dumps(dict(name=name,top=top,period=period,size=size,started=start,ended=time.time(),hold_pre=before,hold_post=guard),indent=2)+'\n')
