"""Join a pinned Concept-to-GDS review to this space. No network or raw PDF needed."""
import argparse
from contextlib import closing
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import sqlite3
import subprocess

from import_design import snapshot

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SNAPSHOT = DATA / "sdd.json"
MAPPING = "ontology/mapping/"
DATABASE = MAPPING + "trace.sqlite"
GRAPH = "ontology/graph.json"
DESIGN_INPUTS = ("rtl", "sw", "tb", "results", "docs/design", "docs/layout_state.md",
                 MAPPING+"mapwork/ac/runs", MAPPING+"generated/code/checks")
# The projection contains project decisions and metadata, not the vendor document corpus.
QUERIES = {
    "sdd_input": "select input_name,state,note,locator from sdd_input order by 1",
    "sdd_ard": "select ard_id,title,intent from sdd_ard order by 1",
    "sdd_input_ard": "select input_name,ard_id from sdd_input_ard order by 1,2",
    "sdd_soc": "select soc_id,ard_id,title,requirement from sdd_soc order by 1",
    "sdd_subsystem": "select subsystem_id,soc_id,title,requirement,planned_target from sdd_subsystem order by 1",
    "sdd_work": """select ip_id,implementation_state,verification_state,approval,proposed_owner,
                    activity,next_action,verification_plan,external_task from sdd_ip order by 1""",
    "sdd_allocation": "select criterion_id,subsystem_id,role from sdd_allocation order by 1,2",
    "sdd_condition": "select criterion_id,condition_id,statement,result,basis from acceptance_item order by 1,2",
    "sdd_issue": "select criterion_id,condition_id,issue_id,issue,required_tests from sdd_issue order by 1,2",
    "sdd_operation": """select step_id,operation,stage,criterion_id,condition_id,check_text,control_path,
                            line_number from sdd_step order by 1""",
    "sdd_guide": "select id,title,summary,sources from fw_guide order by 1",
    "sdd_instruction": "select guide,seq,title,instruction,source from fw_step order by 1,2",
    "sdd_fw": "select ip_id,guide from fw_requirement order by 1,2",
    "sdd_symbol": """select symbol,ip_id,space,location,access,reset_value,effect,caution,source,declaration
                        from fw_register order by 1""",
    "sdd_guide_symbol": "select guide,symbol from fw_reference order by 1,2",
    "sdd_layout": "select criterion_id,source_path,block,relation from sdd_layout_link order by 1,2,3",
}


def require(ok, why):
    if not ok:
        raise ValueError(why)


def read(name):
    return json.loads((DATA / name).read_text())


def fingerprint(obj):
    return sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def capture(repo, rev):
    require(re.fullmatch("[0-9a-f]{40}", rev), "Use the full Git commit ID")
    def git(*args):
        return subprocess.check_output(["git", "-C", repo, *args])

    def blob(path):
        return git("show", rev + ":" + path)

    # Compare criteria, citations, code line hashes, evidence records and layout snapshots.
    # A changed baseline requires review via the original importers, never an implicit upgrade.
    design = read("design.json")
    changed = git("diff","--name-only",design["review"],rev,"--",*DESIGN_INPUTS)
    require(not changed, "Review changed design inputs before linking this version\n"+changed.decode())
    imported = snapshot(repo, rev)
    require(imported == dict(design, review=rev), "Design review changed. Reconcile the two baselines first.")
    raw = blob(DATABASE)
    graph = blob(GRAPH)
    manifest = {line[66:]: line[:64] for line in blob(MAPPING+"SHA256SUMS").decode().splitlines()}
    digest = sha256(raw).hexdigest()
    require(manifest.get("trace.sqlite") == digest, "trace.sqlite manifest mismatch")
    result = dict(revision=rev, trace_sha256=digest, graph_sha256=sha256(graph).hexdigest(),
                  baseline_sha256=fingerprint(design), tables={})
    tables = result["tables"]
    with closing(sqlite3.connect(":memory:")) as db:
        db.deserialize(raw)
        db.execute("pragma trusted_schema=off")
        db.execute("pragma query_only=on")
        meta = dict(db.execute("select key,value from metadata"))
        require(meta["repo"] == design["repository"] and meta["sha"] == design["design"], "Wrong design")
        for name, sql in QUERIES.items():
            tables[name] = [list(r) for r in db.execute(sql)]
        files = {}
        for path, expected in db.execute("select distinct path,sha256 from sdd_proof order by path"):
            key = MAPPING + path if path.startswith(("generated/", "mapwork/")) else path
            actual = sha256(blob(key)).hexdigest()
            require(expected is None or actual == expected, f"Evidence digest mismatch {key}")
            files[key] = actual
        tables["sdd_artifact"] = [[k,v] for k,v in sorted(files.items())]

    objects = json.loads(graph)["objects"]
    needs = {r["id"]:r for r in objects if r["type"]=="need"}
    clauses = {r["name"]:r for r in objects if r["type"]=="clause"}
    features = {f["id"]:f for f in read("hbf_checks.json")["features"]}
    require(needs.keys()==features.keys(), "HBF feature IDs changed")
    checks = []
    for k, f in sorted(features.items()):
        require(sorted(needs[k]["statements"])==sorted(c["id"] for c in f["checks"]), "HBF allocation changed "+k)
        for c in f["checks"]:
            q = clauses[c["id"]]
            require((q["text"],q["line"])==(c["statement"],c["line"]), "HBF definition changed "+c["id"])
            checks.append([c["id"],q["state"]])
    require(len(checks)==len(clauses), "Incomplete HBF check inventory")
    tables["sdd_graph_feature"] = [[k,n["state"]] for k,n in sorted(needs.items())]
    tables["sdd_graph_check"] = sorted(checks)
    return result


def populate(db, design):
    saved = read("sdd.json")
    require(fingerprint(design)==saved["baseline_sha256"], "SDD baseline changed, run the cross-repository check")
    for field in ("revision","trace_sha256","graph_sha256"):
        db.execute("insert into metadata values(?,?)", ("sdd_"+field, saved[field]))
    allowed = [*QUERIES, "sdd_artifact", "sdd_graph_feature", "sdd_graph_check"]
    require(set(allowed)==saved["tables"].keys(), "Unrecognized SDD snapshot")
    for name in allowed:
        records = saved["tables"][name]
        columns = ",".join("?" for _ in records[0])
        db.executemany(f"insert into {name} values ({columns})", records)


def check(db):
    saved = read("sdd.json")
    meta = dict(db.execute("select key,value from metadata"))
    for field in ("revision","trace_sha256","graph_sha256"):
        require(meta["sdd_"+field]==saved[field], "Incorrect SDD pin "+field)
    for name, records in saved["tables"].items():
        require(name in {*QUERIES,"sdd_artifact","sdd_graph_feature","sdd_graph_check"}, "Unknown SDD table")
        require([list(r) for r in db.execute(f"select * from {name} order by rowid")]==records, "Stale "+name)
    def count(sql):
        return db.execute("select count(*) from "+sql).fetchone()[0]
    require(count("sdd_status")==count("requirement"), "More than one decision per IP")
    require(not count("""sdd_status where (scope='baseline') != (link_state='linked')
            or (scope='baseline' and (implementation is not design_impl or verification_status is not design_result))"""),
            "Missing peer or inconsistent decision")
    require(not count("""sdd_work w where (w.design_result='pass' and not exists (select 1 from sdd_condition c where c.id=w.id))
                          or not exists (select 1 from sdd_allocation a where a.id=w.id and role='primary')"""),
            "Missing primary assignment or pass without conditions")
    require(count("sdd_evidence")==count("evidence"), "Unresolved evidence")
    require(count("sdd_graph_check")==count("hbf_check") and count("sdd_graph_feature")==count("hbf_feature"),
            "Incomplete HBF comparison")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["sync","check"])
    parser.add_argument("repository",type=Path)
    parser.add_argument("--revision", help="Explicit 40-character Git revision for sync")
    args = parser.parse_args()
    if args.action=="sync" and not args.revision:
        parser.error("sync requires --revision")
    if args.action=="check" and args.revision:
        parser.error("check uses the saved revision")
    rev = args.revision or read("sdd.json")["revision"]
    current = capture(args.repository, rev)
    if args.action=="sync":
        SNAPSHOT.write_text(json.dumps(current,ensure_ascii=False,indent=1)+"\n")
    else:
        require(current==read("sdd.json"), "SDD snapshot differs from the pinned Git objects")
        changed = subprocess.check_output(["git","-C",args.repository,"diff","--name-only",rev,"HEAD","--",
                    DATABASE, GRAPH, *DESIGN_INPUTS],text=True)
        require(not changed, "Design inputs changed since this review. Reassess evidence for\n"+changed)
    print(f"{rev[:12]} · {len(current['tables']['sdd_work'])} IP checks · {len(current['tables']['sdd_condition'])} conditions")


def outputs(db):
    """Publish one primary decision per requirement. Keep the secondary paths in the detail pages."""
    cursor = db.cursor()
    cursor.row_factory = sqlite3.Row
    def rows(sql,*keys):
        return cursor.execute(sql,keys).fetchall()

    root = ROOT/"wiki"
    meta = dict(rows("select key,value from metadata"))
    rev, repo = meta["sdd_revision"], meta["repository"]
    summary = [
        "# SDD · SoC Knowledge Space ↔ Concept to GDS",
        f"[Design review {rev[:8]}]({repo}/tree/{rev}/ontology/mapping) · "
        f"[RTL {meta['design'][:8]}]({repo}/tree/{meta['design']}) · "
        "[Dashboard](../index.html#sdd/sys/S31) · [CSV](sdd.csv) · [SQLite](../db/README.md) · [운영과 판정 기준](SDD-workflow.md)",
        "Each linked IP has one decision. The repositories’ architecture paths are independent. "
        "The hardware denominator keeps deferred items, excludes the model-only item and leaves proposals separate. "
        "A passing check or previous layout run does not grant product approval.",
        "| Area | Linked | Proposed | HW | Implemented | Verified | Blocked | Approval records |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    stats = rows("select * from sdd_progress order by domain")
    def metrics(label, group):
        return "| " + " | ".join([label]+[str(sum(x[k] for x in group)) for k in
            ("linked","proposed","hardware","implemented","verified","blocked","approval_records")])+" |"
    for r in stats:
        summary.append(metrics(f"[{r['domain']}](sdd/{r['domain']}.md)",[r]))
    summary.append(metrics("**Total**",stats))
    summary += ["", "## HBF review differences", "",
        "Compare the Knowledge Space lab snapshot with the design graph. Both are observations. "
        "The acceptance review is a third record. Check the build and test inputs before resolving a difference. "
        "Open the IP to see individual check IDs.", "",
        "| IP | Lab | Design graph | Different checks | Acceptance review |", "|---|---|---|---:|---|"]
    out, pages = {}, {}
    csv_file = io.StringIO()
    writer = csv.writer(csv_file, lineterminator="\n")
    fields = "id domain link_state ard soc subsystem ip verification design_ard design_soc design_subsystem implementation verification_status conditions passed evidence_rows lab design_graph check_diffs approval".split()
    writer.writerow(fields+["shared_subsystems","guides","steps","issues","design_review"])
    for r in rows("select * from sdd_status order by domain,id"):
        k, area, ip = r["id"], r["domain"], r["ip"]
        anchor = ip.lower()
        def linked(table, col):
            return ", ".join(x[0] for x in rows(f"select distinct {col} from {table} where id=? order by 1", k))
        paths = rows("select * from sdd_path where id=? order by role,subsystem", k)
        guides, issues = linked("sdd_fw","guide"), linked("sdd_issue","issue_id")
        steps = rows("""select o.step,o.operation,o.check_text,c.result from sdd_operation o
                        join sdd_condition c using(id,condition_id) where id=? order by step""",k)
        writer.writerow([r[key] for key in fields]+[", ".join(p["subsystem"] for p in paths if p["role"]=="shared"),
            guides,", ".join(o["step"] for o in steps),issues,rev if paths else ""])
        if r["feature_diff"] or r["check_diffs"]:
            summary.append(f"| [{k}](sdd/{area}.md#{anchor}) | {r['lab']} | {r['design_graph']} | "
                           f"{r['check_diffs']} | {r['verification_status']} |")
        page = pages.setdefault(area, [f"# {area} · SDD", "[All domains](../SDD.md) · [판정 기준](../SDD-workflow.md)",
            "The first path belongs to Knowledge Space. Concept to GDS allocations follow when linked. "
            "Linked files and historical runs are evidence for review. Approval is recorded separately."])
        trail = " → ".join(f"[{r[t]}](../trace/{r[t]}.md)" for t in ("ard","soc","subsystem","ip","verification"))
        page += [f"## {ip}", f"**[{k}](../../index.html#sdd/{k}) · {r['title']}**", trail]
        plans = rows("select plan,role from ma_allocation where requirement=? order by role,plan", k)
        page.append("**Micro Architecture Planning** · " + " · ".join(
            f"[{m}](../microarchitecture/{m}.md#{anchor}) ({role})" for m,role in plans))
        requirement = rows("select * from requirement where id=?",k)[0]
        page.append(f"**요구사항** {requirement['acceptance']}")
        if not paths:
            page.append(f"**Knowledge Space 제안** {r['verification_status']} · 설계 기준선 미배정. "
                        f"대상 `{requirement['target']}`. {requirement['test_plan']}")
            continue
        for p in paths:
            page.append(f"**Concept to GDS · {p['role']}** `{p['ard']}` {p['goal']} → `{p['soc']}` "
                        f"{p['spec']} → `{p['subsystem']}` {p['title']} → `{k}`\n\n"
                        f"{p['soc_requirement']} {p['subsystem_requirement']}")
        page.append(f"**구현** {r['implementation']} · **검증** {r['verification_status']} · "
                    f"**승인** {r['approval'] or '기록 없음'} · **연결된 실행 근거** {r['evidence_rows']}건")
        if r["lab"]:
            page.append(f"HBF · Lab `{r['lab']}` · Design graph `{r['design_graph']}`")
        diffs = rows("select check_id,lab,design_graph from sdd_check_diff where id=? order by check_id",k)
        if diffs:
            page.append("\n".join(f"- [{key}](../../index.html#hbf/{key}) · Lab {lab} / Design graph {graph}"
                                  for key,lab,graph in diffs))
        sources = rows("select * from sdd_source where id=? order by kind desc,path,line",k)
        if sources:
            page.append("\n".join(f"- {s['kind']} · [{s['path']}"+(f" L{s['line']}" if s["line"] else "")+
                        f"]({s['url']})" for s in sources))
        if issues:
            page.append("**연결된 결함** "+issues)
        if k=="sys/S31":
            page.append("[링크 단절 시 DMA 완료 판정과 FW 처리 순서](../SDD-workflow.md#syss31)")
        if steps:
            page.append("\n".join(f"- {step} · {op} · {text} ({state})" for step,op,text,state in steps))
        if guides:
            page.append("**FW** "+guides+" · "+f"`python3 tools/context.py {k} --full`")
        symbols = rows("select symbol,location,access,effect from sdd_symbol where id=? order by symbol", k)
        if symbols:
            page.append("\n".join(f"- `{s}` · {loc} · {access or '—'} · {effect}" for s,loc,access,effect in symbols))
        conditions = rows("select condition_id,result,statement from sdd_condition where id=? order by condition_id", k)
        page.append(f"**세부 수용 조건** {r['passed']}/{r['conditions']} 통과" if conditions else
                    "**세부 수용 조건 미등록** · 범위와 조건을 먼저 검토한다.")
        if conditions:
            page.append("\n".join(f"- `{key}` · **{state}** · {text}" for key,state,text in conditions))
        page.append(f"**다음 조치 · 담당 제안 {r['proposed_owner']}** {r['next_action']}")
    out[root/"SDD.md"] = "\n\n".join(summary[:3])+"\n\n"+"\n".join(summary[3:])+"\n"
    out[root/"sdd.csv"] = csv_file.getvalue()
    for area, page in pages.items():
        out[root/f"sdd/{area}.md"] = "\n\n".join(page)+"\n"
    return out


if __name__=="__main__":
    main()
