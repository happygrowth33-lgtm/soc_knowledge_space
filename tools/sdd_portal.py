"""Render the downloadable English SDD summary from the same read-only database."""
import csv
import json
import sync_view
import microarchitecture
import re
import sqlite3
from pathlib import Path


ACTIVITIES = {"구현 보완":"Complete the implementation", "근거 확보":"Collect evidence",
              "모델 검토":"Review the model", "범위 결정":"Decide the scope",
              "설계 할당":"Allocate the design", "재검증":"Repeat verification",
              "차단 해소":"Resolve the blocker", "판정 검토":"Review the decision"}


def render(db):
    with Path(__file__).with_name("en").joinpath("sdd.tsv").open(encoding="utf-8") as f:
        glossary = {r["source"]: r["english"] for r in csv.DictReader(f, delimiter="\t")}

    def english(value):
        # A changed clause needs a fresh translation, even when its ID is unchanged.
        if not value or not re.search("[가-힣]", value):
            return value
        return glossary[value]

    db.row_factory=sqlite3.Row
    stats=[dict(r) for r in db.execute("select * from sdd_progress order by domain")]
    v8=json.loads((Path(__file__).resolve().parents[1]/"data/v8.json").read_text())
    items=v8.pop("items")
    rows=[]
    for r in db.execute("""select s.*,e.expectation as acceptance,q.test_plan,q.target
                            from sdd_status s join requirement q using(id) join requirement_en e using(id)
                            order by s.id='sys/S31' desc,s.feature_diff desc,s.verification_status='blocked' desc,s.id"""):
        k=r['id']
        def data(sql):return [list(i) for i in db.execute(sql,(k,))]
        plan=english(r["verification_plan"])
        rows.append(dict(r,activity=ACTIVITIES[r["activity"]] if r["activity"] else None,next_action=english(r["next_action"]),
             proposed_owner=english(r["proposed_owner"]),verification_plan=plan,
             test_plan=english(r["test_plan"]) if r["link_state"]=="proposal" else plan,
             v8=items[k],followup=data("select retest_status,measurement,next_action,report from blocker_review where id=?"),
             experiments=data("select platform,passed,total,unit,report,id,log from requirement_run where requirement=? order by id"),
             fpga=data("select probe,coverage,tested,remaining,board_log,timing_report,latest from fpga_evidence where requirement=? order by latest desc,probe"),
             paths=data("select ard,soc,subsystem,role from sdd_path where id=? order by role,subsystem"),
             steps=[[step,op,english(stage+" · "+check).replace(" | ", " · ", 1)]
                    for step,op,stage,check in data("select step,operation,stage,check_text from sdd_operation where id=? order by step")],
             fw=[[*ref,english(effect)] for *ref,effect in data("select symbol,location,access,effect from sdd_symbol where id=? order by symbol")],
             files=data("select kind,path,line,url from sdd_source where id=? order by kind desc,path,line"),
             issues=data("select distinct issue_id from sdd_issue where id=?"),
             diffs=data("select check_id,lab,design_graph from sdd_check_diff where id=? order by check_id"),
             checks=[[i,result,english(t)] for i,result,t in data("select condition_id,result,statement from sdd_condition where id=? order by condition_id")]))
    meta = dict(db.execute("select key,value from metadata"))
    payload = json.dumps([stats,rows],ensure_ascii=False,separators=(",",":")).replace("<",r"\u003c")
    return (microarchitecture.template(sync_view.template(Path(__file__).with_suffix(".html").read_text()))
             .replace("__V8__",json.dumps(v8,ensure_ascii=False,separators=(",",":")).replace("<",r"\u003c"))
            .replace("__DESIGN__",meta["design"][:7]).replace("__REVIEW__",meta["sdd_revision"][:8])
            .replace("__LAB__",meta["updated"]).replace("__DB__",payload))
