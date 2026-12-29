insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_42495_/B}] -location {58.868 3.631} -buffer_name branch0 -net_name branch0_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_32602_/A2 _32572_/A2 _32568_/A2 _32594_/A2 _32622_/A2 _32624_/A2}] -location {20.871 69.795} -buffer_name branch1 -net_name branch1_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_32596_/A2 _32586_/A2 _32578_/A2 _32584_/A2 _32588_/A2 _32590_/A2}] -location {21.431 83.835} -buffer_name branch2 -net_name branch2_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_32570_/A2 _32606_/A2 _32614_/A2 _32608_/A2 _32616_/A2 _32626_/A2}] -location {29.902 70.807} -buffer_name branch3 -net_name branch3_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_32592_/A2 _32580_/A2 _32582_/A2}] -location {23.099 83.700} -buffer_name branch4 -net_name branch4_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_32612_/A2 _32620_/A2 _32610_/A2 _32618_/A2}] -location {25.181 82.384} -buffer_name branch5 -net_name branch5_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_36504_/A _36480_/A _36538_/A _36549_/A}] -location {64.891 71.246} -buffer_name branch6 -net_name branch6_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_36650_/A _36605_/A _36594_/A _36582_/A}] -location {63.707 74.385} -buffer_name branch7 -net_name branch7_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_36794_/A _36816_/A _36493_/A _36616_/A}] -location {69.103 69.727} -buffer_name branch8 -net_name branch8_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_36627_/A _36516_/A _36571_/A _36527_/A}] -location {69.356 74.588} -buffer_name branch9 -net_name branch9_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_36739_/A _36728_/A _36827_/A _36639_/A}] -location {75.472 71.044} -buffer_name branch10 -net_name branch10_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_36783_/A _36560_/A _36761_/A _36805_/A}] -location {74.520 74.486} -buffer_name branch11 -net_name branch11_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_36750_/A _36772_/A _36706_/A _36717_/A}] -location {79.481 70.942} -buffer_name branch12 -net_name branch12_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_36695_/A _36660_/A _36671_/A _36684_/A}] -location {79.431 74.689} -buffer_name branch13 -net_name branch13_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_44051_/B _42054_/B _43409_/B _42089_/B}] -location {39.828 27.810} -buffer_name branch14 -net_name branch14_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_43458_/B place15515/A _39605_/B _37594_/B}] -location {42.846 41.580} -buffer_name branch15 -net_name branch15_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_39633_/B _40757_/B _43605_/B _41106_/B}] -location {48.759 49.832} -buffer_name branch16 -net_name branch16_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_40324_/B _39081_/B _40646_/B _43633_/B}] -location {64.250 49.781} -buffer_name branch17 -net_name branch17_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_37622_/B _43674_/B _37946_/B _39217_/B}] -location {46.754 54.489} -buffer_name branch18 -net_name branch18_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_37918_/B _39190_/B _36991_/B _38746_/B}] -location {52.009 55.198} -buffer_name branch19 -net_name branch19_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_38393_/B _37020_/B _38773_/B _38366_/B}] -location {54.793 55.046} -buffer_name branch20 -net_name branch20_out
insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {_38214_/B _40297_/B _42598_/B _43398_/B}] -location {62.478 54.641} -buffer_name branch21 -net_name branch21_out
detailed_placement
check_placement -verbose
global_connect
estimate_parasitics -placement
repair_timing -hold -hold_margin 42 -allow_setup_violations -max_buffer_percent 8
detailed_placement
check_placement -verbose
global_connect
estimate_parasitics -placement
report_check_types -max_slew -max_capacitance -violators > repaired.rpt
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
write_db fixed.odb
