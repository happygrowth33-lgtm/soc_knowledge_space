import csv
from collections import Counter
from contextlib import closing
import io
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools import library, wiki


class TraceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages, cls.graph = wiki.compile_space()
        cls.nodes = {n["id"]: n for n in cls.graph["nodes"]}
        cls.paths = list(csv.DictReader(io.StringIO(cls.pages["trace.csv"])))

    def test_every_criterion_has_a_complete_path(self):
        expected = json.loads(wiki.read("design.json"))["criteria"]
        self.assertEqual({row["criterion"] for row in self.paths if row["scope"]=="baseline"}, set(expected))
        self.assertEqual({row["criterion"] for row in self.paths if row["scope"]=="proposal"},
                         set(wiki.records("extensions.tsv", "id")))
        self.assertEqual(len(expected), 200)
        edges = {(a, b) for a, _, b in self.graph["edges"]}
        for row in self.paths:
            path = [row[x] for x in ("ard", "soc", "subsystem", "ip", "verification_id", "pnr_id")]
            self.assertEqual([self.nodes[n]["type"] for n in path],
                             ["ard", "soc", "subsystem", "ip", "verification", "pnr"])
            self.assertTrue(all((a, b) in edges for a, b in zip(path, path[1:])))
            self.assertEqual(self.nodes[path[3]]["criterion"], row["criterion"])

    def test_observation_does_not_change_baseline(self):
        status = Counter(n["status"] for n in self.nodes.values() if n["type"] == "verification" and not n.get("proposal"))
        self.assertEqual(status, {"pass":49, "pass (모델)":1, "gap":135, "blocked":8, "deferred":7})
        self.assertEqual(self.nodes["V-nand-N30"]["status"], "blocked")
        self.assertIn("20/20", self.nodes["V-ucie-999_2"]["observation"])
        self.assertTrue(self.nodes["PNR-hbf_rd_dir"]["impact"])
        self.assertEqual(self.nodes["PNR-hbf_rd_dir"]["stage"], "accepted")
        self.assertEqual(self.nodes["PNR-phy"]["stage"], "separate")

    def test_forward_and_reverse(self):
        for target in ("nand/N30", "PNR-hbf_rd_dir", "SS-ECC"):
            with patch("sys.stdout", new_callable=io.StringIO) as out:
                wiki.trace(self.graph, target)
                self.assertIn("ARD-03 → SOC-03 → SS-ECC → IP-nand-N30 → V-nand-N30 → PNR-hbf_rd_dir", out.getvalue())

    def test_reject_orphan_and_unrecognized_physical_targets(self):
        raw = wiki.read("allocation.tsv")
        normal = wiki.read
        for text in (raw.rsplit("\n", 2)[0], raw.replace("hbf_rd_dir", "no_such_block"), raw + raw.splitlines()[1]):
            with patch.object(wiki, "read", side_effect=lambda p: text if p == "allocation.tsv" else normal(p)):
                with self.assertRaises(ValueError):
                    wiki.compile_space()

    def test_local_links(self):
        wiki.validate_docs()

    def test_invalid_pdf_cannot_replace_index(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            db = folder / "snapshot.db"
            db.write_bytes(b"previous")
            (folder / library.SPECS["HBF"]["pdf"]).write_bytes(b"<html>error</html>")
            with patch.object(library, "DB", db):
                with self.assertRaises(ValueError):
                    library.build(folder)
            self.assertEqual(db.read_bytes(), b"previous")

    def test_wiki_search_without_pdfs(self):
        with TemporaryDirectory() as tmp:
            db = Path(tmp) / "local.db"
            with patch.object(library, "DB", db), patch("sys.stdout", new_callable=io.StringIO) as out:
                library.build(Path(tmp))
                library.search("매핑 변경", "WIKI", 20)
                self.assertIn("IP-nand-N30.md", out.getvalue())
                with closing(sqlite3.connect(db)) as cx:
                    self.assertEqual(cx.execute("select count(*) from pages where source!='WIKI'").fetchone()[0], 0)
