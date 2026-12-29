-- Which HBF requirements still have a blocker?
SELECT f.id,f.title,n.note,f.ard,f.soc,f.subsystem,f.ip,f.verification
FROM hbf_requirements f JOIN review_en n USING(id)
WHERE f.baseline='blocked' ORDER BY f.id;

-- How much evidence do we have for sustained bandwidth?
SELECT id,title,page,line,state FROM hbf_check WHERE requirement='need/rate' ORDER BY line,id;

-- Which source entries still need a decision?
SELECT id,page,section,category,kind FROM hbf_inventory WHERE linked=0 ORDER BY page,id;

-- Which registers affect page retries, and which blocks implement them?
SELECT DISTINCT f.reg,r.summary,t.id,e.title,t.baseline,t.block,t.stage
FROM fw_status f JOIN register_en r ON f.reg=r.name JOIN trace t ON t.id=f.requirement
JOIN requirement_en e ON e.id=t.id WHERE f.reg='RDCFG' ORDER BY t.id,t.block;

-- What should firmware do for each meaning of 0x4?
SELECT r.space,r.name,e.title,e.action FROM response r JOIN response_en e USING(name)
WHERE r.code=4 ORDER BY r.space;

-- 기준선에서 설계 영역별 구현과 검증의 분모를 확인한다.
SELECT * FROM soc_status ORDER BY domain;

-- FW가 만나는 차단 항목과 새로운 관찰을 찾는다.
SELECT reg, offset_hex, requirement, title, baseline, observation, page
FROM fw_status WHERE baseline = 'blocked' OR observation IS NOT NULL
ORDER BY reg, requirement;

-- 현재 HBF 검토 상태를 구분해 집계한다.
SELECT hbf_review, COUNT(*) FROM requirement
WHERE domain='HBF' GROUP BY hbf_review;

-- 명령 공간에 따라 달라지는 코드 의미를 확인한다.
SELECT * FROM response WHERE code=4;

-- 인터럽트 처리가 다른 필드를 찾는다.
SELECT reg,name,high,low,access,reset,meaning FROM field
WHERE access IN ('W0C','W1C','W1S') ORDER BY reg;

-- 변경 영향과 과거 배선 결과를 함께 비교한다.
SELECT * FROM pnr_review ORDER BY block;
SELECT ard,soc,subsystem,ip,verification,baseline,block,stage,impact
FROM trace WHERE id='nand/N30';

-- 관련 시험 기록을 찾는다.
SELECT condition,test,outcome,command,path FROM evidence WHERE requirement='ucie/1014';
SELECT suite,command,scope,passed,failures,note FROM run ORDER BY suite,scope;

-- 신규 검증 계획과 NAND 후보별 차단 원인을 분리한다.
SELECT * FROM proposal_status ORDER BY ard;
SELECT l.profile,n.read_us,n.read_basis,r.id,r.title,r.reason
FROM profile_link l JOIN nand_profile n ON l.profile=n.id
JOIN requirement r ON r.id=l.requirement
WHERE r.verification_status='blocked' ORDER BY l.profile,r.id;

-- UCIe 규격에서 시험과 물리 단계로 이동한다.
SELECT u.id,u.first_page,t.ard,t.soc,t.subsystem,t.ip,t.verification,
       t.verification_status,t.block,t.stage,t.historical_stage
FROM ucie_trace u JOIN trace t ON u.requirement=t.id WHERE u.id='3.7';
SELECT chapter,scope,count(*) AS needs_review
FROM ucie_trace WHERE requirement IS NULL GROUP BY chapter,scope;

-- 해당 CSR과 연결된 신규 요구만 확인한다.
SELECT reg,requirement,title,verification_status,page FROM fw_status
WHERE scope='proposal' AND reg='RDCFG';

-- Count each IP once for each goal. A model result has its own column.
SELECT * FROM architecture_status ORDER BY ard;

-- Read the subsystem acceptance test and each connected block's review.
SELECT ard,soc,subsystem,subsystem_pass_rule,ip,verification,ip_pass_rule,
       verification_status,block,stage,historical_stage,physical_review
FROM architecture_trace WHERE id='nand/N30' ORDER BY block;

-- Look up each original reference for one complete path.
SELECT subject,label,url FROM basis_link
WHERE subject IN ('ARD-03','SS-ECC','IP-nand-N30') ORDER BY subject,rowid;

-- Which tests changed our understanding of the 28 original blockers?
SELECT id,ard,subsystem,verification_status,retest_status,measurement,next_action,report
FROM blocker_review ORDER BY report IS NULL,scope,id;

-- Check timing and electrical limits independently of the detailed route.
SELECT block,corner,period_ps,setup_ps,hold_ps,drc,electrical,result,report,routing_report
FROM physical_trial WHERE selected ORDER BY block,corner DESC;

-- Count a hardware decision once, even when an IP serves several subsystems.
SELECT domain, hardware, implemented, verified, blocked, proposed, approval_records
FROM sdd_progress ORDER BY domain;

-- Resolve a firmware access to both allocation trees and its outstanding conditions.
SELECT f.symbol, f.access, f.location, r.ard, r.soc, r.subsystem,
       p.role, p.ard AS design_ard, p.soc AS design_soc, p.subsystem AS design_subsystem,
       r.id, c.condition_id, c.result, r.next_action
FROM sdd_symbol f JOIN sdd_status r USING(id) JOIN sdd_path p USING(id)
LEFT JOIN sdd_condition c USING(id)
WHERE f.symbol='DMA_DONE' ORDER BY p.role, c.condition_id;

-- A recorded test outcome is narrower than the IP decision.
SELECT c.id, c.condition_id, c.result, e.run, e.test, e.outcome, e.path, e.sha256
FROM sdd_condition c LEFT JOIN sdd_evidence e USING(id,condition_id)
WHERE c.id='nand/N30' ORDER BY c.condition_id,e.run,e.test;

-- The graph and lab snapshot use separate test configurations.
SELECT id, check_id, lab, design_graph, page FROM sdd_check_diff ORDER BY id,check_id;

-- Decision counts have an IP denominator, even if a run has many test cases.
SELECT scope, state, count(*) AS requirements FROM v8_status GROUP BY scope,state;
SELECT id, domain, subsystem, state, baseline_verdict, pending FROM v8_queue ORDER BY id;
SELECT repo, path, kind, detail FROM v8_impact WHERE id='nand/N30';
SELECT run, condition_id, test, outcome, validity, sha256 FROM v8_result WHERE id='nand/N30';
SELECT * FROM v8_unmapped ORDER BY repo,path;

-- Which design paths did the KV260 probe exercise?
SELECT r.ard,r.soc,r.subsystem,r.ip,r.verification,r.verification_status,
       e.id,e.platform,e.passed,e.total,e.unit,e.log
FROM requirement_run e JOIN requirement r ON r.id=e.requirement
WHERE e.id='DIR-KV260' ORDER BY r.ard,r.ip;

-- Compare timing and area across revisions of the read directory.
SELECT name,corner,period_ps,setup_ps,hold_ps,setup_tns_ps,area_um2,
       drc,electrical,result,selected,report
FROM physical_trial WHERE block='hbf_rd_dir' ORDER BY corner DESC,setup_ps DESC;

-- Count IPs once across all physical runs.
SELECT fpga_status, COUNT(*) AS requirements
FROM fpga_status GROUP BY fpga_status;

-- Inspect physical observations and the corresponding review path.
SELECT s.ard, s.subsystem, s.ip, s.verification, e.probe, e.coverage,
       e.tested, e.remaining, e.board_log
FROM fpga_status AS s JOIN fpga_evidence AS e ON e.requirement=s.id
WHERE e.latest=1 ORDER BY s.id;

-- Keep non-target periods separate from the 900 ps scorecard.
SELECT routing_report, MIN(period_ps) AS first_passing_sample_ps
FROM layout_window WHERE timing_met=1 GROUP BY routing_report;

-- V8.1 publication, current versions and mapping decisions
SELECT * FROM sync_snapshot;
SELECT * FROM sync_source ORDER BY repo;
SELECT * FROM sync_pending ORDER BY id;
SELECT * FROM sync_difference ORDER BY id,field;
SELECT * FROM sync_current WHERE id='sys/S31' ORDER BY repo;
SELECT repo,version,change_kind,commit_sha,fields FROM sync_version
 WHERE id='sys/S31' ORDER BY repo,version;
SELECT r.id,r.scope,r.method,m.relation,m.target
 FROM sync_requirement r LEFT JOIN sync_mapping m USING(id)
 WHERE r.id='sys/S31' ORDER BY m.relation,m.target;
