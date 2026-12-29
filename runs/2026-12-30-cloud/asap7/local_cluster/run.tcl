# Read directory experiment. All time units below are ps, load is fF.
set top hbf_rd_dir
if {[info exists ::env(TOP)]} {set top $::env(TOP)}
set kit $::env(ASAP7)
set clk_period 900
set guard 0
if {[info exists ::env(HOLD_PS)]} {set guard $::env(HOLD_PS)}
set_thread_count 4
foreach lib [lsort [glob lib/*.lib]] { read_liberty $lib }
if {[info exists ::env(RESUME)]} {
    read_db $::env(RESUME)
} else {
    read_lef $kit/asap7_tech_1x_201209.lef
    read_lef $kit/asap7sc7p5t_28_R_1x_220121a.lef
    read_verilog mapped.v
    link_design $top
    if {$top == "hbf_rd_plane"} {
        initialize_floorplan -die_area {0 0 21 21} -core_area {1 1 20 20} -site asap7sc7p5t
    } else {
        initialize_floorplan -die_area {0 0 94 94} -core_area {1 1 93 93} -site asap7sc7p5t
    }
    source $kit/asap7.tracks.tcl
    source $kit/asap7.pdn.tcl
    global_connect
    pdngen
}
create_clock -period $clk_period -name core [get_ports clk]
create_clock -period $clk_period -name io
set_clock_uncertainty -setup 25 [all_clocks]
set_clock_uncertainty -hold 10 [all_clocks]
set_input_delay 180 -clock io [all_inputs -no_clock]
set_output_delay 180 -clock io [all_outputs]
if {$top == "hbf_rd_dir"} {source $::env(SDC)}
set_input_delay -min 0 -clock io [all_inputs -no_clock]
set_output_delay -min 0 -clock io [all_outputs]
set_input_transition 50 [all_inputs -no_clock]
set_load 5 [all_outputs]
source $kit/setRC.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set_global_routing_layer_adjustment M2-M7 0.3
if {![info exists ::env(RESUME)]} {
    place_pins -hor_layers M4 -ver_layers M5
    if {[info exists ::env(PREBUFFER)]} {
        buffer_ports
        repair_design -pre_placement
    }
    global_placement -density 0.53 -pad_left 1 -pad_right 1
    estimate_parasitics -placement
    if {[info exists ::env(PREBUFFER)]} {
        repair_design -slew_margin 22 -cap_margin 20
    } else {
        repair_design
    }
    detailed_placement
    check_placement -verbose
    write_db placed.odb
}
if {![info exists ::env(RESUME)] || $::env(RESUME) == "placed.odb"} {
    clock_tree_synthesis -root_buf BUFx8_ASAP7_75t_R -buf_list {BUFx4_ASAP7_75t_R BUFx8_ASAP7_75t_R} -sink_clustering_enable -sink_clustering_size 16 -sink_clustering_max_diameter 35
    set_propagated_clock [get_clocks core]
    detailed_placement
    estimate_parasitics -placement
    repair_timing -setup -max_passes 5
    detailed_placement
    estimate_parasitics -placement
    repair_timing -hold -hold_margin $guard -allow_setup_violations -max_buffer_percent 15
    detailed_placement
    check_placement -verbose
    global_connect
    report_cts
    write_db cts.odb
}
set_propagated_clock [get_clocks core]
if {[info exists ::env(RESUME)] && $::env(RESUME) == "cts.odb"} {source ../focus.tcl}
if {![info exists ::env(RESUME)] || $::env(RESUME) != "routed.odb"} {
    global_route -congestion_iterations 40 -guide_file route.guide -verbose
    write_db grt.odb
    detailed_route -output_drc drc.rpt -output_maze maze.log -droute_end_iter 40 -verbose 1
    write_db routed.odb
}
write_def routed.def
write_verilog routed.v
if {[info exists ::env(EXTRACT)]} {
    define_process_corner -ext_model_index 0 X
    extract_parasitics -ext_model_file $kit/rcx_patterns.rules
    write_spef routed.spef
    read_spef routed.spef
} else {
    estimate_parasitics -global_routing
}
report_design_area
report_units
report_checks -path_delay max -group_path_count 6 -digits 3 > setup.rpt
report_checks -path_delay min -group_path_count 6 -digits 3 > hold.rpt
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
report_tns -max -digits 3
report_tns -min -digits 3
report_check_types -max_slew -max_capacitance -violators > electrical.rpt
check_setup -verbose
puts "ROUTED [design_is_routed]"
exit
