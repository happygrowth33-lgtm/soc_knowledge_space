# Map the ECO6 physical interface onto a real synthesized netlist.
set p $::env(MODEL)
set root $::env(SOC)
set run $::env(OUT)
set common $p/../common
set kit $root/stage/flow/kit
source $p/vars.tcl
set ::env(DESIGN_NAME) $top
set ::env(PDN_TOP) M7
set corner SS
if {[info exists ::env(VIEW)]} {set corner $::env(VIEW)}
set ::env(CORNER) $corner
set_thread_count 6
set libs [glob $root/stage/flow/lib/*.lib]
if {$corner=="FF"} {set libs [glob $root/s3/ff/*.lib]}
foreach lib [concat [lsort $libs] [lsort [glob $p/models/*_$corner.lib]]] {read_liberty $lib}
proc lock_macro {n x y orient} {
 set real $::named($n)
 place_macro -macro_name $real -location [list $x $y] -orientation $orient -exact
}
proc attach {name l a b c d} {
 set bt [[ord::get_db_block] findBTerm $name]
 if {$bt=="NULL"} {error "missing port $name"}
 if {[llength [$bt getBPins]]} {error "duplicate port $name"}
 set layer [[ord::get_db_tech] findLayer $l]
 set pin [odb::dbBPin_create $bt]
 set u [[ord::get_db_block] getDbUnitsPerMicron]
 odb::dbBox_create $pin $layer {*}[lmap q [list $a $b $c $d] {expr {round($q*$u/1000.0)}}]
 $pin setPlacementStatus FIRM
 incr ::signal_ports
}
proc mark {stage} {
 global run
 puts "CHECKPOINT $stage [clock seconds] [llength [[ord::get_db_block] getInsts]]"
 write_db $run/$stage.odb
 write_def $run/$stage.def
}
if {![info exists ::env(RESTART)]} {
 read_lef $kit/asap7_tech_1x_201209.lef
 read_lef $kit/asap7sc7p5t_28_R_1x_220121a.lef
 foreach f [lsort [glob $p/models/*.lef]] {read_lef $f}
 read_verilog $p/locked.v
 link_design $top
 initialize_floorplan -die_area [list 0 0 $width $height] -core_area [list 0.54 0.54 [expr {$width-0.54}] [expr {$height-0.54}]] -site asap7sc7p5t
 source $common/tracks.tcl
 foreach inst [[ord::get_db_block] getInsts] {
   if {[[$inst getMaster] isBlock]} {set named([string map {\\ {}} [$inst getName]]) [$inst getName]}
 }
 puts "MACROS [array size named]"
 source $p/placement.tcl
 cut_rows -halo_width_x 0.54 -halo_width_y 0.54
 add_global_connection -net VDD -inst_pattern {.*} -pin_pattern {^VDD$} -power
 add_global_connection -net VSS -inst_pattern {.*} -pin_pattern {^VSS$} -ground
 global_connect
 if {$top=="hbf_rd_core"} {set ::env(M5_OFFSET) 0.336}
 if {$top=="hbf_dat"} {set ::env(M5_PITCH) 2.16;set ::env(M5_OFFSET) 0.432}
 source $common/pdn.tcl
 pdngen
 source $common/pdn_post.tcl
 set signal_ports 0
 source $::env(MODEL)/pins.tcl
 puts "PORTS $signal_ports"
 mark floor
} else {read_db $::env(RESTART)}
if {[info exists ::env(FLOOR_ONLY)]} {exit}
report_units
create_clock -name clk -period $clk_period [get_ports clk]
create_clock -name io -period $clk_period
set_clock_latency $io_latency [get_clocks io]
set_clock_uncertainty -setup 25 [all_clocks]
set_clock_uncertainty -hold 10 [all_clocks]
set_input_delay [expr {0.2*$clk_period}] -clock io [all_inputs -no_clock]
set_output_delay [expr {0.2*$clk_period}] -clock io [all_outputs]
set_input_transition 40 [all_inputs]
set_load 5 [all_outputs]
source $common/$top.sdc
set_input_delay -min 0 -clock io [all_inputs -no_clock]
set_output_delay -min 0 -clock io [all_outputs]
source $kit/setRC.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set_global_routing_layer_adjustment M2-M7 0.18
set_global_routing_layer_adjustment M6 0.10
write_sdc $run/applied.sdc
set step floor
if {[info exists ::env(STEP)]} {set step $::env(STEP)}
set dp {detailed_placement -max_displacement {1100 400}}
if {$step=="floor"} {
 if {$top=="ucie_adapter_wrap"} {
   global_placement -density 0.50
 } else {
   set ::env(OBJECTS_DIR) $run
   set ::env(ROOM_DENSITY) "0.76,0.72,0.5"
   source $::env(ALT)/room.tcl
   global_placement
 }
 mark global
 estimate_parasitics -placement
 puts "Legalize first"
 {*}$dp
 check_placement -verbose
 global_connect
 mark placed
 set step placed
}
if {$top!="ucie_adapter_wrap"} {
 source $::env(BOX)/seat.tcl
 set dp seat
}
if {$step=="placed"} {
 estimate_parasitics -placement
 repair_design -slew_margin 12 -cap_margin 10
 {*}$dp
 check_placement -verbose
 global_connect
 mark repaired
 set step repaired
}
if {$step=="repaired"} {
 estimate_parasitics -placement
 clock_tree_synthesis -root_buf BUFx8_ASAP7_75t_R -buf_list {BUFx4_ASAP7_75t_R BUFx8_ASAP7_75t_R} -sink_clustering_enable -delay_buffer_derate 0 -dont_use_dummy_load -no_insertion_delay
 {*}$dp
 global_connect
 check_placement -verbose
 mark cts
 set step cts
}
set_propagated_clock [get_clocks clk]
if {$step=="guides" && [info exists ::env(ESTIMATE)]} {
 estimate_parasitics -global_routing
 report_checks -path_delay max -digits 3 -group_path_count 12 > $run/setup.rpt
 report_checks -path_delay min -digits 3 -group_path_count 12 > $run/hold.rpt
 report_check_types -max_slew -max_capacitance -violators > $run/electrical.rpt
 report_worst_slack -max -digits 3
 report_worst_slack -min -digits 3
 exit
}
if {$step=="cts"} {
 set its [expr {$top=="ucie_adapter_wrap" ? 6 : 0}]
 global_route -allow_congestion -congestion_iterations $its -congestion_report_iter_step 5 -verbose -guide_file $run/route.guide
 mark guides
 estimate_parasitics -global_routing
 report_checks -path_delay max -digits 3 -group_path_count 12 > $run/global-setup.rpt
 report_checks -path_delay min -digits 3 -group_path_count 12 > $run/global-hold.rpt
 report_check_types -max_slew -max_capacitance -violators > $run/global-electrical.rpt
 if {![info exists ::env(DETAIL)] || $top!="ucie_adapter_wrap"} {exit}
 set step guides
}
if {$step=="guides"} {
 detailed_route -via_in_pin_bottom_layer M1 -via_in_pin_top_layer M1 -droute_end_iter 22 -output_drc $run/drc.rpt -output_maze $run/maze.log -verbose 1
 global_connect
 mark routed
 write_verilog $run/routed.v
}
puts "ROUTED [design_is_routed]"
check_placement -verbose
define_process_corner -ext_model_index 0 X
extract_parasitics -ext_model_file $kit/rcx_patterns.rules
write_spef $run/routed.spef
read_spef $run/routed.spef
report_checks -path_delay max -digits 3 -group_path_count 12 > $run/setup.rpt
report_checks -path_delay min -digits 3 -group_path_count 12 > $run/hold.rpt
report_check_types -max_slew -max_capacitance -violators > $run/electrical.rpt
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
report_power > $run/power.rpt
foreach net {VDD VSS} {if {[catch {check_power_grid -net $net} msg]} {puts "GRID $net FAIL $msg"} else {puts "GRID $net OK"}}
