import json
from pathlib import Path
import sqlite3
import unittest

from tools import microarchitecture as ma
from tools.context import collect

ROOT = Path(__file__).resolve().parents[1]


class PlanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = sqlite3.connect((ROOT / "db/soc.sqlite").as_uri()+"?mode=ro", uri=True)
        cls.catalog = json.loads((ROOT / "planning/catalog.json").read_text())

    @classmethod
    def tearDownClass(cls):
        cls.db.close()

    def test_scope_and_graph(self):
        d = self.db
        self.assertEqual(dict(d.execute("select state,count(*) from micro_architecture group by 1")),
                         {"draft":52,"proposed":13})
        self.assertEqual(dict(d.execute("select role,count(*) from ma_trace group by 1")),
                         {"primary":200,"proposed":62,"shared":60})
        self.assertEqual(d.execute("select count(distinct requirement) from ma_trace").fetchone(), (262,))
        self.assertEqual(d.execute("select count(*) from edge where relation='planned_in'").fetchone(), (322,))
        self.assertEqual(d.execute("select count(*) from ma_trace where role='proposed' and "
                                   "(rtl_anchors or evidence_rows or implementation!='unassessed')").fetchone(), (0,))
        self.assertEqual(d.execute("select count(distinct requirement) from ma_rtl").fetchone(), (149,))
        self.assertEqual(d.execute("select count(distinct requirement) from ma_evidence").fetchone(), (97,))

    def test_links_and_both_browsers(self):
        self.assertEqual(ma.catalog(self.db), self.catalog)
        for name in ("index.html","sdd.html"):
            page = (ROOT / name).read_text()
            self.assertEqual(json.loads(page.split('id="ma-data">')[1].split('</script>')[0]), self.catalog)
        for mid,p in self.catalog["plans"].items():
            page = (ROOT / "wiki/microarchitecture" / (mid+".md")).read_text()
            self.assertIn(p["revision"][:12], page)
            for k in p["members"]:
                ip = self.catalog["ips"][k]
                for key in [ip["ip"],ip["verification"],*(r["physical_id"] for r in ip["physical"])]:
                    self.assertIn("../trace/"+key+".md", page)
                    self.assertIn("../microarchitecture/"+mid+".md", (ROOT/"wiki/trace"/(key+".md")).read_text())
                for row in ip["rtl"]+ip["tests"]:
                    self.assertIn(row["url"], page)

    def test_shared_evidence_does_not_cross_ip_boundaries(self):
        d = self.db
        self.assertEqual(d.execute("""select implementation,rtl_anchors,verification_status,passed,
            conditions,evidence_rows,revalidation from ma_trace where requirement='need/ecc'""").fetchone(),
                         ("full",2,"blocked",6,8,11,"required"))
        self.assertEqual(d.execute("""select count(*) from ma_evidence
            where plan='MA-READ-ECC' and requirement='need/ecc'""").fetchone(), (11,))
        self.assertIn(("PNR-hbf_ecc_dec","accepted"), list(d.execute(
            "select physical_id,stage from ma_physical where plan='MA-READ-ECC' and requirement='need/ecc'")))
        self.assertFalse(list(d.execute("select * from ma_evidence where requirement='sys/S31'")))
        self.assertFalse(list(d.execute("select * from ma_rtl where requirement='npu/R8'")))

    def test_board_evidence_is_separate(self):
        ips = self.catalog["ips"]
        self.assertEqual(sum(any(f["board_log"] for f in v["fpga"]) for v in ips.values()), 12)
        for r in ips.values():
            for f in r["fpga"]:
                self.assertTrue((ROOT / f["timing_report"]).is_file())
                if f["board_log"]:
                    self.assertTrue((ROOT / f["board_log"]).is_file())

    def test_reverse_lookup(self):
        for key in ("MA-DMA","IP-sys-S31","V-sys-S31","gds:rtl/soc/chan_dma.sv"):
            r = next(r for r in collect(self.db,key,True)["requirements"] if r["id"]=="sys/S31")
            self.assertEqual({m["id"] for m in r["microarchitecture"]}, {"MA-DMA","MA-FAULT","MA-HOST"})
            self.assertEqual({t["rtl_anchors"] for t in r["engineering_trace"]}, {1})
        self.assertIn("need/ecc", {r["id"] for r in collect(self.db,"PNR-hbf_ecc_dec")["requirements"]})

    def test_reject_missing_links_and_duplicate_primary(self):
        d = sqlite3.connect(":memory:")
        self.addCleanup(d.close)
        self.db.backup(d)
        with self.assertRaises(sqlite3.IntegrityError):
            d.execute("update ma_allocation set role='primary' where requirement='sys/S31' and plan='MA-HOST'")
        d.execute("delete from edge where parent='IP-sys-S31' and child='MA-DMA'")
        with self.assertRaises(ValueError):
            ma.check(d)
