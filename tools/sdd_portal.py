"""Render the downloadable Korean SDD summary from the same read-only database."""
import json
from pathlib import Path
import sqlite3


def render(db):
    db.row_factory=sqlite3.Row
    stats=[dict(r) for r in db.execute("select * from sdd_progress order by domain")]
    v8=json.loads((Path(__file__).resolve().parents[1]/"data/v8.json").read_text())
    items=v8.pop("items")
    rows=[]
    for r in db.execute("""select s.*,q.title as ko,q.acceptance,q.test_plan,q.target
                            from sdd_status s join requirement q using(id)
                            order by s.id='sys/S31' desc,s.feature_diff desc,s.verification_status='blocked' desc,s.id"""):
        k=r['id']
        def data(sql):return [list(i) for i in db.execute(sql,(k,))]
        rows.append(dict(r,v8=items[k],followup=data("select retest_status,measurement,next_action,report from blocker_review where id=?"),
             experiments=data("select platform,passed,total,unit,report,id,log from requirement_run where requirement=? order by id"),
             paths=data("select ard,soc,subsystem,role from sdd_path where id=? order by role,subsystem"),
             steps=data("select step,operation,check_text from sdd_operation where id=? order by step"),
             fw=data("select symbol,location,access,effect from sdd_symbol where id=? order by symbol"),
             files=data("select kind,path,line,url from sdd_source where id=? order by kind desc,path,line"),
             issues=data("select distinct issue_id from sdd_issue where id=?"),
             diffs=data("select check_id,lab,design_graph from sdd_check_diff where id=? order by check_id"),
             checks=data("select condition_id,result,statement from sdd_condition where id=? order by condition_id")))
    meta = dict(db.execute("select key,value from metadata"))
    payload = json.dumps([stats,rows],ensure_ascii=False,separators=(",",":")).replace("<",r"\u003c")
    return (Path(__file__).with_suffix(".html").read_text()
             .replace("__V8__",json.dumps(v8,ensure_ascii=False,separators=(",",":")).replace("<",r"\u003c"))
            .replace("__DESIGN__",meta["design"][:7]).replace("__REVIEW__",meta["sdd_revision"][:8])
            .replace("__LAB__",meta["updated"]).replace("__DB__",payload))
