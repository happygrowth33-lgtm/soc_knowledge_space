"""Check the published V10 report, editable diagrams and architecture examples."""
from contextlib import closing
import hashlib
from pathlib import Path
import re
import sqlite3
import unittest

from tools import diagrams

ROOT = Path(__file__).resolve().parents[1]


class ArchitectureDocs(unittest.TestCase):
    def test_editable_sources_match_github_previews(self):
        self.assertGreater(diagrams.sync(), 0)

    def test_snapshot_report(self):
        folder = ROOT / "reports/V10.0"
        pdf = (folder / "SoC_Knowledge_Space_V10.pdf").read_bytes()
        self.assertTrue(pdf.startswith(b"%PDF-"))
        self.assertIn(hashlib.sha256(pdf).hexdigest(), (folder / "README.md").read_text())

    def test_local_references(self):
        for folder in ("architecture", "diagrams", "integrations", "reports"):
            for path in (ROOT / folder).rglob("*.md"):
                for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                    if url.startswith(("https://", "http://")):
                        continue
                    name = url.partition("#")[0]
                    dest = (path.parent / name).resolve() if name else path
                    self.assertTrue(dest.is_relative_to(ROOT) and dest.exists(), (path, url))

    def test_documented_queries(self):
        page = (ROOT / "architecture/database_erd.md").read_text()
        queries = re.findall(r"```sql\n(.*?)\n```", page, re.DOTALL)
        self.assertEqual(len(queries), 2)
        with closing(sqlite3.connect((ROOT / "db/soc.sqlite").as_uri() + "?mode=ro",
                                    uri=True)) as db:
            db.row_factory = sqlite3.Row
            attempts, gates = [db.execute(q).fetchall() for q in queries]
        self.assertTrue({"KV-001", "KV-002", "GC-001"} <= {r["attempt"] for r in attempts})
        self.assertEqual(len(attempts), len({r["attempt"] for r in attempts}))
        self.assertTrue(all(r["eco"] == "P-01" and r["result"] != "pass" for r in gates))
