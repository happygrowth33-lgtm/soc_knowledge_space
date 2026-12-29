#!/usr/bin/env python3
"""Collect HBF review metadata and project checks, keeping PDF extracts out of Git."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def load(repo, reader=False):
    design = json.loads((DATA / "design.json").read_text())
    spec = json.loads((DATA / "sources.json").read_text())["HBF"]
    review = json.loads((DATA / "lab.json").read_text())["hbf_review"]

    def pinned(path):
        return subprocess.check_output(["git","-C",str(repo),"show",design["review"]+":"+path])

    def read_csv(path):
        return csv.DictReader(io.StringIO(pinned("ontology/mapping/"+path).decode("utf-8-sig")))

    for line in pinned("ontology/mapping/mapwork/source-hashes.txt").decode().splitlines():
        digest, path = line.split()
        if sha256((repo/path).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Source does not match the review: {path}")
    if sha256((repo/"sources"/spec["pdf"]).read_bytes()).hexdigest() != spec["sha256"]:
        raise ValueError("Unexpected HBF edition")
    source_rows = [r for r in read_csv("source-ledger.csv") if r["ID"].startswith("HBF07.")]
    counts = Counter(r["처리"] for r in source_rows)
    candidates = {r["ID"]:r for r in source_rows if r["처리"]=="candidate"}
    if set(candidates) != {r["ID"] for r in read_csv("candidates.csv") if r["ID"].startswith("HBF07.")}:
        raise ValueError("Candidate set differs from the source ledger")
    metadata = io.StringIO()
    w = csv.writer(metadata, delimiter="\t", lineterminator="\n")
    w.writerow(["id","page","section","category","kind"])
    for key, r in candidates.items():
        if r["출처"] != spec["url"] or int(key[7:10]) != int(r["PDF쪽"]):
            raise ValueError(key)
        w.writerow([key,r["PDF쪽"],r["절"],r["분류"],r["종류"]])
    # Project checks are written by the original design team. Their line numbers refer
    # to the pinned layout text, not to the spec's table of contents.
    page, pages = 1, {}
    for n, line in enumerate((repo/"sources"/spec["text"]).read_text().split("\n"),1):
        page += line.count("\f")
        pages[n] = page
    objects = json.loads((repo/"ontology/graph.json").read_bytes())["objects"]
    clauses = {r["name"]:r for r in objects if r["type"]=="clause"}
    needs = [r for r in objects if r["type"]=="need"]
    source_ids = [s for n in needs for s in n["statements"]]
    if len(set(source_ids))!=len(source_ids) or set(source_ids)!=set(clauses) or len(clauses)!=326:
        raise ValueError("Incomplete or duplicate clause assignment")
    if {n["id"]:n["state"] for n in needs}!=review:
        raise ValueError("HBF graph differs from the lab snapshot")
    features = []
    for r in needs:
        items=[]
        for key in r["statements"]:
            q = clauses[key]
            items.append(dict(id=key, statement=q["text"], line=q["line"], page=pages[q["line"]], state=q["state"]))
        features.append(dict(id=r["id"],reference=r["at"],checks=items))
    results=dict(review=design["review"],ledger=dict(counts),features=features)
    lines = {int(n) for r in design["criteria"].values()
             for n in re.findall(r"HBF v0\.7 · L(\d+)",r["source_ref"])}
    out = {DATA/"hbf_sources.tsv":metadata.getvalue(),
           DATA/"hbf_line_pages.tsv":"line\tpage\n"+"".join(f"{n}\t{pages[n]}\n" for n in sorted(lines)),
           DATA/"hbf_checks.json":json.dumps(results,indent=1,ensure_ascii=False)+"\n"}
    if reader:
        if sha256((ROOT/"raw"/spec["pdf"]).read_bytes()).hexdigest() != spec["sha256"]:
            raise ValueError("Local reader needs the reviewed PDF in raw/")
        links = {key:[] for key in candidates}
        for req, item in design["criteria"].items():
            for source, relation in item["candidates"]:
                if source.startswith("HBF07."):
                    links[source].append([req,relation])
        rows = [dict(id=key,page=int(r["PDF쪽"]),section=r["절"],kind=r["종류"],area=r["분류"],
                     context=r["문맥"],excerpt=r["후보내용"],links=links[key]) for key,r in candidates.items()]
        private = json.dumps(rows,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
        template = (ROOT/"tools/hbf_reader.html").read_text()
        out[ROOT/".local/hbf/index.html"] = template.replace("__PRIVATE__",private)
    return out


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("design",type=Path)
    ap.add_argument("--check",action="store_true")
    ap.add_argument("--reader",action="store_true",help="Include a private copy of the source viewer in .local/hbf/")
    args=ap.parse_args()
    for path, content in load(args.design,args.reader).items():
        if args.check:
            if not path.exists() or path.read_text()!=content:
                raise SystemExit("Snapshot differs: "+name)
        else:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(content)
        print(path.relative_to(ROOT), "verified" if args.check else "imported")
