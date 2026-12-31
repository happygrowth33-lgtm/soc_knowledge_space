#!/usr/bin/env python3
"""V8. Compare two committed trees to the reviewed SDD baseline. Never run imported tests."""
import argparse
import csv
import hashlib
import io
import json
import re
import sqlite3
import subprocess
import tempfile
import tomllib
import xml.etree.ElementTree as ET
from collections import defaultdict
from contextlib import closing
from pathlib import Path

BASE = {"design": "92dd1d8558c73d1dc5f15be883d966d068b454da",
        "knowledge": "24892494b3c86edcfa4c68e5dca013cdd7625459"}
MAP = "ontology/mapping/"
WATCH = {
    "design": ["rtl", "tb", "sw", "model", "formal", "flow", "docs/design", "docs/layout_state.md",
               "results", "verification/sdd", "ontology/graph.json", "ontology/objects.toml",
               MAP+"mapwork/ac", MAP+"generated/code/checks", MAP+"mapwork/kb",
               MAP+"mapwork/sdd/*.psv", MAP+"trace.sqlite"],
    "knowledge": ["data", "raw", "runs", "verification/sdd", "include",
                  ":(exclude)data/v8.json"]}

def digest(raw):
    return hashlib.sha256(raw).hexdigest()


class Repo:
    def __init__(self, name, path, ref):
        self.name, self.path, self.base = name, path, BASE[name]
        self.head = self.git("rev-parse", "--verify", "--end-of-options", ref+"^{commit}").decode().strip()
        if not self.ancestor(self.base, self.head):
            raise ValueError(f"Missing {name} baseline {self.base}. Fetch full history.")
        # Ignore dashboard-only commits, including the bot's own refresh.
        self.revision = self.git("log","-1","--format=%H",self.base+".."+self.head,
                                 "--",*WATCH[name]).decode().strip() or self.base
        self.changes = self.diff(self.base)
        # A result added after the review and later removed is absent in a net diff.
        # Preserve its last committed identity so deleting a run cannot hide the gap.
        self.removed={}
        deleted=self.git("log","--no-renames","--diff-filter=D","--format=","--name-only","-z",
                         self.base+".."+self.head,"--","verification/sdd","runs","results")
        for path in set(deleted.decode().split("\0")):
            if result_path(path) and path not in self.changes and not self.git("ls-tree",self.head,"--",path):
                commit=self.git("log","-1","--no-renames","--diff-filter=D","--format=%H",self.head,
                                "--",path).decode().strip()
                if commit:
                    self.removed[path]=commit+"^"
                    self.changes[path]="D"
        self.cache = {}

    def git(self,*args):
        return subprocess.check_output(["git","-C",self.path,*args])

    def ancestor(self, child, parent):
        return subprocess.run(["git","-C",self.path,"merge-base","--is-ancestor",child,parent],
                              stderr=subprocess.DEVNULL).returncode == 0

    def diff(self, old):
        fields = self.git("diff","--no-renames","--name-status","-z",old,self.head,
                          "--",*WATCH[self.name]).decode().split("\0")
        return dict(zip(fields[1::2],fields[0::2]))

    def read(self, path, ref=None):
        return self.git("show",(ref or self.head)+":"+path)

    def versions(self, path):
        state = self.changes[path]
        return (b"" if state=="A" else self.read(path,self.removed.get(path,self.base)),
                b"" if state=="D" else self.read(path))

    def since(self, rev):
        if rev not in self.cache:
            valid = (isinstance(rev,str) and re.fullmatch("[a-f0-9]{40}",rev)
                     and self.ancestor(self.base,rev) and self.ancestor(rev,self.head))
            self.cache[rev] = self.diff(rev) if valid else None
        return self.cache[rev]


def index(db, trace):
    """All edges are pinned. Treat the repositories' parent names as separate namespaces."""
    children = defaultdict(set)
    refs = defaultdict(lambda:defaultdict(set))
    cases = defaultdict(set)
    native = defaultdict(set)
    requirements = {}
    def dep(k, path, kind):
        if path:
            refs[path][k].add(kind)
    def extract(k,text,kind):
        for path in re.findall(r'\b(?:rtl|tb|sw|model|docs|formal|ontology)/[\w./-]+\.\w+',text or ""):
            dep(k,path,kind)
    for k,scope,ard,soc,ss,target,decision in db.execute(
            "select id,scope,ard,soc,subsystem,target,verification_status from requirement order by id"):
        requirements[k] = (scope,decision)
        for key in (ard,soc,ss,k):
            children['knowledge',key].add(k)
        children['design',k].add(k)
        extract(k,target,"target")
    for k,a,s,b in db.execute("select id,ard,soc,subsystem from sdd_path"):
        for key in (a,s,b):
            children['design',key].add(k)
    for k,p in db.execute("select requirement,path from source_line"):
        dep(k,p,"source")
    for k,p in db.execute("select id,control_path from sdd_operation"):
        dep(k,p,"operation")
    for k,guide in db.execute("select id,guide from sdd_fw"):
        children["design",guide].add(k)
    for k,symbol,src,decl in db.execute("select id,symbol,source,declaration from sdd_symbol"):
        children["design",symbol].add(k)
        extract(k,src,"firmware")
        extract(k,decl,"firmware")
    for k,src in db.execute("select id,source from sdd_fw join sdd_instruction using(guide)"):
        extract(k,src,"firmware")
    for k,tests in db.execute("select id,required_tests from sdd_issue"):
        extract(k,tests,"test")
    for k,kind,ref in trace.execute("select ip_id,kind,reference from sdd_impact where kind in ('test','citation','file')"):
        extract(k,ref,kind)
    for k,c in db.execute("select id,condition_id from sdd_condition"):
        cases[k,c]  # Keep conditions with no linked test visible.
    for k,c,run,test,cmd,p in db.execute("select id,condition_id,run,test,command,path from sdd_evidence"):
        extract(k,test,"test")
        extract(k,cmd,"bench")
        if test and run:
            cases[k,c].add((run,test))
        native[p].add((k,c,run,test,cmd))
    for k,c,test,p,cmd in trace.execute("select requirement_id,clause_id,test_id,file,command from hbf_test"):
        if k not in requirements:
            continue
        extract(k,test,"test")
        extract(k,cmd,"bench")
        if p and test and cmd:
            native[p].add((k,c,"baseline",test,cmd))
    for k,block in db.execute("select id,block from trace"):
        children["block",block].add(k)
    for k,reg in db.execute("select requirement,reg from register_link"):
        children["register",reg].add(k)
    return requirements,children,refs,cases,native


# Compare semantic rows instead of treating every edit to a shared table as a chip-wide change.
def records(path, raw):
    if not raw:
        return {}
    text = raw.decode("utf-8-sig")
    if path.endswith(".toml"):
        data = tomllib.loads(text)
        if path=="data/ard_details.toml":
            for row in data.values():
                row.pop("open",None)  # Lab notes, not a change to the contract.
        return data
    if path.endswith(".json"):
        obj = json.loads(text)
        if path=="data/design.json":
            return obj["criteria"]
        if path=="data/hbf_checks.json":
            return {f["id"]:f for f in obj["features"]}
        if path=="ontology/graph.json":
            return {n["id"]:n for n in obj["objects"] if n["type"]=="need"}
    by_id = defaultdict(list)
    for row in csv.reader(io.StringIO(text),delimiter="\t" if path.endswith(".tsv") else "|"):
        if row and not row[0].startswith("#"):
            by_id[row[0]].append(row[1:])
    return by_id


def changed_keys(path,pair):
    old,new = [records(path,raw) for raw in pair]
    return sorted(k for k in old.keys()|new.keys() if old.get(k)!=new.get(k))


def parsed_case(raw):
    """CI contract. A test must identify its actual condition, suite and both tested commits."""
    if raw.lstrip().startswith(b"<"):
        if b"<!DOCTYPE" in raw.upper() or b"<!ENTITY" in raw.upper():
            raise ValueError("Unsafe XML declaration")
        root=ET.fromstring(raw)
        for suite in root.iter("testsuite"):
            props = {n.get("name"):n.get("value") for n in suite.findall("properties/property")}
            for case in suite.findall("testcase"):
                tags = {c.tag for c in case}
                result = "fail" if tags & {"failure","error"} else "skip" if "skipped" in tags else "pass"
                yield dict(props,**case.attrib) | {"test":case.get("name"),"outcome":result}
    else:
        data=json.loads(raw)
        if data["version"]!=1:
            raise ValueError("Unsupported result schema")
        for case in data["cases"]:
            yield {**case,"design":data["design"],"knowledge":data["knowledge"],"run":data["run"]}


def result_path(path):
    return (path.startswith("verification/sdd/") and path.endswith((".json",".xml"))) or path.endswith(
        ("/sdd-results.json","/sdd-results.xml"))


def outcome(raw):
    """Fail closed on unknown or incomplete native test formats."""
    if isinstance(raw,dict):
        if 'result' in raw:
            return outcome(raw["result"])
        values=[outcome(v) for v in raw.values()]
        if 'fail' in values:
            return 'fail'
        if values and all(x=='pass' for x in values):
            return 'pass'
    if isinstance(raw,str):
        if raw.lower() in {"pass","passed","ok"}:
            return "pass"
        if raw.lower() in {"fail","failed","error"}:
            return "fail"
    return "unknown"


def native_result(data,run,test,cmd):
    if not isinstance(data,dict):
        return "unknown"
    entry=data.get(cmd) or data.get("runs",{}).get(run) or data.get(run)
    if not isinstance(entry,dict):
        return "unknown"
    short=test.split("::")[-1]
    for failed in entry.get("failed",[]):
        if str(failed).split(" (seed")[0] in (test,short):
            return "fail"
    tests=entry.get("tests",{})
    if isinstance(tests,dict):
        result=outcome(tests.get(test,tests.get(short)))
        if result!="unknown":
            return result
    return "aggregate" if entry.get("passed") and not entry.get("failed") else "unknown"


def lab_events(knowledge,design):
    """The retry campaign was run on a patch. Its manifest is not a result for design/main."""
    if "data/retests.json" not in knowledge.changes or knowledge.changes["data/retests.json"]=="D":
        return
    lab=json.loads(knowledge.read("data/retests.json"))
    prefix="runs/"+lab["run"]+"/"
    manifest={line[66:].removeprefix("./"):line[:64] for line in
              knowledge.read(prefix+"SHA256SUMS").decode().splitlines() if line}
    def checked(path):
        raw=knowledge.read(prefix+path)
        if manifest.get(path)!=digest(raw):
            raise ValueError("Lab digest mismatch "+path)
        return json.loads(raw)
    inputs=checked("inputs.json")["files"]
    scopes={"retry":["rtl/hbf/hbf_rd_plane.sv","tb/hbf_top/test_hbf_top_move.py"],
            "startup":["rtl/ucie/ucie_adapter_pkg.sv","tb/hbf_die/test_pending_start.py"]}
    groups={"retry":["final/hbf_top_tests.json","channel/hbf_top_tests.json"],
            "startup":["npu/hbf_die_tests.json","stack/hbf_die_tests.json"]}
    for key,(state,_,_,group) in lab["entries"].items():
        if group not in groups:
            yield key, "data/retests.json",lab["run"],state,group,"unknown",[]
            continue
        mismatch=[]
        for path in scopes[group]:
            if not design.git("ls-tree",design.head,"--",path) or digest(design.read(path))!=inputs.get(path):
                mismatch.append(path)
        for name in groups[group]:
            p="sim/"+name
            suite,=checked(p).values()
            if group=="retry":
                result="fail" if suite["failed"] else "pass" if suite["passed"]==9 else "unknown"
            else:
                seeds=suite["tests"]["test_link_start"]
                starts,=checked(p.replace("_tests","_starts")).values()
                result=outcome(seeds)
                if result=="pass" and (len(seeds)!=16 or seeds.keys()!=starts["seeds"].keys() or
                        any(sum(row["starts"].values())!=64 for row in starts["seeds"].values())):
                    result="unknown"
            yield key,prefix+p,lab["run"],state,name.split("/")[0],result,mismatch


EXPERIMENTS = "data/experiments.json"


def directory_outcome(sample, text, reference, consistent):
    """Check a measured observation without upgrading it to a current SDD case."""
    file = sample["log"]
    total = sample["total"]
    if not 0 <= sample["passed"] <= total or total <= 0:
        raise ValueError("Invalid test count for " + file)
    if sample["passed"] < total:
        return "fail"
    if file == "sim/verilator.log" or re.fullmatch(r"sim/xsim(?:_[a-z]+)?\.log", file):
        vectors = re.findall(r"^DIR_CASE seed=(\w+) status=(\w+)", text, re.M)
        totals = re.findall(r"^DIR_PASS seeds=(\d+) completions=(\d+) cycles=(\d+).*", text, re.M)
        ok = (consistent and int(reference[0][1]) == total and
              vectors == reference[1] and totals == [reference[0]])
    elif file == "fpga/board.log" or file.endswith("_gate.log"):
        vectors = re.findall(r"^DIR_CASE seed=(\w+) status=(\w+)", text, re.M)
        prefix = "BOARD" if file == "fpga/board.log" else "GATE"
        cycles = sum(int(word, 16) & 0x7fff for _,word in vectors)
        end = f"{prefix}_PASS seeds={len(vectors)} completions={total} cycles={cycles}"
        ok = (consistent and vectors == reference[1] and int(reference[0][1]) == total
              and end in text.splitlines())
    elif file == "fpga/route.rpt":
        counts = re.findall(r"# of (routable nets|fully routed nets|nets with routing errors)\.+\s*:\s*(\d+)", text)
        ok = dict(counts) == {"routable nets":str(total), "fully routed nets":str(total),
                              "nets with routing errors":"0"}
    else:
        groups = re.findall(r"TESTS=(\d+) PASS=(\d+) FAIL=(\d+) SKIP=(\d+)", text)
        ok = sum(int(n) for n,_,_,_ in groups) == total and all(
            n == passed and failed == skipped == "0" for n,passed,failed,skipped in groups)
    return "pass" if ok else "unknown"


def comparative_runs(knowledge, design):
    """Typed experiment bundles are observations. Never apply a patch or execute the contributing repo."""
    roots = sorted({p.rsplit("/",1)[0] for p in knowledge.changes if re.fullmatch(
        r"runs/[^/]+/SHA256SUMS",p) and knowledge.changes[p]!="D"})
    ledgers = {}
    if knowledge.changes.get(EXPERIMENTS) in ("A", "M"):
        index = json.loads(knowledge.read(EXPERIMENTS))
        for item in index.get("runs", [index]):
            root = "runs/" + item["run"]
            if root in ledgers or root not in roots:
                raise ValueError("Duplicate or missing experiment bundle "+root)
            ledgers[root] = item
    for root in roots:
        manifest={s[66:].removeprefix("./"):s[:64] for s in
                  knowledge.read(root+"/SHA256SUMS").decode().splitlines() if s}
        required={"README.md","sim/sources.sha256","sim/verilator.log","sim/xsim.log"}
        if not required.issubset(manifest):
            if root in ledgers:
                raise ValueError("Incomplete experiment manifest "+root)
            continue
        def checked(name):
            if name not in manifest or ".." in Path(name).parts or Path(name).is_absolute():
                raise ValueError("Unlisted experiment path "+name)
            raw=knowledge.read(root+"/"+name)
            if digest(raw)!=manifest[name]:
                raise ValueError("Experiment checksum mismatch "+name)
            return raw.decode()
        targets=set(re.findall(r"wiki/trace/(IP-[\w.-]+)\.md",checked("README.md")))
        if not targets and root not in ledgers:
            continue
        rtl = design.git("ls-tree","-r","--name-only",design.head,"--","rtl").decode().splitlines()
        comparisons = {}
        def differences(source):
            if source not in comparisons:
                hashes = {r[66:]:r[:64] for r in checked(source).splitlines() if r}
                if not {"hbf_rd_dir.sv", "hbf_rd_plane.sv"}.issubset(hashes):
                    raise ValueError("Missing directory RTL hashes in "+source)
                actual = {path: digest(design.read(path)) for path in rtl if Path(path).name in hashes}
                changes = [path for path,value in actual.items() if hashes[Path(path).name] != value]
                for name in ("hbf_rd_dir.sv", "hbf_rd_plane.sv"):
                    if not any(Path(path).name == name for path in actual):
                        changes.append(name+" missing")
                comparisons[source] = tuple(changes)
            return comparisons[source]
        logs=[checked(p) for p in ("sim/xsim.log","sim/verilator.log")]
        cases=[re.findall(r"^DIR_CASE seed=(\w+) status=(\w+)",text,re.M) for text in logs]
        summaries=[re.findall(r"^DIR_PASS seeds=(\d+) completions=(\d+) cycles=(\d+).*",text,re.M)
                   for text in logs]
        consistent=(summaries[0]==summaries[1] and len(summaries[0])==1 and cases[0]==cases[1]
                    and len(set(s for s,_ in cases[0]))==len(cases[0])==int(summaries[0][0][0])>0)
        if root in ledgers:
            # In a mixed bundle, a page-move check and a directory probe have different targets.
            reference = (summaries[0][0] if consistent else None, cases[0])
            by_requirement = defaultdict(list)
            for sample in ledgers[root]["checks"]:
                file = sample["log"]
                diff = differences(sample.get("sources", "sim/sources.sha256"))
                status = directory_outcome(sample, checked(file), reference, consistent)
                label = (f"{sample['id']} · {sample['platform']} · "
                         f"{sample['passed']}/{sample['total']} {sample['unit']}")
                for key in sample["requirements"]:
                    by_requirement[key,diff].append((file,label,status))
            if not by_requirement:
                raise ValueError("No requirements in "+EXPERIMENTS)
            for (key,diff),outcomes in by_requirement.items():
                yield root,(),diff,outcomes,key
            continue
        outcomes=[]
        for file in ("sim/verilator.log","sim/xsim.log"):
            label=Path(file).stem
            if consistent:
                label+=" · %s seeds · %s completions · %s cycles"%summaries[0][0]
            outcomes.append((file,label,"pass" if consistent else "unknown"))
        for file in sorted(manifest):
            if re.fullmatch(r"sim/[\w.-]+_tests.json",file):
                for command,suite in json.loads(checked(file)).items():
                    passed=suite.get("passed",0)
                    status="fail" if suite.get("failed") else "pass" if passed>0 and suite.get("failed")==[] else "unknown"
                    outcomes.append((file,command+" · "+str(passed)+" passed",status))
        yield root,targets,differences("sim/sources.sha256"),outcomes,None



def candidate_files(knowledge):
    """Index the post-route bundles per file. A matching variant never clears a baseline test."""
    if knowledge.changes.get(EXPERIMENTS) not in ("A", "M"):
        return
    def descriptor(name):
        return json.loads(knowledge.read("engineering/records/builds/" + name + ".json"))

    jobs = {"K26-RESET": "KV-003", "K26-DIRECT": "KV-004", "K26-TILE": "KV-005", "K26-TILEQ": "KV-006",
            "K26-DUOQ": "KV-007", "K26-TAGQ": "KV-008", "K26-EVTBND": "KV-009",
            "K26-CAPQ": "KV-010", "K26-PICK0": "KV-011",
            "K26-SLICEQ": "KV-012", "K26-SLICE0": "KV-013"}
    for board in json.loads(knowledge.read(EXPERIMENTS)).get("boards", []):
        if board["id"] not in jobs:
            continue
        job = jobs[board["id"]]
        receipt = json.loads(knowledge.read(f"engineering/records/jobs/{job}/job.json"))
        build = descriptor(receipt["build"])
        root = "runs/" + board["run"] + "/"
        if (set(build["requirements"]) != set(board["checks"]) or
                receipt["input_sha256"] != board["bitstream"] or board["bitstream"] != build["artifact_sha256"]):
            raise ValueError("Board scope or payload mismatch " + job)

        def read(name):
            return knowledge.read(root + name)
        cases = read("xsim.log")
        log = read("fpga/board.log")
        if (cases != read("verilator.log") or digest(cases) != receipt["reference_sha256"]
                or digest(log) != receipt["log_sha256"] or receipt["state"] != "pass"
                or digest(read("fpga/inputs.sha256")) != build["config"]["inputs_manifest"]
                or board["bitstream"] + "  kv260-hbf-probe.bit.bin" not in read("fpga/MANIFEST").decode().splitlines()):
            raise ValueError("Different probe inputs or observations " + job)
        if job == "KV-009":
            if __package__:
                from .engineering.runner import rx_compare
            else:
                from engineering.runner import rx_compare
            if (rx_compare(log, cases) != receipt["vectors_sha256"] or
                    [receipt[k] for k in ("seeds","cycles","pins","injected","detected")] != [8,512,2075,8,8]):
                raise ValueError("Incomplete RX board replay")
            if board["clock_mhz"] * 1_000_000 != build["config"]["frequency_hz"]:
                raise ValueError("Different RX diagnostic clock")
            for manifest, files in (("inputs.sha256", ("build.tcl","probe.sv","test.sv","kv260_probe.v")),
                                    ("MANIFEST", ("test_probe.c",))):
                entries = read("fpga/" + manifest).decode().splitlines()
                for file in files:
                    name = "fpga/" + file
                    if entries.count(digest(read(name)) + "  " + file) != 1:
                        raise ValueError("RX diagnostic source mismatch " + file)
                    yield root + name, build, None
            vectors = None
        else:
            vectors = re.findall(r"^DIR_CASE seed=(\w+) status=(\w+)", cases.decode(), re.M)
        if vectors is not None and (len(vectors) != len({s for s, _ in vectors}) or len(vectors) != receipt["seeds"]
                or directory_outcome({"log":"fpga/board.log", "total":receipt["reads"], "passed":receipt["reads"]},
                                     log.decode(), ((receipt["seeds"], receipt["reads"]), vectors), True) != "pass"):
            raise ValueError("Incomplete board replay " + job)

        for name in ("README.md", "fpga/MANIFEST", "fpga/inputs.sha256", "fpga/route.rpt",
                     "fpga/timing.rpt", "fpga/drc.rpt", "fpga/utilization.rpt"):
            yield root + name, build, None
        for name, test in (("verilator.log", "Verilator"), ("xsim.log", "XSim"), ("fpga/board.log", "KV260")):
            yield root + name, build, (job + " · " + test, "pass")

        if board["id"] != "K26-DIRECT":
            continue
        yield root + ".gitattributes", build, None
        variants = {}
        for key in ("direct", "bank", "select", "pick", "rx64", "rx128"):
            candidate = descriptor("gds-" + key + "-guard-p2via")
            if digest(read(key + ".patch")) != candidate["config"]["candidate_patch"]:
                raise ValueError("Different patch for " + key)
            variants[key] = candidate
            yield root + key + ".patch", candidate, None
        if b"Fatal: XF diverged" not in read("first-xsim.log") or b"expect=05:" not in read("first-trace.log"):
            raise ValueError("Missing first encoder mismatch")
        yield root + "first-trace.log", variants["bank"], None
        yield root + "first-xsim.log", variants["bank"], ("First grant encoder · XSim", "fail")

        # These files compare the two RX variants against a common reference. No board credit.
        rx = variants["rx128"]
        summary = read("rx-measured.txt")
        if (rx["requirements"] != variants["rx64"]["requirements"] or summary != read("rx-verilator.txt")
                or len({s.split()[0] for s in read("rx-stimuli.sha256").splitlines()}) != 8
                or re.findall(rb"^RX_PASS seed=(\d+) cycles=4096 ", summary, re.M)
                != [str(i).encode() for i in range(1,9)]):
            raise ValueError("Different or incomplete RX trials")
        yield root + "rx-stimuli.sha256", rx, None
        for name, tool in (("rx-measured.txt", "XSim"), ("rx-verilator.txt", "Verilator")):
            yield root + name, rx, ("RX64 and RX128 · " + tool, "pass")



def scan(knowledge,design):
    repos={"knowledge":knowledge,"design":design}
    with closing(sqlite3.connect(":memory:")) as db, closing(sqlite3.connect(":memory:")) as trace:
        db.deserialize(knowledge.read("db/soc.sqlite",knowledge.base))
        trace.deserialize(design.read(MAP+"trace.sqlite",design.base))
        for conn in (trace,db):
            conn.execute("pragma trusted_schema=off")
            conn.execute("pragma query_only=on")
        requirements,children,refs,cases,native=index(db,trace)
        by_ip=dict(db.execute("select ip,id from requirement"))
        for step,k in db.execute("select step,id from sdd_operation"):
            children["design",step].add(k)
        for block,k in db.execute("select block,id from sdd_layout"):
            refs["docs/layout_state.md"][k].add("layout")
    events=defaultdict(set)
    results=defaultdict(list)
    unresolved=set()
    artifacts={}
    def impact(k,repo,path,kind,detail=""):
        if k in requirements:
            events[k].add((repo.name,path,kind,detail))
        else:
            unresolved.add((repo.name,path,"unknown ID "+str(k)))

    def record(k,repo,path,run,case,test,status,validity):
        signature=(repo.name,path)
        if signature not in artifacts:
            artifacts[signature]=digest(repo.read(path))
        results[k].append([repo.name,path,run,case,test,status,validity,artifacts[signature]])

    def mark_file(repo,path):
        for k,kinds in refs[path].items():
            impact(k,repo,path,"layout" if kinds=={"layout"} else "input",", ".join(sorted(kinds)))
        return bool(refs[path])

    mapped_files=set()
    for path,build,reading in candidate_files(knowledge):
        if knowledge.changes.get(path) not in ("A","M"):
            raise ValueError("Missing candidate observation " + path)
        mapped_files.add(path)
        for k in build["requirements"]:
            if k not in requirements:
                unresolved.add(("knowledge",path,"unknown candidate requirement " + k))
                continue
            detail = build["id"] if "/rx-" not in path else "RX64 and RX128"
            impact(k,knowledge,path,"variant",detail)
            if reading:
                record(k,knowledge,path,path.split("/")[1],"experiment",*reading,"variant")

    handled=set()
    ledger_mapped=False
    for root,targets,diff,readings,requirement in comparative_runs(knowledge,design):
        handled.add(root)
        ledger_mapped |= requirement is not None
        source = EXPERIMENTS if requirement is not None else root+"/README.md"
        for target in ([requirement] if requirement is not None else targets):
            k=target if requirement is not None else by_ip.get(target)
            if k not in requirements:
                unresolved.add(("knowledge",source,"unmapped experiment "+target))
                continue
            for name,test,status in readings:
                path=root+"/"+name
                record(k,knowledge,path,root.split("/")[-1],"experiment",test,status,"variant" if diff else "scenario")
            impact(k,knowledge,source,"variant" if diff else "scenario",", ".join(diff))
    tables={"data/architecture.toml","data/ard_details.toml","data/subsystems.tsv",
            "data/allocation.tsv","data/subsystem_acceptance.tsv",
            "data/extensions.tsv","data/design.json","data/hbf_checks.json",
            "ontology/graph.json",MAP+"mapwork/ac/criteria.txt"}
    for repo in repos.values():
        for path,change in sorted(repo.changes.items()):
            if result_path(path):
                continue
            if path.startswith(MAP+"mapwork/") and path.endswith(("/dashboard.css","/dashboard.js")):
                continue
            if repo is knowledge:
                if path in mapped_files or (path == EXPERIMENTS and ledger_mapped):
                    continue
                if any(path.startswith(root+"/") for root in handled):
                    continue
                if path=="data/retests.json" and change=="D":
                    unresolved.add((repo.name,path,"removed experiment ledger"))
                    continue
                if path in ("data/retests.json","data/updates.json","data/physical_trials.json"):
                    continue
                if path.startswith("runs/") and "data/retests.json" in knowledge.changes:
                    run=json.loads(knowledge.read("data/retests.json"))["run"] if knowledge.changes["data/retests.json"]!="D" else ""
                    if path.startswith("runs/"+run+"/"):
                        continue
            if path=="data/sources.json":
                old,new=(json.loads(raw or b"{}") for raw in repo.versions(path))
                for document in old.keys()|new.keys():
                    if old.get(document)==new.get(document):
                        continue
                    with closing(sqlite3.connect(":memory:")) as docs:
                        docs.deserialize(knowledge.read("db/soc.sqlite",knowledge.base))
                        linked={k for k, in docs.execute("""select distinct r.id from requirement r join basis_link b
                                on b.subject in (r.ard,r.soc,r.subsystem,r.ip) where b.locator like ?""",(document+"@%",))}
                    if not linked:
                        unresolved.add((repo.name,path,"unmapped specification "+document))
                    for k in linked:
                        impact(k,repo,path,"contract",document)
                continue
            if path=="data/fw_map.tsv":
                pair=repo.versions(path)
                for regs in changed_keys(path,pair):
                    ids={k for reg in regs.split() for k in children["register",reg]}
                    for raw in pair:
                        for row in records(path,raw).get(regs,[]):
                            ids.update(row[0].split())
                    for k in ids:
                        impact(k,repo,path,"contract",regs)
                continue
            if path in tables or path.endswith(".psv"):
                for key in changed_keys(path,repo.versions(path)):
                    ids=set(children[repo.name,key] or children[repo.name,"SS-"+key])
                    if path.endswith(("subsystem.psv","operations.psv","topics.psv","registers.psv")):
                        for raw in repo.versions(path):
                            for row in records(path,raw).get(key,[]):
                                ids.update(word for word in " ".join(row).split() if word in requirements)
                    if not ids:
                        unresolved.add((repo.name,path,"unmapped row "+key))
                    for k in ids:
                        impact(k,repo,path,"contract",key)
                continue
            if repo is design and path in native:
                old,new=repo.versions(path)
                if path.endswith(".json"):
                    old,new=(json.loads(x or b"{}") for x in (old,new))
                for k,c,run,test,cmd in sorted(native[path]):
                    if path.endswith(".json") and new.get(cmd) is not None and old.get(cmd)==new.get(cmd):
                        continue
                    if path.endswith(".json") and old.get("runs",{}).get(run) and (
                            old["runs"][run]==new.get("runs",{}).get(run)):
                        continue
                    if change=="D":
                        impact(k,repo,path,"missing",c)
                        continue
                    # Legacy suites do not attest both input revisions. Never upgrade from an aggregate.
                    state=native_result(new,run,test,cmd) if path.endswith(".json") else "unknown"
                    record(k,repo,path,run,c,test,state,"unversioned")
                    impact(k,repo,path,"evidence",c)
                continue
            if repo is design and mark_file(repo,path):
                continue
            if path.startswith(("rtl/","sw/","tb/","model/","formal/","flow/","docs/","results/",
                                "ontology/","data/","raw/","runs/","include/")):
                unresolved.add((repo.name,path,"no exact mapping"))

    for k,path,run,state,test,result,mismatch in lab_events(knowledge,design):
        if k not in requirements:
            unresolved.add(("knowledge",path,"unmapped retest "+k))
            continue
        record(k,knowledge,path,run,state,test,result,"variant" if mismatch else "scenario")
        impact(k,knowledge,path,"variant" if mismatch else "scenario",", ".join(mismatch) or state)

    # A passing case can cover only its linked test. Failed, skipped or stale siblings remain visible.
    for repo in repos.values():
        for path,change in sorted(repo.changes.items()):
            if not result_path(path):
                continue
            old,new=repo.versions(path)
            before=set()
            after=set()
            if old:
                for row in parsed_case(old):
                    before.add((row['id'],row['condition'],row['run'],row['test']))
            if new:
                for row in parsed_case(new):
                    k,c,run,test,status=[row.get(f) for f in ("id","condition","run","test","outcome")]
                    if not all(isinstance(x,str) and 0<len(x)<=512 for x in (k,c,run,test,status)):
                        raise ValueError("Incomplete result identity in "+path)
                    if status not in ("pass","fail","skip","error"):
                        raise ValueError("Unknown outcome in "+path)
                    after.add((k,c,run,test))
                    if (k,c) not in cases:
                        unresolved.add((repo.name,path,"unknown requirement/condition "+k+" "+c))
                        if k in requirements:
                            impact(k,repo,path,"unknown",c)
                        continue
                    valid="current" if (run,test) in cases[k,c] else "unlinked"
                    for name,source in repos.items():
                        delta=source.since(row.get(name))
                        if delta is None:
                            valid="unversioned"
                            break
                        # Conservative on unclassified files. A report-only commit does not age a result.
                        if any(not result_path(p) and
                               (k in refs.get(p,{}) or not refs.get(p)) for p in delta):
                            valid="stale"
                            break
                    record(k,repo,path,run,c,test,status,valid)
                    impact(k,repo,path,"evidence",c)
                if not after:
                    raise ValueError("Empty result set in "+path)
            for k,c,_,_ in before-after:
                impact(k,repo,path,"missing",c)

    items={}
    for k,(scope,decision) in requirements.items():
        changes=sorted(events[k])
        rows=sorted(results[k])
        expected={(c,run,test) for (key,c),links in cases.items() if key==k for run,test in links}
        uncovered=any(key==k and not links for (key,_),links in cases.items())
        matching={(c,run,test) for _,_,run,c,test,state,valid,_ in rows if valid=="current" and state=="pass"}
        missing=sorted(expected-matching)
        kinds={item[2] for item in changes}
        failed=any(r[5] in {"fail","error"} for r in rows)
        invalid=any(r[6]!="current" or r[5]!="pass" for r in rows)
        if not changes:
            state="unchanged"
        elif scope=="proposal":
            state="review"
        elif failed or "missing" in kinds:
            state="required"
        elif (expected and not missing and not uncovered and not invalid and decision=="pass"
              and kinds <= {"input","evidence"}):
            state="covered"
        elif kinds & {"input","contract","variant"} or any(
                r[5]=="skip" or r[6]=="stale" for r in rows):
            state="required"
        else:
            state="review"
        items[k]=dict(state=state,scope=scope,changes=changes,results=rows,
                      pending=missing if changes else [],expected=len(expected),unmapped_condition=uncovered)
    return dict(version=8,base=BASE,revision={n:r.revision for n,r in repos.items()},
                changes={n:r.changes for n,r in repos.items()},unmapped=sorted(unresolved),items=items)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("design",type=Path)
    parser.add_argument("--knowledge",type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument("--knowledge-ref",default="HEAD")
    parser.add_argument("--design-ref",default="HEAD")
    parser.add_argument("--output",type=Path)
    parser.add_argument("--check",action="store_true")
    a=parser.parse_args()
    snapshot=scan(Repo("knowledge",a.knowledge,a.knowledge_ref),Repo("design",a.design,a.design_ref))
    payload=json.dumps(snapshot,ensure_ascii=False,indent=1,sort_keys=True)+"\n"
    dest=a.output or a.knowledge/"data/v8.json"
    if a.check:
        if dest.read_text()!=payload:
            raise SystemExit("Stale V8 snapshot. Regenerate before publishing.")
    elif not dest.exists() or dest.read_text()!=payload:
        with tempfile.NamedTemporaryFile(dir=dest.parent,mode="w",encoding="utf-8",delete=False) as f:
            f.write(payload)
        Path(f.name).replace(dest)
    print("V8", {state:sum(item["state"]==state for item in snapshot["items"].values())
                 for state in ("required","review","covered","unchanged")},len(snapshot["unmapped"]),"unmapped")


if __name__=="__main__":
    main()
