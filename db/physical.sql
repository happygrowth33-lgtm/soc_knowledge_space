-- V10.1. Tables and views in this namespace can also be exported for read-only use with trace.sqlite.
PRAGMA foreign_keys = ON;
CREATE TABLE ppa_package(
 name TEXT PRIMARY KEY, design_commit TEXT NOT NULL CHECK(length(design_commit)=40),
 technology TEXT NOT NULL, evidence TEXT NOT NULL, scope_sha256 TEXT NOT NULL, reports_sha256 TEXT NOT NULL);
CREATE TABLE ppa_source(path TEXT PRIMARY KEY, git_blob TEXT NOT NULL CHECK(length(git_blob)=40));
CREATE TABLE ppa_die(
 id TEXT PRIMARY KEY, package TEXT NOT NULL REFERENCES ppa_package, title TEXT UNIQUE NOT NULL,
 copies INTEGER NOT NULL CHECK(copies>0), width_mm REAL NOT NULL, height_mm REAL NOT NULL,
 outline_source TEXT NOT NULL REFERENCES ppa_source);
CREATE TABLE ppa_exclusion(name TEXT PRIMARY KEY, units INTEGER, scope TEXT NOT NULL);
CREATE TABLE ppa_block(
 block TEXT PRIMARY KEY, design_key TEXT UNIQUE NOT NULL, module TEXT NOT NULL, description TEXT NOT NULL,
 target TEXT NOT NULL UNIQUE, run TEXT NOT NULL UNIQUE, floorplan_run TEXT NOT NULL, stage TEXT NOT NULL,
 size_phase TEXT NOT NULL, catalog_cells INTEGER, catalog_macros INTEGER, target_ps REAL, estimated_mhz REAL,
 quick_mw REAL, drc INTEGER, lvs TEXT NOT NULL, gds TEXT REFERENCES ppa_source, review TEXT, notes TEXT);
CREATE TABLE ppa_stage(
 block TEXT NOT NULL REFERENCES ppa_block, phase TEXT NOT NULL, report TEXT NOT NULL REFERENCES ppa_source,
 cells INTEGER CHECK(cells>=0), macros INTEGER CHECK(macros>=0), cell_um2 REAL, macro_um2 REAL, outline_um2 REAL,
 utilization REAL, setup_ws_ps REAL, hold_ws_ps REAL, setup_tns_ps REAL, hold_tns_ps REAL, power_w REAL, drc INTEGER,
 PRIMARY KEY(block,phase));
CREATE TABLE ppa_corner(
 block TEXT NOT NULL REFERENCES ppa_block, corner TEXT NOT NULL, setup_wns_ps REAL, hold_wns_ps REAL,
 fmax_mhz REAL, busy_mw REAL, idle_mw REAL, full_memory_mw REAL, period_ps REAL, PRIMARY KEY(block,corner));
CREATE TABLE ppa_input(
 block TEXT NOT NULL REFERENCES ppa_block, path TEXT NOT NULL, build_sha256 TEXT NOT NULL,
 design_sha256 TEXT, PRIMARY KEY(block,path));
CREATE TABLE ppa_placement(
 die TEXT NOT NULL REFERENCES ppa_die, block TEXT NOT NULL REFERENCES ppa_block, function TEXT NOT NULL,
 copies INTEGER NOT NULL CHECK(copies>0), PRIMARY KEY(die,block));
CREATE TABLE ppa_child(
 parent TEXT NOT NULL REFERENCES ppa_block, child TEXT NOT NULL REFERENCES ppa_block,
 copies INTEGER NOT NULL CHECK(copies>0), PRIMARY KEY(parent,child), CHECK(parent<>child));
CREATE TABLE ppa_memory(
 block TEXT NOT NULL REFERENCES ppa_block, name TEXT NOT NULL, basis TEXT NOT NULL,
 quantity INTEGER NOT NULL CHECK(quantity>0), words INTEGER NOT NULL CHECK(words>0), bits INTEGER NOT NULL CHECK(bits>0),
 source TEXT NOT NULL REFERENCES ppa_source, PRIMARY KEY(block,name,basis,words,bits));
CREATE TABLE ppa_gap(
 die TEXT NOT NULL REFERENCES ppa_die, id TEXT PRIMARY KEY, title TEXT NOT NULL, scope TEXT NOT NULL,
 copies INTEGER NOT NULL CHECK(copies>0), budget_mm2 REAL, required_mm2 REAL, reserved_mm2 REAL,
 logic_mm2 REAL, rationale TEXT NOT NULL, source TEXT NOT NULL REFERENCES ppa_source);
CREATE TABLE ppa_requirement(
 id TEXT PRIMARY KEY, ard TEXT NOT NULL, soc TEXT NOT NULL, subsystem TEXT NOT NULL, ip TEXT NOT NULL UNIQUE,
 title TEXT NOT NULL, implementation TEXT NOT NULL, verification TEXT NOT NULL, verdict TEXT NOT NULL,
 criteria INTEGER NOT NULL, passed INTEGER NOT NULL, evidence_count INTEGER NOT NULL);
CREATE TABLE ppa_plan(
 requirement TEXT NOT NULL REFERENCES ppa_requirement, plan TEXT NOT NULL, role TEXT NOT NULL, revision TEXT NOT NULL,
 PRIMARY KEY(requirement,plan));
CREATE TABLE ppa_candidate(
 gap TEXT PRIMARY KEY REFERENCES ppa_gap, requirement TEXT NOT NULL,plan TEXT NOT NULL,
 FOREIGN KEY(requirement,plan) REFERENCES ppa_plan(requirement,plan));
CREATE TABLE ppa_link(
 requirement TEXT NOT NULL REFERENCES ppa_requirement, block TEXT NOT NULL REFERENCES ppa_block,
 relation TEXT NOT NULL, rtl TEXT NOT NULL, PRIMARY KEY(requirement,block,relation,rtl));
CREATE INDEX ppa_reverse ON ppa_link(block);
CREATE TABLE ppa_build(
 id TEXT PRIMARY KEY, block TEXT NOT NULL, stage TEXT NOT NULL, variant TEXT NOT NULL, rtl TEXT, build_sha256 TEXT,
 inputs_match TEXT, routed_instances INTEGER, utilization_pct REAL, area_um2 REAL, synth_cells INTEGER,
 synth_area_um2 REAL, selected INTEGER);
CREATE TABLE ppa_build_requirement(
 build TEXT NOT NULL REFERENCES ppa_build, requirement TEXT NOT NULL REFERENCES ppa_requirement,
 PRIMARY KEY(build,requirement));
CREATE TABLE ppa_trial(
 build TEXT NOT NULL REFERENCES ppa_build, trial TEXT PRIMARY KEY, corner TEXT NOT NULL,
 period_ps INTEGER NOT NULL, setup_ps REAL, hold_ps REAL, setup_tns_ps REAL, drc INTEGER, electrical INTEGER,
 report TEXT, routing_report TEXT);
CREATE TABLE ppa_change(
 id TEXT PRIMARY KEY, kind TEXT NOT NULL, block TEXT NOT NULL, before_id TEXT NOT NULL REFERENCES ppa_build,
 after_id TEXT NOT NULL REFERENCES ppa_build, cause TEXT NOT NULL, description TEXT NOT NULL, residual_risk TEXT);
CREATE TABLE ppa_impact(
 change_id TEXT NOT NULL REFERENCES ppa_change, requirement TEXT NOT NULL REFERENCES ppa_requirement,
 relation TEXT NOT NULL, PRIMARY KEY(change_id,requirement));
CREATE TABLE ppa_power_sample(
 record_key TEXT PRIMARY KEY, block TEXT, build TEXT REFERENCES ppa_build, mode TEXT, corner TEXT, method TEXT,
 technology TEXT, voltage_v REAL, temp_c REAL, frequency_hz REAL, workload TEXT, activity_method TEXT,
 total_mw REAL, provenance TEXT, source TEXT);

-- Use only the block's own standard cells. A hard child is a macro at the parent.
CREATE VIEW ppa_block_status AS
 WITH child AS (SELECT parent, SUM(copies) AS child_macros FROM ppa_child GROUP BY parent),
 src AS (SELECT block,count(*) AS files,SUM(build_sha256 IS NOT design_sha256) AS changed
         FROM ppa_input GROUP BY block)
 SELECT b.*,s.report,s.cells,s.macros,s.cell_um2,s.macro_um2,s.outline_um2,s.utilization,
        coalesce(c.child_macros,0) AS hard_children,s.macros-coalesce(c.child_macros,0) AS leaf_macros,
        coalesce(src.files,0) AS input_files,src.changed,
        CASE WHEN src.files IS NULL THEN 'Unknown' WHEN src.changed>0 THEN 'Changed' ELSE 'Matched' END AS freshness,
        tt.fmax_mhz AS tt_mhz,slow.fmax_mhz AS ss_mhz,tt.setup_wns_ps,tt.hold_wns_ps,
        s.setup_ws_ps,s.hold_ws_ps,s.setup_tns_ps,s.hold_tns_ps,
        tt.busy_mw,tt.idle_mw,s.power_w*1000 AS tool_mw
 FROM ppa_block b JOIN ppa_stage s ON s.block=b.block AND s.phase=b.size_phase
 LEFT JOIN child c ON c.parent=b.block LEFT JOIN src ON src.block=b.block
 LEFT JOIN ppa_corner tt ON tt.block=b.block AND tt.corner='TT'
 LEFT JOIN ppa_corner slow ON slow.block=b.block AND slow.corner='SS';

CREATE VIEW ppa_inventory AS
 SELECT p.die,p.function,p.copies AS per_die,d.copies AS dies,p.copies*d.copies AS package_copies,
        p.copies*s.cells AS die_cells,p.copies*d.copies*s.cells AS package_cells,
        p.copies*s.leaf_macros AS die_leaf_macros,p.copies*s.cell_um2 AS die_cell_um2,s.*
 FROM ppa_placement p JOIN ppa_die d ON d.id=p.die JOIN ppa_block_status s ON s.block=p.block;

CREATE VIEW ppa_function_totals AS
 SELECT die,function,count(*) AS types,sum(die_cells) AS die_cells,sum(package_cells) AS package_cells,
        sum(die_leaf_macros) AS leaf_macros,sum(die_cell_um2) AS known_cell_um2,
        count(*)-count(die_cell_um2) AS missing_areas
 FROM ppa_inventory GROUP BY die,function;
CREATE VIEW ppa_die_totals AS
 SELECT d.id AS die,d.title,d.copies,d.width_mm*d.height_mm AS outline_mm2,
        count(*) AS types,sum(i.die_cells) AS die_cells,sum(i.package_cells) AS package_cells,
        sum(i.die_leaf_macros) AS leaf_macros,sum(i.die_cell_um2) AS known_cell_um2,
        count(*)-count(i.die_cell_um2) AS missing_areas,
        sum(CASE WHEN i.stage='accepted' THEN i.die_cells ELSE 0 END) AS accepted_block_cells,
        (SELECT count(*) FROM ppa_gap g WHERE g.die=d.id) AS gaps
 FROM ppa_die d JOIN ppa_inventory i ON i.die=d.id GROUP BY d.id;
CREATE VIEW ppa_package_totals AS
 SELECT package,sum(t.copies) AS counted_dies,sum(t.package_cells) AS standard_cells,
        sum(t.copies*t.leaf_macros) AS leaf_macros,sum(t.copies*t.known_cell_um2) AS known_cell_um2,
        sum(t.missing_areas) AS missing_areas,sum(t.gaps) AS gaps
 FROM ppa_die_totals t JOIN ppa_die d ON d.id=t.die GROUP BY package;
CREATE VIEW ppa_memory_totals AS
 SELECT p.die,m.basis,sum(p.copies*m.quantity) AS units,
        sum(p.copies*m.quantity*m.words*m.bits) AS bits_per_die,
        sum(p.copies*m.quantity*m.words*m.bits*d.copies) AS package_bits
 FROM ppa_memory m JOIN ppa_placement p USING(block) JOIN ppa_die d ON d.id=p.die
 WHERE (p.die='base' AND m.basis='Logical RAM') OR (p.die='compute' AND m.basis='RAM macro')
 GROUP BY p.die,m.basis;

-- Scenario: apply the weighted standard-cell density to explicitly separated logic budgets only.
CREATE VIEW ppa_gap_estimate AS
 WITH density AS (SELECT die,sum(die_cells)*1e6/sum(die_cell_um2) AS cells_per_mm2
                  FROM ppa_inventory WHERE die_cell_um2>0 GROUP BY die)
 SELECT g.*,x.cells_per_mm2,cast(round(g.logic_mm2*x.cells_per_mm2) AS INTEGER) AS scenario_cells
 FROM ppa_gap g JOIN density x USING(die);
CREATE VIEW ppa_unplaced AS
 SELECT * FROM ppa_block_status WHERE block NOT IN (SELECT block FROM ppa_placement);
CREATE VIEW ppa_trace AS
 SELECT r.*,p.plan,p.role,p.revision,l.block,l.relation,l.rtl,b.run,b.stage,b.cells,b.freshness,b.gds
 FROM ppa_requirement r JOIN ppa_plan p ON p.requirement=r.id JOIN ppa_link l ON l.requirement=r.id
 JOIN ppa_block_status b ON b.block=l.block;
-- Relationship counts cannot be used as physical quantities.
CREATE VIEW ppa_ip_scope AS
 SELECT m.requirement,i.die,count(*) AS related_blocks,sum(i.die_cells) AS related_cells
 FROM (SELECT DISTINCT requirement,block FROM ppa_link) m JOIN ppa_inventory i USING(block)
 GROUP BY m.requirement,i.die;
CREATE VIEW ppa_change_delta AS
 SELECT c.*,a.rtl AS before_rtl,b.rtl AS after_rtl,a.routed_instances AS before_instances,
        b.routed_instances AS after_instances,b.routed_instances-a.routed_instances AS delta_instances,
        a.area_um2 AS before_um2,b.area_um2 AS after_um2,b.area_um2-a.area_um2 AS delta_um2
 FROM ppa_change c JOIN ppa_build a ON c.before_id=a.id JOIN ppa_build b ON c.after_id=b.id;
CREATE VIEW ppa_change_trace AS
 SELECT d.*,i.requirement,i.relation FROM ppa_change_delta d JOIN ppa_impact i ON i.change_id=d.id;
-- Containment helps discovery but grants neither an RTL allocation nor acceptance credit.
CREATE VIEW ppa_parent_context AS
 WITH RECURSIVE descendants(parent,child) AS (
   SELECT parent,child FROM ppa_child
   UNION SELECT d.parent,c.child FROM descendants d JOIN ppa_child c ON c.parent=d.child
 )
 SELECT DISTINCT l.requirement,d.parent,d.child AS block FROM descendants d
 JOIN ppa_link l ON l.block=d.parent
 WHERE NOT EXISTS (SELECT 1 FROM ppa_link x WHERE x.block=d.child AND x.requirement=l.requirement);
CREATE VIEW ppa_mapping_coverage AS
 SELECT i.die,i.block,i.die_cells,
   (SELECT count(DISTINCT requirement) FROM ppa_link WHERE block=i.block) AS linked_ips,
   (SELECT count(DISTINCT requirement) FROM ppa_parent_context WHERE block=i.block) AS parent_only_ips
 FROM ppa_inventory i;
