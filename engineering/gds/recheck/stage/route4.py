from pathlib import Path
import subprocess as sp,os,sys,time,json,hashlib
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
data={
 'direct':('probe',97,900), 'select':('hbf_rd_dir',96,900),
 'bank':('probe',97,900), 'pick':('hbf_rd_dir',96,900),
 'rx64':('ucie_adapter_rx',139,1000), 'rx128':('ucie_adapter_rx',139,1000),
 'reset':('probe',97,900),
 'writefix':('hbf_wr_dir',120,900),'rx':('ucie_adapter_rx',113,1000),'probe':('probe',97,900),
 'read':('hbf_rd_dir',94,900), 'read_q':('hbf_rd_dir',96,900),
 'plane':('hbf_rd_plane',21,900),'link':('ucie_adapter_lsm',25,1000),
 'program':('hbf_wr_pln',100,900),'write':('hbf_wr_dir',110,900)}
def run(name):
    base=name.split('-')[0]
    top,size,ps=data[base]
    eco=name.endswith('-eco')
    if '-' in name and name.split('-')[1].isdigit():size=int(name.split('-')[1])
    w=root/'runs'/name
    w.mkdir(parents=True)
    (w/'ss').mkdir()
    (w/'ff').mkdir()
    flow=root/'flow'
    env=os.environ.copy()
    env.update(ASAP7=str(flow/'kit'),FLOW=str(flow),TOP=top,EXTRACT='1',PREBUFFER='1',HOLD_PS='24',SDC=str(flow/(top+'.sdc')))
    env.pop('RESUME',None)
    text=(flow/'place_route.tcl').read_text()
    text=text[:text.index('    if {$top == "hbf_rd_plane"}')] + f'    initialize_floorplan -die_area {{0 0 {size} {size}}} -core_area {{1.08 1.08 {size-1.08} {size-1.08}}} -site asap7sc7p5t\n' + text[text.index('    source $kit/asap7.tracks.tcl'):]
    text=text.replace('set clk_period 900','set clk_period '+str(ps)).replace('source $kit/asap7.pdn.tcl','''tapcell -distance 20 -tapcell_master TAPCELL_ASAP7_75t_R -endcap_master TAPCELL_ASAP7_75t_R
    add_global_connection -net VDD -inst_pattern {.*} -pin_pattern {^VDD$} -power
    add_global_connection -net VSS -inst_pattern {.*} -pin_pattern {^VSS$} -ground
    source $::env(FLOW)/host_l1_pdn.tcl''').replace('    pdngen\n','    pdngen\n    source $::env(FLOW)/hbf_die_pdn_post.tcl\n')
    text=text.replace('if {$top == "hbf_rd_dir"}','if {[file exists $::env(SDC)]}').replace('global_placement -density 0.53','global_placement -timing_driven -density 0.59').replace('max_passes 2','max_passes 5')
    text=text.replace('    write_db routed.odb','''    write_db prefill.odb
    filler_placement {FILLER_ASAP7_75t_R FILLERxp5_ASAP7_75t_R}
    global_connect
    check_placement -verbose
    write_db routed.odb''').replace('report_design_area','''report_design_area
report_power > power.rpt
foreach rail {VDD VSS} {
    if {[catch {check_power_grid -net $rail} msg]} {puts "GRID $rail FAIL $msg"} else {puts "GRID $rail OK $msg"}
}''')
    if eco:
        origin=root/'runs'/name[:-4]/'ss/grt.odb'
        assert origin.is_file()
        (w/'ss/grt.odb').symlink_to(origin)
        env['RESUME']='grt.odb'
    repair=eco or (base in ('bank','pick','direct','select','rx64','rx128','reset','rx','read_q') and name.endswith('-guard-p2via'))
    if repair:
        text=text.replace('    global_route -congestion_iterations 40 -guide_file route.guide -verbose','''    global_route -congestion_iterations 40 -verbose
    estimate_parasitics -global_routing
    global_route -start_incremental
    repair_design -slew_margin 24 -cap_margin 20
    detailed_placement
    global_route -end_incremental -congestion_iterations 40
    estimate_parasitics -global_routing
    global_route -start_incremental
    repair_timing -setup -setup_margin 25 -max_passes 5
    repair_timing -hold -hold_margin 12 -allow_setup_violations -max_buffer_percent 15
    detailed_placement
    global_connect
    global_route -end_incremental -congestion_iterations 40 -guide_file route.guide
    check_placement -verbose''').replace('    write_db grt.odb','    write_db eco.odb')
    if base in ('rx','rx64','rx128'):
        env['HOLD_PS']='10'
        if repair: text=text.replace('hold_margin 12','hold_margin 58')
        text=text.replace('max_buffer_percent 15','max_buffer_percent 55')
    if base in ('bank','pick','direct','select'):text=text.replace('hold_margin 12','hold_margin 26')
    if name.endswith(('-p2','-p3','-p2via','-p1via','-p3via')):
        pitch=int(name.split('-p')[-1][0])
        tracks=(flow/'kit/asap7.tracks.tcl').read_text()
        original='make_tracks M4 -x_offset 0.009 -x_pitch 0.036 -y_offset 0.012 -y_pitch '
        assert original+'0.048' in tracks
        tracks=tracks.replace(original+'0.048',original+f'{0.048*pitch:.3f}')
        text=text.replace('source $kit/asap7.tracks.tcl',tracks)
        if name.endswith('via'):
            text=text.replace('detailed_route -output_drc','detailed_route -via_in_pin_bottom_layer M1 -via_in_pin_top_layer M1 -output_drc')
    if name.endswith(('-cut-p2via','-edge-p2via','-guard-p2via')):
        tech=(flow/'kit/asap7_tech_1x_201209.lef').read_text()
        original=tech
        if '-edge-' not in name:
            tech=tech.replace('LAYER V1\n  TYPE CUT ;\n SPACING 0.018 ;','LAYER V1\n  TYPE CUT ;\n SPACING 0.027 ;')
        if '-cut-' not in name:
            tech=tech.replace('CORNERONLY 0.01 WIDTH 0.018 SPACING 0.018 ;','CORNERONLY 0.021 WIDTH 0.018 SPACING 0.020 ;',1)
        assert tech!=original
        (w/'routing.lef').write_text(tech)
        text=text.replace('read_lef $kit/asap7_tech_1x_201209.lef','read_lef ../routing.lef')
    (w/'run.tcl').write_text(text)
    (w/'ss/mapped.v').symlink_to(Path('../../../new')/base/'mapped.v')
    start=time.time()
    for corner,lib in [('ss','lib'),('ff','ff')]:
        d=w/corner
        (d/'lib').symlink_to(root.parent/'s3/ff' if corner=='ff' else flow/'lib')
        if corner=='ff':
            env['RESUME']='routed.odb'
            (d/'routed.odb').symlink_to('../ss/routed.odb')
        with (d/'route.log').open('w') as log:
            result=sp.run([os.environ['OPENROAD'],'-no_init','-exit','../run.tcl'],cwd=d,env=env,stdout=log,stderr=sp.STDOUT,timeout=1500)
        output=(d/'route.log').read_text()
        print(name,corner,result.returncode,round(time.time()-start),[l for l in output.splitlines() if l.startswith(('GRID ','worst slack','ROUTED','[ERROR'))][-6:],flush=True)
        if result.returncode or 'ROUTED 1' not in output:return False
    (w/'completed.json').write_text(json.dumps(dict(name=name,top=top,size=size,period=ps,started=start,ended=time.time()),indent=2)+'\n')
    return True
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=6) as pool: results=list(pool.map(run,sys.argv[1:]))
    sys.exit(not all(results))
