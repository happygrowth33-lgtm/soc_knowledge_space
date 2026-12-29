insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_29744_/A2 _44004_/B}] -location {58.285 36.362} -buffer_name branch0 -net_name branch0_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_31599_/B1 _36435_/A _39163_/C}] -location {73.124 52.502} -buffer_name branch1 -net_name branch1_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_37648_/A}] -location {14.496 72.536} -buffer_name branch2 -net_name branch2_out
detailed_placement
check_placement -verbose
global_connect
estimate_parasitics -placement
report_check_types -max_slew -max_capacitance -violators > repaired.rpt
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
write_db fixed.odb
