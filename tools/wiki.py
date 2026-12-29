#!/usr/bin/env python3
"""Compile reviewable Markdown, graph and flat traces. Python 3.11+, standard library."""
import argparse
import csv
from collections import Counter, defaultdict
import io
import json
from pathlib import Path
import re
import tomllib
from urllib.parse import quote
if __package__:
    from . import requirements as req
    from . import architecture, retest, microarchitecture
else:
    import requirements as req
    import architecture, retest, microarchitecture

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "wiki/trace"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def read(name):
    return (DATA / name).read_text(encoding="utf8")


def records(name, key):
    result = {}
    for row in csv.DictReader(io.StringIO(read(name)), delimiter="\t"):
        k = row.pop(key)
        require(k and k not in result, f"duplicate or empty {key}: {k}")
        result[k] = row
    return result


def link(key, title=None):
    return f"[{title or key}]({key}.md)"


def table(headers, rows):
    def line(row):
        return "| " + " | ".join(str(x).replace("|", r"\|").replace("\n", " ") for x in row) + " |"
    return "\n".join([line(headers), line(["---"] * len(headers)), *(line(r) for r in rows)])


def ip(key):
    return "IP-" + key.replace("/", "-").replace("need-", "hbf-")


def verdict(r):
    if r.get("proposal"):
        return req.STATES[r["verification_state"]]
    return "pass (모델)" if r["implementation_state"] == "model" and r["verification_state"] == "pass" else r["verification_state"]


def counts(keys, criteria):
    total = Counter(verdict(criteria[k]) for k in keys)
    return f"{sum(total.values())}건 · " + " · ".join(f"{s} {n}" for s, n in sorted(total.items()))


SCOPES = {
    "@media": "코어 NAND 실물과 모델의 경계. 공급사·공정 증거가 필요하다.",
    "@package": "다이·패키지 또는 보드 수준의 물리 검증이 필요하다.",
    "@system": "통합 설계와 전체 경로의 판정이 필요하다.",
    "@software": "펌웨어·제어 경로를 하드웨어와 함께 검증해야 한다.",
    "@model": "모델 평가다. 개별 게이트 배치와 연결하지 않는다.",
    "@optional": "보류 기능이다. 범위 확정과 구현 근거가 필요하다.",
    "@missing": "해당 기능에 대해 확정한 물리 블록이나 배선 결과가 없다.",
    "@phy": "실물 PHY와 링크의 전기 측정이 필요하다.",
}

RESULT_EN = {"pass":"Passed", "gap":"Needs evidence", "blocked":"Blocked",
             "deferred":"Deferred", "planned":"Test planned", "conditional":"If selected"}


def english_overview(pages, nodes, criteria, layouts, allocation, groups, subs, impact):
    """Give each graph node a short English description and keep the original notes."""
    english = records("english.tsv","id")
    arch = records("architecture_en.tsv","id")
    review = records("review_en.tsv","id")
    blocks = records("layout_en.tsv","block")
    changes = records("impact_en.tsv","block")
    keys = {ip(k):k for k in criteria}
    keys.update({"V-"+ip(k)[3:]:k for k in criteria})
    require(english.keys() == criteria.keys(), "English requirement mismatch")
    require(arch.keys() == {k for k in nodes if k.startswith(("SOC-","SS-"))}, "English architecture mismatch")
    require(changes.keys() == impact.keys(), "Missing physical review note")
    require(blocks.keys() == {k.removeprefix("PNR-") for k,n in nodes.items() if n["type"]=="pnr"}, "English block mismatch")

    def result(k):
        return "Model only" if verdict(criteria[k]) == "pass (모델)" else RESULT_EN[criteria[k]["verification_state"]]

    for code,n in nodes.items():
        mode = n["type"]
        detail, note = [], None
        if mode in ("ip","verification"):
            k = keys[code]
            title, summary = english[k]["title"], english[k]["expectation"]
            note = review.get(k,{}).get("note")
            scope = "draft" if criteria[k].get("proposal") else "req"
            label = "Proposal" if scope=="draft" else "Baseline"
            detail.append(f"**{label} · {result(k)}** · [Open in the dashboard](../../index.html#{scope}/{k})")
            ss = allocation[k]["subsystem"]
            soc = subs[ss]["soc"]
            path = [soc.replace("SOC-","ARD-"),soc,ss,ip(k),"V-"+ip(k)[3:]]
            detail.append(" → ".join(link(step) if step!=code else step for step in path))
            if mode=="ip":
                detail.append("Physical design · "+" · ".join(link("PNR-"+b.lstrip("@"),b.lstrip("@"))
                                                              for b in allocation[k]["pnr"].split()))
        elif mode=="pnr":
            block = code.removeprefix("PNR-")
            title, summary = blocks[block]["title"],blocks[block]["summary"]
            if block in layouts:
                note = changes.get(block,{}).get("note")
                detail.append(f"Last ASAP7 stage · {n['stage']} · [Open block history](../../index.html#pnr/{quote(n['title'])})")
            else:
                detail.append("This work needs its own review outside the block layout flow.")
        else:
            item = arch[code.replace("ARD-","SOC-")]
            title, summary = item["title"],item["expectation"]
            if mode=="ard":
                detail.append("SoC requirement · "+link(code.replace("ARD-","SOC-")))
            elif mode=="soc":
                detail.append("Architecture goal · "+link(code.replace("SOC-","ARD-")))
                detail.append(table(["Subsystem","What it must do"],
                    ((link(ss,arch[ss]["title"]),arch[ss]["expectation"]) for ss,r in subs.items() if r["soc"]==code)))
        n.update(title_en=title,summary_en=summary)
        if note:
            detail.insert(0,"**Original review note** · "+note)
            n["note_en"] = note
        body = pages[code+".md"].split("\n\n",1)[1]
        first = ["## Pass criterion",summary] if mode=="verification" else [summary]
        intro = [f"# {title}", f"`{code}` · [Guide](../guide.md) · [Design status](../../index.html)",*first,
                 *detail, "## 설계 기록 · "+n["title"]]
        pages[code+".md"] = "\n\n".join(intro)+"\n\n"+body
    architecture.enrich(pages,nodes,criteria,groups,subs,allocation,ip,link,table,req.physical_status,result)


def compile_space():
    review = json.loads(read("design.json"))
    criteria, layouts = review["criteria"], review["layout"]
    sources = json.loads(read("sources.json"))
    socs = tomllib.loads(read("architecture.toml"))
    subs = records("subsystems.tsv", "id")
    allocation = records("allocation.tsv", "criterion")
    changes = json.loads(read("updates.json"))
    impact = changes["impact"]
    observed = changes["observations"]
    fw = json.loads(read("fw.json"))
    registers = {r["name"] for r in fw["registers"]}
    fw_links = defaultdict(list)
    for names, info in records("fw_map.tsv", "names").items():
        require(set(names.split()) <= registers, f"unknown register: {names}")
        for k in info["criteria"].split():
            require(k in criteria, f"unknown FW requirement: {k}")
            fw_links[k].extend(names.split())
    current = json.loads(read("lab.json"))["hbf_review"]
    require(allocation.keys() == criteria.keys(), f"allocation mismatch: {allocation.keys() ^ criteria.keys()}")
    original = list(criteria)
    ext, profiles, sections = req.load(records, sources, criteria, registers)
    backlinks = defaultdict(list)
    for k, r in ext.items():
        allocation[k] = r
        criteria[k] = dict(title=r["title"], proposal=True, implementation_state="unassessed",
                           verification_state=r["state"])
        fw_links[k].extend(req.words(r["fw"]))
        for old in r["related"].split():
            backlinks[old].append(k)
    require(set(impact) <= layouts.keys(), "unknown impacted block")
    require(set(observed) <= criteria.keys(), "observation without criterion")
    require({s["soc"] for s in subs.values()} == socs.keys(), "orphan SoC goal or subsystem")
    require({a["subsystem"] for a in allocation.values()} == subs.keys(), "orphan subsystem or IP")
    notes = defaultdict(list)
    for note in changes["notes"]:
        for spec, pages in note["pages"].items():
            require(all(1 <= p <= sources[spec]["pages"] for p in pages), f"invalid page: {spec}")
        for k in note["items"].split():
            require(k in criteria, f"unknown reference: {k}")
            notes[k].append(note)
    groups, reverse = defaultdict(list), defaultdict(list)
    for key, alloc in allocation.items():
        group = alloc["subsystem"]
        blocks = alloc["pnr"].split()
        require(blocks and len(set(blocks)) == len(blocks), f"missing or duplicate P&R target: {key}")
        for block in blocks:
            require(block in layouts or block in SCOPES, f"unknown layout: {block}")
            reverse[block].append(key)
        groups[group].append(key)
        groups[subs[group]["soc"]].append(key)

    pages, nodes, edges = {}, {}, []
    def node(code, kind, title, body, **attrs):
        require(re.fullmatch(r"[\w.-]+", code) and code not in nodes, f"bad ID: {code}")
        nodes[code] = dict(id=code, type=kind, title=title, path=f"wiki/trace/{code}.md", **attrs)
        pages[code + ".md"] = (f"# {code} · {title}\n\n[홈](../../README.md) · [전체 목록](index.md) · "
                               "[판정 기준](../method.md) · [원문 목록](../../raw/README.md)\n\n" + "\n\n".join(body) + "\n")

    def edge(a, relation, b):
        edges.append([a, relation, b])

    def ref(path, n=None, design=False):
        commit = review["design" if design else "review"]
        return f"{review['repository']}/blob/{commit}/{path}" + (f"#L{n}" if n else "")

    def pnr(block):
        return "PNR-" + block.lstrip("@")

    def stages(blocks, links=True):
        result = []
        for b in blocks:
            state = layouts[b]["stage"] if b in layouts else "별도 판정"
            label = b.lstrip("@") + " · " + state + (" · 재검토" if b in impact else "")
            result.append(link(pnr(b), label) if links else label)
        return " / ".join(result)

    def planned_stages(blocks):
        return " / ".join(link(pnr(b), b.lstrip("@")+" · "+req.physical_status(b)) for b in blocks)

    def chain(k):
        ss = allocation[k]["subsystem"]
        soc = subs[ss]["soc"]
        return soc.replace("SOC-", "ARD-"), soc, ss, ip(k), "V-" + ip(k)[3:]

    def row(k):
        r = criteria[k]
        *_, ident, v = chain(k)
        extra = " · 관찰" if k in observed else ""
        return (link(ident, k), r["title"], r["implementation_state"], link(v, verdict(r) + extra),
                (planned_stages if k in ext else stages)(allocation[k]["pnr"].split()))

    headings = ["ID", "IP·통합 조건", "구현", "검증", "P&R 상태·별도 범위"]
    index = ["# 요구사항 추적표", "[홈](../../README.md) · [아키텍처](../ARD.md) · [판정 기준](../method.md) · [배치·배선](pnr.md)",
             "고정 검토본 · "+counts(original, criteria), "[신규 제안](proposals.md) · "+counts(ext, criteria)
             +" · [NAND 후보](profiles.md) · [UCIe 3.0 절별 색인](UCIe.md)",
             "‘관찰’은 후속 시험이 있는 항목이다. 신규 조건의 검증과 배선은 과거 판정을 승계하지 않는다."]
    goals = []
    for soc, goal in socs.items():
        ard = soc.replace("SOC-", "ARD-")
        children = [sid for sid, sub in subs.items() if sub["soc"] == soc]
        node(ard, "ard", goal["title"], ["[ARD 초안](../ARD.md)", goal["objective"], "## 근거",
             goal["basis"], "## 배정된 SoC 요구사항", link(soc) + " · " + goal["requirement"],
             "## 검토 조건", goal["review"]])
        edge(ard, "allocated_to", soc)
        node(soc, "soc", goal["title"], [link(ard) + " → " + soc, goal["requirement"], goal["review"],
             "## 하위 검증 계획" if groups[soc][0] in ext else "## 하위 검증 기준선", counts(groups[soc], criteria),
             table(["서브시스템", "책임", "조건 수"], [(link(s, subs[s]["title"]), subs[s]["requirement"], len(groups[s])) for s in children])])
        goals.append((link(ard), link(soc, goal["title"]), len(children), counts(groups[soc], criteria)))
        for ss in children:
            edge(soc, "allocated_to", ss)
            summary = [f"{link(ard)} → {link(soc)} → {ss}", subs[ss]["requirement"], counts(groups[ss], criteria),
                       table(headings, [row(k) for k in groups[ss]])]
            node(ss, "subsystem", subs[ss]["title"], summary)
            index.extend([f"## {link(ss, subs[ss]['title'])} · {link(soc)}", summary[-1]])
    index.insert(5, table(["ARD", "SoC", "서브시스템", "검증 상태"], goals))
    pages["index.md"] = "\n\n".join(index) + "\n"

    flat = io.StringIO()
    writer = csv.writer(flat, lineterminator="\n")
    writer.writerow(["ard", "soc", "subsystem", "ip", "criterion", "title", "implementation",
                     "verification_id", "baseline", "observation", "pnr_id", "stage", "impact",
                     "scope", "verification_status", "historical_stage", "spec_sections", "profiles"])
    for k, r in criteria.items():
        ard, soc, ss, ident, v = chain(k)
        edge(ss, "allocated_to", ident)
        edge(ident, "verified_by", v)
        blocks = allocation[k]["pnr"].split()
        for b in blocks:
            edge(v, "physical_context", pnr(b))
            stage = layouts.get(b, {}).get("stage", "separate")
            writer.writerow([ard, soc, ss, ident, k, r["title"], r["implementation_state"], v,
                             "" if k in ext else verdict(r), observed.get(k, ""), pnr(b),
                             req.physical_status(b) if k in ext else stage, impact.get(b, ""),
                             "proposal" if k in ext else "baseline", r["verification_state"], stage,
                             " ".join(ext.get(k,{}).get("sections",[])), " ".join(ext.get(k,{}).get("profile_ids",[]))])
        crumbs = " → ".join(map(link, (ard, soc, ss)))
        if k in ext:
            x = ext[k]
            for old in x["related"].split():
                edge(ident, "refines", ip(old))
            related = " · ".join(link(ip(old), old) for old in x["related"].split())
            target = f"[{x['target']}]({ref(x['target'])})"
            statements = [f"{crumbs} → {k} → {link(v, verdict(r))}", "**신규 설계 조건 · 검토 초안**",
                          x["requirement"], "## 근거와 적용 판본", " · ".join(x["citations"]),
                          "## 기존 설계와의 관계", related,
                          "검토할 코드 · "+target+" · 관련 파일의 존재만으로 구현을 인정하지 않는다."]
            if x["profile_ids"]:
                statements.append("[매체 후보](profiles.md) · "+" · ".join(
                    link(ip(a),a) if a!=k else k for a in x["profile_ids"]))
            if fw_links[k]:
                statements.append("FW 관측점 · "+" · ".join(
                    f"[{reg}](../fw/registers.md#{reg.lower()})" for reg in fw_links[k]))
            statements.extend(["## 검증과 물리 범위",link(v,"시험 방법과 합격 조건")+" → "+planned_stages(blocks)])
            node(ident,"ip",r["title"],statements,criterion=k,implementation="unassessed",
                 proposal=True,sections=x["sections"],profiles=x["profile_ids"])
            node(v,"verification",r["title"],[f"{crumbs} → {link(ident,k)} → {v}",
                 "**신규 검증 · "+verdict(r)+"**",x["reason"],"## 시험과 합격 기준",x["test"],
                 "## 기존 시험을 조사할 출발점"," · ".join(link("V-"+ip(a)[3:],a) for a in x["related"].split()),
                 "이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.",
                 "## 물리 범위",planned_stages(blocks),"[상태 해석](../method.md)"],
                 status=x["state"],proposal=True,observation=None)
            continue
        statements = [f"{crumbs} → `{k}` → {link(v, '검증 ' + verdict(r))}",
                      "## 판정할 조건", r["criterion"], "## 출처", r["source_ref"]]
        hbf = set(r["hbf_pages"]) | {int(x) for x in re.findall(r"HBF07\.p(\d+)", r["source_ref"])}
        if hbf:
            require(min(hbf) > 0 and max(hbf) <= sources["HBF"]["pages"], f"HBF page: {k}")
            statements.append("[HBF 원문](" + sources["HBF"]["url"] + ") · 관련 페이지 " + ", ".join(map(str, sorted(hbf))))
        if notes[k]:
            statements.append("## 관련 설계 노트")
            for note in notes[k]:
                pp = [f"{s} p. " + ", ".join(map(str, p)) for s, p in note["pages"].items()]
                statements.append(f"- [{note['label']}](../{note['file']}.md)" + (" · " + " / ".join(pp) if pp else ""))
        statements.extend(["## 구현 기준선", f"`{r['implementation_state']}` · {r.get('observation') or '관찰 기록 없음'}"])
        if r["sources"]:
            statements.append("\n".join(f"- [{p} L{n}]({ref(p,n,True)})" for p, n in r["sources"]))
        else:
            statements.append("검토본에 확인된 소스 줄이 없다.")
        statements.extend(["## 추적", link(v, "시험·증거·보류 사유") + " → " + stages(blocks)])
        if k in fw_links:
            statements.extend(["## FW 레지스터", " · ".join(
                f"[{name}](../fw/registers.md#{name.lower()})" for name in fw_links[k])])
        if k in observed:
            statements.append("**후속 관찰**\n\n" + observed[k])
        if backlinks[k]:
            statements.extend(["## 관련 신규 조건"," · ".join(link(ip(p),p) for p in backlinks[k])])
        node(ident, "ip", r["title"], statements, criterion=k, implementation=r["implementation_state"])
        test = [f"{crumbs} → {link(ident, k)} → {v}", f"**검증 기준선 · {verdict(r)}**",
                r.get("decision_reason") or "판정 사유 미기록", r.get("verification_method") or r["criterion"]]
        if k in observed:
            test.extend(["## 후속 관찰", observed[k], "[시험 조건 및 한계](../lab.md)"])
        if k in current:
            test.append(f"[별도 HBF RTL 검토](../lab.md) · {current[k]}")
        test.extend(["## 실행 근거", "아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다."])
        if r["evidence"]:
            commands = list(dict.fromkeys(e.get("command", "") for e in r["evidence"] if e.get("command")))
            rows = []
            for e in r["evidence"]:
                run = e.get("run_id") or "기록"
                metric = f" · {e['measured']} / {e.get('minimum','?')}" if "measured" in e else ""
                rows.append((e["condition_id"], e.get("test_id", ""), e["outcome"] + metric,
                             f"[{run}]({ref(e['path'])})", e.get("evaluated_under", "")))
            test.append(table(["조건", "시험", "결과 · 측정/하한", "자료", "평가 대상"], rows))
            if commands:
                test.extend(["### 기록된 실행 명령", "```sh\n" + "\n".join(commands) + "\n```"])
        else:
            test.append("기준선에서 이 조건에 연결된 개별 실행 자료가 없다.")
        test.extend(["## 관련 배치·배선", stages(blocks)])
        node(v, "verification", r["title"], test, status=verdict(r), observation=observed.get(k))


    physical = ["# 블록 단위 P&R", "[홈](../../README.md) · [전체 요구사항](index.md) · [판정 기준](../method.md)",
                "ASAP7 예측 공정의 과거 블록 기록이다. 재검토 표시는 변경 RTL의 영향을 받는 범위다. 요구사항 매핑이 없는 블록도 보존한다."]
    runs = []
    for block in [*layouts, *SCOPES]:
        used = reverse[block]
        if block in SCOPES and not used:
            continue
        if block in layouts:
            r = layouts[block]
            status = r["stage"]
            label = r["block"]
            summary = ["[P&R 전체 목록](pnr.md)", r["role"], f"**기록 단계 · {status}**",
                       table(["실행", "셀", "매크로", "MHz", "기록된 위반·경고"],
                             [(r["run"], r["cells"], r["macros"], r["mhz"], r["issues"])]),
                       "주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.",
                       f"[원본 표]({ref('docs/layout_state.md',r['line'])}) · [판정 내역]({ref('flow/plan/judged.md')})"]
            if block in impact:
                summary.extend(["## 변경 영향 · 재검토", impact[block]])
            runs.append((link(pnr(block), label), status, r["mhz"], len(used), "재검토" if block in impact else "기준선"))
        else:
            status = "separate"
            label = block[1:]
            summary = ["[P&R 전체 목록](pnr.md)", "## 별도 판정", SCOPES[block]]
        summary.append("## 이 범위를 참조하는 요구사항")
        old = [k for k in used if k not in ext]
        new = [k for k in used if k in ext]
        summary.append(table(headings[:-1], [row(k)[:-1] for k in old]) if old else "기존 심사 항목이 없다.")
        if new:
            summary.extend(["## 신규 조건 · "+req.physical_status(block),
                            "과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.",
                            table(headings[:-1], [row(k)[:-1] for k in new])])
        node(pnr(block), "pnr", label, summary, stage=status, impact=impact.get(block))
    physical.append(table(["블록", "단계", "MHz", "참조 수", "변경 영향"], runs))
    physical.append("## 개별 배선 결과가 없는 범위")
    physical.extend(f"- {link(pnr(b))} · {SCOPES[b]}" for b in SCOPES if reverse[b])
    pages["pnr.md"] = "\n\n".join(physical) + "\n"
    req.indexes(pages, ext, profiles, sections, table, link)

    architecture.load(read,records,require,nodes,(review,criteria,subs,allocation,sources,sections,ext),ip)
    english_overview(pages,nodes,criteria,layouts,allocation,groups,subs,impact)
    retest.attach(pages,nodes,read,ip,subs,allocation,table,link,require)
    for a, relation, b in edges:
        require(a in nodes and b in nodes, f"broken edge {a} → {b}")
        first, last = (pages[x + ".md"] for x in (a, b))
        require(f"]({b}.md)" in first and f"]({a}.md)" in last, f"missing backlink {a} ↔ {b}")
    microarchitecture.attach(pages, nodes, edges)
    graph = {"design": review["design"], "review": review["review"], "nodes": list(nodes.values()), "edges": edges}
    pages["graph.json"] = json.dumps(graph, ensure_ascii=False, indent=1) + "\n"
    pages["trace.csv"] = flat.getvalue()
    return pages, graph


def validate_docs():
    broken = []
    docs = [ROOT / name for name in ("README.md", "raw/README.md", "db/README.md", "AGENTS.md")]
    docs.extend(sorted((ROOT / "wiki").rglob("*.md")))
    for path in docs:
        lines = path.read_text(encoding="utf8").splitlines()
        fenced = False
        for n, line in enumerate(lines, 1):
            if line.startswith("```"):
                fenced = not fenced
            if not fenced:
                for url in re.findall(r"\]\(([^)]+)\)", line):
                    if url.startswith(("http://", "https://")):
                        continue
                    name, _, anchor = url.partition("#")
                    dest = path.parent / name if name else path
                    if not dest.exists():
                        broken.append(f"{path.name}:{n} → {url}")
                    elif anchor and dest.name == "registers.md":
                        if f"## {anchor.upper()}\n" not in dest.read_text(encoding="utf8"):
                            broken.append(f"{path.name}:{n} → {url}")
    require(not broken, "\n".join(broken[:12]))


def trace(graph, key):
    ids = {r["id"]: r for r in graph["nodes"]}
    aliases = {v["criterion"]: k for k, v in ids.items() if v["type"] == "ip"}
    key = aliases.get(key, key)
    if key not in ids:
        raise SystemExit("Unknown ID: " + key)
    plans = defaultdict(list)
    for a, relation, b in graph["edges"]:
        if relation == "planned_in":
            plans[a].append(b)
    if ids[key]["type"] == "micro_architecture":
        print(key, ids[key]["title_en"], ids[key]["path"])
        for ip_id, members in plans.items():
            if key in members:
                trace(graph, ip_id)
        return
    up, down = defaultdict(list), defaultdict(list)
    for a, relation, b in graph["edges"]:
        if relation in ("refines", "planned_in"):
            continue
        up[b].append(a)
        down[a].append(b)

    def paths(node, arrows):
        if not arrows[node]:
            yield [node]
        for nxt in arrows[node]:
            for tail in paths(nxt, arrows):
                yield [node, *tail]

    for ancestors in paths(key, up):
        for descendants in paths(key, down):
            line = [*reversed(ancestors), *descendants[1:]]
            print(" → ".join(line))
            for node in map(ids.get, line):
                if node["type"] == "ip":
                    print(" ", node["criterion"], node["title_en"], "→", ", ".join(plans[node["id"]]), "→ RTL ·", node["implementation"])
                if node["type"] == "verification":
                    label = node["status"]
                    print(" ", RESULT_EN.get(label, "Model only" if label=="pass (모델)" else label), node.get("note_en",""))
                if node["type"] == "pnr":
                    if any(ids[x].get("proposal") for x in line):
                        print(" ", req.physical_status(("@"+node["title"]) if node["stage"]=="separate" else node["title"]),
                              "· last recorded stage",node["stage"])
                    else:
                        print(" ", node["stage"], node.get("note_en",""))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=("build", "check", "trace"))
    parser.add_argument("id", nargs="?")
    args = parser.parse_args()
    pages, graph = compile_space()
    if args.task == "trace":
        return trace(graph, args.id)
    if args.task == "build":
        OUT.mkdir(exist_ok=True, parents=True)
        for name, data in pages.items():
            (OUT / name).write_text(data, encoding="utf8")
    if args.task == "check":
        stale = {n for n, v in pages.items() if not (OUT/n).exists() or (OUT/n).read_text(encoding="utf8") != v}
        stale.update(p.name for p in OUT.glob("*.md") if p.name not in pages)
        require(not stale, f"stale generated files: {sorted(stale)[:10]}")
        validate_docs()
    print(dict(Counter(r["type"] for r in graph["nodes"])), len(graph["edges"]), "edges")


if __name__ == "__main__":
    main()
