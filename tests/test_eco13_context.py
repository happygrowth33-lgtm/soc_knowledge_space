"""The KV260 directory build covers the shared RTL and its diagnostic signatures."""
import sqlite3
import unittest

from tools.context import ROOT, collect


class ECO13Context(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((ROOT / "db/soc.sqlite").as_uri() + "?mode=ro", uri=True)
        self.addCleanup(self.db.close)

    def lookup(self, key, full=False):
        return {r["id"]: r for r in collect(self.db, key, full)["requirements"]}

    def test_controls_keep_explicit_pairs_within_their_requirement_scope(self):
        results = self.lookup("eco13-dir-sense")
        retry = results["need/retry"]
        builds = {b["build"]: b for b in retry["builds"]}
        controls = {c["build"]: c for c in retry["build_controls"]}
        for key, prior, same in (("eco13-dir-sense", "eco12-dir-host", 0),
                                 ("eco12-dir-drive", "eco12-dir-host", 1),
                                 ("kv260-host", "kv260-sync", 0)):
            row = controls[key]
            self.assertEqual((row["control"], row["same_rtl"]), (prior, same))
            self.assertEqual(row["build_sha256"], builds[key]["build_sha256"])
            self.assertEqual(row["control_build_sha256"], builds[prior]["build_sha256"])
        self.assertTrue(all(c["control"] in builds for c in controls.values()))
        self.assertFalse(any(c["build"].startswith("kv260-") for c in results["need/read_status"]["build_controls"]))
        self.assertFalse(any(c["build"].startswith("eco12-spread-") for c in controls.values()))

    def test_probe_artifacts_follow_the_fpga_requirement_scope(self):
        results = self.lookup("KV-019")
        self.assertEqual(set(results), {"nand/N30", "need/retry"})
        probe, = [p for p in results["need/retry"]["directory_probes"] if p["job"] == "KV-019"]
        self.assertEqual((probe["fpga_build"], probe["archive"]), ("kv260-sense", "gds-eco13-fpga"))
        self.assertEqual((probe["planes"], probe["seeds"], probe["check_steps"]), (32, 512, 32768))
        self.assertEqual((probe["directed_cases"], probe["contended_cases"]), (128, 384))
        self.assertEqual(probe["simulated_senses"], 2944)
        self.assertNotEqual(probe["events_sha256"], probe["board_log_sha256"])
        self.assertEqual(probe["restored"], "k26-starter-kits.bit.bin operating")
        self.assertEqual(probe["board_outcome"], "pass")
        for field in ("fpga_build", "archive", "image_sha256", "signatures_sha256", "board_log_sha256",
                      "xsim", "xsim_sha256", "events", "events_sha256", "summary", "summary_sha256",
                      "monitor_sha256", "simulated_grants_sha256", "records_sha256", "fault_log_sha256"):
            with self.subTest(field=field):
                self.assertEqual(self.lookup(probe[field]).keys(), results.keys())

    def test_shared_sources_do_not_promote_the_asic_route_or_other_requirements(self):
        results = self.lookup("eco13-dir-sense", True)
        self.assertEqual(set(results), {"need/read_status", "need/retry", "nand/N30"})
        item = results["nand/N30"]
        probe, = [p for p in item["directory_probes"] if p["job"] == "KV-019"]
        board, = [f for f in item["fpga_implementation"] if f["job"] == probe["job"]]
        directory, = [d for d in item["directory_routes"] if d["build"] == probe["directory_build"]]
        self.assertEqual((board["label"], board["version"]), ("eco13-sense-probe", probe["fpga_version"]))
        self.assertEqual((board["setup_ns"], board["hold_ns"], board["drc"], board["routing_errors"]),
                         (3.570, 0.019, 0, 0))
        self.assertEqual((directory["build"], directory["version"]), ("eco13-dir-sense", probe["directory_version"]))
        self.assertNotEqual(board["version"], directory["version"])
        self.assertEqual((directory["integration"], directory["timing"], directory["signoff"]),
                         ("standalone", "open", "not assessed"))
        shared = [r for r in item["directory_probe_files"] if r["job"] == probe["job"]]
        self.assertEqual(len(shared), probe["shared_rtl_files"])
        self.assertEqual({r["path"] for r in shared},
                         {"rtl/hbf/hbf_" + name + ".sv" for name in ("pkg", "fifo", "rr", "rd_plane", "rd_dir")})
        self.assertTrue(all(r["fpga_build"] == board["build"] and r["directory_build"] == directory["build"]
                            for r in shared))
        read = results["need/read_status"]
        self.assertFalse(any(p["job"] == probe["job"] for p in read["directory_probes"]))
        self.assertFalse(any(p["job"] == probe["job"] for p in read["directory_probe_files"]))
        self.assertFalse(any(p["job"] == probe["job"] for p in read["fpga_implementation"]))
        self.assertFalse(any(p["id"] == probe["job"] for p in read["job_attempts"]))

    def test_initial_dsp_image_has_implementation_results_without_a_board_attempt(self):
        results = self.lookup("gds-eco13-fpga-dsp", True)
        item = results["need/retry"]
        initial, = [b for b in item["fpga_trials"] if b["build"] == "kv260-sense-dsp"]
        final, = [p for p in item["directory_probes"] if p["job"] == "KV-019"]
        self.assertEqual((initial["setup_ns"], initial["hold_ns"], initial["drc"]), (2.427, 0.015, 3))
        self.assertEqual(initial["version"], final["fpga_version"])
        self.assertEqual(initial["board_attempts"], 0)
        for field in ("image_sha256", "summary", "summary_sha256"):
            self.assertEqual(self.lookup(initial[field]).keys(), results.keys())
        self.assertNotEqual(initial["build_sha256"], final["fpga_build_sha256"])
        self.assertNotEqual(initial["image_sha256"], final["image_sha256"])
        self.assertFalse(any(a["build"] == initial["build"] for a in item["job_attempts"]))
        self.assertFalse(any(p["fpga_build"] == initial["build"] for p in item["directory_probes"]))
