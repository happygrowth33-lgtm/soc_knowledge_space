-- Trace a requirement to plans, known issues and preventive checks.
SELECT ard,soc,subsystem,requirement,block,eco,relation,lesson,guard_test
FROM eng_lesson_trace WHERE requirement='nand/N30';

-- Review functional observations independently from change approval.
SELECT * FROM eng_change_checks WHERE eco='F-01';
SELECT DISTINCT eco,block,after_id,decisions,residual_risk FROM eng_eco_trace;

-- Inspect final routing by layout, then compare the actual parent of the repair.
SELECT * FROM eng_route_summary ORDER BY selected DESC,variant;
SELECT * FROM eng_route_delta ORDER BY corner;

-- A single row per historical block. Avoid adding parent and child totals.
SELECT p.block,p.stage,l.cells,l.macros,p.run,p.impact
FROM pnr p LEFT JOIN eng_original_layout l ON l.target=p.id ORDER BY p.block;

-- Inspect scope before quoting a power number. NULL energy for idle is intentional.
SELECT ard,subsystem,requirement,parent_block,instance_path,block,stage,
       workload,bit_error_rate,mode,total_mw,pj_per_word,applicable_budgets,boundary
FROM eng_power_by_requirement WHERE requirement='need/ecc';

-- Match operating conditions within the same source report.
SELECT * FROM eng_power_comparison ORDER BY bit_error_rate;
SELECT repository,revision,path,sha256 FROM eng_source WHERE id='ecc-power';

-- Final block artwork, separate from package totals and the original review.
SELECT build, top, kind, non_fill_tap, fillers, taps, period_ps,
       worst_setup_ps, worst_hold_ps, max_electrical, router_drc, connectivity,
       markers, wire_markers, replay, seeds, signoff
FROM eng_gds_status ORDER BY kind DESC,build;
SELECT requirement,build,archive,member,gds_sha256 FROM eng_gds_trace
WHERE requirement='need/retry' ORDER BY build;
SELECT s.build,s.corner,c.period_ps AS target_ps,s.period_ps AS measured_ps,
       s.setup_ps,s.hold_ps,s.electrical,s.archive,s.report,
       CASE WHEN s.corner='FF' AND s.archive<>'gds-pvt' THEN 'historical mixed FF' ELSE 'aligned' END AS conditions
FROM eng_gds_sweep s JOIN eng_gds_corner c USING(build,corner)
WHERE s.period_ps<>c.period_ps ORDER BY s.build,s.period_ps,s.corner;

-- Compare candidates only when RTL, mapped netlist and period agree.
SELECT build,baseline,before_wires,after_wires,before_setup_ps,after_setup_ps,
       before_hold_ps,after_hold_ps,before_electrical,after_electrical
FROM eng_gds_delta ORDER BY build;

-- Cross-check the actual board result and its scope against the routed reset candidate.
SELECT a.id,a.build,r.version,s.requirement,e.coverage,a.outcome,a.restored
FROM eng_attempt a JOIN rtl_build r USING(build) JOIN eng_build_scope s USING(build)
JOIN fpga_evidence e ON e.requirement=s.requirement AND e.bitstream_sha256=a.input_sha256
WHERE a.id='KV-003' AND r.version=(SELECT version FROM rtl_build WHERE build='gds-reset-guard-p2via');

-- These are the first observations. For current inputs see eng_aligned_liberty below.
SELECT * FROM eng_corner_conditions;
SELECT corner,nominal_v,nominal_c,path FROM eng_liberty ORDER BY corner,path;

SELECT g.build,corner,rail_v,activity,seeds,warning,total_mw,
       vdd_drop_mv,vss_drop_mv,vdd_peak_ua,vss_peak_ua,g.archive,ir_report
FROM eng_grid g JOIN eng_build_scope s USING(build)
WHERE s.requirement='need/retry' ORDER BY g.build,corner;

-- These are instances in the older base die, separate from block trials.
SELECT d.top,d.status,d.channels,m.cell,m.per_channel,m.placements,m.replaced,m.xor_dbu2
FROM eng_die d JOIN eng_die_macro m USING(top) ORDER BY m.cell;

-- Compare the initial FF reading with its repeat on the same layout.
SELECT corner,nominal_v,nominal_c,path FROM eng_aligned_liberty ORDER BY corner,path;
SELECT build,corner,first_hold_ps,hold_ps,evidence,source
FROM eng_latest_corner WHERE first_hold_ps>=0 AND hold_ps<0 ORDER BY build;

-- Both the candidate and the reference must have the same target and footprint.
SELECT build,prior,version,previous_version,period_ps,cells,old_setup_ps,worst_setup_ps,
       old_hold_ps,worst_hold_ps,max_electrical,replay,check_status,review
FROM eng_candidate_delta ORDER BY build;

-- Match the diagnostic version and exact hardware payload to the requirements it exercised.
SELECT a.id,r.version,a.build,s.requirement,e.coverage,a.outcome,a.restored
FROM eng_attempt a JOIN rtl_build r USING(build) JOIN eng_build_scope s USING(build)
JOIN fpga_evidence e ON e.requirement=s.requirement AND e.bitstream_sha256=a.input_sha256
WHERE a.id='KV-004' AND r.version=(SELECT version FROM rtl_build WHERE build='gds-direct-guard-p2via')
ORDER BY s.requirement;

-- P0 evidence. The first screened period is a sampled result, separate from target timing.
SELECT build,version,period_ps,non_fill_tap,replay,board_job,worst_setup_ps,worst_hold_ps,
       max_electrical,first_screen_ps,ss_mw,ff_mw FROM eng_p0 ORDER BY top,worst_setup_ps DESC;
SELECT build,startpoint,endpoint,path_group,slack_ps,tns_ps,report FROM eng_p0_path
 WHERE slack_ps<0 ORDER BY slack_ps;
SELECT s.requirement,p.build,p.board_job,a.outcome,a.restored FROM eng_p0 p
 JOIN eng_attempt a ON p.board_job=a.id JOIN eng_build_scope s ON a.build=s.build ORDER BY requirement,p.build;
SELECT * FROM eng_die_assembly;
SELECT cell,placements,signals,pins_on_metal,errors FROM eng_die_component;
SELECT cell,width_um,height_um,pins,member FROM eng_die_ram ORDER BY cell;

-- Use the current channel assembly and inspect previous pin plans separately.
SELECT channel,channels,std_per_channel,signal_nets,drawn,undrawn,drawn-planned_endpoint AS physical_pairs,
       planned_endpoint,routed,signoff,archive,member,sha256 FROM eng_channel_layout;
SELECT variant,moved,drawn,added,retired,undrawn,planned_endpoint,wire_length_um,gds_sha256
  FROM eng_channel_pin_eco ORDER BY moved;
SELECT trial,highest_layer,iterations,guide_nets,overflow,estimated_setup_ps,estimated_hold_ps,electrical
  FROM eng_channel_grt WHERE aligned ORDER BY overflow;
SELECT trial,layer,overflow FROM eng_channel_overflow WHERE trial IN ('facing-6','wide-6')
  ORDER BY trial,overflow DESC;
SELECT requirement,channel,archive,sha256 FROM eng_channel_scope ORDER BY requirement;
SELECT trial,edge_ps,inner_ps,io_ps,setup_from,setup_to,setup_ps,hold_from,hold_to,hold_ps
  FROM eng_channel_ss ORDER BY trial;
SELECT i.trial,g.iterations AS requested,i.started,i.batches,i.ndr_changes,i.changed_nets,g.overflow
  FROM eng_channel_iteration i JOIN eng_channel_grt g USING(trial) ORDER BY i.trial;
SELECT trial,started,batches,exit_code,reason,archive,report FROM eng_channel_stop;
SELECT first_pin,second_pin,net_count FROM eng_channel_contacts ORDER BY net_count DESC;
