"""Cross-repository checks that also run offline, without the design checkout."""
from contextlib import closing
import csv
import json
from pathlib import Path
import sqlite3
import unittest

from tools.context import collect

ROOT = Path(__file__).resolve().parents[1]


class SDDTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = sqlite3.connect((ROOT/"db/soc.sqlite").as_uri()+"?mode=ro", uri=True)
        cls.addClassCleanup(cls.db.close)
        html = (ROOT/"index.html").read_text()
        data = json.loads(html.split('id="payload">',1)[1].split("</script>",1)[0])
        cls.panels = {p["id"]:p for p in data["sdd"]}

    def test_unique_decisions(self):
        self.assertEqual(self.db.execute("""select sum(total),sum(linked),sum(proposed),sum(hardware),
            sum(implemented),sum(verified),sum(blocked),sum(approval_records) from sdd_progress""").fetchone(),
            (262,200,62,199,83,49,8,0))
        self.assertEqual(dict(self.db.execute("select role,count(*) from sdd_path group by role")),
                         {"primary":200,"shared":59})
        self.assertEqual(self.db.execute("select count(*),count(distinct id) from sdd_condition").fetchone(),(578,193))
        self.assertEqual(self.db.execute("select count(*) from sdd_evidence").fetchone(),(658,))
        self.assertEqual(self.db.execute("select count(*) from sdd_source where kind='implementation'").fetchone(),(336,))
        self.assertFalse(self.db.execute("select id from sdd_status where conditions=0 and verification_status='pass'").fetchall())

    def test_scoped_names_and_dma(self):
        def ids(k):
            return {r["id"] for r in collect(self.db,k)["requirements"]}
        self.assertIn("sys/S31",ids("SS-QUAL"))
        self.assertNotIn("sys/S31",ids("gds:SS-QUAL"))
        self.assertEqual(ids("gds:W15"),{"sys/S31"})
        self.assertEqual(ids("gds:finding/own.2"),{"need/ecc","need/read_status","nand/N30"})
        self.assertEqual(ids("gds:box.arg"),ids("gds:BOX.ARG"))
        item, = collect(self.db,"gds:DMA_DONE",True)["requirements"]
        self.assertEqual(item["id"],"sys/S31")
        s = item["sdd"]
        self.assertEqual([p["subsystem"] for p in s["paths"]],["SS-FAULT","SS-HOST"])
        self.assertEqual({g["guide"] for g in s["guides"]},{"dma","fault","write"})
        self.assertTrue(all(g["steps"] for g in s["guides"]))
        self.assertEqual(s["acceptance"][0]["result"],"gap")
        self.assertFalse(item["evidence"])
        self.assertIn("rtl/soc/chan_dma.sv#L192",s["files"][0]["url"])
        self.assertIsNone(s["approval"])

    def test_distinct_reviews(self):
        self.assertEqual(self.db.execute("""select sum(feature_diff),sum(check_diffs),
            sum(check_diffs>0) from sdd_status""").fetchone(),(9,76,26))
        self.assertEqual(self.db.execute("""select lab,design_graph,verification_status from sdd_status
            where id='need/ecc'""").fetchone(),("open","failed","blocked"))
        self.assertFalse(self.db.execute("select id from sdd_status where scope='proposal' and design_result is not null").fetchall())
        self.assertEqual(dict(self.db.execute("select operation,count(*) from sdd_operation group by operation")),
            {"Read":13,"Write":15,"Erase":10,"Secure Erase":6})
        with closing(sqlite3.connect(":memory:")) as db:
            self.db.backup(db)
            db.execute("pragma foreign_keys=on")
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("update sdd_allocation set role='primary' where id='sys/S31' and role='shared'")
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("update sdd_operation set id='nand/N30' where step='W15'")

    def test_english_summary_matches_the_same_review(self):
        page = (ROOT/"sdd.html").read_text()
        self.assertIn('<html lang="en">',page)
        self.assertNotRegex(page,r'[가-힣]')
        metrics, items = json.loads(page.split('id="payload">',1)[1].split("</script>",1)[0])
        self.assertEqual({r["id"] for r in items},self.panels.keys())
        self.assertEqual({r["id"]:(r["title"],r["acceptance"]) for r in items},
                         {k:(title,text) for k,title,text in self.db.execute("select * from requirement_en")})
        self.assertEqual(sum(s["hardware"] for s in metrics),199)
        self.assertEqual(sum(len(r["checks"]) for r in items),578)
        self.assertEqual(sum(len(r["diffs"]) for r in items),76)
        self.assertEqual(sum(len(r["paths"]) for r in items),259)
        self.assertEqual(sum(len(r["fw"]) for r in items),209)
        self.assertEqual(sum(len(r["steps"]) for r in items),44)
        self.assertTrue(all(bool(r["paths"])==(r["scope"]=="baseline") for r in items))

    def test_all_exports(self):
        with (ROOT/"wiki/sdd.csv").open() as stream:
            records = list(csv.DictReader(stream))
        self.assertEqual(len(records),len(self.panels))
        self.assertEqual({r["id"] for r in records},self.panels.keys())
        docs = {f.stem:f.read_text() for f in (ROOT/"wiki/sdd").glob("*.md")}
        for r in records:
            panel = self.panels[r["id"]]
            self.assertIn("## "+r["ip"]+"\n",docs[r["domain"]])
            self.assertIn(f'wiki/sdd/{r["domain"]}.md#{r["ip"].lower()}',panel["html"])
            if r["link_state"]=="linked":
                self.assertIn(r["design_subsystem"],panel["html"])
                self.assertEqual(len(r["design_review"]),40)
            else:
                self.assertFalse(r["design_review"])
                self.assertEqual(panel["state"],"Proposal only")
        meta = dict(self.db.execute("select key,value from metadata"))
        for kind,url in self.db.execute("select kind,url from sdd_source"):
            pin = meta["design" if kind=="implementation" else "sdd_revision"]
            self.assertTrue(url.startswith(meta["repository"]+"/blob/"+pin+"/"))
