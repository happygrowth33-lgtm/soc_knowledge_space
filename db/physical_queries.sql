-- Run against db/soc.sqlite or the physical.sqlite companion in ontology/mapping.
SELECT counted_dies, standard_cells, leaf_macros, missing_areas, gaps
FROM ppa_package_totals;
SELECT die, copies, types, die_cells, package_cells, leaf_macros,
       round(known_cell_um2/1e6, 3) AS known_cell_mm2, missing_areas, outline_mm2
FROM ppa_die_totals ORDER BY die;
SELECT die, function, die_cells, package_cells FROM ppa_function_totals ORDER BY die, die_cells DESC;
SELECT die, block, stage, cells, per_die, die_cells, hard_children, leaf_macros,
       freshness, report FROM ppa_inventory ORDER BY die, die_cells DESC;
SELECT * FROM ppa_memory_totals ORDER BY die;
SELECT block, stage, cells FROM ppa_unplaced ORDER BY block;
SELECT die, id, copies, logic_mm2, scenario_cells, rationale FROM ppa_gap_estimate ORDER BY die, id;

-- The trace has multiple paths to shared hardware. Aggregate quantities only from ppa_inventory.
SELECT ard, soc, subsystem, ip, id, plan, role, rtl, relation, block, run, stage, cells,
       verdict, passed, criteria, evidence_count, freshness
FROM ppa_trace WHERE id='need/ecc' ORDER BY plan, block, rtl;
SELECT * FROM ppa_ip_scope WHERE requirement='need/ecc';
SELECT block, phase, setup_ws_ps, hold_ws_ps, setup_tns_ps, hold_tns_ps, power_w,
       utilization, drc, report FROM ppa_stage WHERE block='hbf_rd_dir' ORDER BY phase;
SELECT * FROM ppa_corner WHERE block='hbf_rd_dir' ORDER BY corner;
SELECT block, path, build_sha256, design_sha256 FROM ppa_input
WHERE design_sha256 IS NOT build_sha256 ORDER BY block, path;

-- One delta per change. Multiple impacted requirements can refer to that delta.
SELECT id, block, before_id, after_id, delta_instances, delta_um2 FROM ppa_change_delta ORDER BY id;
SELECT requirement, relation FROM ppa_change_trace WHERE id='P-01' ORDER BY requirement;
SELECT b.id, b.rtl, b.inputs_match, t.corner, t.setup_ps, t.hold_ps, t.drc, t.electrical, t.report
FROM ppa_build b JOIN ppa_trial t ON t.build=b.id WHERE b.selected=1 ORDER BY t.corner;
SELECT * FROM ppa_mapping_coverage WHERE linked_ips=0 ORDER BY die,block;
