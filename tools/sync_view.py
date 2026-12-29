"""Publish one local receipt to SQLite and the two offline English dashboards."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SYNC = ROOT / "sync"


def snapshot():
    payload = json.loads((SYNC/"state.json").read_text())
    def digest(obj):
        return hashlib.sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    if (payload["version"]!="8.1" or payload["v8"]!=digest(json.loads((ROOT/"data/v8.json").read_text()))
        or payload["fingerprint"]!=digest({k:v for k,v in payload.items() if k not in ("fingerprint","synced_at")})):
        raise ValueError("Run make v8 to update the sync ledger")
    return payload


def tables():
    s=snapshot()
    yield "sync_snapshot",(s["fingerprint"],s["synced_at"],s["compared"])
    for side,sha in s["sources"].items():
        yield "sync_source",(side,s["inputs"][side],sha,s["databases"][side])
    for key,r in s["items"].items():
        yield "sync_requirement",(key,r["scope"],r["title"],r["method"]," / ".join(r["pending"]))
        for side,history in r["history"].items():
            for x in history:
                yield "sync_version",(key,side,x["version"],x["commit"],x["date"],x["change"],", ".join(x["fields"]),x["hash"])
        for name,kind in (("links","ip"),("targets","subsystem"),("candidates","candidate")):
            for target in r[name]:
                yield "sync_mapping",(key,target,kind)
    for row in s["mismatches"]:
        yield "sync_difference",tuple(row)


def check(db):
    expected={k:[] for k in ("sync_snapshot","sync_source","sync_requirement","sync_version","sync_mapping","sync_difference")}
    for k,row in tables():
        expected[k].append(row)
    for t,rows in expected.items():
        if list(map(tuple,db.execute("select * from "+t+" order by rowid")))!=rows:
            raise ValueError("Sync ledger and SQL differ for "+t)


def template(html):
    # Script content is trusted local code. Metadata is JSON, never executable input.
    data=json.dumps(snapshot(),ensure_ascii=False,separators=(",",":")).replace("<",r"\u003c")
    block='<script type="application/json" id="sync-data">'+data+'</script>\n<script>'+(
        SYNC/"status.js").read_text()+'\nconst syncStatus=syncView(JSON.parse(document.getElementById("sync-data").textContent));\n'+(
        'document.getElementById("sync-panel").innerHTML=syncStatus.overview();</script>')
    return html.replace("</style>",(SYNC/"status.css").read_text()+"\n</style>",1).replace("__SYNC__",block)
