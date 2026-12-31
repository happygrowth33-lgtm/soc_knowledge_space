set run $::env(CH_RUN)
set kit stage/flow/kit
set ch scripts/channel
set_thread_count 6
foreach lib [lsort [glob stage/flow/lib/*.lib $ch/*_SS.lib]] {read_liberty $lib}
set ::env(DESIGN_NAME) hbf_base_die_ch
set ::env(CLK_PS) 1000
read_lef $kit/asap7_tech_1x_201209.lef
read_lef $kit/asap7sc7p5t_28_R_1x_220121a.lef
foreach lef [lsort [glob $ch/*.lef]] {read_lef $lef}
read_def ../cts.def
check_placement
write_db $run/cts.odb
source $ch/channel.sdc
source $kit/setRC.tcl
set_propagated_clock [get_clocks {clk ref pins0 pins1}]
set maxLayer M7
if {$::env(ARM) eq "wide"} {set maxLayer M8}
set_routing_layers -signal M2-$maxLayer -clock M4-M7
set_global_routing_layer_adjustment M2-$maxLayer 0.05
if {![info exists ::env(DRT)]} {
 global_route -congestion_iterations 10 -allow_congestion -guide_file $run/route.guide -verbose
 write_db $run/grt.odb
 write_def $run/grt.def
 estimate_parasitics -global_routing
} else {
 detailed_route -via_in_pin_bottom_layer M1 -via_in_pin_top_layer M1 -output_drc $run/drc.rpt -output_maze $run/maze.log -droute_end_iter 3 -verbose 1
 write_db $run/routed.odb
 write_def $run/routed.def
 puts "ROUTED [design_is_routed]"
 define_process_corner -ext_model_index 0 X
 extract_parasitics -ext_model_file $kit/rcx_patterns.rules
 write_spef $run/routed.spef
 read_spef $run/routed.spef
}
report_checks -path_delay max -digits 3 > $run/setup.rpt
report_checks -path_delay min -digits 3 > $run/hold.rpt
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
report_tns -digits 3
report_check_types -max_slew -max_capacitance -violators > $run/electrical.rpt
exit
