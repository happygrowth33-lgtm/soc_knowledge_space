"""Architecture decisions, subsystem acceptance plans and source-to-layout traces."""
from collections import Counter
import csv
import io
import json
import re
import tomllib

DESIGN = {
    "SOC": "docs/design/soc.md", "DIE": "docs/design/hbf_die.md",
    "READ": "docs/design/hbf_read.md", "TEST": "docs/design/hbf_test.md",
    "MODEL": "docs/npu_hbf_design.md"
}
PUBLIC = {"SK321":"SK hynix TLC", "SKQLC":"SK hynix QLC", "SK375":"SK hynix V10",
          "XL2":"XL-FLASH", "XL3":"XL-FLASH Gen3", "ONFI6":"ONFI 6.0",
          "TOGGLE":"Toggle DDR", "G9":"Micron G9", "PLAN":"SG3 project model"}
STAGES = {"accepted":"Block accepted","clock tree":"Clock tree","routed":"Routed",
          "wires drawn":"Wires drawn","not_run":"Not run","external":"External review",
          "unallocated":"Unassigned","not_applicable":"Not applicable","separate":"Separate scope"}


def load(read, records, require, nodes, graph_inputs, ip):
    review, criteria, subs, allocation, docs, sections, proposals = graph_inputs
    goals = tomllib.loads(read("ard_details.toml"))
    plans = records("subsystem_acceptance.tsv","subsystem")
    catalog = records("public_refs.tsv","id")
    pages = records("hbf_line_pages.tsv","line")
    checks = json.loads(read("hbf_checks.json"))["features"]
    feature_pages = {f["id"]:sorted({c["page"] for c in f["checks"]}) for f in checks}
    require(set(goals) == {k for k,n in nodes.items() if n["type"]=="ard"}, "Incomplete ARD set")
    require(plans.keys()==subs.keys(), "Incomplete subsystem plans")
    tree = f'{review["repository"]}/blob/{review["review"]}'

    def resolve(token):
        code,_,value = token.partition("@")
        if code in DESIGN:
            code = DESIGN[code]
        if code in PUBLIC:
            label,url = PUBLIC[code],catalog[code]["url"]
        elif code=="UCIE":
            s = sections[value]
            label = f'UCIe 3.0 §{value} · PDF p.{s["first"]}'
            url = docs[code]["url"]
        elif code in docs:
            require(1 <= int(value) <= docs[code]["pages"], "Unknown PDF page "+token)
            label = {"HBF":"HBF 0.7.0", "AOU":"AoU 0.8", "ONFI":"ONFI 2.2", "SLC":"SkyHigh Rev. R"}[code]
            label += f" p.{value}"
            url = ("raw/hbf.pdf" if code=="HBF" else docs[code].get("download",docs[code]["url"]))+"#page="+value
        else:
            require(re.fullmatch(r"(docs|ontology|rtl|sw|tb)/[\w./-]+",code) and
                    ".." not in code and int(value)>0, "Unknown design source "+token)
            label,url = f'{code.split("/")[-1]} L{value}',f"{tree}/{code}#L{value}"
        return {"locator":token, "label":label,"url":url}

    def references(tokens):
        require(bool(tokens),"Empty source list")
        return [resolve(t) for t in dict.fromkeys(tokens)]

    for ident,g in goals.items():
        require(set(g)=={"question","rationale","basis","boundary","acceptance","firmware","open","related"}
                and all(g.values()), "Incomplete architecture review "+ident)
        require(set(g["related"])<=goals.keys() and ident not in g["related"],"Invalid related goal "+ident)
        nodes[ident]["sources_en"]=references(g.pop("basis").split())
        nodes[ident]["review_en"]=g
    for ss,p in plans.items():
        require(set(p)=={"anchor","basis","scenario","pass_rule","evidence"} and all(p.values()), "Missing acceptance fields "+ss)
        require(allocation.get(p["anchor"],{}).get("subsystem")==ss, "Wrong anchor for "+ss)
        nodes[ss]["sources_en"]=references(p.pop("basis").split())
        nodes[ss]["review_en"]=p
    for k,r in criteria.items():
        if k in proposals:
            tokens=proposals[k]["refs"].split()
        else:
            ref=r["source_ref"]
            tokens=[f"{p}@{n}" for p,n in re.findall(r"((?:docs|ontology|rtl|sw|tb)/[\w./-]+):(\d+)",ref)]
            tokens += ["TEST@"+n for n in re.findall(r"HBF_TEST\.L(\d+)",ref)]
            pdf = set(r["hbf_pages"]) | set(feature_pages.get(k,[]))
            pdf.update(int(n) for n in re.findall(r"HBF07\.p(\d+)",ref))
            pdf.update(int(pages[n]["page"]) for n in re.findall(r"HBF v0\.7 · L(\d+)",ref))
            tokens += ["HBF@"+str(n) for n in sorted(pdf)]
        require(tokens,"No source for "+k)
        nodes[ip(k)]["sources_en"]=references(tokens)


def source_links(node, prefix="../../"):
    def link(ref):
        url=ref["url"]
        if url.startswith("raw/"):
            url=prefix+url
        return f'[{ref["label"]}]({url})'
    return " · ".join(link(r) for r in node["sources_en"])


def enrich(pages,nodes,criteria,groups,subs,allocation,ip,link,table,stage,result):
    """Keep recorded verdicts distinct from the proposed acceptance procedures."""
    def status(keys):
        states = Counter(result(k) for k in keys)
        names = {"Needs evidence":"need evidence","If selected":"conditional","Test planned":"planned"}
        return " · ".join(f"{n} {names.get(s,s.lower()) if n>1 else s.lower()}" for s,n in sorted(states.items()))

    def insert(ident,lines):
        filename=ident+".md"
        head,body=pages[filename].split("\n\n## 설계 기록",1)
        pages[filename]="\n\n".join([head,*lines])+"\n\n## 설계 기록"+body

    def target(block,proposal):
        ident="PNR-"+block.lstrip("@")
        n=nodes[ident]
        hist=n["stage"]
        current=stage(block) if proposal else hist
        title=STAGES[current]
        if current!=hist and hist!="separate":
            title+=f" (previously {STAGES[hist].lower()})"
        return link(ident,n["title"]),title,n.get("note_en")

    def physical(key):
        rows=[]
        for block in allocation[key]["pnr"].split():
            name,title,note=target(block,criteria[key].get("proposal"))
            rows.append(name+" · "+title+(" · review needed" if note else ""))
        return "<br>".join(rows)

    def layout_table(keys):
        targets={}
        for k in keys:
            for block in allocation[k]["pnr"].split():
                targets.setdefault((block,bool(criteria[k].get("proposal"))),[]).append(k)
        rows=[]
        for (block,proposal),members in sorted(targets.items()):
            name,title,note=target(block,proposal)
            rows.append((name,title,len(members),note or "—"))
        return table(["Target","Place and route","Linked IPs","Reason to review again"],rows)

    def verification(k):
        return link("V-"+ip(k)[3:],result(k))

    def one_row(k):
        refs = nodes[ip(k)]["sources_en"]
        sources = source_links({"sources_en":refs[:3]})
        if len(refs)>3:
            sources+=" · "+link(ip(k),f"+{len(refs)-3} more")
        return (link(ip(k),k),sources,nodes[ip(k)]["summary_en"],verification(k),physical(k))

    for k in criteria:
        block=ip(k)
        ss=allocation[k]["subsystem"]
        refs=source_links(nodes[block])
        insert(block,["## Source and acceptance",refs,
                      f"Review the [subsystem test]({ss}.md) and {verification(k)} for this requirement."])
        insert("V-"+block[3:],["## Source and evidence",refs, "Integration test · "+link(ss,nodes[ss]["title_en"]),
                "### Physical targets",physical(k)])

    for ss,r in subs.items():
        soc=r["soc"]
        ard=soc.replace("SOC-","ARD-")
        p=nodes[ss]["review_en"]
        k=p["anchor"]
        keys=groups[ss]
        scope="Proposed tests" if criteria[keys[0]].get("proposal") else "Baseline review"
        insert(ss,[f"{link(ard)} → {link(soc)} → {ss} · [Open this subsystem](../../index.html#arch/{ss})",
                   "## Sources and test procedure",source_links(nodes[ss]),
                   "**Test setup** · "+p["scenario"],"**Pass criterion** · "+p["pass_rule"],
                   "**Save for review** · "+p["evidence"],
                   f"Example · {link(ip(k),k)} → {verification(k)} → {physical(k).replace('<br>', ' / ')}",
                   f"## {scope} · {len(keys)} requirements",status(keys),
                   "Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.",
                   table(["IP","Original source","Pass criterion","Verification","Place and route"],
                         (one_row(k) for k in keys))])

    for ident,n in nodes.items():
        if n["type"]!="ard":
            continue
        soc=ident.replace("ARD-","SOC-")
        g=n["review_en"]
        ids=[k for k,s in subs.items() if s["soc"]==soc]
        keys=groups[soc]
        rows=[]
        for ss in ids:
            plan=nodes[ss]["review_en"]
            k=plan["anchor"]
            rows.append((link(ss,ss+" · "+nodes[ss]["title_en"]),source_links(nodes[ss]),
                         link(ip(k),k),plan["pass_rule"],verification(k),physical(k)))
        examples=table(["Subsystem","Basis","Example IP","Subsystem pass criterion","IP status","Physical targets"],rows)
        totals=f"{len(keys)} requirements across {len(ids)} subsystems · {status(keys)}"
        blocked=[link("V-"+ip(k)[3:],k) for k in keys if criteria[k]["verification_state"]=="blocked"]
        out=[f"## {g['question']}",g["rationale"],"**Source references** · "+source_links(n),
             "### Operating conditions",g["boundary"],"### What must pass",g["acceptance"],
             "### Firmware responsibilities",g["firmware"],"### What remains open",g["open"],
             "## From the SoC to the physical blocks",totals]
        if blocked:
            out.append("**Blocked reviews** · "+" · ".join(blocked))
        out.extend(["Each subsystem has one example below. Open it for its full IP list, test evidence and layout history.",
                    examples,"### All physical targets",
                    "An IP can use several targets. The recorded stage applies to the reviewed block configuration. Open a target for the original report or the scope of its separate review.",
                    layout_table(keys),"Related goals · "+" · ".join(link(k) for k in g["related"]),
                    f"[All architecture goals](../ARD.md) · [Dashboard](../../index.html#arch/{ident})"])
        insert(ident,out)
        insert(soc,["## How to verify this SoC requirement",source_links(n),g["acceptance"],totals,examples,
                    "Open question · "+g["open"]])


def outputs(root,db,table):
    overview=["# Architecture requirements",
        "[LLM wiki](LLM.md) · [Latest retests](retests.md) · [Dashboard](../index.html#arch/ARD-01) · [End-to-end trace CSV](architecture.csv) · [Original Korean overview](ARD-ko.md)",
        "The design pairs two compute dies with four HBF stacks and eight HBM4 stacks. The NPU reads expert weights from flash and uses HBM for active data. The architecture review asks whether this path stays fast, correct and recoverable under load.",
        "## How to read the review",
        "ARD-01 through ARD-06 organize the 200 baseline requirements. ARD-07 through ARD-10 cover 62 proposed NAND and UCIe requirements. The ten architecture goals and the integration tests below are project decisions. Only the individual verification records carry test outcomes.",
        "Start with a system question. Each goal links to the original sources, its SoC allocation and every subsystem. A subsystem page shows its test procedure, evidence to collect, every IP pass criterion and all physical targets.",
        "The PDF page numbers count from the first page. UCIe links lead to the publisher’s access page. Use the section number and PDF page in the cited edition. Design file links use the pinned project revision. NPU budgets come from the project design. Supplier announcements identify candidates and cannot establish device timing limits.",
        "## Architecture and current review"]
    summary=[]
    detail=[]
    for ident,soc,question,scope,total,passed,model,gap,blocked,deferred,planned,conditional in db.execute(
            "select * from architecture_status order by ard"):
        if scope=="baseline":
            counts=f"{passed} passed · {gap} need evidence · {blocked} blocked · {deferred} deferred"
            if model:
                counts+=f" · {model} model only"
        else:
            counts=f"{planned} planned · {blocked} blocked · {conditional} conditional"
        summary.append((f"[{ident}](trace/{ident}.md)",question,f"[{soc}](trace/{soc}.md)",total,counts))
        for ss,title,anchor,k,verdict in db.execute("""select p.subsystem,a.title,p.anchor,r.ip,r.verification_status
                from subsystem_plan p join requirement r on p.anchor=r.id join architecture_en a on p.subsystem=a.id
                where r.ard=? order by p.rowid""",(ident,)):
            detail.append((f"[{ident}](trace/{ident}.md)",f"[{ss} · {title}](trace/{ss}.md)",
                           f"[{anchor}](trace/{k}.md)",f"[{verdict}](trace/V-{k[3:]}.md)"))
    reviews=[(f"[{b}](trace/{pid}.md)",STAGES[st],note) for b,pid,st,note in db.execute(
        "select block,id,stage,note from pnr join layout_en using(block) where note is not null order by block")]
    overview.extend([table(["Goal","Design question","SoC","IP count","Review status"],summary),
        "## Walk through one example",
        "[HBF Table 4 on page 16](../raw/hbf.pdf#page=16) lists a maximum of 3.072 TB/s for speed grade 3. "
        "The project tests that target across all 16 channels in one measurement window. "
        "[ARD-01](trace/ARD-01.md) → [SOC-01](trace/SOC-01.md) → [SS-IO](trace/SS-IO.md) → "
        "[IP-hbf-rate](trace/IP-hbf-rate.md) → [V-hbf-rate](trace/V-hbf-rate.md) → "
        "[PNR-hbf_base_die_ch](trace/PNR-hbf_base_die_ch.md).",
        "The adapter has a raw-rate test. Simultaneous useful payload still needs evidence. The base die channel reached clock tree construction in a historical ASAP7 run. The thermal performance of the assembled stack has its own review in [ARD-08](trace/ARD-08.md).",
        "## All 34 subsystems",
        "The final column refers to the example IP only. Open the subsystem to see every requirement.",
        table(["Goal","Subsystem","Example requirement","Example status"],detail),
        "## Which physical results need another review?",
        "These blocks have recorded ASAP7 results. Check the changes below before relying on the old timing or routing numbers. Each goal lists all its physical targets, including work outside the block flow.",
        table(["Block","Recorded stage","What changed or needs checking"],reviews),
        "## Reproduce a result",
        "```sh\npython3 tools/context.py ARD-01 --full\npython3 tools/context.py SS-ECC\npython3 tools/status.py trace nand/N30\n```",
        "[Source documents](../raw/README.md) · [HBF evidence](HBF.md) · [Register guide](guide.md) · [Review method in Korean](method.md)"])
    out=io.StringIO()
    writer=csv.writer(out,lineterminator="\n")
    cur=db.execute("select * from architecture_trace order by ard,subsystem,id,physical_id")
    writer.writerow(col[0] for col in cur.description)
    writer.writerows(cur)
    return {root/"wiki/ARD.md":"\n\n".join(overview)+"\n",root/"wiki/architecture.csv":out.getvalue()}
