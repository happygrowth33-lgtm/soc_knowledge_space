PRAGMA foreign_keys = ON;
PRAGMA user_version = 13;
CREATE TABLE metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE node(id TEXT PRIMARY KEY, kind TEXT, title TEXT, page TEXT);
CREATE TABLE edge(parent TEXT REFERENCES node, relation TEXT, child TEXT REFERENCES node, PRIMARY KEY(parent,relation,child));
CREATE INDEX reverse_edge ON edge(child);
CREATE TABLE requirement(
 id TEXT PRIMARY KEY, domain TEXT, title TEXT, acceptance TEXT, source_ref TEXT, reason TEXT,
 ard TEXT REFERENCES node, soc TEXT REFERENCES node, subsystem TEXT REFERENCES node,
 ip TEXT REFERENCES node UNIQUE, verification TEXT REFERENCES node UNIQUE,
 implementation TEXT, baseline TEXT, observation TEXT, hbf_review TEXT,
 scope TEXT NOT NULL CHECK(scope IN ('baseline','proposal')),
 verification_status TEXT NOT NULL, test_plan TEXT, target TEXT,
 CHECK((scope='baseline' AND baseline IS NOT NULL AND baseline=verification_status) OR
       (scope='proposal' AND baseline IS NULL AND verification_status IN ('planned','conditional','blocked')
        AND test_plan IS NOT NULL AND target IS NOT NULL)));
CREATE TABLE pnr(id TEXT PRIMARY KEY REFERENCES node, block TEXT UNIQUE, stage TEXT, run TEXT,
 frequency TEXT, violations TEXT, impact TEXT, report_line INTEGER);
CREATE TABLE physical_link(requirement TEXT REFERENCES requirement, pnr TEXT REFERENCES pnr,
 status TEXT NOT NULL, PRIMARY KEY(requirement,pnr));
CREATE TABLE source_line(requirement TEXT REFERENCES requirement, path TEXT, line INTEGER);
CREATE TABLE evidence(requirement TEXT REFERENCES requirement, condition TEXT, run TEXT, test TEXT, outcome TEXT, path TEXT, command TEXT, evaluated_under TEXT);
CREATE TABLE candidate_link(requirement TEXT REFERENCES requirement, source_id TEXT, relation TEXT);
CREATE INDEX candidate_source_idx ON candidate_link(source_id);
CREATE TABLE requirement_en(id TEXT PRIMARY KEY REFERENCES requirement,title TEXT NOT NULL,expectation TEXT NOT NULL);
CREATE TABLE architecture_en(id TEXT PRIMARY KEY REFERENCES node,title TEXT NOT NULL,expectation TEXT NOT NULL);
CREATE TABLE architecture_goal(ard TEXT PRIMARY KEY REFERENCES node, question TEXT NOT NULL, rationale TEXT NOT NULL,
 boundary TEXT NOT NULL, acceptance TEXT NOT NULL, firmware TEXT NOT NULL, open TEXT NOT NULL, related TEXT NOT NULL);
CREATE TABLE subsystem_plan(subsystem TEXT PRIMARY KEY REFERENCES node, anchor TEXT NOT NULL UNIQUE REFERENCES requirement,
 scenario TEXT NOT NULL, pass_rule TEXT NOT NULL, evidence TEXT NOT NULL);
CREATE TABLE basis_link(subject TEXT NOT NULL REFERENCES node,locator TEXT NOT NULL,label TEXT NOT NULL,url TEXT NOT NULL,
 PRIMARY KEY(subject,locator));
CREATE TABLE review_en(id TEXT PRIMARY KEY REFERENCES requirement,note TEXT NOT NULL);
CREATE TABLE layout_en(block TEXT PRIMARY KEY REFERENCES pnr(block), title TEXT NOT NULL, summary TEXT NOT NULL, note TEXT);
CREATE TABLE hbf_feature(requirement TEXT PRIMARY KEY REFERENCES requirement,reference TEXT NOT NULL);
CREATE TABLE hbf_check(id TEXT PRIMARY KEY,requirement TEXT NOT NULL REFERENCES hbf_feature,
                       title TEXT NOT NULL,statement TEXT NOT NULL,
                       page INTEGER NOT NULL CHECK(page BETWEEN 1 AND 130),line INTEGER NOT NULL,
                       state TEXT NOT NULL CHECK(state IN ('tested','weak','older','no result','no test')));
CREATE INDEX hbf_check_req ON hbf_check(requirement);
CREATE TABLE hbf_source(id TEXT PRIMARY KEY,page INTEGER CHECK(page BETWEEN 1 AND 130),
                        section TEXT,category TEXT,kind TEXT);
CREATE VIEW hbf_inventory AS
 SELECT s.*,count(DISTINCT c.requirement) AS linked,
        group_concat(DISTINCT c.requirement) AS requirement_ids
 FROM hbf_source s LEFT JOIN candidate_link c ON s.id=c.source_id GROUP BY s.id;
CREATE VIEW hbf_requirements AS
 SELECT r.id,e.title,e.expectation,f.reference,r.ard,r.soc,r.subsystem,r.ip,r.verification,
        r.implementation,r.baseline,r.hbf_review,count(c.id) AS checks,
        count(CASE WHEN c.state='tested' THEN 1 END) AS tested,
        (SELECT count(DISTINCT s.id) FROM candidate_link l JOIN hbf_source s ON s.id=l.source_id
         WHERE l.requirement=r.id) AS source_entries
 FROM hbf_feature f JOIN requirement r ON f.requirement=r.id JOIN requirement_en e ON e.id=r.id
 LEFT JOIN hbf_check c ON c.requirement=f.requirement GROUP BY r.id;
CREATE TABLE register(name TEXT PRIMARY KEY, byte_offset INTEGER UNIQUE, size INTEGER, summary TEXT, source_line INTEGER, hbf_page INTEGER);
CREATE TABLE field(reg TEXT REFERENCES register, name TEXT, high INTEGER, low INTEGER, access TEXT, reset INTEGER, meaning TEXT, source_line INTEGER, hbf_page INTEGER, PRIMARY KEY(reg,name));
CREATE TABLE register_link(reg TEXT REFERENCES register, requirement TEXT REFERENCES requirement, PRIMARY KEY(reg,requirement));
CREATE TABLE hal(name TEXT PRIMARY KEY, address INTEGER, source_line INTEGER);
CREATE TABLE mailbox(name TEXT PRIMARY KEY, byte_offset INTEGER, address INTEGER, stride INTEGER, count INTEGER, data_type TEXT);
CREATE TABLE enum(name TEXT PRIMARY KEY, value INTEGER);
CREATE TABLE response(space TEXT, code INTEGER, info INTEGER, name TEXT PRIMARY KEY, action TEXT, requirement TEXT REFERENCES requirement);
CREATE TABLE irq(bit INTEGER PRIMARY KEY, cause TEXT);
CREATE TABLE register_en(name TEXT PRIMARY KEY REFERENCES register, summary TEXT NOT NULL);
CREATE TABLE response_en(name TEXT PRIMARY KEY REFERENCES response, title TEXT NOT NULL, action TEXT NOT NULL);
CREATE TABLE irq_en(bit INTEGER PRIMARY KEY REFERENCES irq, cause TEXT NOT NULL);
CREATE TABLE ucie_topic_en(prefix TEXT PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE run(suite TEXT, command TEXT, scope TEXT, passed INTEGER, failures INTEGER, digest TEXT, note TEXT);
CREATE TABLE document(id TEXT PRIMARY KEY, title TEXT, edition TEXT, pages INTEGER, sha256 TEXT, url TEXT);
CREATE TABLE nand_profile(id TEXT PRIMARY KEY REFERENCES requirement, name TEXT, basis TEXT, cell TEXT,
 die_label TEXT, page_bytes INTEGER, spare_bytes INTEGER, read_us REAL, read_basis TEXT, intent TEXT, missing TEXT);
CREATE TABLE profile_link(profile TEXT REFERENCES nand_profile, requirement TEXT REFERENCES requirement, PRIMARY KEY(profile,requirement));
CREATE TABLE profile_en(id TEXT PRIMARY KEY REFERENCES nand_profile, name TEXT NOT NULL,
 read_basis TEXT NOT NULL, missing TEXT NOT NULL);
CREATE TABLE ucie_section(id TEXT PRIMARY KEY, chapter TEXT, first_page INTEGER, last_page INTEGER,
 hits INTEGER, obligation INTEGER, guidance INTEGER, permission INTEGER, scope TEXT, topic TEXT, source_prefix TEXT);
CREATE TABLE section_link(section TEXT REFERENCES ucie_section, requirement TEXT REFERENCES requirement, PRIMARY KEY(section,requirement));
CREATE TABLE public_ref(id TEXT PRIMARY KEY,label TEXT,url TEXT);
CREATE TABLE requirement_ref(requirement TEXT REFERENCES requirement,ref TEXT, PRIMARY KEY(requirement,ref));
CREATE VIEW ucie_trace AS
 SELECT s.*,r.id AS requirement,r.ard,r.soc,r.subsystem,r.ip,r.verification,r.verification_status
 FROM ucie_section s LEFT JOIN section_link l ON s.id=l.section LEFT JOIN requirement r ON r.id=l.requirement;
CREATE VIEW proposal_status AS
 SELECT domain,ard,soc,count(*) AS total,sum(verification_status='planned') AS planned,
 sum(verification_status='blocked') AS blocked,sum(verification_status='conditional') AS conditional
 FROM requirement WHERE scope='proposal' GROUP BY domain,ard,soc;
CREATE VIEW soc_status AS
 SELECT domain, count(*) AS total, sum(implementation='full') AS implemented,
 sum(baseline='pass' AND implementation!='model') AS passed, sum(baseline='pass' AND implementation='model') AS model_pass,
 sum(baseline='gap') AS gap, sum(baseline='blocked') AS blocked, sum(baseline='deferred') AS deferred
 FROM requirement WHERE scope='baseline' GROUP BY domain;
CREATE VIEW trace AS
 SELECT r.*,p.id AS physical_id,p.block,l.status AS stage,p.stage AS historical_stage,p.impact,p.violations,p.frequency
 FROM requirement r JOIN physical_link l ON l.requirement=r.id JOIN pnr p ON p.id=l.pnr;
CREATE VIEW fw_status AS
 SELECT g.name AS reg, printf('0x%03X',g.byte_offset) AS offset_hex,g.summary,r.id AS requirement,r.title,r.implementation,
 r.baseline,r.hbf_review,r.observation,r.subsystem,r.ip,r.verification,n.page,r.scope,r.verification_status
 FROM register g JOIN register_link l ON l.reg=g.name JOIN requirement r ON r.id=l.requirement JOIN node n ON n.id=r.ip;
CREATE VIEW open_items AS
 SELECT id,title,subsystem,baseline,reason,observation,scope,verification_status FROM requirement
 WHERE scope='proposal' OR baseline!='pass' OR implementation='model' OR observation IS NOT NULL;
CREATE VIEW pnr_review AS
 SELECT p.id,p.block,p.stage,p.impact,group_concat(l.requirement) AS requirements
 FROM pnr p LEFT JOIN physical_link l ON l.pnr=p.id WHERE p.impact IS NOT NULL GROUP BY p.id;

-- Count requirements once, independent of the number of layout targets.
CREATE VIEW architecture_status AS
 SELECT g.ard,r.soc,g.question,r.scope,count(*) AS total,
        sum(r.verification_status='pass' AND r.implementation!='model') AS passed,
        sum(r.verification_status='pass' AND r.implementation='model') AS model_only,
        sum(r.verification_status='gap') AS needs_evidence,
        sum(r.verification_status='blocked') AS blocked,
        sum(r.verification_status='deferred') AS deferred,
        sum(r.verification_status='planned') AS planned,
        sum(r.verification_status='conditional') AS conditional
 FROM architecture_goal g JOIN requirement r ON r.ard=g.ard GROUP BY g.ard,r.soc,r.scope;
CREATE VIEW architecture_basis AS
 SELECT subject,group_concat(label,' / ') AS labels,group_concat(url,' ') AS urls
 FROM (SELECT subject,label,url FROM basis_link ORDER BY rowid) GROUP BY subject;
CREATE VIEW layout_history AS
 SELECT p.id,p.run,p.frequency,p.violations,p.report_line,
        (SELECT value FROM metadata WHERE key='repository') || '/blob/' ||
        (SELECT value FROM metadata WHERE key='review') || '/docs/layout_state.md#L' ||
        p.report_line AS report_url
 FROM pnr p;
CREATE TABLE followup(
 requirement TEXT PRIMARY KEY REFERENCES requirement,
 state TEXT NOT NULL CHECK(state IN ('Scenario passed','Partial')),
 summary TEXT NOT NULL, remaining TEXT NOT NULL, report TEXT NOT NULL);
-- One run may exercise several requirements. Count it once in the run ledger.
CREATE TABLE experiment(
 id TEXT PRIMARY KEY, run_date TEXT NOT NULL, platform TEXT NOT NULL, summary TEXT NOT NULL,
 passed INTEGER NOT NULL CHECK(passed>=0), total INTEGER NOT NULL CHECK(total>0 AND total>=passed),
 unit TEXT NOT NULL, report TEXT NOT NULL, log TEXT NOT NULL);
CREATE TABLE experiment_link(
 experiment TEXT REFERENCES experiment, requirement TEXT REFERENCES requirement,
 PRIMARY KEY(experiment,requirement));
CREATE VIEW requirement_run AS
 SELECT l.requirement,e.* FROM experiment e JOIN experiment_link l ON e.id=l.experiment;
CREATE TABLE fpga_run(
 id TEXT PRIMARY KEY, title TEXT NOT NULL, folder TEXT NOT NULL UNIQUE, bitstream_sha256 TEXT NOT NULL CHECK(length(bitstream_sha256)=64),
 setup_ns REAL NOT NULL,hold_ns REAL NOT NULL, route_report TEXT NOT NULL, timing_report TEXT NOT NULL, board_log TEXT,
 latest INTEGER NOT NULL CHECK(latest IN (0,1)),
 run_order INTEGER NOT NULL UNIQUE CHECK(run_order>0), clock_mhz INTEGER NOT NULL CHECK(clock_mhz>0));
CREATE UNIQUE INDEX one_latest_probe ON fpga_run(latest) WHERE latest;
CREATE TABLE fpga_case(
 requirement TEXT REFERENCES requirement, probe TEXT REFERENCES fpga_run,
 coverage TEXT NOT NULL CHECK(coverage IN ('Scenario','Component')),
 tested TEXT NOT NULL, remaining TEXT NOT NULL, PRIMARY KEY(requirement,probe));
CREATE VIEW fpga_evidence AS
 SELECT c.*, f.title,f.folder,f.setup_ns,f.hold_ns,f.bitstream_sha256,f.latest,
        f.route_report,f.timing_report,f.board_log,f.run_order,f.clock_mhz FROM fpga_case c JOIN fpga_run f ON f.id=c.probe;
CREATE VIEW fpga_status AS
 SELECT r.id,r.ard,r.soc,r.subsystem,r.ip,r.verification,r.verification_status,
        CASE WHEN max(CASE WHEN e.board_log IS NOT NULL THEN e.latest END)=1 THEN 'Latest board run'
             WHEN count(e.board_log)>0 THEN 'Earlier board run'
             WHEN count(e.probe)>0 THEN 'Build only' ELSE 'No board record' END AS fpga_status,
        count(e.board_log) AS board_runs, count(e.probe) AS builds,
        CASE WHEN max(e.board_log IS NOT NULL AND e.coverage='Scenario') THEN 'Scenario'
             WHEN count(e.board_log)>0 THEN 'Component' END AS strongest_coverage
 FROM requirement r LEFT JOIN fpga_evidence e ON e.requirement=r.id GROUP BY r.id;
CREATE TABLE physical_trial(
 name TEXT PRIMARY KEY, block TEXT NOT NULL, corner TEXT NOT NULL CHECK(corner IN ('SS','FF')),
 period_ps INTEGER NOT NULL CHECK(period_ps>0), setup_ps REAL NOT NULL, hold_ps REAL NOT NULL,
 drc INTEGER NOT NULL CHECK(drc>=0), electrical INTEGER NOT NULL CHECK(electrical>=0),
 result TEXT NOT NULL, selected INTEGER NOT NULL CHECK(selected IN (0,1)),
 report TEXT NOT NULL, routing_report TEXT NOT NULL,
 area_um2 REAL NOT NULL CHECK(area_um2>0), setup_tns_ps REAL NOT NULL CHECK(setup_tns_ps<=0));
CREATE UNIQUE INDEX selected_corner ON physical_trial(block,corner) WHERE selected;
-- Fixed detailed route with the original SDC reapplied at diagnostic periods.
-- Never combine samples from different layouts or use them as target results.
CREATE TABLE clock_sample(
 trial TEXT NOT NULL REFERENCES physical_trial, period_ps INTEGER NOT NULL CHECK(period_ps>0),
 setup_ps REAL NOT NULL, hold_ps REAL NOT NULL, setup_tns_ps REAL NOT NULL CHECK(setup_tns_ps<=0),
 PRIMARY KEY(trial,period_ps));
CREATE VIEW layout_window AS
 SELECT p.routing_report,c.period_ps,min(c.setup_ps) AS setup_ps,min(c.hold_ps) AS hold_ps,
        min(c.setup_ps)>=0 AND min(c.hold_ps)>=0 AS timing_met
 FROM clock_sample c JOIN physical_trial p ON c.trial=p.name
 GROUP BY p.routing_report,c.period_ps HAVING count(*)=2 AND count(distinct p.corner)=2;
-- The read plane is a child experiment. Keep the parent layout status separate.
CREATE TABLE trial_scope(block TEXT PRIMARY KEY, parent_block TEXT NOT NULL REFERENCES pnr(block));
CREATE VIEW linked_trial AS
 SELECT t.id AS requirement,t.block AS layout_target,p.* FROM physical_trial p
 JOIN trial_scope s ON p.block=s.block JOIN trace t ON t.block=s.parent_block;
CREATE VIEW blocker_review AS
 SELECT r.id,r.ard,r.soc,r.subsystem,r.ip,r.verification,r.scope,r.verification_status,
        coalesce(f.state,'Awaiting evidence') AS retest_status,f.summary AS measurement,
        coalesce(f.remaining,n.note) AS next_action,f.report
 FROM requirement r LEFT JOIN followup f ON f.requirement=r.id JOIN review_en n ON n.id=r.id
 WHERE r.verification_status='blocked';
CREATE VIEW architecture_trace AS
 SELECT r.ard,g.question,a.labels AS architecture_sources,a.urls AS architecture_links,g.acceptance AS architecture_pass_rule,
        r.soc,s.expectation AS soc_requirement,r.subsystem,u.title AS subsystem_name,
        u.expectation AS subsystem_requirement,b.labels AS subsystem_sources,b.urls AS subsystem_links,
        p.scenario,p.pass_rule AS subsystem_pass_rule,p.evidence AS evidence_to_save,
        r.id,r.ip,e.title AS ip_requirement,r.source_ref,f.labels AS ip_sources,f.urls AS source_links,
        r.verification,e.expectation AS ip_pass_rule,r.scope,r.verification_status,r.implementation,n.note AS verification_note,
        (SELECT count(*) FROM evidence v WHERE v.requirement=r.id) AS baseline_evidence_count,
        r.physical_id,r.block,r.stage,r.historical_stage,l.note AS physical_review,
        h.run AS historical_run,h.frequency AS historical_frequency,h.violations AS historical_violations,h.report_url,
        x.retest_status,x.measurement,x.next_action,x.report AS retest_report,
        (SELECT group_concat(id,' / ') FROM requirement_run t WHERE t.requirement=r.id) AS experiment_ids,
        (SELECT fpga_status FROM fpga_status f WHERE f.id=r.id) AS fpga_status,
        (SELECT group_concat(t.corner || ' ' || t.result || ' (' || t.name || ')', ' / ')
           FROM physical_trial t WHERE t.selected AND t.block=r.block) AS latest_layout
 FROM trace r JOIN architecture_goal g ON g.ard=r.ard
 JOIN architecture_en s ON s.id=r.soc JOIN architecture_en u ON u.id=r.subsystem
 JOIN subsystem_plan p ON p.subsystem=r.subsystem JOIN requirement_en e ON e.id=r.id
 JOIN architecture_basis a ON a.subject=r.ard JOIN architecture_basis b ON b.subject=r.subsystem
 JOIN architecture_basis f ON f.subject=r.ip JOIN layout_en l ON l.block=r.block
 JOIN layout_history h ON h.id=r.physical_id LEFT JOIN review_en n ON n.id=r.id
 LEFT JOIN blocker_review x ON x.id=r.id;


-- Concept-to-GDS is a second allocation tree. Only the reviewed IP ID crosses the boundary.
CREATE TABLE sdd_input(name TEXT PRIMARY KEY, state TEXT, note TEXT, locator TEXT);
CREATE TABLE sdd_ard(ard TEXT PRIMARY KEY, title TEXT, intent TEXT);
CREATE TABLE sdd_input_ard(name TEXT REFERENCES sdd_input, ard TEXT REFERENCES sdd_ard, PRIMARY KEY(name,ard));
CREATE TABLE sdd_soc(soc TEXT PRIMARY KEY, ard TEXT NOT NULL REFERENCES sdd_ard, title TEXT, requirement TEXT);
CREATE TABLE sdd_subsystem(subsystem TEXT PRIMARY KEY, soc TEXT NOT NULL REFERENCES sdd_soc,
 title TEXT, requirement TEXT, planned_target TEXT);
CREATE TABLE sdd_work(id TEXT PRIMARY KEY REFERENCES requirement, design_impl TEXT NOT NULL,
 design_result TEXT NOT NULL, approval TEXT, proposed_owner TEXT, activity TEXT, next_action TEXT,
 verification_plan TEXT, external_task TEXT);
CREATE TABLE sdd_allocation(id TEXT REFERENCES sdd_work, subsystem TEXT REFERENCES sdd_subsystem,
 role TEXT NOT NULL CHECK(role IN ('primary','shared')), PRIMARY KEY(id,subsystem));
CREATE UNIQUE INDEX sdd_primary ON sdd_allocation(id) WHERE role='primary';
CREATE TABLE sdd_condition(id TEXT REFERENCES sdd_work, condition_id TEXT, statement TEXT, result TEXT,
 basis TEXT, PRIMARY KEY(id,condition_id));
CREATE TABLE sdd_issue(id TEXT, condition_id TEXT, issue_id TEXT, description TEXT, required_tests TEXT,
 PRIMARY KEY(id,condition_id,issue_id), FOREIGN KEY(id,condition_id) REFERENCES sdd_condition);
CREATE TABLE sdd_operation(step TEXT PRIMARY KEY, operation TEXT, stage TEXT, id TEXT, condition_id TEXT,
 check_text TEXT, control_path TEXT, line INTEGER, FOREIGN KEY(id,condition_id) REFERENCES sdd_condition);
CREATE TABLE sdd_guide(guide TEXT PRIMARY KEY, title TEXT, summary TEXT, sources TEXT);
CREATE TABLE sdd_instruction(guide TEXT REFERENCES sdd_guide, seq INTEGER, title TEXT, instruction TEXT,
 source TEXT, PRIMARY KEY(guide,seq));
CREATE TABLE sdd_fw(id TEXT REFERENCES sdd_work, guide TEXT REFERENCES sdd_guide, PRIMARY KEY(id,guide));
CREATE TABLE sdd_symbol(symbol TEXT PRIMARY KEY, id TEXT REFERENCES sdd_work, space TEXT, location TEXT,
 access TEXT, reset_value TEXT, effect TEXT, caution TEXT, source TEXT, declaration TEXT);
CREATE TABLE sdd_guide_symbol(guide TEXT REFERENCES sdd_guide, symbol TEXT REFERENCES sdd_symbol, PRIMARY KEY(guide,symbol));
CREATE TABLE sdd_layout(id TEXT REFERENCES sdd_work, path TEXT, block TEXT REFERENCES pnr(block), relation TEXT,
 PRIMARY KEY(id,path,block));
CREATE TABLE sdd_artifact(path TEXT PRIMARY KEY, sha256 TEXT NOT NULL);
CREATE TABLE sdd_graph_feature(id TEXT PRIMARY KEY REFERENCES hbf_feature, state TEXT NOT NULL);
CREATE TABLE sdd_graph_check(id TEXT PRIMARY KEY REFERENCES hbf_check, state TEXT NOT NULL);

CREATE VIEW sdd_path AS
 SELECT l.id, l.role, a.ard, a.title AS goal, a.intent, s.soc, s.title AS spec, s.requirement AS soc_requirement,
        b.subsystem, b.title, b.requirement AS subsystem_requirement, b.planned_target
 FROM sdd_allocation l JOIN sdd_subsystem b USING(subsystem) JOIN sdd_soc s USING(soc) JOIN sdd_ard a USING(ard);
CREATE VIEW sdd_check_diff AS
 SELECT c.requirement AS id, c.id AS check_id, c.title, c.page, c.state AS lab, g.state AS design_graph
 FROM hbf_check c JOIN sdd_graph_check g USING(id) WHERE c.state<>g.state;
CREATE VIEW sdd_status AS
 SELECT r.id, r.domain, e.title, r.scope, r.ard, r.soc, r.subsystem, r.ip, r.verification,
        CASE WHEN w.id IS NULL THEN 'proposal' ELSE 'linked' END AS link_state,
        p.ard AS design_ard, p.soc AS design_soc, p.subsystem AS design_subsystem,
        r.implementation, r.verification_status, w.design_impl, w.design_result, w.approval,
        w.proposed_owner, w.activity, w.next_action, w.verification_plan, w.external_task,
        r.hbf_review AS lab, g.state AS design_graph,
        CASE WHEN g.state IS NULL THEN NULL ELSE g.state<>r.hbf_review END AS feature_diff,
        (SELECT count(*) FROM sdd_check_diff c WHERE c.id=r.id) AS check_diffs,
        (SELECT count(*) FROM sdd_condition c WHERE c.id=r.id) AS conditions,
        (SELECT count(*) FROM sdd_condition c WHERE c.id=r.id AND result='pass') AS passed,
        (SELECT count(*) FROM evidence x WHERE x.requirement=r.id) AS evidence_rows
 FROM requirement r JOIN requirement_en e USING(id) LEFT JOIN sdd_work w USING(id)
 LEFT JOIN sdd_path p ON p.id=r.id AND p.role='primary' LEFT JOIN sdd_graph_feature g ON g.id=r.id;
CREATE VIEW sdd_progress AS
 SELECT domain, count(*) AS total, sum(link_state='linked') AS linked, sum(link_state='proposal') AS proposed,
        sum(link_state='linked' AND implementation<>'model') AS hardware,
        sum(link_state='linked' AND implementation='full') AS implemented,
        sum(link_state='linked' AND implementation<>'model' AND verification_status='pass') AS verified,
        sum(link_state='linked' AND verification_status='blocked') AS blocked,
        sum(approval IS NOT NULL) AS approval_records, sum(coalesce(feature_diff,0)) AS feature_diffs,
        sum(check_diffs) AS check_diffs FROM sdd_status GROUP BY domain;
CREATE VIEW sdd_evidence AS
 SELECT c.id, c.condition_id, c.result, e.evaluated_under, e.run, e.test, e.outcome, e.command, e.path, a.sha256
 FROM sdd_condition c JOIN evidence e ON e.requirement=c.id AND e.condition=c.condition_id
 JOIN sdd_artifact a ON a.path=e.path;
CREATE VIEW sdd_source AS
 SELECT 'implementation' AS kind, s.requirement AS id, s.path, s.line,
        repo.value||'/blob/'||d.value||'/'||s.path||'#L'||s.line AS url
 FROM source_line s JOIN metadata repo ON repo.key='repository' JOIN metadata d ON d.key='design'
 UNION ALL
 SELECT DISTINCT 'evidence', e.id, e.path, NULL, repo.value||'/blob/'||d.value||'/'||e.path
 FROM sdd_evidence e JOIN metadata repo ON repo.key='repository' JOIN metadata d ON d.key='sdd_revision';

-- V8 compares observed inputs and runs with a frozen acceptance baseline.
CREATE TABLE v8_revision(repo TEXT PRIMARY KEY, baseline TEXT NOT NULL, revision TEXT NOT NULL);
CREATE TABLE v8_change(repo TEXT REFERENCES v8_revision, path TEXT, status TEXT NOT NULL, PRIMARY KEY(repo,path));
CREATE TABLE v8_unmapped(repo TEXT, path TEXT, reason TEXT, FOREIGN KEY(repo,path) REFERENCES v8_change);
CREATE TABLE v8_decision(id TEXT PRIMARY KEY REFERENCES requirement, state TEXT NOT NULL
 CHECK(state IN ('required','review','covered','unchanged')), expected INTEGER, unmapped_condition INTEGER);
CREATE TABLE v8_impact(id TEXT REFERENCES v8_decision, repo TEXT, path TEXT, kind TEXT, detail TEXT,
 PRIMARY KEY(id,repo,path,kind,detail), FOREIGN KEY(repo,path) REFERENCES v8_change);
CREATE TABLE v8_result(id TEXT REFERENCES v8_decision, repo TEXT, path TEXT, run TEXT, condition_id TEXT,
 test TEXT, outcome TEXT, validity TEXT, sha256 TEXT CHECK(length(sha256)=64),
 FOREIGN KEY(repo,path) REFERENCES v8_change);
CREATE TABLE v8_pending(id TEXT REFERENCES v8_decision, condition_id TEXT, run TEXT, test TEXT,
 PRIMARY KEY(id,condition_id,run,test), FOREIGN KEY(id,condition_id) REFERENCES sdd_condition);
CREATE INDEX v8_by_test ON v8_result(id,condition_id);
CREATE VIEW v8_status AS
 SELECT d.*, r.domain, r.scope, r.verification_status AS baseline_verdict,
        CASE d.state WHEN 'required' THEN 1 WHEN 'covered' THEN 0 END AS rerun_required,
        (SELECT count(*) FROM v8_impact i WHERE i.id=r.id) AS reasons,
        (SELECT count(*) FROM v8_result v WHERE v.id=r.id) AS result_links,
        (SELECT count(*) FROM v8_pending p WHERE p.id=r.id) AS pending
 FROM v8_decision d JOIN requirement r USING(id);
CREATE VIEW v8_queue AS
 SELECT s.*, r.ard,r.soc,r.subsystem,r.design_ard,r.design_soc,r.design_subsystem,
        r.proposed_owner,r.next_action FROM v8_status s JOIN sdd_status r USING(id)
 WHERE s.state<>'unchanged';

-- V8.1 keeps incoming IDs outside the approved IP denominator.
CREATE TABLE sync_snapshot(fingerprint TEXT PRIMARY KEY, synced_at TEXT NOT NULL, shared_ips INTEGER NOT NULL);
CREATE TABLE sync_source(repo TEXT PRIMARY KEY, source_commit TEXT NOT NULL, catalog_commit TEXT NOT NULL, projection_sha256 TEXT NOT NULL);
CREATE TABLE sync_requirement(id TEXT PRIMARY KEY, scope TEXT NOT NULL, title TEXT, method TEXT NOT NULL, pending TEXT NOT NULL);
CREATE TABLE sync_version(id TEXT REFERENCES sync_requirement, repo TEXT REFERENCES sync_source, version INTEGER NOT NULL,
 commit_sha TEXT NOT NULL, committed_at TEXT NOT NULL, change_kind TEXT NOT NULL, fields TEXT NOT NULL, content_sha256 TEXT,
 PRIMARY KEY(id,repo,version));
CREATE TABLE sync_mapping(id TEXT REFERENCES sync_requirement, target TEXT NOT NULL, relation TEXT NOT NULL,
 PRIMARY KEY(id,target,relation));
CREATE TABLE sync_difference(id TEXT REFERENCES sync_requirement, field TEXT, knowledge TEXT, design TEXT,
 PRIMARY KEY(id,field));
CREATE VIEW sync_pending AS SELECT * FROM sync_requirement WHERE pending <> '';
CREATE VIEW sync_current AS SELECT * FROM sync_version v WHERE version=(
 SELECT max(version) FROM sync_version WHERE id=v.id AND repo=v.repo);

-- Design decisions are independent of the four-level requirement hierarchy.
CREATE TABLE micro_architecture(
 id TEXT PRIMARY KEY REFERENCES node, title TEXT NOT NULL, interface TEXT NOT NULL,
 data_flow TEXT NOT NULL, control_review TEXT NOT NULL, reference TEXT NOT NULL,
 state TEXT NOT NULL CHECK(state IN ('draft','proposed')),
 revision TEXT NOT NULL CHECK(length(revision)=64));
CREATE TABLE ma_allocation(
 requirement TEXT NOT NULL REFERENCES requirement, plan TEXT NOT NULL REFERENCES micro_architecture,
 role TEXT NOT NULL CHECK(role IN ('primary','shared','proposed')), basis TEXT NOT NULL,
 PRIMARY KEY(requirement,plan));
CREATE UNIQUE INDEX ma_owner ON ma_allocation(requirement) WHERE role!='shared';
CREATE INDEX ma_members ON ma_allocation(plan,requirement);

-- The same plan may span IPs. Always retain the IP key on downstream facts.
CREATE VIEW ma_rtl AS
 SELECT a.plan,a.requirement,r.ip,s.path,s.line,s.url,r.implementation,r.verification
 FROM ma_allocation a JOIN requirement r ON r.id=a.requirement
 JOIN sdd_source s ON s.id=a.requirement AND s.kind='implementation' AND s.path GLOB 'rtl/*.sv';
CREATE VIEW ma_evidence AS
 SELECT a.plan,a.requirement,r.verification,e.condition_id,e.result,e.evaluated_under,
        e.run,e.test,e.outcome,e.path,e.sha256
 FROM ma_allocation a JOIN requirement r ON r.id=a.requirement JOIN sdd_evidence e ON e.id=r.id;
CREATE VIEW ma_physical AS
 SELECT a.plan,a.requirement,t.verification,t.physical_id,t.block,t.stage,t.historical_stage,
        t.historical_run,t.report_url,t.physical_review,t.latest_layout
 FROM ma_allocation a JOIN architecture_trace t ON t.id=a.requirement;
CREATE VIEW ma_trace AS
 SELECT r.ard,r.soc,r.subsystem,r.ip,a.requirement,a.plan,a.role,a.basis,m.state AS plan_state,
        m.revision,r.implementation,
        (SELECT count(*) FROM ma_rtl i WHERE i.plan=a.plan AND i.requirement=r.id) AS rtl_anchors,
        r.verification,r.verification_status,s.passed,s.conditions,s.evidence_rows,v.state AS revalidation,
        (SELECT count(*) FROM physical_link p WHERE p.requirement=r.id) AS physical_targets
 FROM ma_allocation a JOIN micro_architecture m ON a.plan=m.id
 JOIN requirement r ON r.id=a.requirement JOIN sdd_status s ON s.id=r.id JOIN v8_status v ON v.id=r.id;
