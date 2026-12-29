"""Overlay measured follow-up runs without changing the pinned acceptance review."""
from collections import defaultdict
import json

def attach(pages,nodes,read,ip,subs,allocation,table,link,require):
    run = json.loads(read("retests.json"))
    path = "runs/"+run["run"]+"/README.md"
    targets = json.loads(read("physical_trials.json"))
    def add(ident,lines):
        head,body = pages[ident+".md"].split("\n\n## 설계 기록",1)
        pages[ident+".md"] = "\n\n".join([head,*lines])+"\n\n## 설계 기록"+body

    parents = defaultdict(list)
    for key,(state,summary,remaining,anchor) in run["entries"].items():
        ss = allocation[key]["subsystem"]
        soc = subs[ss]["soc"]
        ident = ip(key)
        check = "V-"+ident[3:]
        require(state in {"Scenario passed","Partial"} and all([summary,remaining,anchor]),"Incomplete retest "+key)
        record = dict(state=state,summary=summary,remaining=remaining,report=path+"#"+anchor)
        for code in (ident,check):
            nodes[code]["followup"] = record
            add(code,["## 29 December engineering test",f"**{state}** · {summary}",
                      "**Still open** · "+remaining,
                      f"[Run evidence](../../{record['report']}) · [All follow-ups](../retests.md)"])
        for parent in (ss,soc,soc.replace("SOC-","ARD-")):
            parents[parent].append((link(check,key),state,summary))
    for parent,rows in parents.items():
        add(parent,["## 29 December engineering tests",
                    "These results cover the stated scenarios. The original review counts remain above.",
                    table(["Check","Retest","What ran"],rows),
                    "[Open the run report](../../"+path+") · [All follow-ups](../retests.md)"])
    evidence = json.loads(read("experiments.json"))
    report = "runs/"+evidence["run"]+"/README.md"
    checks = defaultdict(list)
    for sample in evidence["checks"]:
        for key in sample["requirements"]:
            require(key in allocation and sample["total"]>=sample["passed"]>=0, "Bad experiment "+key)
            checks[key].append(sample)
    measured_parents = defaultdict(list)
    for key,items in checks.items():
        ident=ip(key)
        ss = allocation[key]["subsystem"]
        soc = subs[ss]["soc"]
        for parent in (ss, soc, soc.replace("SOC-", "ARD-")):
            measured_parents[parent].append((key,items))
        for code in (ident,"V-"+ident[3:]):
            nodes[code]["experiments"] = [item["id"] for item in items]
            add(code,["## Read directory measurements · "+evidence["date"],
                "Each row covers the stated stimulus. Some platforms replay the same vectors.",
                table(["Platform","What ran","Result"],(
                    (f"[{t['platform']}](../../runs/{evidence['run']}/{t['log']})",t["summary"],
                     f"{t['passed']:,}/{t['total']:,} {t['unit']}") for t in items)),
                f"[RTL, configuration and limits](../../{report}) · [Timing](PNR-hbf_rd_dir.md)"])
    for parent, entries in measured_parents.items():
        nodes[parent]["experiments"] = sorted({r["id"] for _,items in entries for r in items})
        add(parent,["## Read directory evidence · "+evidence["date"],
                    "Open a verification record to see what each test covers. Shared tests appear under each related requirement.",
                    table(["Requirement","Verification","Test logs"],(
                        (link(ip(key),key),link("V-"+ip(key)[3:],"Checks and limits"),
                         " · ".join(f"[{r['id']}](../../runs/{evidence['run']}/{r['log']})" for r in items))
                        for key,items in entries)),
                    f"[Experiment and limitations](../../{report}) · [Directory timing](PNR-hbf_rd_dir.md)"])
    chosen = [p for p in targets if p["selected"]]
    require({(p["block"],p["corner"]) for p in chosen} == {
        (b,c) for b in ("hbf_rd_dir","hbf_rd_plane") for c in ("SS","FF")
    } and len(chosen)==4,"Missing timing corners")
    nodes["PNR-hbf_rd_dir"]["physical_trials"]=chosen
    add("PNR-hbf_rd_dir",["## New OpenROAD run on Google Cloud",
        "The earlier layout covers a different design. These measurements use the revised read plane, a standalone floorplan, a 900 ps target and extracted parasitics.",
        table(["Block","Corner","Setup (ps)","Hold (ps)","Route violations","Electrical violations","Result"],
              ((f"[{p['block']}](../../{p['report']})",p["corner"],p["setup_ps"],p["hold_ps"],p["drc"],
                p["electrical"],p["result"]) for p in chosen)),
        "[Directory implementation](../../"+report+"#physical-design) · [Earlier plane and directory](../../"+path+"#physical-design)"])


def populate(insert,read):
    run=json.loads(read("retests.json"))
    evidence=json.loads(read("experiments.json"))
    directory="runs/"+evidence["run"]+"/"
    insert("metadata","last_experiment",evidence["date"])
    for sample in evidence["checks"]:
        insert("experiment",sample["id"],evidence["date"],sample["platform"],sample["summary"],
               sample["passed"],sample["total"],sample["unit"],directory+"README.md",directory+sample["log"])
        for key in sample["requirements"]:
            insert("experiment_link",sample["id"],key)
    for block in ("hbf_rd_dir","hbf_rd_plane"):
        insert("trial_scope",block,"hbf_rd_dir")
    for key,(state,summary,remaining,anchor) in run["entries"].items():
        insert("followup",key,state,summary,remaining,"runs/"+run["run"]+"/README.md#"+anchor)
    for p in json.loads(read("physical_trials.json")):
        insert("physical_trial",*(p[f] for f in ("name","block","corner","period_ps","setup_ps","hold_ps",
                 "drc","electrical","result","selected","report","routing_report","area_um2","setup_tns_ps")))


def outputs(root,db,table):
    run = json.loads((root/"data/retests.json").read_text())
    report="../runs/"+run["run"]+"/README.md"
    page = ["# Follow-up on the blocked requirements",
        f"[Run report and RTL patch]({report}) · [Dashboard](../index.html#retest/nand/N30) · [Architecture](ARD.md) · [SQLite](../db/README.md)",
        "The pinned review listed eight baseline blockers and twenty blocked proposals. This page shows subsequent experiments. A passing scenario covers the specified stimulus and configuration. Product qualification and acceptance decisions remain separate.",
        "## Read directory experiments",
        "Several platforms replay the same vectors. Count each suite once. Open the experiment ID for the configuration and the platform for its log.",
        table(["Experiment","Platform","What ran","Passed"],(
            (f"[{ident}](../{report})",f"[{platform}](../{log})",summary,f"{n:,}/{total:,} {unit}") for
            ident,platform,summary,n,total,unit,report,log in db.execute(
                "select id,platform,summary,passed,total,unit,report,log from experiment order by rowid"))),
        "## Retest results",
        table(["Requirement","Test outcome","Evidence","Remaining work"],(
            (f"[{key}](trace/{v}.md)",f"[{state}](../{path})",note,remaining) for key,v,state,note,remaining,path in db.execute(
              "select id,verification,retest_status,measurement,next_action,report from blocker_review where report is not null order by scope,id"))),
        "## Physical design",
        "Each row uses the same 900 ps period. The two selected designs have separate timing reports for the slow and fast libraries. The remaining runs are recorded in the database.",
        table(["Block","Run","Corner","Setup (ps)","Hold (ps)","Route violations","Electrical violations","Status"],(
            (block,f"[{name}](../{url})",corner,setup,hold,drc,violations,state) for block,name,corner,setup,hold,drc,violations,state,url
            in db.execute("select block,name,corner,setup_ps,hold_ps,drc,electrical,result,report from physical_trial where selected order by block,corner desc"))),
        "## Still waiting for evidence",
        "These items have no new qualifying run in this experiment.",
        table(["Requirement","Subsystem","Outstanding evidence"],(
            (f"[{key}](trace/{v}.md)",f"[{ss}](trace/{ss}.md)",reason)
            for key,v,ss,reason in db.execute("select id,verification,subsystem,next_action from blocker_review where report is null order by scope,id")))]
    return {root/"wiki/retests.md":"\n\n".join(page)+"\n"}
