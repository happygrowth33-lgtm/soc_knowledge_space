
detailed_placement
check_placement -verbose
global_connect
estimate_parasitics -placement
repair_timing -hold -hold_margin 32 -allow_setup_violations -max_buffer_percent 8
detailed_placement
check_placement -verbose
global_connect
estimate_parasitics -placement
report_check_types -max_slew -max_capacitance -violators > repaired.rpt
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
write_db fixed.odb
