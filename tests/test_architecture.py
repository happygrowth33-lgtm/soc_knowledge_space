"""Verify source coverage and scope across the Markdown, graph, CSV and SQLite exports."""
import csv
import json
from pathlib import Path
import sqlite3
import unittest

from tools.context import collect

ROOT = Path(__file__).resolve().parents[1]


class ArchitectureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = sqlite3.connect((ROOT / "db/soc.sqlite").as_uri() + "?mode=ro", uri=True)
        cls.addClassCleanup(cls.db.close)
        graph = json.loads((ROOT / "wiki/trace/graph.json").read_text())
        cls.nodes = {n["id"]:n for n in graph["nodes"]}

    def test_citations_are_available_at_each_level(self):
        wanted = {k for k,n in self.nodes.items() if n["type"] in ("ard","subsystem","ip")}
        self.assertEqual(len(wanted), 10 + 34 + 262)
        links = list(self.db.execute("select subject,locator,label,url from basis_link"))
        self.assertEqual({subject for subject,*_ in links}, wanted)
        self.assertEqual(set(links), {
            (k,s["locator"],s["label"],s["url"]) for k in wanted for s in self.nodes[k]["sources_en"]
        })
        for subject, locator, label, url in links:
            self.assertTrue(label and locator and url,subject)
            if url.startswith("raw/"):
                self.assertRegex(url,r"^raw/hbf\.pdf#page=\d+$")
                self.assertTrue(1 <= int(url.split("=")[-1]) <= 130)
            else:
                self.assertTrue(url.startswith("https://"),url)

    def test_review_pages_cover_every_ip_and_target(self):
        overview = (ROOT/"wiki/ARD.md").read_text()
        plans = self.db.execute("""select r.ard,r.soc,p.subsystem,p.anchor,p.scenario,p.pass_rule,p.evidence
            from subsystem_plan p join requirement r on r.id=p.anchor and r.subsystem=p.subsystem""").fetchall()
        self.assertEqual(len(plans),34)
        self.assertEqual(len({p[0] for p in plans}),10)
        for ard,soc,ss,anchor,scenario,rule,evidence in plans:
            self.assertIn(f"(trace/{ss}.md)",overview)
            for parent in (ard,soc):
                page = (ROOT/self.nodes[parent]["path"]).read_text()
                self.assertIn(f"({ss}.md)",page)
                self.assertIn(rule,page)
            sub = (ROOT/self.nodes[ss]["path"]).read_text()
            for value in (anchor,scenario,rule,evidence):
                self.assertIn(value,sub)
            for ip,v,phys,condition in self.db.execute("""select ip,verification,physical_id,ip_pass_rule
                    from architecture_trace where subsystem=?""",(ss,)):
                for key in (ip,v,phys):
                    self.assertIn(f"({key}.md)",sub)
                self.assertIn(condition.replace("|","\\|"),sub)
                self.assertIn(condition,(ROOT/self.nodes[v]["path"]).read_text())

    def test_counts_do_not_multiply_with_physical_links(self):
        totals = list(self.db.execute("""select scope,sum(total),sum(passed),sum(model_only),sum(needs_evidence),
            sum(blocked),sum(deferred),sum(planned),sum(conditional)
            from architecture_status group by scope order by scope"""))
        self.assertEqual(totals,[("baseline",200,49,1,135,8,7,0,0),("proposal",62,0,0,0,20,0,33,9)])
        rows = self.db.execute("""select count(*),count(distinct ip),count(distinct verification),
            count(distinct physical_id) from architecture_trace""").fetchone()
        self.assertEqual(rows,(425,262,262,36))
        self.assertEqual(self.db.execute("""select count(*) from architecture_trace where
            (scope='proposal' and stage not in ('external','not_run','unallocated','not_applicable'))
            or (historical_stage='separate') != (report_url is null)""").fetchone()[0],0)

    def test_csv_matches_each_end_to_end_path(self):
        with (ROOT/"wiki/architecture.csv").open(newline="") as fh:
            exported = list(csv.reader(fh))
        cursor = self.db.execute("select * from architecture_trace order by ard,subsystem,id,physical_id")
        self.assertEqual(exported[0],[col[0] for col in cursor.description])
        self.assertEqual(exported[1:], [["" if x is None else str(x) for x in row] for row in cursor])

    def test_context_preserves_the_difference_between_test_and_layout(self):
        ctx = collect(self.db,"SS-ECC",full=True)
        self.assertEqual(set(ctx["goals"]),{"ARD-03"})
        self.assertEqual(ctx["subsystems"]["SS-ECC"]["anchor"],"nand/N30")
        retry = next(r for r in ctx["requirements"] if r["id"]=="nand/N30")
        self.assertIn("HBF@19",{s["locator"] for s in retry["sources"]})
        self.assertEqual(retry["verification_status"],"blocked")
        self.assertIn("1 of 64",retry["review_note"])
        block = next(p for p in retry["physical_design"] if p["block"]=="hbf_rd_dir")
        self.assertEqual(block["historical_stage"],"accepted")
        self.assertTrue(block["review_note"])
        self.assertTrue(block["report_url"].endswith("/docs/layout_state.md#L55"))
        ucie = collect(self.db,"UCIE-CRC")["requirements"][0]
        self.assertEqual(ucie["verification_status"],"planned")
        self.assertIn(("not_run","clock tree"),{(p["stage"],p["historical_stage"]) for p in ucie["physical_design"]})
        self.assertIn("UCIE@3.7",{s["locator"] for s in ucie["sources"]})

    def test_reverse_source_lookup(self):
        for locator, subjects, req in [
                ("HBF@16",{"ARD-01","SS-IO","IP-hbf-rate"},"need/rate"),
                ("UCIE@3.7",{"ARD-09","SS-REPLAY","IP-UCIE-CRC"},"UCIE-CRC")]:
            ctx = collect(self.db,locator)
            self.assertTrue(subjects <= {r["subject"] for r in ctx["citation_matches"]})
            ids = [r["id"] for r in ctx["requirements"]]
            self.assertIn(req,ids)
            self.assertEqual(len(ids),len(set(ids)))
