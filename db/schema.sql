PRAGMA foreign_keys = ON;
PRAGMA user_version = 4;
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
CREATE VIEW architecture_trace AS
 SELECT r.ard,g.question,a.labels AS architecture_sources,a.urls AS architecture_links,g.acceptance AS architecture_pass_rule,
        r.soc,s.expectation AS soc_requirement,r.subsystem,u.title AS subsystem_name,
        u.expectation AS subsystem_requirement,b.labels AS subsystem_sources,b.urls AS subsystem_links,
        p.scenario,p.pass_rule AS subsystem_pass_rule,p.evidence AS evidence_to_save,
        r.id,r.ip,e.title AS ip_requirement,r.source_ref,f.labels AS ip_sources,f.urls AS source_links,
        r.verification,e.expectation AS ip_pass_rule,r.scope,r.verification_status,r.implementation,n.note AS verification_note,
        (SELECT count(*) FROM evidence v WHERE v.requirement=r.id) AS baseline_evidence_count,
        r.physical_id,r.block,r.stage,r.historical_stage,l.note AS physical_review,
        h.run AS historical_run,h.frequency AS historical_frequency,h.violations AS historical_violations,h.report_url
 FROM trace r JOIN architecture_goal g ON g.ard=r.ard
 JOIN architecture_en s ON s.id=r.soc JOIN architecture_en u ON u.id=r.subsystem
 JOIN subsystem_plan p ON p.subsystem=r.subsystem JOIN requirement_en e ON e.id=r.id
 JOIN architecture_basis a ON a.subject=r.ard JOIN architecture_basis b ON b.subject=r.subsystem
 JOIN architecture_basis f ON f.subject=r.ip JOIN layout_en l ON l.block=r.block
 JOIN layout_history h ON h.id=r.physical_id LEFT JOIN review_en n ON n.id=r.id;
