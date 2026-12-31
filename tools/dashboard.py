#!/usr/bin/env python3
"""Build the offline English dashboard from the same records used by the wiki."""
from contextlib import closing
from collections import Counter, defaultdict
from html import escape
import json
import sync_view
from engineering import portal
import re
import sqlite3
import sys

import microarchitecture
import sdd_portal
import revalidation
from status import ROOT, DB, check
from hbf import RESULTS, STATES, reference
from architecture import STAGES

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
    color = {"Latest board run":"good","Earlier board run":"warn","Scenario passed":"good","Partial":"warn","Awaiting evidence":"warn","Setup open":"stop",
             "pass":"good","tested":"good","accepted":"good","대상":"good","gap":"warn",
             "blocked":"stop","older":"warn","weak":"warn","no test":"stop",
             "no result":"warn","검토":"warn"}.get(state,"")
    return f'<span class="tag {color}">{e(LABEL.get(state,state))}</span>'


def render(db):
    db.row_factory = sqlite3.Row
    data = {k:[] for k in ("arch","req","retest","fpga","hbf","draft","spec","fw","fault","pnr","sdd","ma")}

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
    basis = defaultdict(list)
    for subject, label, url in query("select subject,label,url from basis_link order by rowid"):
        basis[subject].append(f'<a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(label)}</a>')

    def source_links(subject):
        return '<p class="references">'+" · ".join(basis[subject])+"</p>"

    def state_for(r):
        if r["implementation"]=="model" and r["baseline"]=="pass":
            return "model"
        return r["verification_status"]

    def related(rows):
        return "".join(jump("draft" if req[k]["scope"]=="proposal" else "req", k,
                            k+" · "+req[k]["name"]) for k, in rows)

    def trace(r):
        soc, sub = arch[r["soc"]], arch[r["subsystem"]]
        return ('<details><summary>From architecture to verification</summary>'
                f'<h4>{e(r["ard"])} · {e(soc["title"])}</h4><p>{e(r["soc"])} · {e(soc["expectation"])}</p>'
                f'<h4>{e(r["subsystem"])} · {e(sub["title"])}</h4><p>{e(sub["expectation"])}</p>'
                '<p class="trail">'+jump("arch",r["ard"],r["ard"])+" → "+link(r["soc"])
                +" → "+jump("arch",r["subsystem"],r["subsystem"])+" → "+link(r["ip"])+" → "+link(r["verification"])
                +'</p><small>Open a goal or subsystem to review the test plan and its sources.</small></details>')

    plans = {p["subsystem"]:p for p in query("""select p.*,r.ard,r.soc
             from subsystem_plan p join requirement r on p.anchor=r.id order by p.rowid""")}
    def counts(rows):
        numbers = Counter(state_for(r) for r in rows)
        return " · ".join(f"{LABEL[state]} ({n})" for state,n in numbers.items())

    for goal in query("select * from architecture_goal order by ard"):
        ident = goal["ard"]
        soc = ident.replace("ARD-","SOC-")
        children = [ss for ss,p in plans.items() if p["ard"]==ident]
        rows = [r for r in req.values() if r["ard"]==ident]
        scope = "Baseline" if rows[0]["scope"]=="baseline" else "Proposal"
        body = (f'<p class="lead">{e(goal["rationale"])}</p>'
                f'<aside><b>{len(rows)} requirements · {len(children)} subsystems</b><p>{counts(rows)}</p></aside>'
                f'<h3>{link(soc)} · {e(arch[soc]["title"])}</h3><p>{e(arch[soc]["expectation"])}</p>'
                f'<h3>What must pass</h3><p>{e(goal["acceptance"])}</p>'
                '<h3>Subsystems and tests</h3>')
        for ss in children:
            subrows = [r for r in rows if r["subsystem"]==ss]
            body += (jump("arch",ss,ss+" · "+arch[ss]["title"])+
                     f'<div><small>{counts(subrows)}</small></div>')
        blocked = [(r["id"],) for r in rows if r["verification_status"]=="blocked"]
        if blocked:
            body += "<h3>Blocked requirements</h3>"+related(blocked)
        body += (f'<h3>What remains open</h3><p>{e(goal["open"])}</p>'
                 f'<h3>What firmware should record</h3><p>{e(goal["firmware"])}</p>'
                 f'<h3>Operating conditions and sources</h3><p>{e(goal["boundary"])}</p>'+source_links(ident)
                 +'<h3>Related goals</h3>'+"".join(jump("arch",g,g) for g in goal["related"].split())
                 +'<p>'+link(ident,"Full review in Markdown")+' · <a href="wiki/architecture.csv" download>Trace CSV</a></p>')
        add("arch",ident,goal["question"],"Goals",scope,body,
            " ".join([soc,arch[soc]["title"],*children,*[r["id"] for r in rows],*goal]))

    for ss,plan in plans.items():
        rows = [r for r in req.values() if r["subsystem"]==ss]
        scope = "Baseline" if rows[0]["scope"]=="baseline" else "Proposal"
        body = (jump("arch",plan["ard"],plan["ard"])+" → "+link(plan["soc"])+" → "+e(ss)
                +f'<p class="lead">{e(arch[ss]["expectation"])}</p><h3>Sources</h3>'+source_links(ss)
                +f'<h3>How to run the test</h3><p>{e(plan["scenario"])}</p>'
                f'<aside><b>Pass criterion</b><p>{e(plan["pass_rule"])}</p></aside>'
                f'<h3>Evidence to save</h3><p>{e(plan["evidence"])}</p>'
                f'<h3>IP requirements and physical targets</h3><small>{counts(rows)}</small>')
        for r in rows:
            mode="req" if r["scope"]=="baseline" else "draft"
            k=r["id"]
            targets=query("""select block,stage,impact,historical_stage,physical_id
                             from trace where id=? order by block""",k)
            paths=[]
            for b,st,note,hist,pid in targets:
                target = jump("pnr",b,b) if hist!="separate" else link(pid,b)
                text = STAGES[st] + (" · Needs review" if note else "")
                paths.append(target+f' <small>{e(text)}</small>')
            body += ('<section class="testcase">'+jump(mode,k,k+" · "+r["name"])+
                     f'<div class="meta">{tag(state_for(r))} {link(r["ip"])} → {link(r["verification"])}</div>'
                     f'<p>{e(r["expectation"])}</p>'+"<br>".join(paths)+"</section>")
        body += '<p>'+link(ss,"Full subsystem review")+'</p>'
        add("arch",ss,arch[ss]["title"],"Subsystems",scope,body,
            " ".join([*plan,*[r["id"] for r in rows],*[r["name"] for r in rows]]))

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

    outcomes = {r["id"]:r for r in query("select * from blocker_review order by report is null,scope,id")}
    fpga = {r["id"]:r for r in query("""select * from fpga_status
        order by case fpga_status when 'Latest board run' then 1 when 'Earlier board run' then 2
        when 'Build only' then 3 else 4 end, strongest_coverage desc, id""")}
    board = {}
    for r in query("select * from fpga_evidence order by run_order desc"):
        board.setdefault(r["requirement"], []).append(r)
    def board_link(k):
        row = fpga[k]
        text = row["fpga_status"]
        if row["board_runs"]:
            text += " · "+row["strongest_coverage"].lower()+" passed"
        return jump("fpga", k, "FPGA · "+text)+f' <a href="engineering.html#req/{e(k)}">V10 · RTL &amp; ECO</a>'
    for k,row in fpga.items():
        r = req[k]
        body = f'<p class="lead">{e(r["expectation"])}</p>'
        body += jump("draft" if r["scope"]=="proposal" else "req",k,"Requirement and pass criteria")
        body += jump("sdd",k,"SDD and review")
        if k not in board:
            body += "<p>No physical KV260 evidence is linked to this requirement. Simulator and P&amp;R results are tracked separately.</p>"
        for t in board.get(k, []):
            body += f'<h3>{e(t["probe"])} · {e(t["title"])}</h3>'
            if t["board_log"]:
                body += (f'<p><b>KV260 · {e(t["coverage"].lower())} passed</b> · '
                         f'<a href="{e(t["board_log"])}">Physical board log</a></p>'
                         f'<p>{e(t["tested"])}</p><aside><b>Remaining work</b><p>{e(t["remaining"])}</p></aside>')
            else:
                body += '<p>Build only. No physical board run recorded.</p>'
            body += (f'<p><a href="{e(t["timing_report"])}">Vivado timing</a> · {t["clock_mhz"]} MHz · '
                     f'Setup {t["setup_ns"]:+.3f} ns · Hold {t["hold_ns"]:+.3f} ns · '
                     f'<a href="{e(t["route_report"])}">Route</a></p>'
                     f'<small>Bitstream SHA-256 · {e(t["bitstream_sha256"][:16])}…</small>')
        body += '<p><a href="wiki/FPGA.md">FPGA verification matrix</a> · '+link(r["verification"],"Verification record")+'</p>'
        terms = [r["subsystem"],r["ard"],r["ip"],r["verification"]]
        terms.extend(" ".join((t["probe"],t["tested"],t["coverage"])) for t in board.get(k,[]))
        add("fpga",k,r["name"],r["domain"],row["fpga_status"],body," ".join(terms))
    runs = {}
    for row in query("select * from requirement_run order by run_date desc,id"):
        runs.setdefault(row["requirement"], []).append(row)
    def run_terms(k):
        return " ".join(r["id"]+" "+r["platform"] for r in runs.get(k, ()))

    def measured_runs(k):
        records = runs.get(k, ())
        if not records:
            return ""
        return (f'<h3>Read directory · {e(records[0]["run_date"])}</h3>'
                + table(["Platform","Measured scope","Passed"],(
                    (f'<a href="{e(t["log"])}">{e(t["id"])}</a><br>{e(t["platform"])}',e(t["summary"]),
                     f'{t["passed"]:,}/{t["total"]:,} {e(t["unit"])}') for t in records))
                + '<p>Run details · ' + ' · '.join(f'<a href="{e(url)}">{e(url.split("/")[1])}</a>'
                    for url in dict.fromkeys(t["report"] for t in records)) + '</p>')
    for k, r in outcomes.items():
        original = req[k]
        scope = "Baseline" if r["scope"]=="baseline" else "Proposal"
        measured = r["measurement"] or ""
        body = f'<p class="lead">{e(original["expectation"])}</p>'
        if measured:
            body += (f'<h3>What we measured</h3><p>{e(measured)}</p>'
                     f'<p><a href="{e(r["report"])}">Run report, logs and RTL</a></p>')
        body += (f'<aside><b>Remaining work</b><p>{e(r["next_action"])}</p></aside>'
                 + '<h3>Original review · Blocked</h3>' + related([(k,)]) + jump("sdd",k,"SDD trace") + trace(original)
                 + '<p><a href="wiki/retests.md">All follow-ups</a></p>')
        add("retest", k, original["name"], scope, r["retest_status"], board_link(k)+body+measured_runs(k),
            " ".join((r["subsystem"],r["ard"],measured,r["next_action"],run_terms(k))))

    for k, r in req.items():
        proposal = r["scope"]=="proposal"
        state = state_for(r)
        extra = [r["name"],r["title"],r["acceptance"],r["expectation"],r["source_ref"] or "",r["note"] or "",run_terms(k)]
        body = f'<p class="lead">{e(r["expectation"])}</p>'
        body += jump("sdd",k,"SDD · Concept to GDS" if not proposal else "SDD · Design allocation")
        body += board_link(k)
        if k == "need/rate":
            body += ('<p><b>What the spec says</b> · HBF 0.7.0, page 16, Table 4 lists 3.072 TB/s as the '
                     'maximum user bandwidth for speed grade 3. Sustaining that rate is the project’s test target.</p>')
        if k in outcomes:
            body += jump("retest",k,"Latest test · "+outcomes[k]["retest_status"])
            extra.extend([outcomes[k]["measurement"] or "",outcomes[k]["next_action"]])
        body += measured_runs(k)
        extra.extend(t["id"]+" "+t["platform"] for t in query("select * from requirement_run where requirement=?",k))
        if r["note"]:
            label = "Original review" if state=="blocked" else "What we know so far"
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
        body += source_links(r["ip"])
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
        body = (f'<p class="lead">{e(desc["summary"])}</p><h3>Original layout run</h3><code>{e(r["run"])}</code>'
                f'<p>{e(r["frequency"])} MHz · {e(r["violations"])}</p>')
        state = r["stage"]
        if title == "hbf_rd_dir":
            latest = query("select * from physical_trial where selected order by block,corner desc")
            directory = [t for t in latest if t["block"]==title]
            worst = min(directory,key=lambda t:t["setup_ps"])
            state = worst["result"]
            trials = query("select * from physical_trial where block=? order by corner desc,setup_ps desc",title)
            samples = query("select * from layout_window where routing_report=? order by period_ps",
                            worst["routing_report"])
            sweep = ""
            if samples:
                sweep = ('<details><summary>Fixed route at other clock periods</summary>'
                         '<p>Each row shows the lower slack across SS and FF. The same SDC scales fractional '
                         'I/O budgets with each period. Only the 900 ps row counts toward the requirement.</p>'
                         + table(["Period (ps)","Setup (ps)","Hold (ps)","Both corners"],
                                  ((s["period_ps"],s["setup_ps"],s["hold_ps"],
                                    "Nonnegative" if s["timing_met"] else "Violation") for s in samples))
                         + '</details>')
            report = query("select report from experiment where id='CLOUD-XSIM'")[0][0]
            body = ('<h3>OpenROAD · 900 ps · Google Cloud</h3>'
                    f'<p>Selected directory layout · {e(worst["name"])}. Worst setup slack {worst["setup_ps"]} ps. '
                    'Each corner uses the same routing database. The plane was measured separately.</p>'
                    + table(["Block","Corner","Setup (ps)","Hold (ps)","Route violations","Electrical violations"],
                            ((f'<a href="{e(t["report"])}">{e(t["block"])}</a>',t["corner"],t["setup_ps"],
                              t["hold_ps"],t["drc"],t["electrical"]) for t in latest))
                    + f'<p><a href="{e(report)}#physical-design">Implementation and critical paths</a></p>'
                    + sweep
                    + '<details><summary>Compare directory runs</summary>'
                    + table(["Run","Corner","Setup (ps)","Hold (ps)","Setup TNS (ps)","Electrical violations","Area (µm²)"],
                            ((f'<a href="{e(t["report"])}">{e(t["name"])}</a>',t["corner"],t["setup_ps"],
                              t["hold_ps"],t["setup_tns_ps"],t["electrical"],t["area_um2"]) for t in trials))
                    + '</details>'+body)
        if r["impact"]:
            body += f'<aside><b>Needs review</b><p>{e(desc["note"])}</p></aside>'
        body += "<h3>Related requirements</h3>" + (related(query(
            "select requirement from physical_link where pnr=? order by requirement",r["id"])) or "No requirements linked yet.")
        body += f'<p>{link(r["id"],"Original block report in Korean")}</p>'
        add("pnr",title,desc["title"],"Needs review" if r["impact"] else "Baseline",state,body,desc["summary"]+" "+(r["run"] or "")
            + (" OpenROAD hbf_rd_plane" if title=="hbf_rd_dir" else ""))

    # Both trees are meaningful in their own repository. Never infer a parent from the other tree.
    review = query("select value from metadata where key='sdd_revision'")[0][0]
    for r in query("select * from sdd_status order by id='sys/S31' desc,domain,id"):
        k = r["id"]
        proposal = r["link_state"]=="proposal"
        diff = r["feature_diff"] or r["check_diffs"]
        bucket = "Proposal only" if proposal else "Linked · review HBF" if diff else "Linked · no differences"
        trail = " → ".join(jump("arch",r[level],r[level]) if level in ("ard","subsystem")
                           else link(r[level]) for level in ("ard","soc","subsystem","ip"))
        report = f'wiki/sdd/{r["domain"]}.md#{r["ip"].lower()}'
        body = (f'<p class="lead">{e(req[k]["expectation"])}</p>'
                +jump("draft" if proposal else "req",k,"Open local requirement")
                +f' <a href="{e(report)}">Full SDD record (Korean)</a>'
                +'<h3>Knowledge Space</h3><p class="trail">'+trail+'</p>')
        if k in outcomes:
            body += jump("retest",k,"Follow-up · "+outcomes[k]["retest_status"])
        decision = query("select state from v8_status where id=?",k)[0][0]
        label = revalidation.LABELS[decision]
        body += f'<aside><b>V8 · {label}</b> · <a href="sdd.html#{e(k)}">Change details</a> · <a href="physical.html#req/{e(k)}">Physical design &amp; PPA</a>'
        for path,kind,detail in query("select path,kind,detail from v8_impact where id=? order by path",k):
            body += f'<p>{e(kind)} · <code>{e(path)}</code> {e(detail)}</p>'
        for test,result,validity in query("select test,outcome,validity from v8_result where id=? order by test",k):
            body += f'<p>{e(test)} · {e(result)} · {e(validity)}</p>'
        body += '</aside>'
        terms = [label,k, r["ard"],r["soc"],r["subsystem"],r["ip"],req[k]["title"],req[k]["source_ref"] or "",
                 r["implementation"],r["verification_status"]]
        if proposal:
            body += ('<aside><b>Awaiting design allocation</b><p>Keep this proposed test outside the '
                     'reviewed hardware totals until an IP owner confirms the requirement and evidence plan.</p></aside>')
        else:
            body += (f'<h3>Concept to GDS · {e(review[:8])}</h3>'
                     '<small>Each path ends at the same IP. Shared allocations count once.</small>')
            for p in query("select * from sdd_path where id=? order by role,subsystem",k):
                path = [p["ard"],p["soc"],p["subsystem"],k]
                body += f'<p><b>{e(p["role"].title())}</b> · <code>{e(" → ".join(path))}</code></p>'
                terms.extend([*path,p["spec"],p["title"],p["goal"]])
            body += ('<p class="peer"></p><h3>Acceptance review</h3>'
                     +table(["Implementation","Verification","Checks passed","Approval record"],[
                         (e(r["implementation"]),tag(state_for(req[k])),
                          f'{r["passed"]} / {r["conditions"]}' if r["conditions"] else "No conditions",
                          e(r["approval"] or "None"))])
                     +f'<p><b>Next step</b> · {sdd_portal.ACTIVITIES[r["activity"]]}</p>')
            if req[k]["note"]:
                body += f'<p>{e(req[k]["note"])}</p>'
            if r["lab"]:
                body += (f'<aside><b>HBF observations</b><p>Lab · {e(r["lab"])} &nbsp; Design graph · '
                         f'{e(r["design_graph"])} &nbsp; Different checks · {r["check_diffs"]}</p>'
                         '<p>Keep these snapshots separate from the acceptance decision.</p></aside>')
            if diff:
                body += table(["Check","Lab","Design graph"],(
                    (jump("hbf",c,c),e(a),e(b)) for c,a,b in query(
                        "select check_id,lab,design_graph from sdd_check_diff where id=? order by check_id",k)))
            issues = query("select distinct issue_id,required_tests from sdd_issue where id=?",k)
            for issue, tests in issues:
                terms += [issue,tests]
                body += f'<h3>Open finding · {e(issue)}</h3><p>Required tests</p>'
                body += "".join(f'<code>{e(t)}</code><br>' for t in json.loads(tests))
            ops = query("""select step,operation,result from sdd_operation join sdd_condition using(id,condition_id)
                           where id=? order by step""",k)
            if ops:
                body += "<h3>Operations</h3>"+"".join(
                    f'<p><code>{e(step)}</code> · {e(name)} · {tag(result)}</p>' for step,name,result in ops)
                terms.extend(f"{step} {name}" for step,name,_ in ops)
            guides = [g for g, in query("select guide from sdd_fw where id=? order by guide",k)]
            syms = query("select symbol,location,access from sdd_symbol where id=? order by symbol",k)
            if guides or syms:
                terms.extend(guides)
                body += '<h3>Controller firmware</h3>'
                if guides:
                    body += f'<p>Guides · {e(" / ".join(guides))}</p>'
                if k=="sys/S31":
                    body += ('<p>Read DMA_DONE once per completion. Read DMA_ERR_PAGE before DMA_ERR_CODE. '
                             'Reading the code removes the error entry.</p>')
                if syms:
                    body += table(["Symbol","Address or offset","Access"], [tuple(map(e,row)) for row in syms])
                    terms.extend(f"{symbol} {addr}" for symbol,addr,_ in syms)
                body += f'<p><code>python3 tools/context.py {e(k)} --full</code></p>'
            body += f'<h3>Code and evidence</h3><p>{r["evidence_rows"]} evidence records · '+link(r["verification"],"Verification review")+"</p>"
            for kind,file,line,url in query("select kind,path,line,url from sdd_source where id=? order by kind desc,path,line", k):
                terms.append(file)
                label = file+(f" L{line}" if line else "")
                body += f'<p><small>{e(kind)}</small> · <a href="{e(url)}" rel="noopener" target="_blank">{e(label)}</a></p>'
            checks = query("select condition_id,result from sdd_condition where id=? order by condition_id",k)
            if checks:
                terms.extend(code for code,_ in checks)
                body += '<details><summary>Individual conditions</summary>'+table(
                    ["Condition","Result"],[(e(code),tag(state)) for code,state in checks])+'</details>'
        body += '<h3>Physical design</h3><p>Check the recorded stage and review notes for each target.</p>'
        for block,hist in query("select block,historical_stage from trace where id=? order by block", k):
            terms.append(block)
            body += jump("pnr",block,block) if hist!="separate" else link("PNR-"+block,block)
        add("sdd",k,r["title"],r["domain"],bucket,board_link(k)+body," ".join(terms))
        data["sdd"][-1]["v8"] = decision
        if not proposal and r["implementation"]!="model":
            data["sdd"][-1].update(hardware=True, implemented=r["implementation"]=="full",
                                    verified=r["verification_status"]=="pass")


    catalog = microarchitecture.catalog(db)
    for mid, p in catalog["plans"].items():
        ips = [catalog["ips"][k] for k in p["members"]]
        terms = [p["interface"], p["data_flow"], p["control_review"]]
        for r in ips:
            terms.extend(r[f] for f in ("ip", "id", "title", "verification"))
            terms.extend(x["path"] for x in r["rtl"])
            terms.extend(x["physical_id"] for x in r["physical"])
            terms.extend(x["test"] for x in r["tests"])
        scope = " / ".join(sorted({r["domain"] for r in ips}))
        add("ma", mid, p["title"], scope, p["state"].title(), "", " ".join(terms))
    for view in ("req","draft","sdd","fpga"):
        for row in data[view]:
            for a in catalog["ips"][row["id"]]["plans"]:
                p = catalog["plans"][a["plan"]]
                row["search"] += " " + (p["id"] + " " + p["title"]).lower()
    for row in data["pnr"]:
        row["plans"] = [m for m, in query(
            "select distinct plan from ma_physical where block=? order by plan", row["id"])]
        row["search"] += " " + " ".join(row["plans"]).lower()

    date = query("select value from metadata where key='updated'")[0][0]
    template = microarchitecture.template(sync_view.template((ROOT / "tools/dashboard.html").read_text()))
    current = query("select value from metadata where key='last_experiment'")[0][0]
    return template.replace("__DATE__", date).replace("__LATEST__",current).replace(
        "__DATA__",json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("</",r"<\/"))


if __name__ == "__main__":
    with closing(sqlite3.connect(DB.as_uri()+"?mode=ro",uri=True)) as db:
        check(db)
        pages = {"index.html":render(db), "sdd.html":sdd_portal.render(db), "engineering.html":portal.render(db)}
    for name,page in pages.items():
        dest = ROOT / name
        if "--check" in sys.argv:
            if dest.read_text()!=page:
                raise SystemExit("stale dashboard "+name)
        else:
            dest.write_text(page,encoding="utf8")
        print(f"{dest.name}: {len(page.encode()):,} bytes")
