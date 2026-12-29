"""Micro Architecture planning objects and their IP-scoped engineering traces."""
from collections import defaultdict
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
PLANNING = ROOT / "planning"
WIKI = ROOT / "wiki/microarchitecture"
INPUTS = [PLANNING / "plans.tsv", PLANNING / "allocations.tsv"]


def read_inputs():
    def rows(path):
        with path.open(encoding="utf-8") as f:
            return list(csv.DictReader(f, delimiter="\t"))

    plans, links = {}, rows(INPUTS[1])
    for p in rows(INPUTS[0]):
        mid = p["id"]
        if not re.fullmatch(r"MA-[A-Z0-9-]+", mid) or mid in plans:
            raise ValueError("Invalid or duplicate plan " + mid)
        if not all(p[f] for f in ("title", "interface", "data_flow", "control_review")):
            raise ValueError("Incomplete plan " + mid)
        if p["reference"] and not re.fullmatch(r"docs/design/[\w.-]+\.md", p["reference"]):
            raise ValueError("Unexpected source path " + mid)
        members = sorted((a["requirement"], a["role"], a["basis"]) for a in links if a["plan"] == mid)
        if not members or not any(role in ("primary", "proposed") for _, role, _ in members):
            raise ValueError("No primary allocation for " + mid)
        p["state"] = "proposed" if members[0][1] == "proposed" else "draft"
        p["revision"] = sha256(json.dumps([p, members], sort_keys=True).encode()).hexdigest()
        plans[mid] = p
    return plans, links


def attach(pages, nodes, edges):
    """Retain the requirement tree. A plan is a fan-out from IP, never a new parent."""
    plans, links = read_inputs()
    ips = {n["criterion"]: k for k, n in nodes.items() if n["type"] == "ip"}
    related = defaultdict(set)
    for mid, p in plans.items():
        nodes[mid] = dict(p, type="micro_architecture", title_en=p["title"],
                          summary_en=p["data_flow"], path=f"wiki/microarchitecture/{mid}.md")
    for a in links:
        ip, mid = ips[a["requirement"]], a["plan"]
        edges.append([ip, "planned_in", mid])
        related[ip].add(mid)
    for source, relation, target in edges:
        if relation == "verified_by":
            related[target].update(related[source])
    for source, relation, target in edges:
        if relation == "physical_context":
            related[target].update(related[source])
    for key, ids in related.items():
        refs = " · ".join(f"[{m} · {plans[m]['title']}](../microarchitecture/{m}.md)" for m in sorted(ids))
        title, body = pages[key+".md"].split("\n\n", 1)
        pages[key+".md"] = f"{title}\n\n**Micro Architecture Planning** · {refs}\n\n{body}"
    pages["index.md"] = pages["index.md"].replace(
        "\n\n", "\n\n[Micro Architecture Planning](../microarchitecture/index.md)\n\n", 1)


def populate(db):
    plans, links = read_inputs()
    db.executemany("""insert into micro_architecture values
        (:id,:title,:interface,:data_flow,:control_review,:reference,:state,:revision)""", plans.values())
    db.executemany("insert into ma_allocation values (:requirement,:plan,:role,:basis)", links)


def check(db):
    plans, links = read_inputs()
    actual = db.execute("select * from micro_architecture order by id").fetchall()
    names = ("id","title","interface","data_flow","control_review","reference","state","revision")
    if [tuple(x) for x in actual] != [tuple(plans[m][k] for k in names) for m in sorted(plans)]:
        raise ValueError("Changed Micro Architecture definitions")
    if {tuple(x) for x in db.execute("select * from ma_allocation")} != {tuple(a.values()) for a in links}:
        raise ValueError("Changed Micro Architecture allocations")
    invalid = db.execute("""select r.id from requirement r
        left join ma_allocation a on a.requirement=r.id and a.role!='shared'
        where a.plan is null or (r.scope='proposal')!=(a.role='proposed')
        union select a.requirement from ma_allocation a join requirement r on r.id=a.requirement
        join micro_architecture m on m.id=a.plan
        where (m.state='proposed')!=(r.scope='proposal') or
          (r.scope='proposal' and (a.role!='proposed' or a.basis!=r.subsystem)) or
          (r.scope='baseline' and not exists (select 1 from sdd_path p
             where p.id=r.id and p.subsystem=a.basis and (p.role=a.role or a.role='shared')))
          or not exists (select 1 from edge where parent=r.ip and child=a.plan and relation='planned_in')
        union select id from sdd_path p where not exists
          (select 1 from ma_allocation a where a.requirement=p.id and a.basis=p.subsystem and a.role=p.role)
        """).fetchall()
    if invalid or db.execute("select count(*) from ma_trace").fetchone()[0] != len(links):
        raise ValueError("Missing or inconsistent plan allocation " + str(invalid[:4]))


def catalog(db):
    """One copy per IP even when assigned to several plans. Never merge on plan alone."""
    cur = db.cursor()
    cur.row_factory = sqlite3.Row

    def rows(sql, *args):
        return [dict(r) for r in cur.execute(sql, args)]

    meta = dict(db.execute("select key,value from metadata"))
    plans = {}
    for p in rows("select * from micro_architecture order by id"):
        if p["reference"]:
            p["reference"] = f"{meta['repository']}/blob/{meta['design']}/" + p["reference"]
        p["members"] = []
        plans[p["id"]] = p
    ips = {}
    for r in rows("""select s.id,s.ip,s.ard,s.soc,s.subsystem,s.domain,s.title,s.implementation,
                      s.verification,s.verification_status,s.passed,s.conditions,s.evidence_rows,
                      e.expectation from sdd_status s join requirement_en e using(id) order by s.id"""):
        k = r["id"]
        r["plans"] = rows("select plan,role,basis from ma_allocation where requirement=? order by role,plan", k)
        for a in r["plans"]:
            plans[a["plan"]]["members"].append(k)
        r["rtl"] = rows("""select path,line,url from sdd_source
                           where id=? and kind='implementation' and path glob 'rtl/*.sv' order by path,line""", k)
        r["tests"] = rows("""select distinct e.condition_id,e.test,e.outcome,e.evaluated_under,s.url
             from sdd_evidence e join sdd_source s on e.id=s.id and e.path=s.path and s.kind='evidence'
             where e.id=? order by 1,2,3,4,5""", k)
        r["fpga"] = rows("""select probe,coverage,tested,remaining,board_log,timing_report
                             from fpga_evidence where requirement=? order by latest desc,probe""", k)
        r["physical"] = rows("""select physical_id,block,stage,historical_stage,historical_run,
                report_url,physical_review,latest_layout from architecture_trace where id=? order by block""", k)
        r["layout"] = rows("select path,block,relation from sdd_layout where id=? order by path,block", k)
        ips[k] = r
    return dict(schema=1, design=meta["design"], review=meta["sdd_revision"],
                trace_sha256=meta["sdd_trace_sha256"], plans=plans, ips=ips)


def csv_trace(db):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    rows = db.execute("select * from ma_trace order by requirement,role,plan")
    writer.writerow([col[0] for col in rows.description])
    writer.writerows(rows)
    return output.getvalue()


def trace_link(key):
    return f"[{key}](../trace/{key}.md)"


def wiki_page(p, data, states):
    mid = p["id"]
    lines = ["# " + p["title"], f"[All plans](index.md) · [{mid} in the dashboard](../../index.html#ma/{mid})"
             f" · {p['state'].title()} · Revision `{p['revision'][:12]}`",
             "## Micro Architecture Planning", "**Interface** · " + p["interface"], p["data_flow"],
             "**Control, limits and open checks** · " + p["control_review"]]
    if p["reference"]:
        lines.append(f"[Design background]({p['reference']}) · RTL revision `{data['design'][:12]}`"
                     f" · Evidence review `{data['review'][:12]}`")
    lines += ["Planning notes describe intended behavior. Check each IP record for evidence. "
              "An accepted layout applies only to the recorded block and run.",
              "## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR"]
    for k in p["members"]:
        r = data["ips"][k]
        a = next(a for a in r["plans"] if a["plan"] == mid)
        hierarchy = " → ".join(trace_link(r[f]) for f in ("ard", "soc", "subsystem", "ip"))
        related = [f"[{x['plan']}]({x['plan']}.md)" for x in r["plans"] if x != a]
        lines += [f"### {r['ip']}", hierarchy + f" → **{mid}** · {a['role']} · {a['basis']}",
                  f"[{k} · {r['title']}](../sdd/{r['domain']}.md#{r['ip'].lower()})", r["expectation"]]
        if related:
            lines.append("Other plans · " + " · ".join(related))
        links = [f"[{s['path']} L{s['line']}]({s['url']})" for s in r["rtl"]]
        score = (f"{r['passed']}/{r['conditions']} criteria passed" if r["conditions"] else "No reviewed criteria")
        lines += ["**RTL Implementation** · " + r["implementation"] + " · " +
                  (" · ".join(links) or "No reviewed RTL location"),
                  f"**Verification** · {trace_link(r['verification'])} · {r['verification_status']} · "
                  f"{score} · {r['evidence_rows']} evidence records · "
                  f"[Revalidation · {states[k]}](../../sdd.html#{k})"]
        if r["tests"]:
            lines.append("\n".join(f"- {t['condition_id']} · [{t['test']}]({t['url']}) · {t['outcome']} "
                                   f"· evaluated under {t['evaluated_under']}" for t in r["tests"]))
        for run in r["fpga"]:
            status = (f"[{run['coverage']} · physical log](../../{run['board_log']}) · "
                      f"{run['tested']} Still open · {run['remaining']}" if run["board_log"] else "Build only")
            lines.append(f"**KV260** · {run['probe']} · {status} · [Timing](../../{run['timing_report']})")
        lines.append("**PnR** · Physical scope for this IP")
        for b in r["physical"]:
            line = f"- {trace_link(b['physical_id'])} · {b['stage']}"
            if b["report_url"]:
                line += f" · [Historical {b['historical_stage']} · {b['historical_run']}]({b['report_url']})"
            lines.append(" · ".join(filter(None, (line, b["physical_review"], b["latest_layout"]))))
        if r["layout"]:
            lines.append("Design mapping\n\n" + "\n".join(
                f"- `{x['path']}` → {x['block']} ({x['relation']})" for x in r["layout"]))
    return "\n\n".join(lines) + "\n"


def outputs(db):
    data = catalog(db)
    raw = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    if re.search("[가-힣]", raw):
        raise ValueError("Missing English translation in planning catalog")
    out = {PLANNING / "catalog.json": raw, WIKI / "trace.csv": csv_trace(db)}
    states = dict(db.execute("select id,state from v8_status"))
    index = ["# Micro Architecture Planning", "", "[LLM wiki](../LLM.md) · [Dashboard](../../index.html#ma/) · "
             "[Allocation trace](trace.csv) · [Authoring guide](../../planning/README.md)", "",
             "Each plan has its own ID and revision. The same IP can contribute to several plans. "
             "Proposals remain outside the reviewed design. All plans await design review.", "",
             "| Plan | Interface | State | IP requirements |", "|---|---|---|---|"]
    for mid, p in data["plans"].items():
        out[WIKI / (mid+".md")] = wiki_page(p, data, states)
        index.append(f"| [{mid} · {p['title']}]({mid}.md) | {p['interface']} | {p['state']} | {len(p['members'])} |")
    out[WIKI / "index.md"] = "\n".join(index) + "\n"
    return out


def template(page):
    """Embed data and the shared read-only renderer in each standalone page."""
    tools = ROOT / "tools"
    raw = (PLANNING / "catalog.json").read_text().replace("<", r"\u003c")
    script = ('<script type="application/json" id="ma-data">' + raw + '</script>\n<script>\n'
              + (tools / "planning.js").read_text()
              + '\nconst maData=JSON.parse(document.getElementById("ma-data").textContent);\n</script>')
    return page.replace("</style>", (tools / "planning.css").read_text()+"</style>", 1).replace("__PLANNING__", script)
