insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_30447_/C _30488_/D}] -location {59.261 22.835} -buffer_name branch0 -net_name branch0_out
detailed_placement
check_placement -verbose
global_connect
estimate_parasitics -placement
report_check_types -max_slew -max_capacitance -violators > repaired.rpt
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
write_db fixed.odb
