"""Check the follow-up against captured results and the original decisions."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import unittest

from tools.context import collect

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT/"runs"/json.loads((ROOT/"data/retests.json").read_text())["run"]


def summary(group, file):
    values = json.loads((RUN/"sim"/group/file).read_text())
    result, = values.values()
    return result


class Retests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = sqlite3.connect((ROOT/"db/soc.sqlite").as_uri()+"?mode=ro",uri=True)
        cls.db.row_factory = sqlite3.Row

    @classmethod
    def tearDownClass(cls):
        cls.db.close()

    def test_trace_preserves_pinned_decision(self):
        rows = self.db.execute("select * from blocker_review").fetchall()
        self.assertEqual(Counter(r["scope"] for r in rows),{"baseline":8,"proposal":20})
        self.assertEqual(Counter(r["retest_status"] for r in rows),
                         {"Scenario passed":5, "Partial":4, "Awaiting evidence":19})
        for r in rows:
            self.assertEqual(r["verification_status"],"blocked")
            self.assertTrue(r["next_action"])
            if r["report"]:
                path,anchor = r["report"].split("#")
                self.assertIn("\n## "+anchor.title()+"\n",(ROOT/path).read_text())
                self.assertIn(r["measurement"],(ROOT/"wiki/trace"/(r["verification"]+".md")).read_text())
        for key in ("RDCFG","hbf_rd_plane","plane_16_ff","SS-ECC","nand/N30"):
            item = next(i for i in collect(self.db,key)["requirements"] if i["id"]=="nand/N30")
            self.assertEqual(item["verification_status"],"blocked")
            self.assertEqual(item["followup"][0]["retest_status"],"Scenario passed")
            self.assertEqual({(t["block"],t["result"]) for t in item["physical_trials"]},
                             {("hbf_rd_plane","Timing met"),("hbf_rd_dir","Setup open")})
        self.assertEqual(self.db.execute("select count(*) from architecture_trace").fetchone()[0],425)

    def test_timing_reports(self):
        rows = self.db.execute("select * from physical_trial").fetchall()
        self.assertEqual(len(rows),46)
        self.assertEqual(sum(r["selected"] for r in rows),4)
        for r in rows:
            with self.subTest(name=r["name"]):
                path = ROOT/r["report"]
                sta,route = path.read_text(),(ROOT/r["routing_report"]).read_text()
                self.assertIn("ROUTED 1",sta)
                self.assertIn("ROUTED 1",route)
                self.assertEqual(int(re.findall(r"Number of violations = (\d+)",route)[-1]),r["drc"])
                self.assertEqual((path.parent/"electrical.rpt").read_text().count("(VIOLATED)"),r["electrical"])
                self.assertEqual(float(re.findall(r"^Design area ([\d.]+) um",sta,re.M)[-1]),r["area_um2"])
                self.assertEqual(float(re.findall(r"^tns max ([-\d.]+)",sta,re.M)[-1]),r["setup_tns_ps"])
                for mode,col,file in (("max","setup_ps","setup.rpt"),("min","hold_ps","hold.rpt")):
                    # A repair may report intermediate slacks before routing and SPEF readback.
                    slack = float(re.findall(r"^worst slack "+mode+r" ([-.\d]+)",sta,re.M)[-1])
                    self.assertEqual(slack,r[col])
                    self.assertIn(f"{slack:.3f}   slack",(path.parent/file).read_text())
                self.assertEqual(r["period_ps"],900)
                clean = min(r["setup_ps"],r["hold_ps"])>=0 and r["drc"]==r["electrical"]==0
                self.assertEqual(r["result"]=="Timing met",clean)
        for c in ("ss","ff"):
            log=(RUN/"local-replay"/c/"route.log").read_text()
            self.assertIn("ROUTED 1",log)
            self.assertTrue(all(float(re.search(r"^worst slack "+m+r" ([-.\d]+)",log,re.M)[1])>0
                                for m in ("max","min")))

    def test_sdd_links_to_the_same_followups(self):
        def payload(name):
            return json.loads((ROOT/name).read_text().split('id="payload">',1)[1].split("</script>",1)[0])
        panels = {r["id"]:r["html"] for r in payload("index.html")["sdd"]}
        _,cards = payload("sdd.html")
        targets = {r["id"]:r["followup"] for r in cards if r["followup"]}
        expected = {r["id"]:[[r["retest_status"],r["measurement"],r["next_action"],r["report"]]]
                    for r in self.db.execute("select * from blocker_review")}
        self.assertEqual(targets,expected)
        for key in expected:
            self.assertIn(f'data-mode="retest" data-id="{key}"',panels[key])

    def test_host_comparison_and_board(self):
        old,now,extra,channel = [summary(group,"hbf_top_tests.json") for group in
                                ("red_same","final","sweep","channel")]
        self.assertEqual(len(old["failed"]),2)
        self.assertNotEqual(old["rtl"],now["rtl"])
        for result,count in ((now,9),(extra,6),(channel,9)):
            self.assertEqual(result["rtl"],now["rtl"])
            self.assertEqual((result["passed"],result["failed"]),(count,[]))
        self.assertIn("(4, 2): 1",(RUN/"sim/red_same.log").read_text())
        for name,count in (("move_final",1),("host_sweep",3)):
            self.assertEqual((RUN/"sim"/(name+".log")).read_text().count(
                "64 changed beats checked, 0 stale, 0 lost"),count)
        board = (RUN/"fpga/board.log").read_text()
        for token in ("PASS host retry after 4 invalidations","RESTORED k26-starter-kits.bit.bin operating",
                      "BOOT_UNCHANGED"):
            self.assertIn(token,board)
        self.assertIn("PASS 4 host invalidations",(RUN/"fpga/verify.log").read_text())
        self.assertRegex((RUN/"fpga/timing.rpt").read_text(),r"5\.469\s+0\.000\s+0\s+5711\s+0\.020")
        self.assertIn("Violations found: 0",(RUN/"fpga/drc.rpt").read_text())

    def test_start_counts_and_pending_reads(self):
        for kind in ("npu","stack"):
            counts=summary(kind,"hbf_die_starts.json")
            results=summary(kind,"hbf_die_tests.json")["tests"]["test_link_start"]
            seeds=counts["seeds"]
            self.assertEqual(results,{f"seed {i}":"passed" for i in range(1,17)})
            self.assertEqual(set(seeds),{str(i) for i in range(1,17)})
            self.assertEqual(counts["all"]["starts"],1024)
            self.assertTrue(all(sum(seed["starts"].values())==64 for seed in seeds.values()))
            for side in ("base die","NPU"):
                for key in ("first flit came before Active","after it"):
                    total=sum(seed[side][key] for seed in seeds.values())
                    self.assertGreater(total,0)
                    self.assertEqual(total,counts["all"][side+": "+key])
            log = (RUN/"sim"/("early_"+kind+".log")).read_text()
            matches = re.findall(r"PENDING_READ ch=(\d) delay_ns=(\d+) early=0 accepted=1 returned=1 lost=0 refused=0",log)
            self.assertCountEqual(matches,[(c,d) for c in ("0","1") for d in ("100","500","1500","3000")])
        for group,n in (("whole",1),("func",7)):
            results=summary(group,"hbf_die_tests.json")["tests"]
            self.assertEqual(len(results),n)
            self.assertTrue(all(r=={"seed 1":"passed"} for r in results.values()))

    def test_manifest_and_links(self):
        for line in (RUN/"SHA256SUMS").read_text().splitlines():
            digest,name=line.split("  ",1)
            self.assertEqual(hashlib.sha256((RUN/name).read_bytes()).hexdigest(),digest,name)
        for page in (ROOT/"wiki/retests.md", RUN/"README.md"):
            for url in re.findall(r"\]\(([^)]+)\)",page.read_text()):
                if not url.startswith("https://"):
                    self.assertTrue((page.parent/url.split("#")[0]).exists(),url)
