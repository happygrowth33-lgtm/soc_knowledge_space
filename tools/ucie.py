#!/usr/bin/env python3
"""Index the licensed UCIe 3.0 PDF locally. Export ONLY numeric locators and hit counts to Git."""
import argparse
from collections import Counter
from contextlib import closing
import csv
import io
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import tempfile

if __package__:
    from .library import ROOT, SPECS, verify
else:
    from library import ROOT, SPECS, verify

PRIVATE = ROOT / ".local/ucie"
PUBLIC = ROOT / "data/ucie_sections.tsv"
SPEC = SPECS["UCIE"]
# Scan every matching line, keeping all categories, including ambiguous and negative phrases.
WORDS = re.compile(r"\b(must|shall|required|mandatory|prohibited|forbidden|"
                   r"should|recommended|recommendation|may|permitted|optional|allowed)\b", re.I)
TYPES = ("obligation", "guidance", "permission")


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def contents(pages, lo, hi, title):
    pending = ""
    for p in pages[lo-1:hi]:
        for line in p.splitlines():
            line = line.strip()
            if not line or line == title or line.startswith(("August 5,", "UCIe Specification Revision")):
                continue
            pending += " " + line
            m = re.fullmatch(r"\s*(.+?)\s*\.{2,}\s*(\d+)\s*", pending)
            if m:
                key, *words = m[1].split()
                yield key, " ".join(words), int(m[2])
                pending = ""
    require(not pending, "incomplete PDF contents entry")


def classify(line):
    terms = {s.lower() for s in WORDS.findall(line)}
    guidance = terms & {"recommended", "should", "recommendation"}
    permission = terms & {"optional", "may", "permitted", "allowed"}
    obligation = terms - guidance - permission
    return [k for k, v in zip(TYPES, (obligation, guidance, permission)) if v]


def clean(pages, toc):
    titles = {t for s,t,p in toc if s in ("A","B") or s.endswith(".0")}
    for pg, page in enumerate(pages[37:], 38):
        for no, raw in enumerate(page.splitlines(), 1):
            line = " ".join(raw.split())
            if (not line or line.startswith(("UCIe Specification Revision 3.0,", "August 5, 2025"))
                    or line == "§§" or (line in titles and no == 1)
                    or (pg in (122,388) and line in titles | {str(pg)})):
                continue
            yield pg, no, line


def parse(pages):
    require(len(pages) == SPEC["pages"], "wrong page count")
    toc = list(contents(pages, 3, 13, "Contents"))[3:]  # preamble pp. 1–37 in full-page library
    require(len(toc) == len(set(s for s,_,_ in toc)) == 508, "unexpected section index")
    catalog = []
    for kind, lo, hi, size in [("Figures",14,21,344), ("Tables",22,27,305)]:
        entries = list(contents(pages, lo, hi, kind))
        require(len(entries) == len({k for k,_,_ in entries}) == size, f"bad {kind} index")
        catalog.extend((kind, key, title, pg) for key,title,pg in entries)
    lines = list(clean(pages, toc))
    indices = {}
    for pos, (pg, no, text) in enumerate(lines):
        key = text.removeprefix("Appendix ").split()[0]
        indices.setdefault((pg,key), []).append(pos)
    starts = []
    for s, title, pg in toc:
        hits = indices.get((pg,s), [])
        require(len(hits) == 1 and (not starts or hits[0] > starts[-1]), f"heading mismatch §{s} p.{pg}")
        starts.append(hits[0])
    require(starts[0] == 0, "content before first heading")
    starts.append(len(lines))
    sections, candidates, metrics = [], [], []
    for i, (s, title, first) in enumerate(toc):
        body = lines[starts[i]:starts[i+1]]
        last = body[-1][0]
        chapter = s.split(".")[0]
        sections.append((s,title,first,last,"\n".join(l for _,_,l in body)))
        count = Counter()
        for j,(pg,no,line) in enumerate(body):
            tags = classify(line)
            if not tags:
                continue
            context = " ".join(t for _,_,t in body[max(0,j-2):j+3])
            candidates.append((f"U30-P{pg:03d}-L{no:03d}",s,pg,no," ".join(tags),line,context))
            count.update(["total",*tags])
        metrics.append((s,chapter,first,last,count["total"],*(count[t] for t in TYPES)))
    require({pg for pg,_,_ in lines} == set(range(38,588)), "body pages missing")
    require(sum(row[4] for row in metrics) == len(candidates), "unassigned hits")
    return sections, catalog, candidates, metrics


def export(header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, delimiter="\t", lineterminator="\n")
    w.writerow(header.split())
    w.writerows(rows)
    return buf.getvalue()


def build(raw, check=False):
    pdf = raw / SPEC["pdf"]
    verify(pdf, SPEC["sha256"])
    text = subprocess.check_output(["pdftotext","-layout",str(pdf),"-"]).decode("utf8")
    sections, catalog, candidates, metrics = parse(text.removesuffix("\f").split("\f"))
    public = export("section chapter first last hits obligation guidance permission", metrics)
    links = {}
    with (ROOT/"data/extensions.tsv").open(encoding="utf8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            for source in r["refs"].split():
                if source.startswith("UCIE@"):
                    links.setdefault(source[5:],[]).append(r["id"])
    template = (ROOT/"tools/ucie_reader.html").read_text(encoding="utf8")
    payload = json.dumps(dict(sections=sections,catalog=catalog,candidates=candidates,links=links),
                         ensure_ascii=False,separators=(",",":")).replace("<",r"\u003c")
    page = template.replace("__PRIVATE__", payload)
    if check:
        require(PUBLIC.read_text() == public, "stale UCIe locators")
        require((PRIVATE/"index.html").read_text() == page, "stale local viewer")
        with closing(sqlite3.connect((PRIVATE/"ucie.sqlite").as_uri()+"?mode=ro",uri=True)) as db:
            for table, rows in (("section",sections),("item",catalog),("candidate",candidates)):
                require(db.execute(f"select * from {table} order by rowid").fetchall() == rows,
                        f"stale private {table}")
    else:
        PRIVATE.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=PRIVATE) as tmp:
            path = Path(tmp)
            (path/"index.html").write_text(page,encoding="utf8")
            with closing(sqlite3.connect(path/"ucie.sqlite")) as db:
                db.executescript("""
                    PRAGMA foreign_keys=ON;
                    CREATE TABLE document(edition TEXT,sha256 TEXT,extractor TEXT);
                    CREATE TABLE section(id TEXT PRIMARY KEY,title TEXT,first INTEGER,last INTEGER,body TEXT);
                    CREATE TABLE item(kind TEXT,id TEXT,title TEXT,page INTEGER,PRIMARY KEY(kind,id));
                    CREATE TABLE candidate(id TEXT PRIMARY KEY,section TEXT REFERENCES section(id),page INTEGER,
                        line INTEGER,tags TEXT,hit TEXT,context TEXT);
                    CREATE INDEX candidate_section ON candidate(section);
                """)
                version = subprocess.run(["pdftotext","-v"],capture_output=True,text=True,check=True).stderr.splitlines()[0]
                db.execute("insert into document values(?,?,?)",(SPEC["edition"],SPEC["sha256"],version))
                db.executemany("insert into section values(?,?,?,?,?)",sections)
                db.executemany("insert into item values(?,?,?,?)",catalog)
                db.executemany("insert into candidate values(?,?,?,?,?,?,?)",candidates)
                db.commit()
            for name, header, rows in (("sections","section title first last", [s[:4] for s in sections]),
                                       ("catalog","kind id title page",catalog),
                                       ("candidates","id section page line tags hit context",candidates)):
                (path/(name+".tsv")).write_text(export(header,rows),encoding="utf8")
            for f in path.iterdir():
                f.replace(PRIVATE/f.name)
        PUBLIC.write_text(public,encoding="utf8")
    print(f"{len(sections)} sections, {len(catalog)} table/figure references, {len(candidates)} candidate lines")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action", choices=["build","check","section","find","catalog"])
    ap.add_argument("query",nargs="?")
    ap.add_argument("--raw", type=Path, default=ROOT/"raw")
    ap.add_argument("--type", choices=TYPES)
    ap.add_argument("--limit",type=int,default=12)
    args = ap.parse_args()
    if args.action in ("build","check"):
        return build(args.raw, args.action=="check")
    if not args.query:
        ap.error("provide a section, term, or figure/table number")
    with closing(sqlite3.connect((PRIVATE/"ucie.sqlite").as_uri()+"?mode=ro",uri=True)) as db:
        if args.action=="section":
            rows = db.execute("select id,title,first,last,body from section where id=?",(args.query,))
        elif args.action=="catalog":
            rows = db.execute("select * from item where id=? or instr(lower(title),lower(?)) limit ?",
                              (args.query,args.query,args.limit))
        else:
            rows = db.execute("""select id,section,tags,context from candidate
                                 where (section=? or id=? or instr(lower(hit),lower(?)))
                                 and instr(tags,?) order by page,line limit ?""",
                              (args.query,args.query,args.query,args.type or "",args.limit))
        for row in rows:
            print(*row,sep=" | ")


if __name__ == "__main__":
    main()
