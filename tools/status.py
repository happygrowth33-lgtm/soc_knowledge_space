#!/usr/bin/env python3
"""Build the firmware reference and a portable, read-only SoC status snapshot."""
import argparse
from contextlib import closing
import csv
import hashlib
import io
import json
from pathlib import Path
import sqlite3
import tempfile

from wiki import ROOT, DATA, OUT, table, records, read, require, ip, compile_space
import requirements as req
import hbf
import architecture
import retest
import revalidation
import sync_view
import sdd
import microarchitecture
from engineering import history, portal
from physical import model as physical, portal as ppa_portal

DB = ROOT / "db/soc.sqlite"
SCHEMA = DB.with_name("schema.sql")
FW = ROOT / "wiki/fw"
HEADER = ROOT / "include/hbf_regs.h"


def digest():
    files = [*physical.INPUTS,*history.sources(), *microarchitecture.INPUTS, ROOT / "tools/microarchitecture.py", *sorted(DATA.iterdir()), SCHEMA, Path(__file__), ROOT / "tools/wiki.py", ROOT/"tools/requirements.py",
             ROOT / "tools/hbf.py", ROOT / "tools/architecture.py", ROOT / "tools/retest.py", ROOT / "tools/sdd.py", ROOT / "tools/revalidation.py"]
    return hashlib.sha256(b"".join(p.read_bytes() for p in files if p.is_file() and not p.name.startswith("."))).hexdigest()


def prepare(db):
    db.executescript(SCHEMA.read_text())
    def insert(name, *row):
        db.execute(f"insert into {name} values ({','.join('?' for _ in row)})", row)
    def add_run(suite, command, scope, passed, failures, code, note=""):
        insert("run", suite, command, scope, passed, failures, code, note)

    design = json.loads(read("design.json"))
    fw = json.loads(read("fw.json"))
    lab = json.loads(read("lab.json"))
    require(design["review"] == fw["revision"] == lab["baseline"], "mixed reference revisions")
    _, graph = compile_space()
    for k, val in [("review", design["review"]), ("design", design["design"]), ("repository",design["repository"]),
                   ("updated", lab["snapshot_date"]), ("input_sha256", digest())]:
        insert("metadata", k, val)
    for key, doc in json.loads(read("sources.json")).items():
        insert("document", key, doc["title"], doc["edition"], doc["pages"], doc["sha256"], doc["url"])
    nodes = {n["id"]: n for n in graph["nodes"]}
    for n in nodes.values():
        insert("node", n["id"], n["type"], n["title"], n["path"])
        if n["type"] == "pnr":
            p = design["layout"].get(n["id"].removeprefix("PNR-"), {})
            insert("pnr", n["id"], n["title"], n["stage"], p.get("run"), p.get("mhz"),
                   p.get("issues"), n["impact"], p.get("line"))
            insert("layout_en",n["title"],n["title_en"],n["summary_en"],n.get("note_en"))
    parent = {}
    for a, rel, b in graph["edges"]:
        insert("edge", a, rel, b)
        if rel == "allocated_to":
            require(b not in parent, "multiple primary assignments: " + b)
            parent[b] = a
    for key, r in design["criteria"].items():
        ident = ip(key)
        sub = parent[ident]
        soc = parent[sub]
        v = "V-" + ident[3:]
        insert("requirement", key, r["domain"], r["title"], r["criterion"], r["source_ref"], r.get("decision_reason"),
               parent[soc], soc, sub, ident, v, r["implementation_state"], r["verification_state"],
               nodes[v]["observation"], lab["hbf_review"].get(key), "baseline", r["verification_state"],
               r.get("verification_method"), None)
        for path, line in r["sources"]:
            insert("source_line", key, path, line)
        for e in r["evidence"]:
            insert("evidence", key, e.get("condition_id"), e.get("run_id"), e.get("test_id"),
                   e.get("outcome"), e["path"], e.get("command"), e.get("evaluated_under"))
        for item, relation in r["candidates"]:
            insert("candidate_link", key, item, relation)
    ext, profiles, sections = req.load(records, json.loads(read("sources.json")), design["criteria"],
                                       {r["name"] for r in fw["registers"]})
    for key, r in records("public_refs.tsv","id").items():
        insert("public_ref", key, r["label"], r["url"])
    for key,r in ext.items():
        ident = ip(key)
        sub = parent[ident]
        soc = parent[sub]
        insert("requirement", key,"NAND" if key.startswith("NAND-") else "UCIe",r["title"],r["requirement"],
               r["refs"],r["reason"],parent[soc],soc,sub,ident,"V-"+key,"unassessed",None,None,None,
               "proposal",r["state"],r["test"],r["target"])
        for ref in r["refs"].split():
            insert("requirement_ref",key,ref)
    for key,r in profiles.items():
        insert("nand_profile",key,*(r[k] or None for k in
               ("name","basis","cell","die_label","page_bytes","spare_bytes","read_us","read_basis","intent","missing")))
    profiles_en = records("profiles_en.tsv","id")
    require(profiles_en.keys() == profiles.keys(), "English profile mismatch")
    for key, entry in profiles_en.items():
        insert("profile_en",key,entry["name"],entry["read_basis"],entry["missing"])
    english = records("english.tsv","id")
    require(english.keys() == (design["criteria"].keys() | ext.keys()), "English catalog mismatch")
    for key, entry in english.items():
        require(entry["title"] and entry["expectation"],"empty English entry: "+key)
        insert("requirement_en",key,entry["title"],entry["expectation"])
    for key, entry in records("architecture_en.tsv","id").items():
        insert("architecture_en", key, entry["title"], entry["expectation"])
    for ident, node in nodes.items():
        for ref in node.get("sources_en",[]):
            insert("basis_link",ident,ref["locator"],ref["label"],ref["url"])
        if node["type"]=="ard":
            fields=node["review_en"]
            insert("architecture_goal",ident,*(fields[k] for k in
                   ("question","rationale","boundary","acceptance","firmware","open"))," ".join(fields["related"]))
        elif node["type"]=="subsystem":
            fields=node["review_en"]
            insert("subsystem_plan",ident,*(fields[k] for k in ("anchor","scenario","pass_rule","evidence")))
    for key, entry in records("review_en.tsv","id").items():
        insert("review_en", key, entry["note"])
    retest.populate(insert,read)
    require(not db.execute("""select id from requirement where verification_status='blocked'
                          or observation is not null except select id from review_en""").fetchall(),
            "Missing review notes for a blocker or later observation")
    snapshot = json.loads(read("hbf_checks.json"))
    require(snapshot["review"] == design["review"],"HBF snapshot mismatch")
    labels = records("hbf_checks_en.tsv","id")
    for feature in snapshot["features"]:
        insert("hbf_feature",feature["id"],feature["reference"])
        for c in feature["checks"]:
            title = labels.pop(c["id"])["title"]
            require(title and title.strip() == title, "Missing HBF check title")
            insert("hbf_check",c["id"],feature["id"],title,c["statement"],c["page"],c["line"],c["state"])
    require(not labels, "Unexpected HBF check titles")
    for key, item in records("hbf_sources.tsv","id").items():
        insert("hbf_source",key,int(item["page"]),item["section"],item["category"],item["kind"])
    topics = records("topics_en.tsv","prefix")
    require(topics.keys() == records("ucie_topics.tsv","prefix").keys(), "English topic mismatch")
    for prefix, row in topics.items():
        insert("ucie_topic_en", prefix, row["title"])
    for key,r in sections.items():
        insert("ucie_section",key,*(r[k] for k in
               ("chapter","first","last","hits","obligation","guidance","permission","scope","topic","prefix")))
        for criterion in r["direct"]:
            insert("section_link",key,criterion)
    for key,r in ext.items():
        for profile in r["profile_ids"]:
            insert("profile_link",profile,key)
    for ident,pnr,key in db.execute("""select r.id,e.child,r.scope from requirement r join edge e
                                      on r.verification=e.parent where e.relation='physical_context'"""):
        node = nodes[pnr]
        block = ("@" if node["stage"]=="separate" else "") + node["title"]
        insert("physical_link",ident,pnr,node["stage"] if key=="baseline" else req.physical_status(block))
    for cmd, r in lab["before"].items():
        add_run("hbf_top", cmd, "before", r["passed"], len(r["failed"]), r["rtl"], ", ".join(r["failed"]))
    for suite, results in lab["after"].items():
        for key, r in results.items():
            if "tests" in r:
                passed = sum(x == "passed" for x in r["tests"].values())
                bad = len(r["tests"]) - passed
            else:
                passed = r["passed"]
                bad = len(r["failed"]) if isinstance(r["failed"], list) else r["failed"]
            note = {"plain_NUM10": "무표시 유실 및 중복에서 잘못된 데이터 각각 20/20회"}.get(key, "")
            if "run.py move " in key:
                note = "host_repeats는 관찰 시험. 별도 재시도 명령 사이에 재기록하면 0x4가 남는다."
            add_run(suite, r.get("command", key), "diagnostic" if key == "plain_NUM10" else "simulation",
                    passed, bad, r.get("rtl") or r.get("sources"), note)
    for cmd, r in lab["link_start"].items():
        add_run("link_start", "TESTCASE=test_link_start " + cmd, "starts", r["all"]["starts"], 0, r["sources"])
    add_run("kv260", "run_board_test.sh", "fpga", 3, 0, lab["kv260"]["bitstream_sha256"],
            "CRC 1010, header 765, read 16. 단일 플레인, 내부 모사 입력.")
    mapping = {}
    summaries = records("firmware_en.tsv", "names")
    for names, entry in records("fw_map.tsv", "names").items():
        entry["english"] = summaries.pop(names)["summary"]
        for name in names.split():
            require(name not in mapping, "duplicate register assignment: " + name)
            mapping[name] = entry
    require(not summaries, "Unused English register summaries")
    last = 0
    for r in fw["registers"]:
        reg, off, size = r["name"], r["offset"], r["size"]
        require(off >= last and off % 4 == size % 4 == 0 and size > 0, f"offset/size conflict: {reg}")
        last = off + size
        desc = mapping.pop(reg)
        insert("register", reg, off, size, desc["summary"], r["line"], r["page"])
        insert("register_en", reg, desc["english"])
        for k in desc["criteria"].split():
            insert("register_link", reg, k)
        used = 0
        for f in r["fields"]:
            hi, lo = f["high"], f["low"]
            require(0 <= lo <= hi < 8 * size, f"field range: {reg}")
            value_mask = (1 << (hi - lo + 1)) - 1
            require(not used & (value_mask << lo), f"overlap: {reg}")
            used |= value_mask << lo
            require(f["reset"] is None or 0 <= f["reset"] <= value_mask, f"reset: {reg}")
            require(f["access"] in ("RO","RW","WO","W0C","W1C","W1S"), "unknown access")
            insert("field", reg, f["name"], hi, lo, f["access"], f["reset"], f["meaning"], f["line"], f["page"])
    require(not mapping, f"extra register assignment: {mapping.keys()}")
    for key,r in ext.items():
        for reg in req.words(r["fw"]):
            insert("register_link",reg,key)
    for x in fw["fixed"]:
        insert("hal", x["name"], x["address"], x["line"])
    for x in fw["structs"]["box_t"]["members"]:
        insert("mailbox", x["name"], x["offset"], fw["mailbox"]+x["offset"], x["stride"], x["count"], x["type"])
    for name, value in fw["enums"].items():
        insert("enum", name, value)
    for x in csv.DictReader(io.StringIO(read("responses.tsv")), delimiter="\t"):
        insert("response", x["space"], int(x["code"]), None if x["info"] == "-" else int(x["info"]),
               x["name"], x["action"], x["requirement"])
    for bit, name in enumerate(read("irq.txt").splitlines()):
        insert("irq", bit, name)
    for name, row in records("responses_en.tsv","name").items():
        insert("response_en", name, row["title"], row["action"])
    for bit, row in records("interrupts_en.tsv","bit").items():
        insert("irq_en", int(bit), row["cause"])
    sdd.populate(db, design)
    for name,row in revalidation.tables():
        insert(name,*row)
    for name,row in sync_view.tables():
        insert(name,*row)
    microarchitecture.populate(db)
    history.populate(db)
    physical.populate(db)
    db.commit()


def outputs(db):
    def query(sql, *args):
        return list(db.execute(sql, args))
    def trace(k):
        return f"[{k}](../trace/{ip(k)}.md)"
    repo = json.loads(read("design.json"))["repository"]
    rev = query("select value from metadata where key='review'")[0][0]
    source = f"{repo}/blob/{rev}"
    def source_link(path, line):
        return f"[L{line}]({source}/{path}#L{line})"
    header = ["/* Generated from the channel CSR table. Byte offsets, no bus accessors. */",
              "#ifndef SOC_KNOWLEDGE_HBF_REGS_H", "#define SOC_KNOWLEDGE_HBF_REGS_H", "#include <stdint.h>"]
    regs = ["# HBF 채널 MMIO", "[FW 홈](README.md) · [오류와 인터럽트](faults.md) · [C 상수](../../include/hbf_regs.h)",
            "주소는 채널 내부 바이트 오프셋이다. 필드 번호는 레지스터 전체를 기준으로 한다. 여러 워드인 경우 상위 필드가 있는 워드도 따로 읽는다. ‘동적’은 고정 리셋값을 정의하지 않았다는 뜻이다. HBF 쪽수가 없는 필드는 프로젝트 정의다."]
    summary, sections = [], []
    for reg, off, size, note, line, page in query("select * from register order by byte_offset"):
        fields = query("select * from field where reg=? order by high desc", reg)
        keys = [x[0] for x in query("select requirement from register_link where reg=? order by requirement", reg)]
        summary.append((f"0x{off:03X}", f"[{reg}](#{reg.lower()})", size, " / ".join(sorted({x[4] for x in fields})), note))
        sections.extend(["## "+reg, f"`0x{off:03X}` · {size} B · " + source_link("rtl/hbf/gen_csr.py", line)
                         + " · " + " / ".join(trace(k) for k in keys), note])
        header.extend(["", f"#define HBF_{reg}_OFFSET 0x{off:03X}u", f"#define HBF_{reg}_BYTES {size}u"])
        rows = []
        for _, name, hi, lo, access, reset, meaning, pos, pg in fields:
            rows.append((f"{hi}:{lo}" if hi != lo else lo, name, access, "동적" if reset is None else hex(reset),
                         pg or "설계", meaning or "—"))
            if hi // 32 == lo // 32:
                field = "HBF_" + reg + "_" + name
                mask = ((1 << (hi-lo+1))-1) << (lo%32)
                header.extend([f"#define {field}_WORD_OFFSET 0x{off+lo//32*4:03X}u  /* {access} */",
                               f"#define {field}_SHIFT {lo%32}u", f"#define {field}_MASK UINT32_C(0x{mask:08X})"])
        sections.append(table(["비트","필드","접근","리셋","HBF 쪽","설계 노트"],rows))
    regs.append(table(["주소","레지스터","B","접근","FW 확인 사항"],summary))
    header.append("#endif")
    hal = ["# 컨트롤러 주소와 메일박스 ABI", "[FW 홈](README.md) · [기동 절차](boot.md)",
           "## 메일박스", "이 표는 RV32 제어기 RAM의 `box_t` 레이아웃이다. `fault_t`의 멤버는 what, where, value, step 순이며 각각 32비트다.",
           table(["멤버","오프셋","주소","개수","간격 B","형식"],
                 [(n,hex(o),hex(a),c,s,t) for n,o,a,s,c,t in query("select * from mailbox order by byte_offset")]),
           "## 명령·상태·오류", table(["기호","값"],query("select * from enum order by name")),
           "## HAL 고정 주소", "채널 번호, 스택 번호 또는 인덱스를 받는 주소는 [기동 절차](boot.md)와 HAL 정의를 확인한다.",
           table(["기호","절대 주소","HAL 소스"],[(n,f"0x{a:08X}",source_link("sw/ctl/hal.h",ln)) for n,a,ln in query("select * from hal order by address")])]
    codes = ["# 응답 코드와 인터럽트", "[FW 홈](README.md) · [복구 절차](boot.md) · [레지스터](registers.md)",
             "같은 숫자라도 읽기, 쓰기, 사이드밴드와 FW에서 의미가 다르다. info가 비어 있는 행은 정보 비트의 추가 해석이 필요할 수 있다. 아래는 이 프로젝트의 디코더에 맞춘 대응 지침이다.",
             table(["공간","코드","info","기호","권장 대응","관련 조건"],
                   [(s,hex(c),i if i is not None else "—",n,a,trace(k)) for s,c,i,n,a,k in query("select * from response order by space,code,info")]),
             "## ISTAT와 IMASK", "원인을 먼저 읽고 처리한 비트만 ISTAT에 1로 쓴다. IMASK의 1은 해당 원인에 대한 인터럽트를 허용한다.",
             table(["비트","마스크","원인"],[(bit,f"0x{1<<bit:04X}",cause) for bit,cause in query("select * from irq order by bit")]),
             "근거 · " + " · ".join(f"[{path.split('/')[-1]}]({source}/{path}#L{ln})" for path,ln in
                    (("rtl/hbf/hbf_pkg.sv",14),("rtl/hbf/hbf_wr_pkg.sv",9),("rtl/hbf/hbf_sbreg_pkg.sv",29),
                     ("rtl/hbf/hbf_log.sv",102),("sw/ctl/flash.c",21)))]
    return {**ppa_portal.outputs(db),**portal.outputs(db),**microarchitecture.outputs(db),**revalidation.outputs(db),**retest.outputs(ROOT,db,table),**sdd.outputs(db),**architecture.outputs(ROOT,db,table),**hbf.outputs(ROOT,db,table),FW/"registers.md": "\n\n".join(regs+sections)+"\n", FW/"hal.md": "\n\n".join(hal)+"\n",
            FW/"faults.md": "\n\n".join(codes)+"\n", HEADER:"\n".join(header)+"\n"}


def check(db):
    microarchitecture.check(db)
    history.check(db)
    physical.check(db)
    sdd.check(db)
    revalidation.check(db)
    sync_view.check(db)
    require(db.execute("pragma integrity_check").fetchone()[0] == "ok", "invalid database")
    require(not db.execute("pragma foreign_key_check").fetchall(), "invalid relationship")
    require(db.execute("select value from metadata where key='input_sha256'").fetchone()[0] == digest(), "stale database")
    total = 200 + len(records("extensions.tsv","id"))
    for table_name, expected in (("requirement",total),("ucie_section",508),("nand_profile",5),
                                 ("register",57),("field",124),("irq",15),("evidence",658),("source_line",336)):
        require(db.execute(f"select count(*) from {table_name}").fetchone()[0] == expected, "count mismatch: " + table_name)
    require(db.execute("select count(distinct id) from trace").fetchone()[0] == total, "unfinished paths")
    require(db.execute("select count(*) from trace").fetchone()==db.execute("select count(*) from architecture_trace").fetchone(),
            "incomplete or duplicated architecture trace")
    require(db.execute("select count(distinct reg) from fw_status").fetchone()[0] == 57, "unlinked register")
    require(db.execute("select count(*) from hbf_source").fetchone()[0] == 1139, "HBF source count")
    require(db.execute("select count(*) from hbf_requirements").fetchone()[0] == 50, "HBF feature count")
    require(db.execute("select count(*) from hbf_check").fetchone()[0] == 326, "HBF check count")
    for name in ("response", "irq", "register", "requirement"):
        require(db.execute(f"select count(*) from {name}").fetchone() ==
                db.execute(f"select count(*) from {name}_en").fetchone(), name+" translation missing")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["build", "check", "fw", "status", "trace", "code","section","profile","hbf"])
    p.add_argument("key", nargs="?")
    args = p.parse_args()
    if args.action == "build":
        with tempfile.TemporaryDirectory(dir=DB.parent) as tmp:
            path = Path(tmp) / "soc.sqlite"
            with closing(sqlite3.connect(path)) as db:
                prepare(db)
                check(db)
                for f, text in outputs(db).items():
                    f.parent.mkdir(exist_ok=True, parents=True)
                    f.write_text(text, encoding="utf8")
            path.replace(DB)
    with closing(sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)) as db:
        if args.action in ("check", "build"):
            check(db)
            published = outputs(db)
            for f, text in published.items():
                require(f.read_text(encoding="utf8") == text, "stale output: "+str(f))
            stale = set(microarchitecture.WIKI.glob("MA-*.md")) - set(published)
            require(not stale, "retired plan pages still present: "+str(stale))
            print("SoC database, register map and C header verified")
            return
        if args.action not in ("status","hbf") and not args.key:
            p.error("provide a name, offset or identifier")
        def show(sql, parameters=()):
            cur = db.execute(sql, parameters)
            print(" | ".join(c[0] for c in cur.description))
            rows = cur.fetchall()
            if not rows:
                raise SystemExit("No matching record")
            for row in rows:
                print(" | ".join("—" if x is None else str(x) for x in row))
        if args.action == "hbf":
            if args.key and args.key.startswith("HBF07."):
                show("select * from hbf_inventory where id=?", (args.key,))
            elif args.key:
                show("select * from hbf_requirements where id=?", (args.key,))
                if db.execute("select 1 from hbf_check where requirement=?", (args.key,)).fetchone():
                    show("select id,page,line,state,title from hbf_check where requirement=? order by line", (args.key,))
                else:
                    print("No detailed checks have been assigned.")
            else:
                show("select id,title,baseline,hbf_review,checks,tested from hbf_requirements order by id")
        if args.action == "status":
            show("select * from soc_status order by domain")
            show("select * from proposal_status order by ard")
            show("select stage,count(*) as blocks, count(impact) as recheck from pnr where stage!='separate' group by stage")
        if args.action == "fw":
            key = args.key.upper()
            if key.startswith("0X") or key.isnumeric():
                row = db.execute("select name from register where ? between byte_offset and byte_offset+size-1", (int(key,0),)).fetchone()
                if not row:
                    raise SystemExit("No register at this offset")
                key = row[0]
            show("select name,summary from register_en where name=?", (key,))
            show("select reg,name,high,low,access,reset,meaning from field where reg=? order by low", (key,))
            show("""select f.offset_hex,f.requirement,e.title,f.scope,f.verification_status,f.hbf_review,n.note,f.page
                    from fw_status f join requirement_en e on e.id=f.requirement
                    left join review_en n on n.id=f.requirement where f.reg=?""", (key,))
        if args.action == "section":
            show("""select u.id,e.title,u.first_page,u.last_page,
                    case u.scope when '대상' then 'In scope' when '조건부' then 'If selected'
                        when '검토' then 'Needs review' when '제외안' then 'Proposed exclusion' end as scope,
                    u.hits,u.requirement,u.verification_status from ucie_trace u
                    join ucie_topic_en e on e.prefix=u.source_prefix
                    where u.id=? or instr(u.id,?||'.')=1""",(args.key,args.key))
        if args.action == "profile":
            show("""select p.id,e.name,p.basis,p.cell,p.die_label,p.page_bytes,p.spare_bytes,p.read_us,
                    e.read_basis,e.missing from nand_profile p join profile_en e using(id) where p.id=?""",(args.key,))
            show("""select r.id,e.title,r.verification_status,e.expectation from requirement r
                    join requirement_en e using(id) join profile_link l on l.requirement=r.id
                    where l.profile=? order by r.id""",(args.key,))
        if args.action == "trace" and args.key.startswith("MA-"):
            show("""select m.ip,m.plan,m.role,m.implementation,m.rtl_anchors,m.verification,
                           m.verification_status,m.revalidation,p.physical_id,p.stage
                    from ma_trace m join ma_physical p using(plan,requirement)
                    where m.plan=? order by m.ip,p.physical_id""",(args.key,))
            return
        if args.action == "trace":
            show("""select ard,soc,subsystem,ip,e.title,scope,verification_status,hbf_review,verification,
                    block,stage,historical_stage,l.note from trace t join layout_en l using(block)
                    join requirement_en e on e.id=t.id
                    where ? in (t.id,ip,block,subsystem,verification,ard,soc,physical_id) order by t.id,block""", (args.key,))
        if args.action == "code":
            show("""select r.space,r.code,r.info,r.name,e.title,e.action,r.requirement
                    from response r join response_en e using(name) where code=? order by space,info""", (int(args.key,0),))


if __name__ == "__main__":
    main()
