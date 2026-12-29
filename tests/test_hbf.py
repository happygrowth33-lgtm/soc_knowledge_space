"""Verify HBF trace coverage, dashboard wording and exported records without the private PDFs."""
from collections import Counter
import csv
import json
from pathlib import Path
import re
import sqlite3
import unittest
from urllib.parse import unquote

from tools.context import collect

ROOT = Path(__file__).resolve().parents[1]


class HBFReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = sqlite3.connect((ROOT / "db/soc.sqlite").as_uri() + "?mode=ro", uri=True)
        cls.addClassCleanup(cls.db.close)
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.payload = json.loads(html.split('id="payload">', 1)[1].split("</script>", 1)[0])

    def counts(self, table, column):
        return dict(self.db.execute(f"select {column},count(*) from {table} group by {column}"))

    def test_source_scope_and_distinct_links(self):
        self.assertEqual(self.counts("hbf_inventory","category"), {"HBF":958, "UCIe":181})
        self.assertEqual(self.db.execute("""select count(*),sum(linked>0),sum(linked=0)
              from hbf_inventory where id like 'HBF07.%'""").fetchone(), (1139,1126,13))
        self.assertFalse(self.db.execute("""select source_id from candidate_link where source_id like 'HBF07.%'
              except select id from hbf_source""").fetchall())
        self.assertEqual(self.db.execute("""select linked from hbf_inventory
              where id='HBF07.p062.t01.r04'""").fetchone(), (0,))
        self.assertEqual(self.db.execute("""select count(distinct s.id),count(distinct c.requirement)
              from hbf_source s join candidate_link c on c.source_id=s.id
              join hbf_feature f on f.requirement=c.requirement""").fetchone(), (1114,48))
        self.assertEqual(self.db.execute("""select id from hbf_requirements
              where source_entries=0 order by id""").fetchall(), [("need/irq",),("need/stop",)])

    def test_baseline_and_later_checks_are_separate(self):
        self.assertEqual(self.counts("hbf_requirements","baseline"),
                         {"pass":8,"gap":30,"blocked":5,"deferred":7})
        self.assertEqual(self.counts("hbf_requirements","implementation"),
                         {"full":30,"partial":13,"deferred":7})
        self.assertEqual(self.counts("hbf_requirements","hbf_review"),
                         {"tested":7,"older":10,"open":25,"part":1,"out":7})
        self.assertEqual(self.counts("hbf_check","state"),
                         {"tested":207,"older":80,"weak":18,"no test":12,"no result":9})
        self.assertEqual(self.db.execute("""select sum(checks),sum(tested),sum(checks=0)
                  from hbf_requirements""").fetchone(),(326,207,7))
        self.assertEqual(self.db.execute("""select ard,soc,subsystem,ip,verification,baseline,checks,tested
                  from hbf_requirements where id='need/rate'""").fetchone(),
                  ("ARD-01","SOC-01","SS-IO","IP-hbf-rate","V-hbf-rate","gap",4,1))
        self.assertFalse(self.db.execute("""select id from requirement where domain='HBF'
                  except select id from hbf_requirements""").fetchall())

    def test_csv_downloads_are_complete(self):
        for suffix,table in (("sources","hbf_inventory"),("requirements","hbf_requirements"),("checks","hbf_check")):
            with (ROOT / f"wiki/hbf-{suffix}.csv").open(encoding="utf-8",newline="") as src:
                rows = list(csv.DictReader(src))
            self.assertEqual(Counter(x["id"] for x in rows),
                             Counter(row[0] for row in self.db.execute("select id from "+table)))
            self.assertFalse(any(None in r or None in r.values() for r in rows))
        first = self.db.execute("select title from hbf_check where id='rate_589_2'").fetchone()[0]
        self.assertIn("3.072 TB/s",first)

    def test_english_summaries_and_check_navigation(self):
        for rows in self.payload.values():
            for r in rows:
                self.assertNotRegex(r["html"]+r["button"]+r["state"]+r["scope"],r"[가-힣]",r["id"])
        self.assertEqual(self.db.execute("select count(*) from architecture_en").fetchone(), (44,))
        features = {r["id"]:r for r in self.payload["req"]}
        for child,parent in self.db.execute("select id,requirement from hbf_check"):
            self.assertIn(f'data-id="{child}"',features[parent]["html"])
        guide = (ROOT / "wiki/HBF.md").read_text(encoding="utf-8")
        destinations = {(mode,x["id"]) for mode,rows in self.payload.items() for x in rows}
        for text in (guide,(ROOT / "wiki/guide.md").read_text(),(ROOT / "README.md").read_text(),(ROOT / "wiki/LLM.md").read_text()):
            for mode,key in re.findall(r'index\.html#(\w+)/([^)]+)\)',text):
                self.assertIn((mode,key),destinations)
        self.assertIn("HBF07.p123.b03.s01",guide)
        self.assertIn("TiB/s",guide)

    def test_retrieve_from_both_directions(self):
        result = collect(self.db,"HBF07.p016.t01.r09",full=True)
        self.assertEqual(result["hbf_document"]["pages"],130)
        rate, = result["requirements"]
        self.assertEqual((rate["id"],rate["verification_status"]),("need/rate","gap"))
        self.assertEqual(len(rate["hbf_checks"]),4)
        self.assertEqual(len(rate["hbf_source_ids"]),12)
        self.assertIn("hbf_base_die_ch",[p["block"] for p in rate["physical_design"]])
        for key in ("hbf_base_die_ch","rate_589_2","V-hbf-rate","ARD-01","IP-hbf-rate"):
            self.assertIn("need/rate",{r["id"] for r in collect(self.db,key)["requirements"]})
        for key in ("RDCFG","ST_UECC","hbf_rd_dir"):
            self.assertIn("nand/N30",{r["id"] for r in collect(self.db,key)["requirements"]})
        self.assertEqual(collect(self.db,"HBF07.p062.t01.r04")["requirements"],[])
        self.assertIn("UCIE-CRC",{r["id"] for r in collect(self.db,"§3.7")["requirements"]})
        with self.assertRaises(ValueError):
            collect(self.db,"not-an-id")

    def test_llm_graph_has_readable_pages(self):
        graph = json.loads((ROOT/"wiki/trace/graph.json").read_text())
        self.assertEqual((len(graph["nodes"]),len(graph["edges"])),(704,1449))
        dest = {(view,item["id"]) for view,items in self.payload.items() for item in items}
        for node in graph["nodes"]:
            text = (ROOT/node["path"]).read_text()
            self.assertTrue(text.startswith("# "+node["title_en"]+"\n"))
            self.assertIn(node["summary_en"],text)
            for mode,key in re.findall(r'index\.html#(\w+)/([^)]+)\)',text):
                self.assertIn((mode,unquote(key)),dest)
