# Run from a copy of the first post-CTS database, before global routing.
# The fanout constraint is a repair target, not a change to clock or IO timing.
set_max_fanout 16 [current_design]
estimate_parasitics -placement
report_check_types -max_slew -max_capacitance -max_fanout -violators > before.rpt
repair_design -slew_margin 28 -cap_margin 20 -max_wire_length 36
detailed_placement
estimate_parasitics -placement
repair_timing -hold -hold_margin 20 -max_buffer_percent 8 -allow_setup_violations
detailed_placement
check_placement -verbose
global_connect
estimate_parasitics -placement
report_check_types -max_slew -max_capacitance -max_fanout -violators > repaired.rpt
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
write_db fixed.odb
