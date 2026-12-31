# Re-evaluate the original SS interface rule using the estimated route.
set_thread_count 4
set kit stage/flow/kit
set ch scripts/channel
set run channel/estimate
set ::env(CORNER) SS
set ::env(DESIGN_NAME) hbf_base_die_ch
set ::env(CLK_PS) 1000
foreach lib [lsort [glob stage/flow/lib/*.lib $ch/*_SS.lib]] {read_liberty $lib}
read_db channel/six/grt.odb
source $kit/setRC.tcl
source $ch/channel.sdc
set_routing_layers -signal M2-$::env(TOP) -clock M4-M7
estimate_parasitics -global_routing
set edge [get_property [get_pins u_adapter/clk] arrival_max_rise]
set delay [expr {$edge + $ch_inner}]
puts "RDI_AT_GUIDES edge=$edge inner=$ch_inner io=$delay"
set_clock_latency $delay [get_clocks io]
report_checks -path_delay max -digits 3 > $run/setup.rpt
report_checks -path_delay min -digits 3 > $run/hold.rpt
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
report_tns -digits 3
exit
