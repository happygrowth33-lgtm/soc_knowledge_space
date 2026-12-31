"""Look up specific RTL, simulation and layout evidence without widening its scope."""
import sqlite3
import unittest

from tools.context import ROOT, collect


class ECO11Context(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((ROOT / "db/soc.sqlite").as_uri() + "?mode=ro", uri=True)
        self.addCleanup(self.db.close)

    def lookup(self, key, full=False):
        return {r["id"]: r for r in collect(self.db, key, full)["requirements"]}

    def test_mapping_links_only_its_physical_runs(self):
        mapping = "eco11-map-drain-data"
        results = self.lookup(mapping, True)
        item = results["need/write_order"]
        model, = [m for m in item["parent_synthesis"] if m["build"] == mapping]
        self.assertEqual((model["label"], model["logic"]), ("eco11-drain", 84033))
        for key in (model["netlist_sha256"], model["label"], model["prefix"]):
            self.assertEqual(self.lookup(key).keys(), results.keys())
        runs = [p for p in item["parent_pnr"] if p["mapped_by"] == mapping and p["build"].startswith("eco11-")]
        self.assertEqual(len(runs), 4)
        self.assertTrue(all(r["netlist_sha256"] == model["netlist_sha256"] and
                            r["version"] == model["version"] and not r["in_candidate"] for r in runs))
        self.assertFalse(results["NAND-BW-02"]["eco11_regressions"])

    def test_board_probe_and_read_regression_have_different_scope(self):
        results = self.lookup("eco11-sdd-read", True)
        self.assertEqual(set(results), {"nand/N30", "need/read_status", "need/retry"})
        self.assertEqual(set(self.lookup("KV-017")), {"nand/N30", "need/retry"})
        item = results["nand/N30"]
        self.assertEqual([(t["variant"], t["passed"], t["failed"]) for t in item["eco11_regressions"]],
                         [("local", 30, 0), ("sdd", 29, 1)])
        failure, = item["eco11_failures"]
        self.assertEqual((failure["attempt"], failure["test"]), ("eco11-sdd-read", "anything"))
        self.assertFalse(item["eco11_stress"])
        self.assertEqual([a["outcome"] for a in item["job_attempts"] if a["id"] == "KV-017"], ["failed"])

    def test_stress_is_separate_from_the_original_runs(self):
        results = self.lookup("eco11-drain6-write", True)
        self.assertEqual(set(results), {"nand/N04", "need/pending", "need/write_answer", "need/write_order"})
        self.assertEqual(self.lookup("gds-eco11-stress").keys(), results.keys())
        item = results["need/write_order"]
        runs = item["eco11_regressions"]
        local, = [r for r in runs if r["attempt"] == "eco11-local-write"]
        self.assertEqual((local["overhead_cycles"], local["bound_cycles"]), (228, 200))
        self.assertEqual(self.lookup(local["trace"]).keys(), results.keys())
        drain = [r for r in runs if r["variant"] == "drain"] + item["eco11_stress"]
        self.assertEqual([r["seed"] for r in drain], list(range(1, 7)))
        self.assertTrue(all(r["passed"] == 46 and r["overhead_cycles"] <= r["bound_cycles"] for r in drain))
        self.assertFalse(item["adapter_streams"])

    def test_standalone_stream_keeps_extracted_corners_and_deck_failures(self):
        results = self.lookup("gds-eco11-adapter", True)
        item = results["UCIE-CRC"]
        stream, = [s for s in item["adapter_streams"] if s["build"] == "eco11-adapter-syncadapter"]
        for field in ("member", "sha256", "gds_sha256", "def_sha256", "routed_v_sha256"):
            self.assertEqual(self.lookup(stream[field]).keys(), results.keys())
        self.assertEqual((stream["router_drc"], stream["violations"]), (0, 301081))
        self.assertEqual((stream["in_base_die"], stream["signoff"]), (0, 0))
        extracted = [e for e in item["adapter_extraction"] if e["build"] == stream["build"]]
        self.assertEqual({x["corner"]: x["setup_ps"] for x in extracted}, {"SS": -1769.841, "FF": -377.278})
        self.assertTrue(all(x["build"] == stream["build"] and "STA-2402" in x["power_warning"]
                            for x in extracted))
        self.assertFalse(item["eco11_regressions"])
