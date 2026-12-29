"""Publish the V8 scanner output through the database, context API and static dashboards."""
import csv
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABELS = {"required":"Retest required", "review":"Review scope",
          "covered":"Linked tests passed", "unchanged":"No linked changes"}


def tables():
    snapshot=json.loads((ROOT/"data/v8.json").read_text())
    if snapshot["version"]!=8:
        raise ValueError("Incorrect revalidation schema")
    for repo,revision in snapshot["revision"].items():
        yield "v8_revision",(repo,snapshot["base"][repo],revision)
        for path,status in snapshot["changes"][repo].items():
            yield "v8_change",(repo,path,status)
    for entry in snapshot["unmapped"]:
        yield "v8_unmapped",tuple(entry)
    for k,item in snapshot["items"].items():
        yield "v8_decision",(k,item["state"],item["expected"],int(item["unmapped_condition"]))
        for field,table in (("changes","v8_impact"),("results","v8_result"),("pending","v8_pending")):
            for row in item[field]:
                yield table,(k,*row)


def check(db):
    expected={t:[] for t in ("v8_revision","v8_change","v8_unmapped","v8_decision","v8_impact","v8_result","v8_pending")}
    for t,row in tables():
        expected[t].append(row)
    for name,rows in expected.items():
        if list(map(tuple,db.execute(f"select * from {name} order by rowid")))!=rows:
            raise ValueError("Outdated V8 table "+name)
    if db.execute("""select id from requirement except select id from v8_status""").fetchone():
        raise ValueError("Missing V8 decision")
    if db.execute("""select id from v8_status where (state='unchanged')<>(reasons=0)
                or (state='covered' and (unmapped_condition or pending or not result_links
                or baseline_verdict<>'pass'))""").fetchone():
        raise ValueError("Inconsistent V8 decision")


def outputs(db):
    stream=io.StringIO()
    writer=csv.writer(stream,lineterminator="\n")
    rows=db.execute("select * from v8_status order by id")
    writer.writerow([d[0] for d in rows.description])
    writer.writerows(rows)
    lines=["# V8 · Requirement revalidation", "",
           "[Dashboard](../sdd.html) · [All decisions (CSV)](v8.csv) · [Collection and evaluation rules (Korean)](V8-guide.md)", ""]
    for repo,base,revision in db.execute("select * from v8_revision order by repo"):
        name="soc_knowledge_space" if repo=="knowledge" else "Anthropic_concept_to_gds"
        lines.append(f"- [{name} · {base[:8]} → {revision[:8]}](https://github.com/happygrowth33-lgtm/{name}/compare/{base}...{revision})")
    lines+=["","These changes and tests were recorded after the baseline. Retest decisions are tracked separately from the existing acceptance review.",
            "", "| Retest status | Requirements |","|---|---:|"]
    for state,n in db.execute("select state,count(*) from v8_status group by state order by state"):
        lines.append(f"| {LABELS[state]} | {n} |")
    lines+=["", "## Change impact", "", "| ID | Retest status | Baseline verification | Linked results | Scope |","|---|---|---|---:|---|"]
    for k,state,status,runs,scope in db.execute("""select id,state,baseline_verdict,result_links,scope
                                                from v8_queue order by state,id"""):
        lines.append(f"| [{k}](../sdd.html#{k}) | {LABELS[state]} | {status} | {runs} | {scope} |")
    n=db.execute("select count(*) from v8_unmapped").fetchone()[0]
    lines+=["",f"Changes awaiting mapping review · {n}. See the dashboard or query `v8_unmapped` for the file list."]
    return {ROOT/"wiki/v8.csv":stream.getvalue(),ROOT/"wiki/V8.md":"\n".join(lines)+"\n"}
