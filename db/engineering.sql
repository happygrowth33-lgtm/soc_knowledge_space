-- Engineering history. Loaded after the base knowledge schema.
PRAGMA foreign_keys = ON;
CREATE TABLE eng_source(
  id TEXT PRIMARY KEY, repository TEXT NOT NULL, revision TEXT NOT NULL CHECK(length(revision)=40),
  path TEXT NOT NULL, sha256 TEXT NOT NULL CHECK(length(sha256)=64),
  UNIQUE(repository, revision, path)
);
CREATE TABLE eng_build(
  id TEXT PRIMARY KEY, block TEXT NOT NULL, stage TEXT NOT NULL,
  variant TEXT NOT NULL, source TEXT REFERENCES eng_source,
  digest_kind TEXT NOT NULL, digest TEXT CHECK(length(digest)=64),
  CHECK(source IS NOT NULL OR digest_kind='archived output'),
  UNIQUE(id,block)
);
CREATE TABLE eng_eco(
  id TEXT PRIMARY KEY, kind TEXT NOT NULL CHECK(kind IN ('functional','physical','power','test')),
  block TEXT NOT NULL, before_id TEXT NOT NULL, after_id TEXT NOT NULL,
  cause TEXT NOT NULL, change_summary TEXT NOT NULL, residual_risk TEXT NOT NULL,
  change_source TEXT NOT NULL REFERENCES eng_source, owner TEXT,
  CHECK(before_id<>after_id), UNIQUE(id,after_id),
  FOREIGN KEY(before_id,block) REFERENCES eng_build(id,block),
  FOREIGN KEY(after_id,block) REFERENCES eng_build(id,block)
);
-- 'affected' and 'regression' describe links, never an individual acceptance decision.
CREATE TABLE eng_impact(
  eco TEXT REFERENCES eng_eco, requirement TEXT REFERENCES requirement(id),
  relation TEXT NOT NULL CHECK(relation IN ('affected','regression','review')),
  PRIMARY KEY(eco,requirement)
) WITHOUT ROWID;
CREATE TABLE eng_observation(
  build TEXT REFERENCES eng_build, test TEXT NOT NULL, scenario TEXT NOT NULL,
  outcome TEXT NOT NULL CHECK(outcome IN ('pass','fail','incomplete')),
  scope TEXT NOT NULL, source TEXT NOT NULL REFERENCES eng_source,
  experiment TEXT REFERENCES experiment(id), PRIMARY KEY(build,test,scenario,source)
) WITHOUT ROWID;
CREATE TABLE eng_decision(
  eco TEXT NOT NULL, build TEXT NOT NULL, review_scope TEXT NOT NULL,
  outcome TEXT NOT NULL CHECK(outcome IN ('approved','rejected','waived')),
  reviewer TEXT NOT NULL CHECK(length(trim(reviewer))>0), reviewed_utc TEXT NOT NULL,
  rationale TEXT NOT NULL, source TEXT NOT NULL REFERENCES eng_source, expires_utc TEXT,
  PRIMARY KEY(eco,build,review_scope,reviewed_utc),
  FOREIGN KEY(eco,build) REFERENCES eng_eco(id,after_id),
  CHECK(outcome<>'waived' OR expires_utc IS NOT NULL)
);
CREATE TABLE eng_lesson(
  id TEXT PRIMARY KEY, eco TEXT NOT NULL REFERENCES eng_eco, applicability TEXT NOT NULL,
  symptom TEXT NOT NULL, cause TEXT NOT NULL, prevention TEXT NOT NULL,
  guard_test TEXT NOT NULL, evidence TEXT NOT NULL REFERENCES eng_source,
  review_state TEXT NOT NULL CHECK(review_state IN ('draft','reviewed','retired'))
);
CREATE TABLE eng_layout(
  build TEXT PRIMARY KEY REFERENCES eng_build,
  netlist_sha256 TEXT NOT NULL CHECK(length(netlist_sha256)=64),
  spef_sha256 TEXT NOT NULL CHECK(length(spef_sha256)=64)
);
CREATE TABLE eng_corner(
  build TEXT NOT NULL REFERENCES eng_layout, trial TEXT NOT NULL UNIQUE REFERENCES physical_trial(name),
  source TEXT NOT NULL REFERENCES eng_source, PRIMARY KEY(build,trial)
);
CREATE VIEW eng_eco_trace AS
SELECT i.eco,e.kind,e.block,r.ard,r.soc,r.subsystem,i.requirement,r.ip,r.verification,
       i.relation,r.verification_status AS original_status,v.state AS change_review,
       e.before_id,e.after_id,e.residual_risk,
       (SELECT count(*) FROM eng_decision d WHERE d.eco=e.id AND d.build=e.after_id) AS decisions
FROM eng_impact i JOIN eng_eco e ON e.id=i.eco JOIN requirement r ON r.id=i.requirement
LEFT JOIN v8_status v ON v.id=r.id;
-- Compare both corners of the same routed pair. Never count one layout twice.
CREATE VIEW eng_route_delta AS
SELECT e.id AS eco,e.block,b.corner,b.period_ps,a.name AS before_trial,b.name AS after_trial,
       a.setup_ps AS before_setup_ps,b.setup_ps AS after_setup_ps,
       round(b.setup_ps-a.setup_ps,3) AS delta_setup_ps,
       a.hold_ps AS before_hold_ps,b.hold_ps AS after_hold_ps,
       a.electrical AS before_electrical,b.electrical AS after_electrical,
       a.drc AS before_drc,b.drc AS after_drc,a.area_um2 AS before_area_um2,b.area_um2 AS after_area_um2
FROM eng_eco e JOIN eng_corner c1 ON c1.build=e.before_id
JOIN physical_trial a ON a.name=c1.trial JOIN eng_corner c2 ON c2.build=e.after_id
JOIN physical_trial b ON b.name=c2.trial AND (a.block,a.corner,a.period_ps)=(b.block,b.corner,b.period_ps)
WHERE e.kind='physical' AND e.block=b.block;
-- Workload and tool assumptions are part of the context. Missing identity is preserved.
CREATE TABLE eng_power_context(
  id TEXT PRIMARY KEY,build TEXT NOT NULL REFERENCES eng_build,method TEXT NOT NULL,
  technology TEXT NOT NULL,corner TEXT NOT NULL,voltage_v REAL CHECK(voltage_v>0),temp_c REAL,
  frequency_hz INTEGER NOT NULL CHECK(frequency_hz>0),workload TEXT NOT NULL,
  bit_error_rate REAL CHECK(bit_error_rate BETWEEN 0 AND 1),
  words_per_cycle REAL NOT NULL CHECK(words_per_cycle>=0),word_bytes INTEGER CHECK(word_bytes>0),
  activity_method TEXT NOT NULL,activity_source TEXT REFERENCES eng_source,
  clock_tree_included INTEGER NOT NULL CHECK(clock_tree_included IN (0,1)),
  wires_included INTEGER NOT NULL CHECK(wires_included IN (0,1)),
  glitches_included INTEGER NOT NULL CHECK(glitches_included IN (0,1)),
  recipe TEXT NOT NULL REFERENCES eng_source
);
CREATE TABLE eng_power_sample(
  context TEXT REFERENCES eng_power_context, mode TEXT NOT NULL,
  source TEXT NOT NULL REFERENCES eng_source, record_key TEXT NOT NULL,
  internal_w REAL NOT NULL CHECK(internal_w>=0),switching_w REAL NOT NULL CHECK(switching_w>=0),
  leakage_w REAL NOT NULL CHECK(leakage_w>=0), total_w REAL NOT NULL CHECK(total_w>=0),
  cycles INTEGER CHECK(cycles>0), PRIMARY KEY(context,mode,source,record_key),
  UNIQUE(source,record_key)
);
CREATE TABLE eng_power_budget(
  id TEXT PRIMARY KEY,context TEXT NOT NULL REFERENCES eng_power_context,mode TEXT NOT NULL,
  requirement TEXT NOT NULL REFERENCES requirement(id), limit_w REAL NOT NULL CHECK(limit_w>0),
  approved_by TEXT NOT NULL,source TEXT NOT NULL REFERENCES eng_source
);
CREATE VIEW eng_power AS
SELECT b.block,b.stage,b.variant,c.*,s.mode,s.source,s.record_key,s.cycles,
       s.internal_w,s.switching_w,s.leakage_w,s.total_w,
       round(s.total_w*1000,5) AS total_mw,
       round(s.total_w*1e12/nullif(c.frequency_hz*c.words_per_cycle,0),4) AS pj_per_word,
       CASE WHEN b.digest IS NULL OR c.voltage_v IS NULL OR c.temp_c IS NULL
       THEN 'incomplete provenance' ELSE 'review required' END AS provenance,
       (SELECT count(*) FROM eng_power_budget t WHERE t.context=c.id AND t.mode=s.mode) AS applicable_budgets
FROM eng_power_context c JOIN eng_build b ON b.id=c.build JOIN eng_power_sample s ON s.context=c.id;
-- One archived report, same operating point, different HOLD mode. Descriptive only.
CREATE VIEW eng_power_comparison AS
SELECT a.block,a.stage,a.id AS context_id,a.bit_error_rate,a.frequency_hz,
       a.total_mw AS hold0_mw,b.total_mw AS hold1_mw,
       round(100*(b.total_w-a.total_w)/nullif(a.total_w,0),2) AS delta_percent,
       a.pj_per_word AS hold0_pj_per_word,b.pj_per_word AS hold1_pj_per_word,a.provenance,a.source
FROM eng_power a JOIN eng_power b ON a.id=b.id AND a.source=b.source
WHERE a.mode='HOLD0' AND b.mode='HOLD1';
CREATE TABLE eng_original_layout(
  target TEXT PRIMARY KEY REFERENCES pnr(id), cells INTEGER CHECK(cells>=0),
  macros INTEGER CHECK(macros>=0), source TEXT NOT NULL REFERENCES eng_source
);
CREATE TABLE eng_route_size(
  build TEXT PRIMARY KEY REFERENCES eng_layout, routed_instances INTEGER NOT NULL CHECK(routed_instances>0),
  utilization_percent REAL NOT NULL CHECK(utilization_percent BETWEEN 0 AND 100),
  source TEXT NOT NULL REFERENCES eng_source
);
CREATE VIEW eng_lesson_trace AS
SELECT DISTINCT l.id AS lesson,l.review_state,l.applicability,l.symptom,l.cause,l.prevention,
       l.guard_test,l.evidence,t.eco,t.block,t.ard,t.soc,t.subsystem,t.requirement,t.relation
FROM eng_lesson l JOIN eng_eco_trace t ON l.eco=t.eco;
CREATE VIEW eng_route_summary AS
SELECT b.id,b.block,b.variant,s.routed_instances,s.utilization_percent,
       count(DISTINCT p.corner) AS corner_count, min(p.setup_ps) AS worst_setup_ps,
       min(p.hold_ps) AS worst_hold_ps,max(p.drc) AS worst_drc,max(p.electrical) AS worst_electrical,
       max(p.area_um2) AS area_um2,min(p.selected) AS selected
FROM eng_build b JOIN eng_route_size s ON b.id=s.build JOIN eng_corner c ON c.build=b.id
JOIN physical_trial p ON p.name=c.trial GROUP BY b.id;
-- Explicit component boundary. A child estimate is never a proxy for the parent total.
CREATE TABLE eng_component_scope(
  build TEXT REFERENCES eng_build, requirement TEXT REFERENCES requirement(id),
  parent_block TEXT NOT NULL, instance_path TEXT NOT NULL, source TEXT NOT NULL REFERENCES eng_source,
  source_line INTEGER NOT NULL CHECK(source_line>0), boundary TEXT NOT NULL,
  PRIMARY KEY(build,requirement,parent_block,instance_path)
) WITHOUT ROWID;
CREATE VIEW eng_power_by_requirement AS
SELECT r.ard,r.soc,r.subsystem,r.id AS requirement,r.ip,r.verification_status,
       l.parent_block,l.instance_path,l.boundary,p.*
FROM eng_component_scope l JOIN requirement r ON l.requirement=r.id JOIN eng_power p ON p.build=l.build;
CREATE VIEW eng_change_checks AS
SELECT e.id AS eco,o.test,o.scenario,a.outcome AS before_result,o.outcome AS after_result,
       a.source AS before_source,o.source AS after_source,o.scope
FROM eng_eco e JOIN eng_observation o ON o.build=e.after_id
LEFT JOIN eng_observation a ON a.build=e.before_id AND a.scenario=o.scenario AND a.test=o.test
WHERE (SELECT count(*) FROM eng_observation x WHERE x.build=e.before_id AND x.test=o.test
       AND x.scenario=o.scenario)<=1
  AND (SELECT count(*) FROM eng_observation x WHERE x.build=e.after_id AND x.test=o.test
       AND x.scenario=o.scenario)=1;

-- V10 engineering history. RTL source, configured build and run attempts have distinct keys.
CREATE TABLE rtl_version(
 id TEXT PRIMARY KEY, label TEXT NOT NULL UNIQUE, origin TEXT NOT NULL,
 base_commit TEXT CHECK(length(base_commit)=40), scope TEXT NOT NULL,
 files_sha256 TEXT CHECK(length(files_sha256)=64), notes TEXT NOT NULL
);
CREATE TABLE rtl_file(
 version TEXT REFERENCES rtl_version,path TEXT,sha256 TEXT NOT NULL CHECK(length(sha256)=64),
 PRIMARY KEY(version,path)
) WITHOUT ROWID;
CREATE TABLE rtl_build(
 build TEXT PRIMARY KEY REFERENCES eng_build, version TEXT NOT NULL REFERENCES rtl_version,
 build_sha256 TEXT NOT NULL UNIQUE CHECK(length(build_sha256)=64), configuration TEXT NOT NULL,
 status TEXT NOT NULL CHECK(status IN ('different','matches listed inputs','unknown'))
);
CREATE TABLE rtl_requirement(
 version TEXT REFERENCES rtl_version, requirement TEXT REFERENCES requirement(id),
 basis TEXT NOT NULL, PRIMARY KEY(version,requirement)
) WITHOUT ROWID;
CREATE TABLE eng_archive(
 label TEXT PRIMARY KEY,key TEXT NOT NULL UNIQUE, sha256 TEXT NOT NULL UNIQUE CHECK(length(sha256)=64),
 compressed_bytes INTEGER NOT NULL CHECK(compressed_bytes>0),generation TEXT NOT NULL,md5 TEXT NOT NULL
);
CREATE TABLE eng_member(
 archive TEXT REFERENCES eng_archive, path TEXT, bytes INTEGER NOT NULL CHECK(bytes>=0),
 sha256 TEXT NOT NULL CHECK(length(sha256)=64), PRIMARY KEY(archive,path)
) WITHOUT ROWID;
CREATE INDEX member_hash ON eng_member(sha256);
CREATE TABLE eng_storage_link(
 build TEXT REFERENCES eng_build, archive TEXT REFERENCES eng_archive, purpose TEXT NOT NULL,
 PRIMARY KEY(build,archive)
) WITHOUT ROWID;
CREATE TABLE eng_attempt(
 id TEXT PRIMARY KEY,build TEXT NOT NULL REFERENCES eng_build,platform TEXT NOT NULL,started TEXT NOT NULL,
 ended TEXT NOT NULL CHECK(ended>=started),outcome TEXT NOT NULL CHECK(outcome IN ('pass','failed')),
 input_sha256 TEXT NOT NULL CHECK(length(input_sha256)=64),proof_sha256 TEXT,log_path TEXT,
 log_sha256 TEXT,restored TEXT,notes TEXT NOT NULL,
 CHECK(outcome!='pass' OR (log_sha256 IS NOT NULL AND length(log_sha256)=64 AND
        proof_sha256 IS NOT NULL AND length(proof_sha256)=64 AND restored IS NOT NULL))
);
CREATE TABLE eng_coverage_point(
 build TEXT REFERENCES eng_build,metric TEXT,path TEXT,line INTEGER,col INTEGER,name TEXT,
 hits INTEGER NOT NULL CHECK(hits>=0),PRIMARY KEY(build,metric,path,line,col,name)
) WITHOUT ROWID;
CREATE VIEW eng_coverage AS
 SELECT build,metric,sum(hits>0) AS covered,count(*) AS total,
        round(100.0*sum(hits>0)/count(*),2) AS percent
 FROM eng_coverage_point GROUP BY build,metric;
CREATE VIEW eng_storage_summary AS
 SELECT label,compressed_bytes,generation,count(*) AS files,sum(m.bytes) AS original_bytes
 FROM eng_archive a JOIN eng_member m ON m.archive=a.label GROUP BY label;
CREATE TABLE eng_issue(
 id TEXT PRIMARY KEY,eco TEXT NOT NULL REFERENCES eng_eco,description TEXT NOT NULL,
 state TEXT NOT NULL CHECK(state IN ('open','retest','resolved')),owner TEXT
);
CREATE TABLE eng_gate(
 eco TEXT,build TEXT,criterion TEXT,result TEXT NOT NULL CHECK(result IN ('pass','fail','pending')),
 evidence TEXT NOT NULL,PRIMARY KEY(eco,build,criterion),
 FOREIGN KEY(eco,build) REFERENCES eng_eco(id,after_id)
) WITHOUT ROWID;
CREATE VIEW eng_review AS
 SELECT e.id AS eco,e.after_id AS build,e.block,
        (SELECT count(*) FROM eng_gate g WHERE g.eco=e.id AND g.result='pass') AS passed,
        (SELECT count(*) FROM eng_gate g WHERE g.eco=e.id AND g.result='fail') AS failed,
        (SELECT count(*) FROM eng_gate g WHERE g.eco=e.id AND g.result='pending') AS pending,
        CASE WHEN EXISTS (SELECT 1 FROM eng_gate g WHERE g.eco=e.id AND g.result='fail') THEN 'failed checks'
             WHEN NOT EXISTS(SELECT 1 FROM eng_gate g WHERE g.eco=e.id)
               OR EXISTS (SELECT 1 FROM eng_gate g WHERE g.eco=e.id AND g.result='pending')
               OR EXISTS (SELECT 1 FROM eng_issue i WHERE i.eco=e.id AND i.state<>'resolved') THEN 'evidence needed'
             WHEN (SELECT outcome FROM eng_decision d WHERE d.eco=e.id AND d.build=e.after_id
                   AND d.review_scope='release' ORDER BY reviewed_utc DESC LIMIT 1)='approved' THEN 'approved'
             ELSE 'awaiting review' END AS status
 FROM eng_eco e;
CREATE VIEW eng_release_trace AS
 SELECT r.id,r.ard,r.soc,r.subsystem,r.ip,r.verification,r.verification_status,
        (SELECT group_concat(plan,', ') FROM (SELECT plan FROM ma_allocation WHERE requirement=r.id ORDER BY plan)) AS plans,
        (SELECT count(*) FROM rtl_requirement x WHERE x.requirement=r.id) AS versions,
        (SELECT count(DISTINCT path) FROM ma_rtl WHERE requirement=r.id) AS rtl_anchors,
        f.fpga_status,v.state AS retest,
        (SELECT group_concat(eco,', ') FROM (SELECT eco FROM eng_impact WHERE requirement=r.id ORDER BY eco)) AS changes
 FROM requirement r JOIN fpga_status f ON r.id=f.id JOIN v8_status v ON v.id=r.id;
CREATE VIEW eng_history AS
 SELECT v.id AS rtl,v.label,b.build,b.build_sha256,x.block,x.stage,b.status AS inputs_vs_snapshot,
        coalesce(m.routed_instances,g.components) AS routed_instances,g.non_fill_tap AS layout_cells,p.std_cells AS placed_logic,
        coalesce(g.worst_setup_ps,m.worst_setup_ps,min(p.ss_setup_ps,p.ff_setup_ps)) AS worst_setup_ps,
        coalesce(g.worst_hold_ps,m.worst_hold_ps,min(p.ss_hold_ps,p.ff_hold_ps)) AS worst_hold_ps,m.area_um2,m.selected,
        (SELECT count(*) FROM eng_attempt a WHERE a.build=b.build) AS attempts
 FROM rtl_version v JOIN rtl_build b ON b.version=v.id JOIN eng_build x ON x.id=b.build
 LEFT JOIN eng_route_summary m ON m.id=b.build LEFT JOIN eng_gds_status g ON g.build=b.build
 LEFT JOIN eng_parent_history p ON p.build=b.build;

CREATE TABLE eng_trial_archive(
 trial TEXT PRIMARY KEY REFERENCES physical_trial(name),
 archive TEXT NOT NULL,path TEXT NOT NULL,FOREIGN KEY(archive,path) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_build_scope(
 build TEXT REFERENCES eng_build,requirement TEXT REFERENCES requirement(id),PRIMARY KEY(build,requirement)
) WITHOUT ROWID;
CREATE TABLE eng_synthesis(
 version TEXT PRIMARY KEY REFERENCES rtl_version,cells INTEGER NOT NULL CHECK(cells>0),
 area_um2 REAL NOT NULL CHECK(area_um2>0),mapped_sha256 TEXT NOT NULL CHECK(length(mapped_sha256)=64),
 log_sha256 TEXT NOT NULL CHECK(length(log_sha256)=64)
);
CREATE VIEW eng_lookup AS
 SELECT eco AS key,requirement FROM eng_impact
 UNION SELECT lesson,requirement FROM eng_lesson_trace
 UNION SELECT i.id,m.requirement FROM eng_issue i JOIN eng_impact m ON i.eco=m.eco
 UNION SELECT version,requirement FROM rtl_requirement
 UNION SELECT v.label,m.requirement FROM rtl_version v JOIN rtl_requirement m ON v.id=m.version
 UNION SELECT v.base_commit,m.requirement FROM rtl_version v JOIN rtl_requirement m ON v.id=m.version WHERE v.origin='commit'
 UNION SELECT build,requirement FROM eng_build_scope
 UNION SELECT b.block,s.requirement FROM eng_build b JOIN eng_build_scope s ON b.id=s.build
 UNION SELECT a.id,s.requirement FROM eng_attempt a JOIN eng_build_scope s ON a.build=s.build
 UNION SELECT b.build_sha256,s.requirement FROM rtl_build b JOIN eng_build_scope s ON b.build=s.build
 UNION SELECT p.id,p.requirement FROM eng_power_by_requirement p;
CREATE VIEW eng_power_budget_status AS
 SELECT b.id,b.requirement,b.context,b.mode,p.total_w,b.limit_w,b.limit_w-p.total_w AS margin_w,
        CASE WHEN p.total_w IS NULL THEN 'missing'
             WHEN p.provenance='incomplete provenance' THEN 'incomplete provenance'
             WHEN p.total_w>b.limit_w THEN 'over' ELSE 'within' END AS comparison
 FROM eng_power_budget b LEFT JOIN eng_power p ON p.id=b.context AND p.mode=b.mode;

-- One physical stream per implementation. Repeat exports use the original DEF build.
CREATE TABLE eng_gds(
 build TEXT PRIMARY KEY REFERENCES eng_layout, archive TEXT NOT NULL, member TEXT NOT NULL,
 kind TEXT NOT NULL CHECK(kind IN ('new route','existing DEF')),
 top TEXT NOT NULL, width_um REAL NOT NULL CHECK(width_um>0), height_um REAL NOT NULL CHECK(height_um>0),
 components INTEGER NOT NULL, fillers INTEGER NOT NULL, taps INTEGER NOT NULL, pins INTEGER NOT NULL,
 masters INTEGER NOT NULL, matched_labels INTEGER NOT NULL, faults INTEGER NOT NULL,
 deck_rules INTEGER NOT NULL, markers INTEGER NOT NULL, wire_markers INTEGER NOT NULL,
 replay TEXT NOT NULL CHECK(replay IN ('pass','fail','not run')), seeds INTEGER NOT NULL, cycles INTEGER,
 CHECK(components>fillers+taps AND fillers>=0 AND taps>=0 AND pins=matched_labels AND pins>0),
 CHECK(markers>=wire_markers AND wire_markers>=0 AND deck_rules>0 AND faults>=0),
 CHECK((replay='pass' AND seeds>0 AND cycles>0) OR (replay<>'pass' AND seeds=0 AND cycles IS NULL)),
 FOREIGN KEY(archive,member) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_gds_corner(
 build TEXT REFERENCES eng_gds, corner TEXT CHECK(corner IN ('SS','FF')), period_ps INTEGER NOT NULL CHECK(period_ps>0),
 setup_ps REAL NOT NULL, hold_ps REAL NOT NULL, drc INTEGER NOT NULL CHECK(drc>=0),
 electrical INTEGER NOT NULL CHECK(electrical>=0), grid_checked INTEGER CHECK(grid_checked IN (0,1)),
 PRIMARY KEY(build,corner)
) WITHOUT ROWID;
CREATE TABLE eng_liberty(
 path TEXT PRIMARY KEY,sha256 TEXT NOT NULL CHECK(length(sha256)=64),corner TEXT NOT NULL CHECK(corner IN ('SS','FF')),
 nominal_v REAL NOT NULL CHECK(nominal_v>0),nominal_c REAL NOT NULL,operating_conditions TEXT NOT NULL
);
CREATE VIEW eng_corner_conditions AS
 SELECT corner,count(*) AS libraries,count(DISTINCT operating_conditions) AS conditions,
        CASE WHEN count(DISTINCT operating_conditions)>1 OR min(nominal_v)<>max(nominal_v)
               OR min(nominal_c)<>max(nominal_c) THEN 'mixed PVT' ELSE 'uniform headers' END AS qualification
 FROM eng_liberty GROUP BY corner;
-- Preserve the first observation while using the aligned corners for current comparisons.
CREATE TABLE eng_retime(
 build TEXT,corner TEXT,period_ps INTEGER NOT NULL,setup_ps REAL NOT NULL,hold_ps REAL NOT NULL,
 setup_tns_ps REAL NOT NULL,hold_tns_ps REAL NOT NULL,electrical INTEGER NOT NULL CHECK(electrical>=0),
 archive TEXT NOT NULL,report TEXT NOT NULL,PRIMARY KEY(build,corner),
 FOREIGN KEY(build,corner) REFERENCES eng_gds_corner(build,corner),
 FOREIGN KEY(archive,report) REFERENCES eng_member(archive,path)
) WITHOUT ROWID;
CREATE TABLE eng_aligned_liberty(
 path TEXT PRIMARY KEY,sha256 TEXT NOT NULL CHECK(length(sha256)=64),corner TEXT NOT NULL,
 nominal_v REAL NOT NULL,nominal_c REAL NOT NULL,operating_conditions TEXT NOT NULL,
 CHECK((corner='SS' AND nominal_v=0.63 AND nominal_c=100) OR (corner='FF' AND nominal_v=0.77 AND nominal_c=0))
);
CREATE VIEW eng_latest_corner AS
 SELECT c.build,c.corner,c.period_ps,coalesce(r.setup_ps,c.setup_ps) AS setup_ps,
        coalesce(r.hold_ps,c.hold_ps) AS hold_ps,coalesce(r.electrical,c.electrical) AS electrical,
        c.drc,c.grid_checked,coalesce(r.archive,c.build) AS evidence,
        c.setup_ps AS first_setup_ps,c.hold_ps AS first_hold_ps,c.electrical AS first_electrical,
        CASE WHEN r.build IS NULL THEN 'new route' ELSE 'extracted replay' END AS source
 FROM eng_gds_corner c LEFT JOIN eng_retime r USING(build,corner);
CREATE TABLE eng_candidate(
 build TEXT PRIMARY KEY REFERENCES eng_gds,prior TEXT NOT NULL REFERENCES eng_gds,
 check_status TEXT NOT NULL,scope TEXT NOT NULL,detail TEXT NOT NULL,review TEXT NOT NULL
);
CREATE VIEW eng_gds_status AS
 SELECT g.*,b.version,m.sha256 AS gds_sha256,m.bytes AS gds_bytes,e.digest AS def_sha256,
   g.components-g.fillers-g.taps AS non_fill_tap,c.period_ps,c.ss_setup_ps,c.ss_hold_ps,c.ff_setup_ps,c.ff_hold_ps,
   c.worst_setup_ps,c.worst_hold_ps,c.router_drc,c.max_electrical,
   CASE WHEN c.corners=2 AND c.worst_setup_ps>=0 AND c.worst_hold_ps>=0 THEN 'met' ELSE 'open' END AS timing,
   CASE WHEN g.faults=0 THEN 'pass' ELSE 'review' END AS connectivity,
   CASE WHEN g.markers>0 THEN 'review' ELSE 'clear' END AS geometry,
   '0.63 V / 100 C' AS ss_library,'0.77 V / 0 C' AS ff_library,
   coalesce(t.check_status,'see original evidence') AS rtl_check,coalesce(t.review,'screen only') AS review,
   'not assessed' AS signoff
 FROM eng_gds g JOIN rtl_build b USING(build) JOIN eng_build e ON e.id=g.build
 LEFT JOIN eng_candidate t ON t.build=g.build
 JOIN eng_member m ON m.archive=g.archive AND m.path=g.member
 JOIN (SELECT build,count(*) AS corners,min(period_ps) AS period_ps,
   max(CASE WHEN corner='SS' THEN setup_ps END) AS ss_setup_ps,
   max(CASE WHEN corner='FF' THEN setup_ps END) AS ff_setup_ps,
   max(CASE WHEN corner='SS' THEN hold_ps END) AS ss_hold_ps,
   max(CASE WHEN corner='FF' THEN hold_ps END) AS ff_hold_ps,
   min(setup_ps) AS worst_setup_ps,min(hold_ps) AS worst_hold_ps,
   max(drc) AS router_drc,max(electrical) AS max_electrical
   FROM eng_latest_corner GROUP BY build) c USING(build);
CREATE VIEW eng_gds_trace AS
 SELECT r.requirement,g.* FROM eng_gds_status g JOIN eng_build_scope r USING(build);


-- Sensitivity measurements use the same extracted layout and cannot change the target period.
CREATE TABLE eng_gds_sweep(
 build TEXT, corner TEXT, period_ps INTEGER CHECK(period_ps>0), setup_ps REAL NOT NULL, hold_ps REAL NOT NULL,
 electrical INTEGER NOT NULL CHECK(electrical>=0), archive TEXT NOT NULL, report TEXT NOT NULL,
 FOREIGN KEY(build,corner) REFERENCES eng_gds_corner(build,corner),
 FOREIGN KEY(archive,report) REFERENCES eng_member(archive,path),
 PRIMARY KEY(build,corner,period_ps)
) WITHOUT ROWID;

-- A comparison needs the same RTL, mapped logic and period.
CREATE VIEW eng_gds_delta AS
 SELECT n.build,b.build AS baseline,n.top,n.version,n.period_ps,
        b.non_fill_tap AS before_cells,n.non_fill_tap AS after_cells,
        b.wire_markers AS before_wires,n.wire_markers AS after_wires,
        b.max_electrical AS before_electrical,n.max_electrical AS after_electrical,
        b.worst_setup_ps AS before_setup_ps,n.worst_setup_ps AS after_setup_ps,
        b.worst_hold_ps AS before_hold_ps,n.worst_hold_ps AS after_hold_ps
 FROM eng_gds_status n JOIN rtl_build r USING(build)
 JOIN eng_gds_status b ON b.build=json_extract(r.configuration,'$.baseline')
 JOIN rtl_build s ON s.build=b.build
 WHERE n.top=b.top AND n.version=b.version AND n.period_ps=b.period_ps
 AND json_extract(r.configuration,'$.mapped_sha256')=json_extract(s.configuration,'$.mapped_sha256');

CREATE TABLE eng_grid_history(
 build TEXT,corner TEXT,archive TEXT NOT NULL REFERENCES eng_archive,rail_v REAL NOT NULL,
 activity TEXT NOT NULL CHECK(activity IN ('VCD','vectorless')),seeds INTEGER NOT NULL,
 annotated INTEGER,unannotated INTEGER,warning TEXT,
 internal_mw REAL NOT NULL,switching_mw REAL NOT NULL,leakage_mw REAL NOT NULL,total_mw REAL NOT NULL,
 vdd_drop_mv REAL NOT NULL,vss_drop_mv REAL NOT NULL,vdd_peak_ua REAL NOT NULL,vss_peak_ua REAL NOT NULL,
 power_report TEXT NOT NULL,ir_report TEXT NOT NULL,
 CHECK(abs(total_mw-internal_mw-switching_mw-leakage_mw)<0.0001),
 CHECK(min(rail_v,total_mw)>0 AND min(vdd_drop_mv,vss_drop_mv,vdd_peak_ua,vss_peak_ua)>=0),
 CHECK((activity='VCD' AND seeds>0 AND annotated IS NOT NULL AND annotated>0 AND unannotated>=0)
    OR (activity='vectorless' AND seeds=0 AND annotated IS NULL AND unannotated IS NULL)),
 PRIMARY KEY(build,corner,archive),FOREIGN KEY(build,corner) REFERENCES eng_gds_corner(build,corner),
 FOREIGN KEY(archive,power_report) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,ir_report) REFERENCES eng_member(archive,path)
) WITHOUT ROWID;

CREATE VIEW eng_grid AS SELECT * FROM eng_grid_history WHERE archive LIKE 'gds-pvt-grid-%';

CREATE VIEW eng_candidate_delta AS
 SELECT t.*,n.top,n.period_ps,n.version,b.version AS previous_version,
 b.non_fill_tap AS old_cells,n.non_fill_tap AS cells,b.wire_markers AS old_wires,n.wire_markers,
 b.worst_setup_ps AS old_setup_ps,n.worst_setup_ps,b.worst_hold_ps AS old_hold_ps,n.worst_hold_ps,
 b.max_electrical AS old_electrical,n.max_electrical,n.replay,n.cycles
 FROM eng_candidate t JOIN eng_gds_status n USING(build) JOIN eng_gds_status b ON b.build=t.prior
 WHERE n.width_um=b.width_um AND n.height_um=b.height_um;

-- This separate hierarchy uses older, footprint-compatible macros only.
CREATE TABLE eng_die(
 top TEXT PRIMARY KEY,archive TEXT NOT NULL,member TEXT NOT NULL,sha256 TEXT NOT NULL,
 channels INTEGER NOT NULL CHECK(channels>0),hierarchy_cells INTEGER NOT NULL,status TEXT NOT NULL,
 missing TEXT NOT NULL,FOREIGN KEY(archive,member) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_die_macro(
 top TEXT REFERENCES eng_die,cell TEXT,archive TEXT NOT NULL,member TEXT NOT NULL,
 per_channel INTEGER NOT NULL CHECK(per_channel>0),placements INTEGER NOT NULL,
 replaced INTEGER NOT NULL CHECK(replaced IN (0,1)),xor_dbu2 TEXT NOT NULL,outline_um TEXT NOT NULL,
 FOREIGN KEY(archive,member) REFERENCES eng_member(archive,path),PRIMARY KEY(top,cell)
) WITHOUT ROWID;

-- Keep the P0 engineering screen separate from requirement approval.
CREATE TABLE eng_p0_run(
 build TEXT PRIMARY KEY REFERENCES eng_gds, recipe TEXT NOT NULL, prior TEXT NOT NULL REFERENCES eng_gds,
 mode TEXT NOT NULL CHECK(mode IN ('RTL','physical')), board_job TEXT REFERENCES eng_attempt,
 rtl_evidence TEXT NOT NULL, elapsed_s REAL NOT NULL CHECK(elapsed_s>0)
);
CREATE TABLE eng_p0_power(
 build TEXT REFERENCES eng_p0_run,corner TEXT,internal_mw REAL NOT NULL,switching_mw REAL NOT NULL,
 leakage_mw REAL NOT NULL,total_mw REAL NOT NULL,report TEXT NOT NULL,
 PRIMARY KEY(build,corner),FOREIGN KEY(build,corner) REFERENCES eng_gds_corner(build,corner),
 FOREIGN KEY(build,report) REFERENCES eng_member(archive,path)
) WITHOUT ROWID;
CREATE VIEW eng_p0 AS
 SELECT p.*,json_extract(b.configuration,'$.campaign') AS campaign,s.top,s.version,s.period_ps,s.non_fill_tap,s.worst_setup_ps,s.worst_hold_ps,
 s.router_drc,s.max_electrical,s.wire_markers,s.markers,s.connectivity,s.timing,s.replay,s.cycles,
 s.gds_sha256,s.signoff,v.ss_mw,v.ff_mw,a.first_screen_ps
 FROM eng_p0_run p JOIN eng_gds_status s USING(build) JOIN rtl_build b USING(build)
 JOIN (SELECT build,max(CASE WHEN corner='SS' THEN total_mw END) ss_mw,
       max(CASE WHEN corner='FF' THEN total_mw END) ff_mw FROM eng_p0_power GROUP BY build) v USING(build)
 LEFT JOIN (SELECT build,min(period_ps) first_screen_ps FROM
       (SELECT build,period_ps FROM eng_gds_sweep WHERE archive IN ('gds-p0-sta','gds-eco5-sta','gds-eco7-sta') GROUP BY build,period_ps
        HAVING count(*)=2 AND min(setup_ps)>=0 AND min(hold_ps)>=0 AND max(electrical)=0) GROUP BY build) a USING(build);

CREATE TABLE eng_die_assembly(
 top TEXT PRIMARY KEY REFERENCES eng_die,archive TEXT NOT NULL,member TEXT NOT NULL,sha256 TEXT NOT NULL,
 channels INTEGER NOT NULL,hierarchy_cells INTEGER NOT NULL,channel_placements INTEGER NOT NULL,
 pin_chain INTEGER NOT NULL,ram_abstracts INTEGER NOT NULL,unresolved INTEGER NOT NULL,
 reader TEXT NOT NULL,status TEXT NOT NULL,missing TEXT NOT NULL,
 FOREIGN KEY(archive,member) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_die_component(
 top TEXT REFERENCES eng_die_assembly,cell TEXT,placements INTEGER NOT NULL,signals INTEGER NOT NULL,
 pins_on_metal INTEGER NOT NULL,windows INTEGER NOT NULL,errors INTEGER NOT NULL,
 archive TEXT NOT NULL,member TEXT NOT NULL,PRIMARY KEY(top,cell),
 FOREIGN KEY(archive,member) REFERENCES eng_member(archive,path)
) WITHOUT ROWID;
CREATE TABLE eng_die_ram(
 top TEXT REFERENCES eng_die_assembly,cell TEXT,width_um REAL NOT NULL,height_um REAL NOT NULL,
 pins INTEGER NOT NULL,rectangles INTEGER NOT NULL,archive TEXT NOT NULL,member TEXT NOT NULL,
 PRIMARY KEY(top,cell),FOREIGN KEY(archive,member) REFERENCES eng_member(archive,path)
) WITHOUT ROWID;


CREATE TABLE eng_p0_path(
 build TEXT REFERENCES eng_p0_run,corner TEXT,mode TEXT CHECK(mode IN ('setup','hold')),
 startpoint TEXT NOT NULL,endpoint TEXT NOT NULL,path_group TEXT NOT NULL,
 slack_ps REAL NOT NULL,tns_ps REAL NOT NULL CHECK(tns_ps<=0),report TEXT NOT NULL,
 PRIMARY KEY(build,corner,mode),FOREIGN KEY(build,corner) REFERENCES eng_gds_corner(build,corner),
 FOREIGN KEY(build,report) REFERENCES eng_member(archive,path)
) WITHOUT ROWID;

-- A physical hierarchy has its own completion criteria. Child timing is tracked per build.
CREATE TABLE eng_channel_layout(
 top TEXT PRIMARY KEY REFERENCES eng_die_assembly,channel TEXT NOT NULL,archive TEXT NOT NULL,
 member TEXT NOT NULL,sha256 TEXT NOT NULL,source_sha256 TEXT NOT NULL,channels INTEGER NOT NULL,
 std_per_channel INTEGER NOT NULL,physical_pin_count INTEGER NOT NULL,planned_pin_count INTEGER NOT NULL,
 signal_ports INTEGER NOT NULL,rails INTEGER NOT NULL,signal_nets INTEGER NOT NULL,
 drawn INTEGER NOT NULL,undrawn INTEGER NOT NULL,planned_endpoint INTEGER NOT NULL,
 routed INTEGER NOT NULL CHECK(routed IN (0,1)),signoff INTEGER NOT NULL CHECK(signoff IN (0,1)),
 CHECK(drawn+undrawn=signal_nets AND planned_endpoint<=drawn AND (routed=0 OR undrawn=0)),
 CHECK(signoff=0 OR (routed AND planned_pin_count=0)),
 FOREIGN KEY(archive,member) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_channel_grt(
 trial TEXT PRIMARY KEY,top TEXT NOT NULL REFERENCES eng_channel_layout,
 power_grid INTEGER NOT NULL,highest_layer INTEGER NOT NULL,iterations INTEGER NOT NULL,
 aligned INTEGER NOT NULL,guide_nets INTEGER NOT NULL,length_um INTEGER NOT NULL,
 overflow INTEGER NOT NULL,estimated_setup_ps REAL NOT NULL,estimated_hold_ps REAL NOT NULL,
 electrical INTEGER NOT NULL,archive TEXT NOT NULL,report TEXT NOT NULL,
 FOREIGN KEY(archive,report) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_channel_pin_eco(
 variant TEXT PRIMARY KEY,top TEXT NOT NULL REFERENCES eng_channel_layout,
 moved INTEGER NOT NULL,drawn INTEGER NOT NULL,added INTEGER NOT NULL,retired INTEGER NOT NULL,
 undrawn INTEGER NOT NULL,planned_endpoint INTEGER NOT NULL,wire_length_um REAL NOT NULL,
 archive TEXT NOT NULL,def_path TEXT NOT NULL,def_sha256 TEXT NOT NULL,
 gds_archive TEXT,gds_member TEXT,gds_sha256 TEXT,
 CHECK(0<=planned_endpoint AND planned_endpoint<=drawn AND undrawn>=0),
 CHECK((gds_archive IS NULL)=(gds_member IS NULL) AND (gds_member IS NULL)=(gds_sha256 IS NULL)),
 FOREIGN KEY(archive,def_path) REFERENCES eng_member(archive,path),
 FOREIGN KEY(gds_archive,gds_member) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_channel_overflow(
 trial TEXT NOT NULL REFERENCES eng_channel_grt,layer TEXT NOT NULL,
 overflow INTEGER NOT NULL CHECK(overflow>=0),PRIMARY KEY(trial,layer)
);
CREATE VIEW eng_channel_scope AS
 SELECT DISTINCT requirement,c.top,c.channel,c.archive,c.sha256
 FROM eng_build_scope b JOIN eng_p0 p USING(build) CROSS JOIN eng_channel_layout c
 WHERE p.campaign='ECO5'
 UNION
 SELECT t.id,c.top,c.channel,c.archive,c.sha256
 FROM trace t JOIN eng_channel_layout c ON t.block=c.channel;

-- Keep the slow-corner I/O alignment screen separate from the raw router reports.
CREATE TABLE eng_channel_ss(
 trial TEXT PRIMARY KEY REFERENCES eng_channel_grt,
 edge_ps REAL NOT NULL,inner_ps REAL NOT NULL,io_ps REAL NOT NULL,
 setup_ps REAL NOT NULL,setup_from TEXT NOT NULL,setup_to TEXT NOT NULL,
 hold_ps REAL NOT NULL,hold_from TEXT NOT NULL,hold_to TEXT NOT NULL,
 archive TEXT NOT NULL,report TEXT NOT NULL,
 CHECK(abs(edge_ps+inner_ps-io_ps)<0.001),
 FOREIGN KEY(archive,report) REFERENCES eng_member(archive,path)
);

CREATE TABLE eng_channel_iteration(
 trial TEXT PRIMARY KEY REFERENCES eng_channel_grt,
 started INTEGER NOT NULL CHECK(started>0),batches TEXT NOT NULL,
 ndr_changes INTEGER NOT NULL CHECK(ndr_changes>=0),changed_nets TEXT NOT NULL
);

CREATE TABLE eng_channel_contacts(
 top TEXT NOT NULL REFERENCES eng_channel_layout,first_pin TEXT NOT NULL,second_pin TEXT NOT NULL,
 net_count INTEGER NOT NULL CHECK(net_count>0),PRIMARY KEY(top,first_pin,second_pin),
 CHECK(first_pin IN ('layout','plan','port') AND second_pin IN ('layout','plan','port'))
);

CREATE TABLE eng_channel_stop(
 trial TEXT PRIMARY KEY,top TEXT NOT NULL REFERENCES eng_channel_layout,
 started INTEGER NOT NULL,batches INTEGER NOT NULL,changed_nets TEXT NOT NULL,
 exit_code INTEGER NOT NULL CHECK(exit_code<>0),reason TEXT NOT NULL,archive TEXT NOT NULL,
 report TEXT NOT NULL,FOREIGN KEY(archive,report) REFERENCES eng_member(archive,path)
);

-- A placed parent can expose real pin geometry while its internal nets are still open.
CREATE TABLE eng_integration(
 revision TEXT PRIMARY KEY, top TEXT NOT NULL REFERENCES eng_channel_layout,
 archive TEXT NOT NULL, member TEXT NOT NULL, sha256 TEXT NOT NULL UNIQUE,
 base_sha256 TEXT NOT NULL, channels INTEGER NOT NULL, hierarchy_cells INTEGER NOT NULL,
 directory TEXT NOT NULL REFERENCES eng_gds, directory_positions INTEGER NOT NULL,
 directory_pins INTEGER NOT NULL, directory_stripes INTEGER NOT NULL,
 upper_nets INTEGER NOT NULL, drawn INTEGER NOT NULL, undrawn INTEGER NOT NULL,
 routed_endpoints INTEGER NOT NULL, placed_endpoints INTEGER NOT NULL,
 ram_abstracts INTEGER NOT NULL, unresolved INTEGER NOT NULL,
 routed INTEGER NOT NULL, signoff INTEGER NOT NULL,
 CHECK(drawn+undrawn=upper_nets AND routed_endpoints+placed_endpoints=drawn),
 CHECK(routed IN (0,1) AND signoff IN (0,1) AND (routed=0 OR undrawn=0)),
 CHECK(signoff=0 OR (routed AND ram_abstracts=0 AND unresolved=0)),
 FOREIGN KEY(archive,member) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_parent_stage(
 revision TEXT REFERENCES eng_integration, block TEXT, netlist_sha256 TEXT NOT NULL,
 period_ps INTEGER NOT NULL, mapped_cells INTEGER NOT NULL, std_cells INTEGER NOT NULL,
 signal_pins INTEGER NOT NULL, sram_instances INTEGER NOT NULL, other_macros INTEGER NOT NULL,
 stage TEXT NOT NULL, timing_basis TEXT NOT NULL, layout_stage TEXT NOT NULL,
 archive TEXT NOT NULL, source_def TEXT NOT NULL, layout_archive TEXT NOT NULL, layout TEXT NOT NULL,
 guide_archive TEXT NOT NULL, guide_log TEXT NOT NULL, guide_nets INTEGER NOT NULL, overflow INTEGER NOT NULL,
 router_drc INTEGER, deck_markers INTEGER, wire_markers INTEGER,
 PRIMARY KEY(revision,block), CHECK(overflow>=0),
 CHECK((timing_basis='extracted' AND layout_stage='routed' AND overflow=0 AND router_drc IS NOT NULL)
    OR (timing_basis='estimated' AND layout_stage='cts' AND router_drc IS NULL AND deck_markers IS NULL)),
 FOREIGN KEY(archive,source_def) REFERENCES eng_member(archive,path),
 FOREIGN KEY(layout_archive,layout) REFERENCES eng_member(archive,path),
 FOREIGN KEY(guide_archive,guide_log) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_parent_trial(
 revision TEXT REFERENCES eng_integration, trial TEXT, archive TEXT NOT NULL, log TEXT NOT NULL,
 guide_nets INTEGER NOT NULL, wire_um INTEGER NOT NULL, overflow INTEGER NOT NULL CHECK(overflow>=0),
 PRIMARY KEY(revision,trial), FOREIGN KEY(archive,log) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_parent_corner(
 revision TEXT, block TEXT, corner TEXT CHECK(corner IN ('SS','FF')),
 setup_ps REAL NOT NULL, hold_ps REAL NOT NULL, electrical INTEGER NOT NULL, power_mw REAL,
 setup_start TEXT NOT NULL, setup_end TEXT NOT NULL, hold_start TEXT NOT NULL, hold_end TEXT NOT NULL,
 archive TEXT NOT NULL, log TEXT NOT NULL, sdc TEXT NOT NULL, setup_report TEXT NOT NULL, hold_report TEXT NOT NULL,
 PRIMARY KEY(revision,block,corner),
 FOREIGN KEY(revision,block) REFERENCES eng_parent_stage(revision,block),
 FOREIGN KEY(archive,log) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,sdc) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,setup_report) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,hold_report) REFERENCES eng_member(archive,path)
);
CREATE VIEW eng_parent_status AS
 SELECT p.*, l.sha256 AS layout_sha256, d.sha256 AS def_sha256,
        min(c.setup_ps) AS setup_ps,min(c.hold_ps) AS hold_ps,max(c.electrical) AS electrical,
        max(CASE WHEN c.corner='SS' THEN c.power_mw END) AS ss_mw,
        max(CASE WHEN c.corner='FF' THEN c.power_mw END) AS ff_mw,
        CASE WHEN p.overflow>0 THEN 'congested'
             WHEN min(c.setup_ps)<0 OR min(c.hold_ps)<0 OR max(c.electrical)>0 THEN 'timing open'
             ELSE 'review physical checks' END AS status
 FROM eng_parent_stage p JOIN eng_parent_corner c USING(revision,block)
 JOIN eng_member l ON l.archive=p.layout_archive AND l.path=p.layout
 JOIN eng_member d ON d.archive=p.archive AND d.path=p.source_def
 GROUP BY p.revision,p.block HAVING count(*)=2;
CREATE VIEW eng_integration_scope AS
 SELECT DISTINCT s.requirement,i.revision,i.top,i.directory,i.sha256,i.routed,i.signoff
 FROM eng_channel_scope s JOIN eng_integration i USING(top);

-- Every physical attempt keeps its own evidence even if the RTL and recipe repeat.
CREATE TABLE eng_parent_reference(
 version TEXT PRIMARY KEY REFERENCES rtl_version,
 snapshot TEXT NOT NULL REFERENCES rtl_version
);
CREATE VIEW eng_parent_file_review AS
 SELECT r.version,r.snapshot,v.base_commit,f.path,f.sha256,b.sha256 AS snapshot_sha256,
        CASE WHEN b.sha256 IS NULL THEN 'outside snapshot'
             WHEN b.sha256=f.sha256 THEN 'same' ELSE 'changed' END AS comparison
 FROM eng_parent_reference r JOIN rtl_file f USING(version)
 JOIN rtl_version v ON r.snapshot=v.id
 LEFT JOIN rtl_file b ON b.version=r.snapshot AND b.path=f.path;
CREATE VIEW eng_parent_review AS
 SELECT version,snapshot,base_commit,count(*) AS verified_inputs,count(snapshot_sha256) AS compared_inputs,
        sum(comparison='changed') AS changed_inputs,sum(comparison='outside snapshot') AS outside_snapshot
 FROM eng_parent_file_review GROUP BY version,snapshot,base_commit;
CREATE TABLE eng_parent_model(
 version TEXT PRIMARY KEY REFERENCES rtl_version, block TEXT NOT NULL, generation TEXT NOT NULL,
 previous TEXT REFERENCES eng_parent_model, archive TEXT NOT NULL, manifest TEXT NOT NULL,
 synth_script TEXT NOT NULL, synth_log TEXT NOT NULL, netlist TEXT NOT NULL, mapped_cells INTEGER NOT NULL,
 macros INTEGER NOT NULL, pins INTEGER NOT NULL, period_ps INTEGER NOT NULL, UNIQUE(block,generation),
 FOREIGN KEY(archive,manifest) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,synth_script) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,synth_log) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,netlist) REFERENCES eng_member(archive,path)
);
CREATE VIEW eng_parent_change AS
 SELECT m.version,m.previous,m.block,f.path,b.sha256 AS before_sha256,f.sha256
 FROM eng_parent_model m JOIN rtl_file f ON f.version=m.version
 LEFT JOIN rtl_file b ON b.version=m.previous AND f.path=b.path
 WHERE m.previous IS NOT NULL AND b.sha256 IS NOT f.sha256;
CREATE TABLE eng_parent_run(
 build TEXT PRIMARY KEY REFERENCES rtl_build, batch TEXT NOT NULL, arm TEXT NOT NULL,
 recipe TEXT NOT NULL CHECK(length(recipe)=64), replay_of TEXT REFERENCES eng_parent_run,
 parent TEXT REFERENCES eng_parent_run, restart_stage TEXT, restart_sha256 TEXT,
 density TEXT NOT NULL, buffering TEXT NOT NULL, cluster INTEGER NOT NULL, iterations INTEGER NOT NULL,
 tool TEXT NOT NULL, std_cells INTEGER NOT NULL, control TEXT, loads INTEGER,
 nets INTEGER NOT NULL, wire_um INTEGER NOT NULL, overflow INTEGER NOT NULL CHECK(overflow>=0),
 archive TEXT NOT NULL, run_log TEXT NOT NULL, guide_odb TEXT, guide_def TEXT,
 CHECK((parent IS NULL AND restart_sha256 IS NULL AND restart_stage IS NULL)
    OR (parent IS NOT NULL AND length(restart_sha256)=64 AND restart_stage IN ('placed','branched','cts'))),
 FOREIGN KEY(archive,run_log) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,guide_odb) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,guide_def) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_parent_step(
 build TEXT REFERENCES eng_parent_run, stage TEXT, epoch INTEGER NOT NULL, instances INTEGER NOT NULL,
 archive TEXT NOT NULL, odb TEXT, layout_def TEXT, PRIMARY KEY(build,stage),
 FOREIGN KEY(archive,odb) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,layout_def) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_parent_estimate(
 build TEXT REFERENCES eng_parent_run, corner TEXT CHECK(corner IN ('SS','FF')),
 setup_ps REAL NOT NULL, hold_ps REAL NOT NULL, electrical INTEGER NOT NULL,
 power_mw REAL NOT NULL, io_latency_ps REAL NOT NULL, constraints_sha256 TEXT NOT NULL,
 archive TEXT NOT NULL, log TEXT NOT NULL, sdc TEXT NOT NULL, setup TEXT NOT NULL,
 hold TEXT NOT NULL, checks TEXT NOT NULL, power TEXT NOT NULL, PRIMARY KEY(build,corner),
 FOREIGN KEY(archive,log) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,sdc) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,setup) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,hold) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,checks) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,power) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_parent_check(
 version TEXT REFERENCES eng_parent_model, test TEXT, scope TEXT NOT NULL,
 passed INTEGER NOT NULL, unit TEXT NOT NULL, board_job TEXT REFERENCES eng_attempt,
 archive TEXT NOT NULL, proof TEXT NOT NULL, PRIMARY KEY(version,test),
 FOREIGN KEY(archive,proof) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_parent_connectivity(
 build TEXT PRIMARY KEY REFERENCES eng_parent_run, buffers INTEGER NOT NULL, signals INTEGER NOT NULL,
 terminals INTEGER NOT NULL, endpoints_sha256 TEXT NOT NULL, CHECK(length(endpoints_sha256)=64)
);
CREATE TABLE eng_candidate_layout(
 revision TEXT PRIMARY KEY, predecessor TEXT NOT NULL REFERENCES eng_integration, archive TEXT NOT NULL,
 member TEXT NOT NULL, channels INTEGER NOT NULL, signal_pins INTEGER NOT NULL,
 open_per_channel INTEGER NOT NULL, fully_routed INTEGER NOT NULL CHECK(fully_routed=0),
 signoff INTEGER NOT NULL CHECK(signoff=0),FOREIGN KEY(archive,member) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_candidate_parent(
 revision TEXT REFERENCES eng_candidate_layout,version TEXT REFERENCES eng_parent_model,
 build TEXT REFERENCES eng_parent_run,stage TEXT NOT NULL,def_sha256 TEXT NOT NULL,PRIMARY KEY(revision,version)
);
CREATE VIEW eng_parent_history AS
 SELECT r.*,b.version,b.build_sha256,m.block,m.generation,m.mapped_cells,m.period_ps,n.sha256 AS netlist_sha256,
        t.base_commit,t.verified_inputs,t.compared_inputs,t.changed_inputs,t.outside_snapshot,
        v.label,v.files_sha256,ss.setup_ps AS ss_setup_ps,ss.hold_ps AS ss_hold_ps,ss.power_mw AS ss_mw,
        ff.setup_ps AS ff_setup_ps,ff.hold_ps AS ff_hold_ps,ff.power_mw AS ff_mw,
        'global route' AS stage,'estimated' AS timing_basis,NULL AS detailed_drc,
        CASE WHEN r.overflow>0 THEN 'congested' WHEN min(ss.setup_ps,ff.setup_ps,ss.hold_ps,ff.hold_ps)<0
             THEN 'timing open' ELSE 'detail pending' END AS status
 FROM eng_parent_run r JOIN rtl_build b USING(build) JOIN rtl_version v ON v.id=b.version
 JOIN eng_parent_review t ON t.version=b.version
 JOIN eng_parent_model m ON m.version=b.version JOIN eng_member n ON n.archive=m.archive AND n.path=m.netlist
 JOIN eng_parent_estimate ss ON ss.build=r.build AND ss.corner='SS'
 JOIN eng_parent_estimate ff ON ff.build=r.build AND ff.corner='FF';
CREATE VIEW eng_parent_comparison AS
 SELECT a.block,a.recipe,a.build AS baseline,b.build AS candidate,
        b.mapped_cells-a.mapped_cells AS mapped_delta,b.std_cells-a.std_cells AS placed_delta,
        b.overflow-a.overflow AS overflow_delta,b.ss_setup_ps-a.ss_setup_ps AS ss_setup_delta_ps,
        b.ss_hold_ps-a.ss_hold_ps AS ss_hold_delta_ps,b.ff_setup_ps-a.ff_setup_ps AS ff_setup_delta_ps,
        b.ff_hold_ps-a.ff_hold_ps AS ff_hold_delta_ps
 FROM eng_parent_history a JOIN eng_parent_history b USING(block,batch,recipe)
 JOIN eng_parent_model m ON b.version=m.version AND a.version=m.previous WHERE a.batch IN ('rerun','eco9','eco10','eco11','eco12');
-- Keep failed and superseded checks even after a testbench correction.
CREATE TABLE eng_parent_regression(
 attempt TEXT PRIMARY KEY, version TEXT NOT NULL REFERENCES eng_parent_model,
 command TEXT NOT NULL, checker_sha256 TEXT NOT NULL CHECK(length(checker_sha256)=64),
 passed INTEGER NOT NULL CHECK(passed>=0), failed INTEGER NOT NULL CHECK(failed>=0),
 supersedes TEXT REFERENCES eng_parent_regression, archive TEXT NOT NULL, log TEXT NOT NULL,
 results TEXT NOT NULL, trace TEXT NOT NULL, nand_trace TEXT NOT NULL,
 FOREIGN KEY(archive,log) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,results) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,trace) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,nand_trace) REFERENCES eng_member(archive,path)
);
CREATE VIEW eng_parent_test_history AS
 SELECT a.*,v.label,d.sha256 AS trace_sha256,n.sha256 AS nand_sha256,
        CASE WHEN a.failed>0 THEN 'failed' ELSE 'passed' END AS status,
        NOT EXISTS(SELECT 1 FROM eng_parent_regression b WHERE b.supersedes=a.attempt) AS current
 FROM eng_parent_regression a JOIN rtl_version v ON v.id=a.version
 JOIN eng_member d ON d.archive=a.archive AND d.path=a.trace
 JOIN eng_member n ON n.archive=a.archive AND n.path=a.nand_trace;

CREATE TABLE eng_parent_timing_path(
 build TEXT, corner TEXT, startpoint TEXT NOT NULL, endpoint TEXT NOT NULL,
 setup_tns_ps REAL NOT NULL, hold_tns_ps REAL NOT NULL, recovery_ps REAL,
 archive TEXT NOT NULL, path_report TEXT NOT NULL, hold_report TEXT NOT NULL,
 PRIMARY KEY(build,corner), FOREIGN KEY(build,corner) REFERENCES eng_parent_estimate,
 FOREIGN KEY(archive,path_report) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,hold_report) REFERENCES eng_member(archive,path)
);

-- Compare an actual rerun with the matching synthesized input or with its parent checkpoint.
CREATE VIEW eng_parent_lineage AS
 SELECT r.build,r.label,r.block,r.version,r.netlist_sha256,r.recipe,r.batch,r.arm,
        r.parent AS resumed_from,r.restart_stage,r.restart_sha256,r.replay_of,
        c.baseline AS matched_rtl_baseline,
        CASE WHEN r.parent IS NOT NULL THEN 'physical restart'
             WHEN r.replay_of IS NOT NULL THEN 'replay'
             WHEN r.batch IN ('eco10','eco12') THEN 'physical experiment'
             WHEN r.batch='eco11' AND r.label IN ('eco11-drain','eco11-data','eco11-adapter') THEN 'RTL change'
             WHEN r.batch='eco11' AND r.label='eco7-read' THEN 'remapped identical logic'
             WHEN r.batch='eco11' THEN 'physical experiment'
             WHEN c.baseline IS NOT NULL THEN 'RTL change'
             WHEN r.batch='eco9' THEN 'unchanged RTL control'
             ELSE 'independent run' END AS start_reason,
        r.stage,r.status,r.archive,
        EXISTS(SELECT 1 FROM eng_candidate_parent p WHERE p.build=r.build) AS in_candidate
 FROM eng_parent_history r LEFT JOIN eng_parent_comparison c ON c.candidate=r.build;

-- A checker scenario can cover a child outside the parent synthesis boundary.
CREATE TABLE eng_parent_regression_scope(
 attempt TEXT REFERENCES eng_parent_regression, requirement TEXT REFERENCES requirement(id),
 scope TEXT NOT NULL, PRIMARY KEY(attempt,requirement)
);

-- Keep the earlier run on identical logic separate from the paired RTL comparison.
CREATE TABLE eng_parent_placement(
 build TEXT PRIMARY KEY REFERENCES eng_parent_run,
 reference_run TEXT NOT NULL REFERENCES eng_parent_run,
 manifest_sha256 TEXT NOT NULL CHECK(length(manifest_sha256)=64),
 floorplan_sha256 TEXT NOT NULL CHECK(length(floorplan_sha256)=64),
 moved_macros INTEGER NOT NULL, narrow_rows_removed INTEGER NOT NULL CHECK(narrow_rows_removed IN (0,1)),
 remaining_rows INTEGER, vdd TEXT, vss TEXT,
 CHECK((narrow_rows_removed=1)=(remaining_rows IS NOT NULL))
);
CREATE TABLE eng_parent_displacement(
 build TEXT REFERENCES eng_parent_run,stage TEXT NOT NULL,
 cells INTEGER NOT NULL CHECK(cells>0),mean_um REAL NOT NULL CHECK(mean_um>=0),
 max_um REAL NOT NULL CHECK(max_um>=mean_um),PRIMARY KEY(build,stage),
 FOREIGN KEY(build,stage) REFERENCES eng_parent_step
);
CREATE VIEW eng_parent_physical_delta AS
 SELECT p.*,b.version,b.label,b.netlist_sha256,b.recipe,l.start_reason,l.matched_rtl_baseline,
        b.std_cells-a.std_cells AS cell_delta,b.overflow-a.overflow AS overflow_delta,
        b.ss_setup_ps-a.ss_setup_ps AS ss_setup_delta_ps,b.ff_setup_ps-a.ff_setup_ps AS ff_setup_delta_ps,
        b.ss_hold_ps-a.ss_hold_ps AS ss_hold_delta_ps,b.ff_hold_ps-a.ff_hold_ps AS ff_hold_delta_ps,
        b.ss_mw-a.ss_mw AS ss_power_delta_mw,b.ff_mw-a.ff_mw AS ff_power_delta_mw
 FROM eng_parent_placement p JOIN eng_parent_history b USING(build) JOIN eng_parent_lineage l USING(build)
 JOIN eng_parent_history a ON a.build=p.reference_run AND a.version=b.version AND a.netlist_sha256=b.netlist_sha256;

-- An overlay keeps the predecessor's parent placements. No new trial enters the GDS by implication.
CREATE TABLE eng_stream_digest(
 revision TEXT PRIMARY KEY, sha256 TEXT NOT NULL UNIQUE, UNIQUE(revision,sha256)
);
CREATE TRIGGER eng_candidate_digest AFTER INSERT ON eng_candidate_layout BEGIN
 INSERT INTO eng_stream_digest SELECT NEW.revision,sha256 FROM eng_member
 WHERE archive=NEW.archive AND path=NEW.member;
END;
CREATE TABLE eng_upper_revision(
 revision TEXT PRIMARY KEY, predecessor TEXT NOT NULL,
 top TEXT NOT NULL, archive TEXT NOT NULL, member TEXT NOT NULL,
 sha256 TEXT NOT NULL UNIQUE, base TEXT NOT NULL, def_sha256 TEXT NOT NULL, additions_sha256 TEXT NOT NULL,
 channels INTEGER NOT NULL, total INTEGER NOT NULL, added INTEGER NOT NULL, drawn INTEGER NOT NULL,
 remaining INTEGER NOT NULL, endpoints INTEGER NOT NULL, added_vias INTEGER NOT NULL, wire_um REAL NOT NULL,
 fully_routed INTEGER NOT NULL CHECK(fully_routed=0), signoff INTEGER NOT NULL CHECK(signoff=0),
 CHECK(total=drawn+remaining AND drawn>=added AND remaining>0 AND endpoints>=2*drawn),
 FOREIGN KEY(archive,member) REFERENCES eng_member(archive,path),
 FOREIGN KEY(predecessor,base) REFERENCES eng_stream_digest(revision,sha256)
);
CREATE TRIGGER eng_upper_digest AFTER INSERT ON eng_upper_revision BEGIN
 INSERT INTO eng_stream_digest VALUES(NEW.revision,NEW.sha256);
END;
CREATE TABLE eng_upper_pair(
 revision TEXT REFERENCES eng_upper_revision,interface TEXT NOT NULL,
 added INTEGER NOT NULL CHECK(added>0),PRIMARY KEY(revision,interface)
);
CREATE VIEW eng_upper_ancestry AS
 WITH RECURSIVE lineage(revision,predecessor) AS (
   SELECT revision,predecessor FROM eng_upper_revision
   UNION SELECT l.revision,u.predecessor FROM lineage l JOIN eng_upper_revision u ON u.revision=l.predecessor
 ) SELECT * FROM lineage;
CREATE VIEW eng_upper_scope AS
 SELECT DISTINCT s.requirement,u.revision FROM eng_channel_scope s JOIN eng_upper_revision u USING(top)
 UNION
 SELECT r.requirement,u.revision FROM eng_upper_ancestry u
 JOIN eng_candidate_parent c ON c.revision=u.predecessor JOIN rtl_requirement r USING(version);

-- A dated observation of the design worktree is independent of the pinned design snapshot.
CREATE TABLE eng_parent_checkout(
 capture TEXT PRIMARY KEY, observed TEXT NOT NULL, base_commit TEXT NOT NULL CHECK(length(base_commit)=40),
 digest TEXT NOT NULL CHECK(length(digest)=64)
);
CREATE TABLE eng_parent_checkout_file(
 capture TEXT REFERENCES eng_parent_checkout, path TEXT NOT NULL, sha256 TEXT NOT NULL CHECK(length(sha256)=64),
 PRIMARY KEY(capture,path)
);
CREATE VIEW eng_parent_checkout_review AS
 SELECT c.capture,c.observed,c.base_commit,r.version,v.label,f.path,f.sha256 AS expected,
        s.sha256 AS observed_sha256,
        CASE WHEN f.path NOT LIKE 'rtl/%' THEN 'external'
             WHEN s.sha256 IS NULL THEN 'unobserved'
             WHEN f.sha256=s.sha256 THEN 'same' ELSE 'changed' END AS comparison
 FROM eng_parent_reference r JOIN rtl_file f USING(version) JOIN rtl_version v ON v.id=r.version
 CROSS JOIN eng_parent_checkout c LEFT JOIN eng_parent_checkout_file s ON s.capture=c.capture AND s.path=f.path;

CREATE TABLE eng_fpga_implementation(
 job TEXT PRIMARY KEY REFERENCES eng_attempt, archive TEXT NOT NULL, manifest TEXT NOT NULL,
 setup_ns REAL NOT NULL, hold_ns REAL NOT NULL, clb_luts INTEGER NOT NULL, clb_registers INTEGER NOT NULL,
 drc INTEGER NOT NULL, routing_errors INTEGER NOT NULL,
 FOREIGN KEY(archive,manifest) REFERENCES eng_member(archive,path)
);

-- A physical parent may be remapped with different input scripts but identical linked bytes.
CREATE TABLE eng_parent_synthesis(
 build TEXT PRIMARY KEY, version TEXT REFERENCES rtl_version, block TEXT NOT NULL, source TEXT NOT NULL,
 archive TEXT NOT NULL REFERENCES eng_archive, prefix TEXT NOT NULL,
 recipe TEXT NOT NULL CHECK(length(recipe)=64), netlist_sha256 TEXT NOT NULL CHECK(length(netlist_sha256)=64),
 logic INTEGER NOT NULL CHECK(logic>0), macros INTEGER NOT NULL CHECK(macros>=0),
 pins INTEGER NOT NULL CHECK(pins>0), area_um2 REAL NOT NULL CHECK(area_um2>0),
 period_ps INTEGER NOT NULL CHECK(period_ps>0), UNIQUE(archive,prefix)
);
CREATE TABLE eng_eco11_regression(
 attempt TEXT PRIMARY KEY, version TEXT NOT NULL REFERENCES rtl_version,
 variant TEXT NOT NULL, suite TEXT NOT NULL CHECK(suite IN ('read','write')),
 seed INTEGER NOT NULL, passed INTEGER NOT NULL CHECK(passed>=0), failed INTEGER NOT NULL CHECK(failed>=0),
 tests INTEGER NOT NULL CHECK(tests=passed+failed), simulated_ns INTEGER NOT NULL CHECK(simulated_ns>0),
 status TEXT NOT NULL CHECK(status IN ('passed','failed') AND (status='passed')=(failed=0)),
 archive TEXT NOT NULL, log TEXT NOT NULL, xml TEXT NOT NULL,
 checker_sha256 TEXT NOT NULL CHECK(length(checker_sha256)=64),
 source_sha256 TEXT NOT NULL CHECK(length(source_sha256)=64),
 simulator TEXT NOT NULL, command TEXT NOT NULL, result TEXT NOT NULL,
 UNIQUE(variant,suite,seed),
 FOREIGN KEY(archive,log) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,xml) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,result) REFERENCES eng_member(archive,path)
);
-- One synchronized baseline and four single-file substitutions. Traces are simulations.
CREATE TABLE eng_retry_isolation(
 attempt TEXT PRIMARY KEY,version TEXT NOT NULL REFERENCES rtl_version,
 variant TEXT NOT NULL UNIQUE,plane_sha256 TEXT NOT NULL CHECK(length(plane_sha256)=64),
 passed INTEGER NOT NULL CHECK(passed>=0),failed INTEGER NOT NULL CHECK(failed>=0 AND passed+failed=30),
 seeds INTEGER NOT NULL CHECK(seeds=512),mismatches INTEGER NOT NULL CHECK(mismatches BETWEEN 0 AND seeds),
 archive TEXT NOT NULL,scope TEXT NOT NULL,trace TEXT NOT NULL,trace_sha256 TEXT NOT NULL,
 read_archive TEXT NOT NULL,read_log TEXT NOT NULL,read_xml TEXT NOT NULL,seed INTEGER NOT NULL,
 failed_tests TEXT NOT NULL,baseline TEXT NOT NULL REFERENCES eng_eco11_regression,
 reference_job TEXT NOT NULL REFERENCES eng_attempt,simulation_only INTEGER NOT NULL CHECK(simulation_only=1),
 FOREIGN KEY(archive,trace) REFERENCES eng_member(archive,path),
 FOREIGN KEY(read_archive,read_log) REFERENCES eng_member(archive,path),
 FOREIGN KEY(read_archive,read_xml) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_eco11_failure(
 attempt TEXT REFERENCES eng_eco11_regression, test TEXT, detail TEXT NOT NULL, PRIMARY KEY(attempt,test)
);
CREATE TABLE eng_eco11_plane_latency(
 attempt TEXT PRIMARY KEY REFERENCES eng_eco11_regression,
 plane INTEGER NOT NULL, acquired INTEGER, started INTEGER, finished INTEGER,
 released INTEGER NOT NULL, overhead_cycles INTEGER NOT NULL, bound_cycles INTEGER NOT NULL,
 archive TEXT NOT NULL, trace TEXT NOT NULL,
 CHECK(acquired<=started AND started<finished AND finished<=released),
 CHECK(overhead_cycles=started-acquired+released-finished),
 FOREIGN KEY(archive,trace) REFERENCES eng_member(archive,path)
);

CREATE TABLE eng_parent_inputs(
 build TEXT PRIMARY KEY REFERENCES eng_parent_run, mapped_by TEXT REFERENCES eng_parent_synthesis,
 sha256 TEXT NOT NULL, placement_sha256 TEXT NOT NULL, moved_macros INTEGER NOT NULL,
 threshold INTEGER, vdd TEXT, vss TEXT, CHECK(length(sha256)=64 AND length(placement_sha256)=64)
);
CREATE TABLE eng_adapter_extraction(
 build TEXT REFERENCES eng_parent_run,corner TEXT,setup_ps REAL NOT NULL,hold_ps REAL NOT NULL,
 power_mw REAL NOT NULL,violations INTEGER NOT NULL,connected INTEGER NOT NULL,
 archive TEXT NOT NULL,spef TEXT NOT NULL,log TEXT NOT NULL,grid_vdd TEXT NOT NULL,grid_vss TEXT NOT NULL,
 drc_markers INTEGER NOT NULL,PRIMARY KEY(build,corner),
 FOREIGN KEY(build,corner) REFERENCES eng_parent_estimate,
 FOREIGN KEY(archive,spef) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,log) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_parent_power_report(
 build TEXT NOT NULL,corner TEXT NOT NULL,stage TEXT NOT NULL CHECK(stage IN ('global route','extracted')),
 activity TEXT NOT NULL,power_mw REAL NOT NULL CHECK(power_mw>=0),power_warning TEXT,
 archive TEXT NOT NULL,report TEXT NOT NULL,sha256 TEXT NOT NULL CHECK(length(sha256)=64),
 PRIMARY KEY(build,corner,stage), FOREIGN KEY(build,corner) REFERENCES eng_parent_estimate,
 FOREIGN KEY(archive,report) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_eco11_stress(
 attempt TEXT PRIMARY KEY, version TEXT NOT NULL REFERENCES rtl_version, seed INTEGER NOT NULL UNIQUE,
 passed INTEGER NOT NULL, failed INTEGER NOT NULL, overhead_cycles INTEGER NOT NULL, bound_cycles INTEGER NOT NULL,
 binary_sha256 TEXT NOT NULL,archive TEXT NOT NULL,log TEXT NOT NULL,xml TEXT NOT NULL,
 FOREIGN KEY(archive,log) REFERENCES eng_member(archive,path),FOREIGN KEY(archive,xml) REFERENCES eng_member(archive,path)
);
CREATE VIEW eng_eco11_scheduler AS
 SELECT r.attempt,r.version,r.seed,r.passed,r.failed,l.overhead_cycles,l.bound_cycles,r.archive,r.log,r.xml
 FROM eng_eco11_regression r JOIN eng_eco11_plane_latency l USING(attempt)
 WHERE r.variant='drain'
 UNION ALL SELECT attempt,version,seed,passed,failed,overhead_cycles,bound_cycles,archive,log,xml
 FROM eng_eco11_stress;

-- A separately streamed adapter can pass connectivity while failing the kit deck and timing.
CREATE TABLE eng_adapter_stream(
 build TEXT PRIMARY KEY REFERENCES eng_parent_run,
 top TEXT NOT NULL, archive TEXT NOT NULL, member TEXT NOT NULL,
 sha256 TEXT NOT NULL CHECK(length(sha256)=64), gds_sha256 TEXT NOT NULL CHECK(length(gds_sha256)=64),
 def_sha256 TEXT NOT NULL CHECK(length(def_sha256)=64), routed_v_sha256 TEXT NOT NULL CHECK(length(routed_v_sha256)=64),
 manifest TEXT NOT NULL, deck TEXT NOT NULL, connectivity TEXT NOT NULL, markers TEXT NOT NULL,
 cells INTEGER NOT NULL CHECK(cells>0), std_cells INTEGER NOT NULL CHECK(std_cells>0),
 sram_instances INTEGER NOT NULL CHECK(sram_instances>0),
 signal_pins INTEGER NOT NULL CHECK(signal_pins>0), power_stripes INTEGER NOT NULL CHECK(power_stripes>0),
 nets INTEGER NOT NULL CHECK(nets>0), pins INTEGER NOT NULL CHECK(pins>0), vias INTEGER NOT NULL CHECK(vias>0),
 connected INTEGER NOT NULL CHECK(connected IN (0,1)), crumbs INTEGER NOT NULL CHECK(crumbs>=0),
 router_drc INTEGER NOT NULL CHECK(router_drc>=0), rules_checked INTEGER NOT NULL CHECK(rules_checked>0),
 violations INTEGER NOT NULL, wire_markers INTEGER NOT NULL CHECK(wire_markers>=0),
 latchup INTEGER NOT NULL CHECK(latchup>=0), geometry_markers INTEGER NOT NULL CHECK(geometry_markers>=wire_markers),
 in_base_die INTEGER NOT NULL CHECK(in_base_die=0), signoff INTEGER NOT NULL CHECK(signoff=0),
 CHECK(violations=geometry_markers+latchup),
 FOREIGN KEY(archive,member) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,manifest) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,deck) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,connectivity) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,markers) REFERENCES eng_member(archive,path)
);

-- Matched ECO12 replacements are standalone child layouts. Their parent is unchanged.
CREATE TABLE eng_directory_route(
 build TEXT PRIMARY KEY REFERENCES rtl_build, variant TEXT NOT NULL UNIQUE CHECK(variant IN ('host','sync','local','drive','sense')),
 prior TEXT NOT NULL REFERENCES eng_gds, baseline TEXT NOT NULL REFERENCES rtl_version,
 archive TEXT NOT NULL REFERENCES eng_archive, evidence TEXT NOT NULL, gds TEXT NOT NULL,
 mapped_sha256 TEXT NOT NULL CHECK(length(mapped_sha256)=64), gds_sha256 TEXT NOT NULL CHECK(length(gds_sha256)=64),
 mapped_cells INTEGER NOT NULL CHECK(mapped_cells>0), components INTEGER NOT NULL, fillers INTEGER NOT NULL,
 taps INTEGER NOT NULL, area_um2 REAL NOT NULL CHECK(area_um2>0), wire_um INTEGER NOT NULL CHECK(wire_um>0),
 pins_matched INTEGER NOT NULL CHECK(pins_matched BETWEEN 0 AND 396),
 stripes_matched INTEGER NOT NULL CHECK(stripes_matched BETWEEN 0 AND 64),
 boundary_match INTEGER NOT NULL CHECK(boundary_match IN (0,1)),
 route_drc INTEGER NOT NULL CHECK(route_drc>=0), connected INTEGER NOT NULL CHECK(connected IN (0,1)),
 deck_rules INTEGER NOT NULL CHECK(deck_rules>0), markers INTEGER NOT NULL, wire_markers INTEGER NOT NULL,
 CHECK(components>fillers+taps AND fillers>=0 AND taps>=0 AND markers>=wire_markers AND wire_markers>=0),
 FOREIGN KEY(archive,evidence) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,gds) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_directory_corner(
 build TEXT REFERENCES eng_directory_route, corner TEXT CHECK(corner IN ('SS','FF')),
 period_ps INTEGER CHECK(period_ps IN (900,3000)), setup_ps REAL NOT NULL, hold_ps REAL NOT NULL,
 setup_tns_ps REAL NOT NULL CHECK(setup_tns_ps<=0), hold_tns_ps REAL NOT NULL CHECK(hold_tns_ps<=0),
 electrical INTEGER NOT NULL CHECK(electrical>=0), power_mw REAL NOT NULL CHECK(power_mw>0),
 power_converged INTEGER NOT NULL CHECK(power_converged IN (0,1)),
 setup_start TEXT NOT NULL, setup_end TEXT NOT NULL, hold_start TEXT NOT NULL, hold_end TEXT NOT NULL,
 archive TEXT NOT NULL, log TEXT NOT NULL, spef TEXT NOT NULL, constraints TEXT NOT NULL,
 PRIMARY KEY(build,corner,period_ps), FOREIGN KEY(archive,log) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,spef) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,constraints) REFERENCES eng_member(archive,path)
) WITHOUT ROWID;
CREATE VIEW eng_directory_status AS
 SELECT d.*,r.version,v.label,d.components-d.fillers-d.taps AS routed_cells,
 CASE WHEN pins_matched=396 AND stripes_matched=64 AND boundary_match=1 THEN 'matched' ELSE 'review' END AS pin_fit,
 min(c.setup_ps) AS worst_setup_ps,min(c.hold_ps) AS worst_hold_ps,max(c.electrical) AS max_electrical,
 CASE WHEN count(*)=2 AND min(c.setup_ps)>=0 AND min(c.hold_ps)>=0 THEN 'met' ELSE 'open' END AS timing,
 'standalone' AS integration,'not assessed' AS signoff
 FROM eng_directory_route d JOIN rtl_build r USING(build) JOIN rtl_version v ON v.id=r.version
 JOIN eng_directory_corner c ON d.build=c.build AND d.archive=c.archive AND c.period_ps=900 GROUP BY d.build;

-- A layout-only revision keeps the same RTL version and records all physical-only instances separately.
CREATE TABLE eng_adapter_tap(
 build TEXT PRIMARY KEY REFERENCES eng_adapter_stream, baseline TEXT NOT NULL REFERENCES eng_adapter_stream,
 master TEXT NOT NULL, distance_um REAL NOT NULL CHECK(distance_um>0),
 taps INTEGER NOT NULL CHECK(taps>0), fillers INTEGER NOT NULL CHECK(fillers>=0),
 components INTEGER NOT NULL CHECK(components>taps+fillers),
 nmos_devices INTEGER NOT NULL, pmos_devices INTEGER NOT NULL,
 nmos_farthest_um REAL NOT NULL, pmos_farthest_um REAL NOT NULL,
 nmos_beyond_30_um INTEGER NOT NULL, pmos_beyond_30_um INTEGER NOT NULL,
 CHECK(build<>baseline AND nmos_devices>0 AND pmos_devices>0),
 CHECK(nmos_farthest_um>=0 AND pmos_farthest_um>=0),
 CHECK(nmos_beyond_30_um BETWEEN 0 AND nmos_devices AND pmos_beyond_30_um BETWEEN 0 AND pmos_devices)
);
CREATE TABLE eng_adapter_rule(
 build TEXT REFERENCES eng_adapter_stream, rule TEXT, markers INTEGER NOT NULL CHECK(markers>=0),
 wire_markers INTEGER NOT NULL CHECK(wire_markers BETWEEN 0 AND markers),
 PRIMARY KEY(build,rule)
);
CREATE TABLE eng_directory_replay(
 build TEXT REFERENCES eng_directory_route, scenario TEXT CHECK(scenario IN ('no invalidate','page','block','other page')),
 cases INTEGER NOT NULL CHECK(cases=32), failures INTEGER NOT NULL CHECK(failures>=0),
 unknowns INTEGER NOT NULL CHECK(unknowns>=0 AND unknowns+failures<=cases),
 archive TEXT NOT NULL, log TEXT NOT NULL, netlist TEXT NOT NULL,
 PRIMARY KEY(build,scenario), FOREIGN KEY(archive,log) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,netlist) REFERENCES eng_member(archive,path)
) WITHOUT ROWID;

-- Count leaf loads and bypasses on each tree independently from the timing result.
CREATE TABLE eng_adapter_tree(
 build TEXT NOT NULL REFERENCES eng_adapter_stream,net TEXT NOT NULL,
 sinks INTEGER NOT NULL CHECK(sinks>0),buffers INTEGER NOT NULL CHECK(buffers>0),
 bypass INTEGER NOT NULL CHECK(bypass BETWEEN 0 AND sinks),
 PRIMARY KEY(build,net)
);
CREATE TABLE eng_adapter_path(
 experiment TEXT NOT NULL REFERENCES eng_adapter_stream,
 build TEXT NOT NULL REFERENCES eng_adapter_stream,corner TEXT NOT NULL,
 startpoint TEXT NOT NULL,endpoint TEXT NOT NULL,slack_ps REAL NOT NULL,
 buffers INTEGER NOT NULL CHECK(buffers>=0),buffer_delay_ps REAL NOT NULL CHECK(buffer_delay_ps>=0),
 archive TEXT NOT NULL,path_report TEXT NOT NULL,
 PRIMARY KEY(experiment,build,corner),
 FOREIGN KEY(build,corner) REFERENCES eng_adapter_extraction,
 FOREIGN KEY(archive,path_report) REFERENCES eng_member(archive,path)
);
-- A replay of the global routing checkpoint keeps the original and resumed commands distinct.
CREATE TABLE eng_directory_restart(
 build TEXT PRIMARY KEY REFERENCES eng_directory_route, predecessor TEXT REFERENCES eng_directory_route,
 source_archive TEXT NOT NULL, checkpoint TEXT NOT NULL, checkpoint_sha256 TEXT NOT NULL CHECK(length(checkpoint_sha256)=64),
 archive TEXT NOT NULL, recipe TEXT NOT NULL, threads INTEGER NOT NULL CHECK(threads>0),
 end_iteration INTEGER NOT NULL CHECK(end_iteration>0), change_summary TEXT NOT NULL,
 FOREIGN KEY(source_archive,checkpoint) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,recipe) REFERENCES eng_member(archive,path)
);

-- Separate the arithmetic used during placement from the timing analysis after routing.
CREATE TABLE eng_parent_macro_timing(
 build TEXT REFERENCES eng_parent_run, master TEXT NOT NULL, setup_groups INTEGER CHECK(setup_groups>0),
 clock_to_q_groups INTEGER CHECK(clock_to_q_groups>0), timed_pins INTEGER NOT NULL CHECK(timed_pins>0),
 archive TEXT NOT NULL, liberty TEXT NOT NULL, PRIMARY KEY(build,master),
 FOREIGN KEY(archive,liberty) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_parent_repair(
 build TEXT PRIMARY KEY REFERENCES eng_parent_connectivity, stage TEXT NOT NULL,
 changed_cells INTEGER NOT NULL CHECK(changed_cells>=0), inserted INTEGER NOT NULL CHECK(inserted>0),
 source_def TEXT NOT NULL CHECK(length(source_def)=64), result_def TEXT NOT NULL CHECK(length(result_def)=64),
 archive TEXT NOT NULL, evidence TEXT NOT NULL,
 FOREIGN KEY(build,stage) REFERENCES eng_parent_step,
 FOREIGN KEY(archive,evidence) REFERENCES eng_member(archive,path)
);
CREATE VIEW eng_parent_rerun AS
 SELECT n.build,n.block,n.label,n.version,n.batch,n.arm,n.recipe,p.reference_run,
        n.version=b.version AS same_rtl,n.netlist_sha256=b.netlist_sha256 AS same_netlist,
        l.start_reason,l.restart_stage,l.restart_sha256,
        n.std_cells-b.std_cells AS cell_delta,n.overflow-b.overflow AS overflow_delta,
        round(n.ss_setup_ps-b.ss_setup_ps,3) AS ss_setup_delta_ps,
        round(n.ff_setup_ps-b.ff_setup_ps,3) AS ff_setup_delta_ps,
        round(n.ss_hold_ps-b.ss_hold_ps,3) AS ss_hold_delta_ps,
        round(n.ff_hold_ps-b.ff_hold_ps,3) AS ff_hold_delta_ps,l.in_candidate
 FROM eng_parent_placement p JOIN eng_parent_history n USING(build)
 JOIN eng_parent_history b ON b.build=p.reference_run
 JOIN eng_parent_lineage l ON l.build=n.build;
-- Separate workload from eng_directory_replay. Each seed completes 64 controller-managed reads.
CREATE TABLE eng_directory_controller(
 build TEXT REFERENCES eng_directory_route, batch INTEGER CHECK(batch BETWEEN 0 AND 7),
 seeds INTEGER NOT NULL CHECK(seeds BETWEEN 0 AND 64),
 completed_reads INTEGER NOT NULL CHECK(completed_reads=seeds*64),
 cycles INTEGER NOT NULL CHECK(cycles>=0), passed INTEGER NOT NULL CHECK(passed IN (0,1) AND (passed=0 OR seeds=64)),
 archive TEXT NOT NULL, vectors TEXT NOT NULL, log TEXT NOT NULL, evidence TEXT NOT NULL,
 PRIMARY KEY(build,batch),
 FOREIGN KEY(archive,vectors) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,log) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,evidence) REFERENCES eng_member(archive,path)
) WITHOUT ROWID;

CREATE TABLE eng_parent_spread(
 build TEXT PRIMARY KEY REFERENCES eng_parent_run,
 cells INTEGER NOT NULL, moved INTEGER NOT NULL CHECK(moved>0 AND moved<=cells),
 repeaters INTEGER NOT NULL CHECK(repeaters>0 AND repeaters<=cells),
 hold_buffers INTEGER NOT NULL CHECK(hold_buffers>0 AND hold_buffers<=repeaters),
 archive TEXT NOT NULL, before_placement TEXT NOT NULL, after_placement TEXT NOT NULL,
 FOREIGN KEY(archive,before_placement) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,after_placement) REFERENCES eng_member(archive,path)
);

-- A post-CTS hold repair inherits the control trees and uses the original clock and I/O budget.
CREATE TABLE eng_adapter_hold(
 build TEXT PRIMARY KEY REFERENCES eng_adapter_stream,
 baseline TEXT NOT NULL REFERENCES eng_adapter_stream,
 buffers INTEGER NOT NULL CHECK(buffers>0),
 placement_violators INTEGER NOT NULL CHECK(placement_violators>0),
 pre_hold_ps REAL NOT NULL, post_hold_ps REAL NOT NULL,
 pre_hold_tns_ps REAL NOT NULL, post_hold_tns_ps REAL NOT NULL,
 m4_x_min_nm INTEGER NOT NULL, m4_y_min_nm INTEGER NOT NULL,
 m4_x_max_nm INTEGER NOT NULL, m4_y_max_nm INTEGER NOT NULL,
 signals INTEGER NOT NULL CHECK(signals>0), terminals INTEGER NOT NULL CHECK(terminals>=signals),
 digest TEXT NOT NULL CHECK(length(digest)=64), archive TEXT NOT NULL, proof TEXT NOT NULL,
 CHECK(m4_x_max_nm>m4_x_min_nm AND m4_y_max_nm>m4_y_min_nm AND baseline<>build),
 FOREIGN KEY(archive,proof) REFERENCES eng_member(archive,path)
);

-- Moved routes contribute new geometry. Count a reconnected net only once.
CREATE TABLE eng_upper_movement(
 revision TEXT PRIMARY KEY REFERENCES eng_upper_revision,
 inserted INTEGER NOT NULL, retired INTEGER NOT NULL CHECK(retired>0),
 replaced INTEGER NOT NULL CHECK(replaced=retired),
 unique_gain INTEGER NOT NULL CHECK(unique_gain=inserted-replaced AND unique_gain>=0),
 retired_vias INTEGER NOT NULL CHECK(retired_vias>=0),
 retired_wire_um REAL NOT NULL CHECK(retired_wire_um>=0),
 removed_sha256 TEXT NOT NULL CHECK(length(removed_sha256)=64),
 retained_def TEXT NOT NULL CHECK(length(retained_def)=64),
 movement_sha256 TEXT NOT NULL CHECK(length(movement_sha256)=64),
 diagnosis_sha256 TEXT NOT NULL CHECK(length(diagnosis_sha256)=64)
);

-- Coverage describes source bytes, independent of a build's pass/fail outcome.
CREATE VIEW eng_parent_checkout_summary AS
 WITH stats AS (
   SELECT capture,observed,base_commit,version,label,
          sum(comparison='same') AS matched,
          sum(comparison='changed') AS changed,
          sum(comparison='unobserved') AS unobserved,
          sum(comparison='external') AS external
   FROM eng_parent_checkout_review GROUP BY capture,version
 )
 SELECT s.*,CASE WHEN unobserved>0 OR matched+changed=0 THEN 'incomplete'
                 WHEN changed>0 THEN 'different' ELSE 'listed RTL matches' END AS source_status,
        m.block,n.sha256 AS linked_sha256,
        EXISTS(SELECT 1 FROM eng_candidate_parent c WHERE c.version=s.version) AS selected_parent,
        (SELECT count(*) FROM eng_parent_history h WHERE h.version=s.version) AS parent_runs
 FROM stats s LEFT JOIN eng_parent_model m ON m.version=s.version
 LEFT JOIN eng_member n ON n.archive=m.archive AND n.path=m.netlist;
CREATE TABLE eng_directory_equivalence(
 build TEXT PRIMARY KEY REFERENCES eng_directory_route, previous TEXT NOT NULL REFERENCES eng_directory_route,
 archive TEXT NOT NULL, proof TEXT NOT NULL, miter TEXT NOT NULL, patch TEXT NOT NULL,
 selector_inputs INTEGER NOT NULL CHECK(selector_inputs>0),
 directed_cases INTEGER NOT NULL CHECK(directed_cases>0),
 controller_seeds INTEGER NOT NULL CHECK(controller_seeds>0),
 controller_reads INTEGER NOT NULL CHECK(controller_reads=controller_seeds*64),
 controller_cycles INTEGER NOT NULL CHECK(controller_cycles>0),
 CHECK(previous<>build),
 FOREIGN KEY(archive,proof) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,miter) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,patch) REFERENCES eng_member(archive,path)
);
CREATE TABLE eng_directory_input_path(
 build TEXT REFERENCES eng_directory_route, corner TEXT CHECK(corner IN ('SS','FF')),
 port_group TEXT NOT NULL, startpoint TEXT NOT NULL, endpoint TEXT NOT NULL, setup_ps REAL NOT NULL,
 archive TEXT NOT NULL, report TEXT NOT NULL,
 PRIMARY KEY(build,corner,port_group), FOREIGN KEY(archive,report) REFERENCES eng_member(archive,path)
) WITHOUT ROWID;
-- The FPGA image adds a checker and wrapper to one exact read-directory source set.
-- Simulated sense events are reference data. The board returns one status signature per seed.
CREATE TABLE eng_directory_probe(
 job TEXT PRIMARY KEY REFERENCES eng_fpga_implementation, build TEXT NOT NULL REFERENCES eng_directory_equivalence,
 shared_rtl_files INTEGER NOT NULL CHECK(shared_rtl_files>0), planes INTEGER NOT NULL CHECK(planes>0),
 seeds INTEGER NOT NULL CHECK(seeds>0), check_steps INTEGER NOT NULL CHECK(check_steps>0),
 directed_cases INTEGER NOT NULL CHECK(directed_cases>0), contended_cases INTEGER NOT NULL CHECK(contended_cases>=0),
 simulated_senses INTEGER NOT NULL CHECK(simulated_senses>0), archive TEXT NOT NULL,
 xsim TEXT NOT NULL, events TEXT NOT NULL, summary TEXT NOT NULL,
 CHECK(directed_cases+contended_cases=seeds),
 FOREIGN KEY(archive,xsim) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,events) REFERENCES eng_member(archive,path),
 FOREIGN KEY(archive,summary) REFERENCES eng_member(archive,path)
);

-- A completed implementation can have reports even when it never ran on a board.
CREATE TABLE eng_fpga_trial(
 build TEXT PRIMARY KEY REFERENCES rtl_build,
 archive TEXT NOT NULL, summary TEXT NOT NULL,
 setup_ns REAL NOT NULL, hold_ns REAL NOT NULL,
 clb_luts INTEGER NOT NULL CHECK(clb_luts>=0), clb_registers INTEGER NOT NULL CHECK(clb_registers>=0),
 drc INTEGER NOT NULL CHECK(drc>=0), routing_errors INTEGER NOT NULL CHECK(routing_errors>=0),
 FOREIGN KEY(archive,summary) REFERENCES eng_member(archive,path)
);
-- Explicit comparison pairs for experiments that use separate control implementations.
CREATE TABLE eng_build_control(
 build TEXT PRIMARY KEY REFERENCES rtl_build, control TEXT NOT NULL REFERENCES rtl_build,
 purpose TEXT NOT NULL CHECK(length(purpose)>0), CHECK(build<>control)
);

-- One row per build. Keep measurements at the same scope, including physical stage and units.
CREATE VIEW eng_build_review AS
 WITH adapter AS (
   SELECT s.build,s.std_cells,s.router_drc,s.violations,min(e.setup_ps) AS setup,min(e.hold_ps) AS hold
   FROM eng_adapter_stream s JOIN eng_adapter_extraction e USING(build)
   GROUP BY s.build HAVING count(DISTINCT corner)=2
 ), boards AS (
   SELECT build,count(*) AS trials,sum(outcome='pass') AS passed,sum(outcome='failed') AS failed
   FROM eng_attempt WHERE platform='kv260' GROUP BY build
 ), images AS (
   SELECT a.build,f.setup_ns,f.hold_ns,f.clb_luts,f.clb_registers,f.drc,f.routing_errors
   FROM eng_fpga_implementation f JOIN eng_attempt a ON a.id=f.job
   UNION ALL
   SELECT build,setup_ns,hold_ns,clb_luts,clb_registers,drc,routing_errors FROM eng_fpga_trial
 ), directed AS (
   SELECT build,sum(cases) AS cases,sum(failures) AS failures,sum(unknowns) AS unknowns
   FROM eng_directory_replay GROUP BY build
 ), regression AS (
   SELECT build,sum(seeds) AS seeds,sum(passed) AS passed,count(*) AS batches
   FROM eng_directory_controller GROUP BY build
 ), refs AS (
   SELECT b.build,coalesce(k.control,r.reference_run,l.matched_rtl_baseline,l.replay_of) AS control,
          coalesce(k.purpose,l.start_reason) AS purpose,
          coalesce(l.resumed_from,z.predecessor) AS resumed_from,
          coalesce(l.restart_stage,z.checkpoint) AS restart_stage,
          coalesce(l.restart_sha256,z.checkpoint_sha256) AS restart_sha256,
          coalesce(l.netlist_sha256,d.mapped_sha256) AS netlist_sha256
   FROM rtl_build b LEFT JOIN eng_build_control k USING(build)
   LEFT JOIN eng_parent_rerun r USING(build) LEFT JOIN eng_parent_lineage l USING(build)
   LEFT JOIN eng_directory_restart z USING(build) LEFT JOIN eng_directory_route d USING(build)
 )
 SELECT h.build,h.block,h.label,h.rtl AS version,h.build_sha256,v.files_sha256,
        c.capture,c.observed,c.matched,c.changed,c.unobserved,c.external,c.source_status,
        ref.control,ref.purpose,h.rtl=old.version AS same_rtl,
        ref.netlist_sha256,ref.netlist_sha256=prev.netlist_sha256 AS same_netlist,
        ref.resumed_from,ref.restart_stage,ref.restart_sha256,
        CASE WHEN a.build IS NOT NULL OR d.build IS NOT NULL THEN 'standalone GDS'
             WHEN g.build IS NOT NULL THEN 'GDS' ELSE h.stage END AS stage,
        coalesce(d.mapped_cells,p.mapped_cells) AS mapped_cells,h.placed_logic,
        coalesce(d.routed_cells,a.std_cells,h.layout_cells) AS layout_cells,
        coalesce(d.components,h.routed_instances) AS components,
        CASE WHEN a.build IS NOT NULL OR d.build IS NOT NULL THEN 'extracted'
             WHEN p.build IS NOT NULL THEN p.timing_basis
             WHEN h.worst_setup_ps IS NOT NULL THEN 'route report' END AS timing_basis,
        coalesce(a.setup,d.worst_setup_ps,h.worst_setup_ps) AS setup_ps,
        coalesce(a.hold,d.worst_hold_ps,h.worst_hold_ps) AS hold_ps,
        p.overflow AS global_overflow,coalesce(a.router_drc,d.route_drc,g.router_drc) AS router_drc,
        coalesce(a.violations,d.markers,g.markers) AS deck_markers,
        cp.stage AS die_parent_stage,cp.revision AS die_parent_selection,
        t.cases AS directed_cases,t.failures AS directed_failures,t.unknowns AS directed_unknowns,
        x.seeds AS controller_seeds,x.passed AS controller_batches_passed,x.batches AS controller_batches,
        f.clb_luts,f.clb_registers,f.setup_ns AS fpga_setup_ns,f.hold_ns AS fpga_hold_ns,
        f.drc AS fpga_drc,f.routing_errors AS fpga_routing_errors,
        coalesce(b.trials,0) AS board_trials,coalesce(b.passed,0) AS board_passes,
        coalesce(b.failed,0) AS board_failures,
        (SELECT group_concat(id,' ') FROM (SELECT id FROM eng_attempt
           WHERE build=h.build AND platform='kv260' ORDER BY id)) AS board_jobs,
        (SELECT group_concat(requirement,' ') FROM (SELECT requirement FROM eng_build_scope
           WHERE build=h.build ORDER BY requirement)) AS requirements,
        (SELECT group_concat(archive,' ') FROM (SELECT archive FROM eng_storage_link
           WHERE build=h.build ORDER BY archive)) AS archives
 FROM eng_history h JOIN rtl_version v ON h.rtl=v.id JOIN refs ref ON ref.build=h.build
 LEFT JOIN rtl_build old ON old.build=ref.control LEFT JOIN refs prev ON prev.build=ref.control
 LEFT JOIN eng_parent_checkout_summary c ON c.version=h.rtl AND c.capture='ECO12-full'
 LEFT JOIN eng_parent_history p ON p.build=h.build LEFT JOIN eng_candidate_parent cp ON cp.build=h.build
 LEFT JOIN eng_gds_status g ON g.build=h.build LEFT JOIN eng_directory_status d ON d.build=h.build
 LEFT JOIN adapter a ON a.build=h.build LEFT JOIN boards b ON b.build=h.build
 LEFT JOIN images f ON f.build=h.build LEFT JOIN directed t ON t.build=h.build
 LEFT JOIN regression x ON x.build=h.build;
