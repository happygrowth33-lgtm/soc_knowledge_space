#!/usr/bin/env python3
"""Build a private, page-addressable PDF + wiki index with Poppler and SQLite."""
import argparse
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SPECS = json.loads((ROOT / "data/sources.json").read_text(encoding="utf8"))
DB = ROOT / ".local/knowledge.sqlite"


def verify(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch for {path.name}")


def build(raw, require_all=False):
    DB.parent.mkdir(exist_ok=True)
    missing = [s["pdf"] for s in SPECS.values() if not (raw / s["pdf"]).is_file()]
    if missing and require_all:
        raise FileNotFoundError(", ".join(missing))
    with tempfile.TemporaryDirectory(dir=DB.parent) as tmp:
        work = Path(tmp)
        with closing(sqlite3.connect(work / "index")) as db:
            db.execute("CREATE VIRTUAL TABLE pages USING fts5(source UNINDEXED, locator UNINDEXED, content)")
            total = 0
            for key, spec in SPECS.items():
                pdf = raw / spec["pdf"]
                if pdf.name in missing:
                    print("Missing local source:", pdf.name)
                    continue
                verify(pdf, spec["sha256"])
                text = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"]).decode()
                pages = text.removesuffix("\f").split("\f")
                if len(pages) != spec["pages"]:
                    raise ValueError(f"unexpected page count: {key}")
                (work / spec["text"]).write_text(text, encoding="utf8")
                if "attachment" in spec:
                    attachment = spec["attachment"]
                    out = work / attachment["name"]
                    subprocess.run(["pdfdetach", "-save", "1", "-o", out, pdf], check=True)
                    verify(out, attachment["sha256"])
                db.executemany("insert into pages values (?,?,?)",
                               ((key, f"{spec['pdf']}#page={i}", p) for i, p in enumerate(pages, 1)))
                total += len(pages)
                print(f"{key}: {len(pages)} pages, SHA-256 OK")
            notes = sorted((ROOT / "wiki").rglob("*.md"))
            db.executemany("insert into pages values (?,?,?)",
                           (("WIKI", str(p.relative_to(ROOT)), p.read_text(encoding="utf8")) for p in notes))
            db.commit()
        for path in work.iterdir():
            path.replace(DB if path.name == "index" else DB.parent / path.name)
        print(f"{total} PDF pages, {len(notes)} wiki pages indexed")


def search(text, source, limit):
    if not DB.exists():
        raise SystemExit("Run tools/library.py build first")
    db = sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)
    query = """SELECT source,locator,snippet(pages,2,'[',']','…',24)
               FROM pages WHERE pages MATCH ? AND (? IS NULL OR source=?)
               ORDER BY rank LIMIT ?"""
    phrase = '"' + text.replace('"', '""') + '"'
    for name, loc, excerpt in db.execute(query, (phrase, source, source, limit)):
        print(name, loc, " ".join(excerpt.split()))
    db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="task", required=True)
    b = sub.add_parser("build")
    b.add_argument("--raw", type=Path, default=ROOT / "raw")
    b.add_argument("--require-all", action="store_true")
    s = sub.add_parser("search")
    s.add_argument("text")
    s.add_argument("--source", choices=[*SPECS, "WIKI"])
    s.add_argument("--limit", type=int, default=6)
    args = parser.parse_args()
    if args.task == "build":
        build(args.raw, args.require_all)
    else:
        search(args.text, args.source, args.limit)
