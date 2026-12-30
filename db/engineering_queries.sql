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
       s.setup_ps,s.hold_ps,s.electrical,s.report
FROM eng_gds_sweep s JOIN eng_gds_corner c USING(build,corner)
WHERE s.period_ps<>c.period_ps ORDER BY s.build,s.period_ps,s.corner;
