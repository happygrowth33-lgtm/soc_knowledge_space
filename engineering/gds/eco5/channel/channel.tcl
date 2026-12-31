set run $::env(CH_RUN)
set root [pwd]
set kit stage/flow/kit
set ch scripts/channel
set_thread_count 7
foreach lib [lsort [glob stage/flow/lib/*.lib $ch/*_SS.lib]] {read_liberty $lib}
read_lef $kit/asap7_tech_1x_201209.lef
read_lef $kit/asap7sc7p5t_28_R_1x_220121a.lef
set ::env(MACROS) {}
foreach lef [lsort [glob $ch/*.lef]] {read_lef $lef; lappend ::env(MACROS) [file rootname [file tail $lef]]}
set ::env(DESIGN_NAME) hbf_base_die_ch
set ::env(CLK_PS) 1000
set ::env(PINS) $ch/hbf_base_die_ch.txt
set ::env(M5_PITCH) 2.688
set ::env(M5_OFFSET) 0.816
read_verilog stage/new/channel/mapped.v
link_design hbf_base_die_ch
initialize_floorplan -die_area {0 0 643.68 2488.32} -core_area {0.54 0.54 643.14 2487.78} -site asap7sc7p5t
source $ch/tracks.tcl
source $ch/macros.tcl
cut_rows -halo_width_x 0.54 -halo_width_y 0.54
add_global_connection -net VDD -inst_pattern {.*} -pin_pattern {^VDD$} -power
add_global_connection -net VSS -inst_pattern {.*} -pin_pattern {^VSS$} -ground
global_connect
if {[string match *grid* $run]} {
 source $ch/hbf_base_die_ch_pdn.tcl
 pdngen
 source $ch/hbf_die_pdn_post.tcl
 source $ch/pdn_v7_bars.tcl
}
source $ch/pins_window.tcl
write_db $run/init.odb
source $ch/channel.sdc
source $kit/setRC.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set_global_routing_layer_adjustment M2-M7 0.18
global_placement -density 0.50 -skip_nesterov_place
global_placement -density 0.50 -skip_initial_place
estimate_parasitics -placement
if {[string match *grid* $run]} {repair_design}
detailed_placement
check_placement -verbose
write_db $run/placed.odb
write_def $run/placed.def
clock_tree_synthesis -root_buf BUFx8_ASAP7_75t_R -buf_list {BUFx4_ASAP7_75t_R BUFx8_ASAP7_75t_R} -sink_clustering_enable
set_propagated_clock [get_clocks {clk ref pins0 pins1}]
detailed_placement
global_connect
write_db $run/cts.odb
write_def $run/cts.def
global_route -congestion_iterations 20 -allow_congestion -guide_file $run/route.guide -verbose
write_db $run/grt.odb
write_def $run/grt.def
estimate_parasitics -global_routing
report_checks -path_delay max -digits 3
report_checks -path_delay min -digits 3
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
report_tns -digits 3
