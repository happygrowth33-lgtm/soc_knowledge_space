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
            add(code,["## Latest engineering test",f"**{state}** · {summary}",
                      "**Still open** · "+remaining,
                      f"[Run evidence](../../{record['report']}) · [All follow-ups](../retests.md)"])
        for parent in (ss,soc,soc.replace("SOC-","ARD-")):
            parents[parent].append((link(check,key),state,summary))
    for parent,rows in parents.items():
        add(parent,["## Latest engineering tests",
                    "These results cover the stated scenarios. The original review counts remain above.",
                    table(["Check","Retest","What ran"],rows),
                    "[Open the run report](../../"+path+") · [All follow-ups](../retests.md)"])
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
        "[Compare runs and timing reports](../../"+path+"#physical-design)"])


def populate(insert,read):
    run=json.loads(read("retests.json"))
    for block in ("hbf_rd_dir","hbf_rd_plane"):
        insert("trial_scope",block,"hbf_rd_dir")
    for key,(state,summary,remaining,anchor) in run["entries"].items():
        insert("followup",key,state,summary,remaining,"runs/"+run["run"]+"/README.md#"+anchor)
    for p in json.loads(read("physical_trials.json")):
        insert("physical_trial",*(p[f] for f in ("name","block","corner","period_ps","setup_ps","hold_ps",
                 "drc","electrical","result","selected","report","routing_report")))


def outputs(root,db,table):
    run = json.loads((root/"data/retests.json").read_text())
    report="../runs/"+run["run"]+"/README.md"
    page = ["# Follow-up on the blocked requirements",
        f"[Run report and RTL patch]({report}) · [Dashboard](../index.html#retest/nand/N30) · [Architecture](ARD.md) · [SQLite](../db/README.md)",
        "The pinned review listed eight baseline blockers and twenty blocked proposals. This page shows subsequent experiments. A passing scenario covers the specified stimulus and configuration. Product qualification and acceptance decisions remain separate.",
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
