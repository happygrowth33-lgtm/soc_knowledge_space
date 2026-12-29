#!/usr/bin/env python3
"""Build the offline English dashboard from the same records used by the wiki."""
from contextlib import closing
from html import escape
import json
import re
import sqlite3
import sys

from status import ROOT, DB, check
from hbf import RESULTS, STATES, reference

LABEL = {**RESULTS, **STATES, "model":"Model only", "planned":"Test planned",
         "conditional":"If selected", "not_applicable":"Not applicable", "external":"Separate test",
         "not_run":"Not run", "unallocated":"Unassigned", "separate":"Separate review",
         "accepted":"Block accepted", "clock tree":"Clock tree", "wires drawn":"Wires drawn",
         "routed":"Routed", "대상":"In scope", "조건부":"If selected", "검토":"Needs review",
         "제외안":"Proposed exclusion"}
CHAPTERS = dict(zip([str(i) for i in range(1,12)] + ["A","B"], (
    "Compatibility", "Protocols", "Adapter", "Logical PHY", "Electrical limits", "UCIe-3D",
    "Sideband", "Management", "Registers", "FDI and RDI", "Compliance", "PCIe and CXL", "AIB")))
ACTIONS = {
    "tested":"This RTL review has a test result for this check. Review the full requirement for wider coverage.",
    "older":"The available result comes from an earlier run. Repeat the check on the current design.",
    "weak":"The existing test covers only part of this condition. Extend the test before closing the review.",
    "no test":"Write a test that exercises this condition and checks the result.",
    "no result":"Find or rerun the test and record the result."
}
REVIEW = {"tested":"Tested", "open":"Still open", "older":"Earlier results", "part":"Partial",
          "out":"Outside this review"}
SPACES = {"read":"Read", "write":"Write", "sb":"Sideband", "fw":"Controller firmware"}


def e(x):
    return escape(str(x)) if x is not None else "—"


def jump(mode, key, title, css="mini"):
    return f'<button class="{css}" data-mode="{mode}" data-id="{e(key)}">{e(title)}</button>'


def link(code, label=None):
    return f'<a href="wiki/trace/{e(code)}.md">{e(label or code)}</a>'


def table(head, rows):
    th = "".join(f"<th>{x}</th>" for x in head)
    body = "".join("<tr>"+"".join(f"<td>{x}</td>" for x in row)+"</tr>" for row in rows)
    return f'<div class="scroll"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def tag(state):
    color = {"pass":"good","tested":"good","accepted":"good","대상":"good","gap":"warn",
             "blocked":"stop","older":"warn","weak":"warn","no test":"stop",
             "no result":"warn","검토":"warn"}.get(state,"")
    return f'<span class="tag {color}">{e(LABEL.get(state,state))}</span>'


def render(db):
    db.row_factory = sqlite3.Row
    data = {k:[] for k in ("req","hbf","draft","spec","fw","fault","pnr")}

    def query(sql,*args):
        return db.execute(sql,args).fetchall()

    def add(mode, key, title, scope, state, html, extra=""):
        label = LABEL.get(state,state)
        chip = tag(state)
        btn = (f'<button class="row" data-key="{e(key)}"><b>{e(title)}</b>'
               f'<span class="meta"><code>{e(key)}</code>{chip}</span></button>')
        info = f'<div class="meta"><code>{e(key)}</code>{chip}</div><h2>{e(title)}</h2>{html}'
        data[mode].append(dict(id=key, scope=scope, state=label, html=info, button=btn,
                               search=" ".join((key,title,scope,label,extra)).lower()))

    req = {r["id"]:r for r in query("""select e.title as name,e.expectation,r.*,n.note from requirement r
             join requirement_en e using(id) left join review_en n using(id)
             order by r.domain,e.rowid""")}
    arch = {r["id"]:r for r in query("select * from architecture_en")}
    physical = {r["block"]:r for r in query("select * from layout_en")}
    codes = query("""select r.*,e.title,e.action as advice from response r
                     join response_en e using(name) order by r.space,r.code,r.info""")
    features = {r["id"]:r for r in query("select * from hbf_requirements")}

    def related(rows):
        return "".join(jump("draft" if req[k]["scope"]=="proposal" else "req", k,
                            k+" · "+req[k]["name"]) for k, in rows)

    def trace(r):
        soc, sub = arch[r["soc"]], arch[r["subsystem"]]
        return ('<details><summary>From architecture to verification</summary>'
                f'<h4>{e(r["ard"])} · {e(soc["title"])}</h4><p>{e(r["soc"])} · {e(soc["expectation"])}</p>'
                f'<h4>{e(r["subsystem"])} · {e(sub["title"])}</h4><p>{e(sub["expectation"])}</p>'
                '<p class="trail">'+" → ".join(link(r[n]) for n in ("ard","soc","subsystem","ip","verification"))
                +'</p><small>Open any step for an English summary and the original Korean notes.</small></details>')

    for s in query("""select u.*,en.title from ucie_section u join ucie_topic_en en
                      on en.prefix=u.source_prefix order by u.rowid"""):
        sid,ch = s["id"],s["chapter"]
        where = str(s["first_page"])
        if s["last_page"] != s["first_page"]:
            where += "–"+str(s["last_page"])
        items = query("select requirement from section_link where section=? order by requirement",sid)
        body = (f'<p>UCIe 3.0 v1.0 · PDF p.{where} · Topic from §{s["source_prefix"]}</p>'
                + '<h3>What does this affect?</h3>' + (related(items) or '<p>No design requirement links directly to this section yet.</p>')
                + '<h3>What to look for in the PDF</h3>'
                + table(["Lines to review","Obligations","Guidance","Permissions"],
                        [(s["hits"],s["obligation"],s["guidance"],s["permission"])])
                + '<small>One line may contain several kinds of wording. Check the surrounding text for exceptions.</small>'
                + '<h3>Read the source</h3><p>With the local PDF installed, run</p>'
                + f'<code>python3 tools/ucie.py section {sid}</code><p>'
                + link("UCIe-"+ch,"Chapter index in Korean")+' · <a href="wiki/guide.md">Source guide</a></p>')
        add("spec","§"+sid,s["title"],ch+" · "+CHAPTERS[ch],s["scope"],body,
            "p."+where+" "+s["topic"]+" "+" ".join(x[0] for x in items))

    for k, r in req.items():
        proposal = r["scope"]=="proposal"
        state = "model" if r["implementation"]=="model" and r["baseline"]=="pass" else r["verification_status"]
        extra = [r["name"],r["title"],r["acceptance"],r["expectation"],r["source_ref"] or "",r["note"] or ""]
        body = f'<p class="lead">{e(r["expectation"])}</p>'
        if k == "need/rate":
            body += ('<p><b>What the spec says</b> · HBF 0.7.0, page 16, Table 4 lists 3.072 TB/s as the '
                     'maximum user bandwidth for speed grade 3. Sustaining that rate is the project’s test target.</p>')
        if r["note"]:
            label = "What’s blocking progress" if state=="blocked" else "What we know so far"
            body += f'<aside><b>{label}</b><p>{e(r["note"])}</p></aside>'
        if proposal:
            sections = query("select section from section_link where requirement=? order by rowid", k)
            if sections:
                body += "<h3>UCIe 3.0 sections</h3>"+"".join(jump("spec","§"+s,"§"+s) for s, in sections)
                extra.extend(s for s, in sections)
            profiles = query("""select p.id,p.name from profile_link l join profile_en p on p.id=l.profile
                                where l.requirement=? order by p.id""",k)
            if profiles:
                body += "<h3>NAND options</h3>"+"".join(
                    jump("draft",p,name) for p,name in profiles if p!=k)
                extra.extend(p+" "+name for p,name in profiles)
                if k.startswith("NAND-REF-"):
                    profile = query("select * from profile_en where id=?",k)[0]
                    body += (f'<b>{e(profile["name"])}</b><p>{e(profile["read_basis"])}</p>'
                             f'<p>{e(profile["missing"])}</p>')
                    body += "<h3>Where this device is used</h3>"+related(
                        query("select requirement from profile_link where profile=? and requirement!=? order by requirement",k,k))
            adjacent = related(query("""select id from requirement join edge on ip=edge.child
                                        where edge.parent=? and relation='refines' order by id""",r["ip"]))
            if adjacent:
                body += "<h3>Related baseline requirements</h3>"+adjacent
            extra.extend([r["target"],r["test_plan"]])
        else:
            if k in features:
                f = features[k]
                checks = query("select * from hbf_check where requirement=? order by line,id",k)
                if checks:
                    body += (f'<h3>What the tests cover</h3><small>HBF 0.7.0 · {e(reference(f["reference"]))}'
                             f' · Current results for {f["tested"]} of {f["checks"]} checks</small>')
                    for c in checks:
                        body += (f'<button class="check" data-mode="hbf" data-id="{e(c["id"])}">'
                                 f'<span>{e(c["title"])}</span>{tag(c["state"])}</button>')
                        extra.extend([c["id"],c["title"],c["statement"]])
                else:
                    body += f'<p>HBF 0.7.0 · {e(reference(f["reference"]))} · No detailed checks assigned yet.</p>'
            adjacent = related(query("""select id from requirement join edge on ip=edge.parent
                                      where edge.child=? and relation='refines' order by id""",r["ip"]))
            if adjacent:
                body += "<h3>Proposed follow-up tests</h3>"+adjacent

        regs = [v[0] for v in query("select reg from register_link where requirement=? order by reg",k)]
        if regs:
            body += "<h3>Firmware registers</h3>"+"".join(jump("fw",x,x) for x in regs)
        matches = [x for x in codes if x["requirement"]==k]
        if matches:
            body += "<h3>Response codes</h3>"+"".join(
                jump("fault",x["name"],f'{x["name"]} · 0x{x["code"]:X}') for x in matches)
        body += trace(r)
        blocks = query("select block,stage,impact,historical_stage from trace where id=? order by block", k)
        body += "<h3>Physical design</h3>" + table(["Block","New run" if proposal else "Last recorded stage","Next step"], (
            (jump("pnr",b,b) if hist!="separate" else link("PNR-"+b,b), LABEL[stage],
             e(physical[b]["note"]) if note else "—") for b,stage,note,hist in blocks))
        refs = query("""select distinct s.id,s.page from hbf_source s join candidate_link c on s.id=c.source_id
                        where c.requirement=? order by s.page,s.id""",k)
        body += '<details><summary>Sources and review notes</summary>'
        if proposal:
            body += f'<p>Start the code review in <code>{e(r["target"])}</code>. This proposed test has no new result yet.</p>'
        else:
            n = query("select count(*) from evidence where requirement=?",k)[0][0]
            body += f'<p>Implementation · {e(r["implementation"])}<br>Baseline evidence records · {n}</p>'
            if r["hbf_review"]:
                body += f'<p>Separate HBF review · {REVIEW[r["hbf_review"]]}</p>'
                if not refs:
                    body += '<p>The baseline has a section or table reference but no direct source row for this feature. Open a check above for its PDF page.</p>'
        if k == "need/rate":
            body += ('<p>Page 16 · Table 2, row HBF07.p016.t01.r09 gives 3,072 GB/s. '
                     'Table 4, row HBF07.p016.t03.r05 gives the speed grade. Page 15 uses TiB/s.</p>')
        if refs:
            pages = sorted({p for _,p in refs})
            body += f'<p>HBF 0.7.0 · PDF pages {", ".join(map(str,pages))}</p>'
            body += '<p><a href="wiki/hbf-sources.csv">Source entries</a> · '+", ".join(e(t) for t,_ in refs)+"</p>"
            extra.extend(t for t,_ in refs)
        body += (f'<p>{e(r["source_ref"])}</p><p>Original notes in Korean · '
                 +link(r["ip"],"Design")+" · "+link(r["verification"],"Verification")+"</p></details>")
        extra.extend([*regs,*[v[0] for v in blocks],*[x["name"] for x in matches],
                      *[r[n] for n in ("ard","soc","subsystem","ip","verification")],
                      arch[r["soc"]]["title"],arch[r["subsystem"]]["title"]])
        add("draft" if proposal else "req",k,r["name"],r["domain"],state,body," ".join(extra))

    for c in query("select * from hbf_check order by line,id"):
        k = c["requirement"]
        feature = features[k]
        body = (f'<p class="lead">{e(c["statement"])}</p>'
                f'<p>HBF 0.7.0 · PDF p.{c["page"]} · Text line {c["line"]} · {e(reference(feature["reference"]))}</p>'
                f'<aside><b>How to read this result</b><p>{ACTIONS[c["state"]]}</p></aside>'
                '<h3>Which requirement does this check?</h3>'+related([(k,)])
                +f'<p>{e(feature["expectation"])}</p>'
                +'<h3>Review the evidence</h3>'
                +link(feature["verification"],"Baseline tests in Korean")
                +' · <a href="wiki/hbf-checks.csv">All checks as CSV</a>')
        if c["id"]=="read_status_2390":
            body += "<h3>Compare the register definition</h3>"+jump("fault","ST_DEAD","Read 0x8 · ST_DEAD")
        add("hbf",c["id"],c["title"],feature["title"],c["state"],body,
            f'{k} {feature["reference"]} p.{c["page"]} {c["line"]} {c["statement"]}')

    interrupts = query("select bit,cause from irq_en order by bit")
    for r in query("select r.*,en.summary as tip from register r join register_en en using(name) order by byte_offset"):
        key = r["name"]
        fields = query("select * from field where reg=? order by high desc",key)
        access = "/".join(sorted({f["access"] for f in fields}))
        source = f'HBF PDF p.{r["hbf_page"]}' if r["hbf_page"] else f'Project register · gen_csr.py line {r["source_line"]}'
        body = (f'<p class="lead">{e(r["tip"])}</p><h3>Fields and access</h3>'
                f'<small>{r["size"]} bytes · {source}</small>')
        body += table(["Field","Bits","Access","Reset"],((e(f["name"]),f'{f["high"]}:{f["low"]}',f["access"],
                       "Dynamic" if f["reset"] is None else hex(f["reset"])) for f in fields))
        body += '<h3>Related requirements</h3>'+related(
            query("select requirement from register_link where reg=? order by requirement",key))
        if key in ("ISTAT","IMASK"):
            body += "<h3>Interrupts</h3>"+"".join(jump("fault",f"IRQ {bit}",f"{bit} · {cause}")
                                                  for bit,cause in interrupts)
        body += '<details open><summary>What the fields mean</summary>'+"".join(
            f'<p><b>{e(f["name"])}</b> · {e(f["meaning"])}</p>' for f in fields if f["meaning"])+"</details>"
        body += '<p><a href="include/hbf_regs.h">C register definitions</a> · <a href="wiki/guide.md">Firmware guide</a></p>'
        add("fw",key,f'{key} · 0x{r["byte_offset"]:03X}',access,"Channel MMIO",body,
            r["summary"]+" "+r["tip"]+" "+" ".join(f["name"] for f in fields))

    guides = '<p><a href="wiki/guide.md">Firmware guide</a> · <a href="wiki/fw/boot.md">Recovery notes in Korean</a></p>'
    for r in codes:
        scope = SPACES[r["space"]]
        title = f'{scope} 0x{r["code"]:X} · {r["title"]}'
        if r["info"] is not None:
            title += f' (info {r["info"]})'
        body = f'<h3>What to do</h3><p>{e(r["advice"])}</p>'
        if r["name"]=="ST_DEAD":
            body += ('<aside><b>Check the design revision</b><p>The response table defines this code. '
                     'The later HBF review expects a failed read to return 0x4 and leave other pages readable. '
                     'Confirm which path the device uses before relying on 0x8.</p>'
                     +jump("hbf","read_status_2390","Review the read failure test")+'</aside>')
        body += '<h3>Related requirement</h3>'
        body += related([(r["requirement"],)])
        words = set(re.findall(r"\w+",r["advice"]))
        named = [reg for reg, in query("select name from register order by byte_offset") if reg in words]
        if named:
            body += "<h3>Registers to check</h3>"+"".join(jump("fw",reg,reg) for reg in named)
        same = [x for x in codes if x["code"]==r["code"] and x["name"]!=r["name"]]
        if same:
            body += '<h3>Other uses of this code</h3>'+"".join(
                jump("fault",x["name"],f'{SPACES[x["space"]]} · {x["name"]}') for x in same)
        add("fault",r["name"],title,scope,"Response",body+guides,
            " ".join((r["action"],r["advice"],r["space"],r["requirement"])))
    for bit,cause in interrupts:
        body = ('<p>Record the cause first. Write one to clear only the bits you handled in ISTAT. '
                'In IMASK, a one enables that interrupt.</p>'
                + jump("fw","ISTAT","ISTAT · W1C") + jump("fw","IMASK","IMASK")
                + "<h3>Related requirement</h3>" + related([("need/irq",)]))
        add("fault",f"IRQ {bit}",f"{cause} · 0x{1<<bit:04X}","Interrupt","IRQ",
            body+guides,"ISTAT IMASK need/irq")

    for r in query("select * from pnr where stage!='separate' order by impact is null,block"):
        title = r["block"]
        desc = physical[title]
        body = (f'<p class="lead">{e(desc["summary"])}</p><h3>Last recorded run</h3><code>{e(r["run"])}</code>'
                f'<p>{e(r["frequency"])} MHz · {e(r["violations"])}</p>')
        if r["impact"]:
            body += f'<aside><b>Needs review</b><p>{e(desc["note"])}</p></aside>'
        body += "<h3>Related requirements</h3>" + (related(query(
            "select requirement from physical_link where pnr=? order by requirement",r["id"])) or "No requirements linked yet.")
        body += f'<p>{link(r["id"],"Original block report in Korean")}</p>'
        add("pnr",title,desc["title"],"Needs review" if r["impact"] else "Baseline",r["stage"],body,desc["summary"]+" "+(r["run"] or ""))

    date = query("select value from metadata where key='updated'")[0][0]
    template = (ROOT / "tools/dashboard.html").read_text()
    return template.replace("__DATE__", date).replace(
        "__DATA__",json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("</",r"<\/"))


if __name__ == "__main__":
    with closing(sqlite3.connect(DB.as_uri()+"?mode=ro",uri=True)) as db:
        check(db)
        page = render(db)
    dest = ROOT / "index.html"
    if "--check" in sys.argv:
        if dest.read_text()!=page:
            raise SystemExit("stale dashboard")
    else:
        dest.write_text(page,encoding="utf8")
    print(f"{dest.name}: {len(page.encode()):,} bytes")
