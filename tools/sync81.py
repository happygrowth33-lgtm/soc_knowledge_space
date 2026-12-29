#!/usr/bin/env python3
"""Build the V8.1 cross-repository ledger from committed inputs, without running peer code."""
import argparse
from collections import defaultdict
from contextlib import closing
import csv
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import tomllib

MAP = "ontology/mapping/"
AC = MAP + "mapwork/ac/"
SD = MAP + "mapwork/sdd/"
QUAL = AC + "qualification/requirements.psv"
CRITERIA = AC + "criteria.txt"
DATABASE = {"knowledge": "db/soc.sqlite", "design": MAP+"trace.sqlite"}
SOURCES = {
    "knowledge": ["data/"+x for x in ("design.json", "extensions.tsv", "sdd.json", "allocation.tsv",
                                        "architecture.toml", "subsystems.tsv", "subsystem_acceptance.tsv")],
    "design": [CRITERIA, QUAL, SD+"architecture.psv", SD+"soc.psv", SD+"subsystem.psv"],
}
INTAKE = "sync/requirements/"
IDENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*(?:/[A-Za-z0-9][A-Za-z0-9._-]*)*")


def encoded(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def digest(obj):
    return hashlib.sha256(encoded(obj).encode()).hexdigest()


class Tree:
    def __init__(self, root, side, base, ref):
        self.root, self.side, self.base = root, side, base
        self.head = self.git("rev-parse","--verify","--end-of-options",ref+"^{commit}").strip()
        self.git("merge-base","--is-ancestor",base,self.head)

    def git(self, *args, binary=False):
        b = subprocess.check_output(["git","-C",self.root,*args])
        return b if binary else b.decode()

    def read(self, rev, path, binary=False):
        return self.git("show",rev+":"+path,binary=binary)

    def catalog(self, rev):
        paths = self.git("ls-tree","-r","--name-only","-z",rev,"--",*SOURCES[self.side],INTAKE)
        files = {path:self.read(rev,path) for path in paths.split("\0") if path in SOURCES[self.side]
                 or (path.startswith(INTAKE) and path.endswith(".json"))}
        return catalog(self.side, files)

    def history(self):
        # Replay each first-parent change, including changes that were reverted between runs.
        commits = self.git("rev-list","--first-parent","--reverse",self.base+".."+self.head,
                           "--",*SOURCES[self.side],INTAKE).splitlines()
        events = defaultdict(list)
        previous = {}
        for sha in [self.base, *commits]:
            current = self.catalog(sha)
            date = self.git("show","-s","--format=%cI",sha).strip()
            record_changes(events, previous, current, sha, date)
            previous = current
        return previous, events, commits[-1] if commits else self.base


def record_changes(history, before, after, sha, date):
    for key in sorted(before.keys() | after.keys()):
        old, new = before.get(key), after.get(key)
        if old == new:
            continue
        rows = history[key]
        op = "removed" if new is None else "changed" if old else "restored" if rows else "added"
        old, new = old or {}, new or {}
        changed = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
        rows.append(dict(version=len(rows)+1, commit=sha, date=date, change=op,
                         fields=changed, hash=digest(new) if new else None))


def lines(text):
    for line in text.splitlines():
        if line.strip() and not line.lstrip().startswith("#"):
            yield [v.strip() for v in line.split("|")]


def insert(out, key, row):
    if not isinstance(key,str) or len(key)>128 or not IDENT.fullmatch(key) or key in out:
        raise ValueError("Duplicate or invalid requirement ID: "+str(key)[:160])
    out[key] = row


def knowledge_rows(files):
    def table(name):
        return csv.DictReader(io.StringIO(files["data/"+name+".tsv"]),delimiter="\t")
    def indexed(name, field):
        return {x[field]:x for x in table(name)}
    out = {}
    subs = indexed("subsystems","id")
    specs = tomllib.loads(files["data/architecture.toml"])
    tests = indexed("subsystem_acceptance","subsystem")
    alloc = indexed("allocation","criterion")
    checks = defaultdict(list)
    for key,condition,text,*_ in json.loads(files["data/sdd.json"])["tables"]["sdd_condition"]:
        checks[key].append((condition,text))
    for key,x in json.loads(files["data/design.json"])["criteria"].items():
        insert(out,key,dict(title=x["title"],requirement=x["criterion"],source=x["source_ref"],
                            domain=x["domain"],test=x.get("verification_method"),
                            conditions=sorted(checks[key]),allocation=alloc.get(key)))
    for x in table("extensions"):
        insert(out,x["id"],{f:x[f] for f in ("title","requirement","test","refs","related","target","subsystem","fw","pnr","profiles")})
    for key,x in out.items():
        sub = x.get("subsystem") or (x.get("allocation") or {}).get("subsystem")
        parent = subs.get(sub,{})
        x["parent"] = digest([parent, tests.get(sub), specs.get(parent.get("soc"))])
    return out


def design_rows(files):
    out = {}
    for key,impl,anchors,observation,criterion in lines(files[CRITERIA]):
        insert(out,key,dict(requirement=criterion))
    for fields in lines(files[QUAL]):
        if fields[0].startswith("@"):
            domain = fields[0][1:]
            continue
        code,risk,origin,title,refs,impl,anchors,conditions,req,test,review = fields
        insert(out,domain.lower()+"/"+code,dict(title=title,requirement=req,domain=domain,
               risk=risk,origin=origin,refs=refs,conditions=conditions,test=test))
    goals = {r[0]:r for r in lines(files[SD+"architecture.psv"])}
    socs = {r[0]:r for r in lines(files[SD+"soc.psv"])}
    paths = defaultdict(list)
    for code,sc,title,req,target,primary,shared in lines(files[SD+"subsystem.psv"]):
        spec = socs["SOC-"+sc]
        parent = digest([title,req,target,spec,goals[spec[1]]])
        for role,ids in (("primary",primary),("shared",shared)):
            for key in ids.split():
                if key in out:
                    paths[key].append((role,"SS-"+code,parent))
    for key,x in out.items():
        x["paths"] = sorted(paths[key])
    return out


def catalog(side, files):
    out = knowledge_rows(files) if side=="knowledge" else design_rows(files)
    for path in sorted(files):
        if not path.startswith(INTAKE):
            continue
        row = json.loads(files[path])
        required = {"id","title","requirement","domain"}
        if (not isinstance(row,dict) or not required <= row.keys()
                or row.keys()-required-{"target","related","test","source","subsystem"}
                or any(not isinstance(v,str) or not v.strip() for v in row.values())):
            raise ValueError("Invalid requirement record in "+path)
        key = row.pop("id")
        if any(not IDENT.fullmatch(k) for k in row.get("related","").split()):
            raise ValueError("Invalid related ID in "+path)
        if "target" in row and (row["target"].startswith("/") or ".." in row["target"].split("/")):
            raise ValueError("Expected a repository-relative target in "+path)
        insert(out,key,dict(row,intake=path))
    return out


# Compare the common design projection. The local Knowledge hierarchy and the
# design hierarchy can legitimately have different parents for the same IP.
QUERIES = {
    "requirement": (
        "select id,domain,title,acceptance,source_ref,implementation,verification_status from requirement where scope='baseline'",
        "select ip_id,domain,title,requirement,source_ref,implementation_state,verification_state from sdd_ip"),
    "decision": (
        "select id,design_impl,design_result,approval,proposed_owner,activity,next_action,verification_plan,external_task from sdd_work",
        "select ip_id,implementation_state,verification_state,approval,proposed_owner,activity,next_action,verification_plan,external_task from sdd_ip"),
    "allocation": (
        "select id,role,ard,goal,intent,soc,spec,soc_requirement,subsystem,title,subsystem_requirement,planned_target from sdd_path",
        "select ip_id,role,ard_id,ard,intent,soc_id,soc,soc_requirement,subsystem_id,subsystem,subsystem_requirement,planned_target from sdd_path"),
    "condition": (
        "select id,condition_id,statement,result,basis from sdd_condition",
        "select criterion_id,condition_id,statement,result,basis from acceptance_item"),
    "implementation": (
        "select id,path,line from sdd_source where kind='implementation'",
        "select criterion_id,path,line_number from acceptance_source"),
    "issue": (
        "select id,condition_id,issue_id,description,required_tests from sdd_issue",
        "select criterion_id,condition_id,issue_id,issue,required_tests from sdd_issue"),
    "evidence": (
        "select id,condition_id,evaluated_under,run,test,outcome,command,path from sdd_evidence",
        """select criterion_id,condition_id,evaluated_under,run_id,test_id,outcome,command,
           case when path like 'mapwork/%' or path like 'generated/%'
           then 'ontology/mapping/'||path else path end from sdd_proof"""),
    "evidence hash": (
        "select id,condition_id,run,test,sha256 from sdd_evidence where path like 'ontology/mapping/%'",
        "select criterion_id,condition_id,run_id,test_id,sha256 from sdd_proof where sha256 is not null"),
    "operation": (
        "select id,step,operation,stage,condition_id,check_text,control_path,line from sdd_operation",
        "select criterion_id,step_id,operation,stage,condition_id,check_text,control_path,line_number from sdd_step"),
    "firmware": (
        "select id,symbol,space,location,access,reset_value,effect,caution,source,declaration from sdd_symbol",
        "select ip_id,symbol,space,location,access,reset_value,effect,caution,source,declaration from fw_register"),
}


def projection(db, side):
    groups = defaultdict(lambda:defaultdict(list))
    for field,queries in QUERIES.items():
        for key,*row in db.execute(queries[side=="design"]):
            groups[key][field].append(row)
    return {k:{field:sorted(items,key=encoded) for field,items in fields.items()}
            for k,fields in groups.items()}


def read_database(tree):
    with closing(sqlite3.connect(":memory:")) as db:
        db.deserialize(tree.read(tree.head,DATABASE[tree.side],binary=True))
        db.execute("pragma trusted_schema=off")
        db.execute("pragma query_only=on")
        if db.execute("pragma quick_check").fetchone()!=("ok",):
            raise ValueError("Invalid "+tree.side+" database")
        return projection(db,tree.side)


def compare(left,right,expected):
    issues = []
    for key in sorted(left.keys() | right.keys() | set(expected)):
        a,b = left.get(key,{}),right.get(key,{})
        if not a.get("requirement") or not b.get("requirement"):
            issues.append([key,"missing IP","present" if a.get("requirement") else "missing",
                           "present" if b.get("requirement") else "missing"])
            continue
        for name in sorted(a.keys() | b.keys()):
            x,y = a.get(name,[]),b.get(name,[])
            if x==y:
                continue
            if name=="requirement" and len(x)==len(y)==1:
                labels = ("domain","title","acceptance","source","implementation status","verification status")
                for label,l,r in zip(labels,x[0],y[0],strict=True):
                    if l!=r:
                        issues.append([key,label,str(l) if label.endswith("status") else digest(l)[:12],
                                       str(r) if label.endswith("status") else digest(r)[:12]])
            else:
                issues.append([key,name,f"{len(x)} rows · {digest(x)[:12]}",f"{len(y)} rows · {digest(y)[:12]}"])
    return issues


def match(key, row, design_ids, paths):
    if key in design_ids:
        return "exact ID",[key]
    related = sorted(set(row.get("related","").split()))
    if related:
        known = sorted(design_ids.intersection(related))
        return ("declared links" if known==related else "review references"),known
    target = row.get("target","")
    candidates = sorted(paths.get(target,())) if target else []
    if len(candidates)==1:
        return "unique source",candidates
    if candidates:
        return "ambiguous source",candidates
    return "unmapped",[]


def scan(knowledge,design,v8):
    sources, histories, commits, dbs = {},{},{},{}
    for tree in (knowledge,design):
        side = tree.side
        sources[side],histories[side],catalog_sha = tree.history()
        commits[side] = catalog_sha
        dbs[side] = read_database(tree)
    base = v8["items"]
    expected = {k for k,x in base.items() if x["scope"]=="baseline"}
    issues = compare(dbs["knowledge"],dbs["design"],expected)
    ids, paths, parents = set(),defaultdict(set),{}
    for key,groups in dbs["design"].items():
        if not groups.get("requirement"):
            continue
        ids.add(key)
        parents[key] = [p[7] for p in groups.get("allocation",[]) if p[0]=="primary"]
        for path,line in groups.get("implementation",[]):
            paths[path].add(key)
    entries = {}
    keys = set(base) | set(histories["knowledge"]) | set(histories["design"]) | ids | set(dbs["knowledge"])
    for key in sorted(keys):
        origin = {s:h[key] for s,h in histories.items() if key in h}
        k = sources["knowledge"].get(key,{})
        g = sources["design"].get(key,{})
        row = k or g
        scope = base.get(key,{}).get("scope","new")
        method,links = match(key,row,ids,paths)
        reasons = []
        if scope=="new":
            reasons.append("New requirement")
        if any(h[-1]["change"]=="removed" for h in origin.values()):
            reasons.append("Source removed")
        if any(len(h)>1 and h[-1]["change"]!="removed" for h in origin.values()):
            reasons.append("Contract changed")
        if scope=="baseline" and (not k or not g) and "Source removed" not in reasons:
            reasons.append("Missing source")
        if not row:
            method,links="no active source",[]
        if g and k and ("intake" in k or "intake" in g) and (k["requirement"]!=g["requirement"]
                or any(k[f]!=g[f] for f in ("test","domain") if f in k and f in g)):
            reasons.append("Conflicting requirements")
            method,links="conflict",[]
        if scope=="new" and g and k and method=="unmapped" and k.get("requirement")==g.get("requirement"):
            method,links="matching source ID",[key]
        if method in ("ambiguous source","review references","unmapped"):
            reasons.append("Review mapping")
        candidates = []
        if method in ("ambiguous source","review references"):
            candidates,links = links,[]
        title = row.get("title","") if scope=="new" else ""
        # Never embed raw specification text. Link to the original commit in the ledger.
        if re.search("[가-힣]",title):
            title = ""
        entries[key]=dict(title=title[:160],candidates=candidates,scope=scope,history=origin,method=method,links=links,
                          targets=sorted({p for x in links for p in parents.get(x,())}),
                          pending=reasons)
    common = dict(version="8.1",sources=commits,inputs=v8["revision"],v8=digest(v8),
                  databases={side:digest(groups) for side,groups in dbs.items()},
                  compared=len(set(dbs["knowledge"]) & ids),mismatches=issues,items=entries)
    return dict(common,fingerprint=digest(common))


def publish(snapshot, path, check=False):
    # Wall clock time belongs to each publisher. Peer equality uses only the common fingerprint.
    old = json.loads(path.read_text()) if path.exists() else None
    if old and old.get("synced_at") and {k:v for k,v in old.items() if k!="synced_at"}==snapshot:
        return
    if check:
        raise ValueError("Stale V8.1 sync ledger")
    path.parent.mkdir(parents=True,exist_ok=True)
    data = dict(snapshot,synced_at=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    path.write_text(json.dumps(data,ensure_ascii=False,sort_keys=True,indent=1)+"\n")


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("design",type=Path)
    ap.add_argument("--knowledge",type=Path,required=True)
    ap.add_argument("--v8",type=Path,required=True)
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--check",action="store_true")
    ap.add_argument("--strict",action="store_true",help="Exit nonzero on a database discrepancy")
    args=ap.parse_args()
    v8=json.loads(args.v8.read_text())
    k=Tree(args.knowledge,"knowledge",v8["base"]["knowledge"],"HEAD")
    g=Tree(args.design,"design",v8["base"]["design"],"HEAD")
    snapshot=scan(k,g,v8)
    publish(snapshot,args.output,args.check)
    print("V8.1",snapshot["fingerprint"][:12],snapshot["compared"],"shared IPs,",
          len(snapshot["mismatches"]),"differences,",sum(bool(x["pending"]) for x in snapshot["items"].values()),"pending")
    if args.strict and snapshot["mismatches"]:
        raise SystemExit("Database differences need review")


if __name__=="__main__":
    main()
