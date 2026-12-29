#!/usr/bin/env python3
"""Import a pinned project review. No vendor documents or working tree files."""
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REVIEW = "6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2"
DESIGN = "c7a349799b765724603b5a0f43693a98dc12babf"


def snapshot(repo, revision=REVIEW):
    def git(*args):
        return subprocess.check_output(["git", "-C", repo, *args])

    def read(path, commit=revision):
        return git("show", f"{commit}:{path}")

    files = set(git("ls-tree", "-r", "--name-only", revision).decode().splitlines())
    db = sqlite3.connect(":memory:")
    db.deserialize(read("ontology/mapping/trace.sqlite"))
    db.execute("pragma trusted_schema=off")
    db.row_factory = sqlite3.Row
    db.execute("pragma query_only=on")
    items = {}
    fields = ("criterion_id,domain,title,criterion,source_ref,implementation_state,"
              "verification_state,decision_reason,observation,verification_method,approval")
    for row in db.execute(f"select {fields} from requirement_register order by criterion_id"):
        record = {k: row[k] for k in row.keys() if row[k]}
        key = record.pop("criterion_id")
        record.update(sources=[], evidence=[], hbf_pages=[], candidates=[])
        items[key] = record
    digests = {}
    for row in db.execute("select * from acceptance_source order by criterion_id,path,line_number"):
        path = row["path"]
        if path not in digests:
            digests[path] = hashlib.sha256(read(path, DESIGN)).hexdigest()
        if digests[path] != row["file_sha256"]:
            raise ValueError(f"unmatched source {path}")
        items[row["criterion_id"]]["sources"].append([path, row["line_number"]])
    for row in db.execute("select * from acceptance_evidence order by criterion_id,run_id,test_id,condition_id"):
        path = row["path"]
        if path not in files:
            path = "ontology/mapping/" + path
        if path not in files:
            raise ValueError(path)
        record = {k: row[k] for k in ("condition_id", "test_id", "outcome", "command", "measured",
                                      "minimum", "run_id", "evaluated_under") if row[k] is not None}
        record["path"] = path
        items[row["criterion_id"]]["evidence"].append(record)
    query = """select c.criterion_id, c.item_id, c.relation, s.page
               from candidate_criteria c join source_item s on c.item_id=s.id
               order by c.criterion_id, c.item_id"""
    for key, item, relation, page in db.execute(query):
        items[key]["candidates"].append([item, relation])
        if item.startswith("HBF07.") and page:
            items[key]["hbf_pages"].append(int(page))
    for item in items.values():
        item["hbf_pages"] = sorted(set(item["hbf_pages"]))
    db.close()

    layouts = {}
    for number, line in enumerate(read("docs/layout_state.md").decode().splitlines(), 1):
        if not line.startswith("| [" + chr(96)):
            continue
        cells = [x.strip().replace(chr(96), "").replace("**", "") for x in line.strip("|").split("|")]
        title, role, stage, count, macros, mhz, violations, run = cells
        name = re.match(r"\[([^\]]+)\]", title)[1]
        key = name.replace(" (", "_").replace(")", "")
        if key in layouts:
            raise ValueError(f"duplicate layout {key}")
        layouts[key] = dict(block=name, role=role, stage=stage, cells=count, macros=macros,
                            mhz=mhz, issues=violations, run=run, line=number)
    if not items or not layouts:
        raise ValueError("Review or layout table is empty")
    return dict(repository="https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds",
                review=revision, design=DESIGN, criteria=items, layout=layouts)


if __name__ == "__main__":
    data = snapshot(sys.argv[1])
    dest = ROOT / "data/design.json"
    dest.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(data['criteria'])} criteria, {len(data['layout'])} layout runs")
