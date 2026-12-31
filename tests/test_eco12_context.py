"""Keep one-plane FPGA results, directory layouts and the actual die lineage distinct."""
import sqlite3
import unittest

from tools.context import ROOT, collect


class ECO12Context(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((ROOT / "db/soc.sqlite").as_uri() + "?mode=ro", uri=True)
        self.addCleanup(self.db.close)

    def lookup(self, key, full=False):
        return {r["id"]: r for r in collect(self.db, key, full)["requirements"]}

    def test_parent_rerun_retains_both_build_hashes_and_the_source_checkpoint(self):
        item = self.lookup("need/channels", True)["need/channels"]
        runs = {r["build"]: r for r in item["parent_pnr"]}
        reruns = {r["build"]: r for r in item["parent_reruns"]}
        repairs = {r["build"]: r for r in item["parent_repairs"]}
        labels = {"baseline": "eco8-read", "data": "eco8-data", "drain": "eco11-drain", "syncdata": "eco11-data"}
        for tag, label in labels.items():
            for arm, stage in (("libaware", None), ("resize", "branched"), ("spread", "branched")):
                key = f"eco12-{arm}-{tag}"
                trial = reruns[key]
                previous = runs[trial["reference_run"]]
                self.assertEqual((trial["label"], trial["reference_label"]), (label, label))
                self.assertEqual((trial["same_rtl"], trial["same_netlist"], trial["in_candidate"]), (1, 1, 0))
                self.assertEqual(trial["reference_build_sha256"], previous["build_sha256"])
                self.assertNotEqual(trial["reference_build_sha256"], trial["build_sha256"])
                self.assertEqual(trial["netlist_sha256"], previous["netlist_sha256"])
                self.assertEqual(trial["restart_stage"], stage)
                self.assertEqual(trial["start_reason"], "physical restart" if stage else "physical experiment")
                if stage:
                    source = "eco11-" + ("trunk-" if tag == "baseline" else "combo-") + tag
                    self.assertEqual(trial["resumed_from"], source)
                    self.assertEqual(trial["checkpoint_archive"], runs[source]["archive"])
                    self.assertTrue(trial["checkpoint_odb"].endswith("/branched.odb"))
                    self.assertEqual(trial["checkpoint_sha256"], trial["restart_sha256"])
                    self.assertGreater(repairs[key]["changed_cells"], 0)
                    if arm == "spread":
                        self.assertEqual(previous["build"], "eco12-resize-" + tag)
                        self.assertEqual(repairs[key]["endpoints_sha256"], repairs[previous["build"]]["endpoints_sha256"])
                        spread, = [p for p in item["parent_spread"] if p["build"] == key]
                        self.assertGreater(spread["moved"], 0)
                        self.assertNotEqual(spread["before_sha256"], spread["after_sha256"])
                    else:
                        self.assertEqual(previous["build"], source)
                else:
                    self.assertIsNone(trial["checkpoint_sha256"])
                    self.assertEqual(repairs[key]["changed_cells"], 0)
                    libs = [m for m in item["parent_macro_timing"] if m["build"] == key]
                    self.assertEqual(len(libs), 6 if tag == "baseline" else 4)
                    self.assertTrue(all(m["setup_groups"] > 0 and m["clock_to_q_groups"] > 0 for m in libs))

    def test_host_probe_keeps_the_failed_image_and_its_own_scope(self):
        results = self.lookup("KV-018")
        self.assertEqual(set(results), {"nand/N30", "need/retry"})
        item = results["nand/N30"]
        probes = {f["job"]: f for f in item["fpga_implementation"]}
        earlier, failed, patched = (probes[f"KV-0{n}"] for n in (16, 17, 18))
        self.assertEqual([f["outcome"] for f in (earlier, failed, patched)], ["pass", "failed", "pass"])
        self.assertEqual((patched["build"], patched["label"]), ("kv260-host", "eco12-host-probe"))
        self.assertEqual((patched["setup_ns"], patched["hold_ns"]), (6.301, 0.023))
        self.assertEqual(patched["restored"], "k26-starter-kits.bit.bin operating")
        self.assertEqual(patched["proof_sha256"], earlier["proof_sha256"])
        self.assertEqual(len({f["input_sha256"] for f in (earlier, failed, patched)}), 3)
        self.assertEqual(len({f["plane_sha256"] for f in (earlier, failed, patched)}), 3)
        for field in ("build", "archive", "input_sha256", "log_sha256", "recovery_sha256", "manifest_sha256"):
            with self.subTest(field=field):
                self.assertEqual(self.lookup(patched[field]).keys(), results.keys())
        by_plane = self.lookup(patched["plane_sha256"], True)
        read = by_plane["need/read_status"]
        self.assertFalse(any(f["job"] == "KV-018" for f in read["fpga_implementation"]))
        self.assertFalse(any(a["id"] == "KV-018" for a in read["job_attempts"]))
        self.assertTrue(any(t["plane_sha256"] == patched["plane_sha256"] and t["simulation_only"]
                            for t in read["retry_isolation"]))

    def test_directory_scope_and_900_ps_target(self):
        results = self.lookup("eco12-dir-host", True)
        self.assertEqual(set(results), {"need/read_status", "need/retry", "nand/N30"})
        item = results["need/retry"]
        routes = {r["variant"]: r for r in item["directory_routes"] if r["build"].startswith("eco12-dir-")}
        self.assertEqual({v: r["mapped_cells"] for v, r in routes.items()},
                         {"host": 25926, "drive": 25926, "sync": 25617, "local": 24840})
        host = routes["host"]
        self.assertEqual((host["timing"], host["worst_setup_ps"]), ("open", -725.337))
        fpga, = [f for f in item["fpga_implementation"] if f["job"] == "KV-018"]
        self.assertEqual(host["plane_sha256"], fpga["plane_sha256"])
        self.assertNotEqual(host["version"], fpga["version"])
        for field in ("archive", "gds_sha256", "mapped_sha256", "evidence_sha256"):
            with self.subTest(field=field):
                self.assertEqual(self.lookup(host[field]).keys(), results.keys())
        for route in routes.values():
            self.assertEqual((route["integration"], route["signoff"]), ("standalone", "not assessed"))
            self.assertEqual(route["target_period_ps"], 900)
            corners = [c for c in item["directory_corners"] if c["build"] == route["build"]]
            self.assertEqual({(c["period_ps"], c["corner"]) for c in corners},
                             {(900, "SS"), (900, "FF"), (3000, "SS"), (3000, "FF")})
            target = [c for c in corners if c["period_ps"] == route["target_period_ps"]]
            for field in ("setup_ps", "hold_ps"):
                self.assertEqual(route["worst_" + field], min(c[field] for c in target))
            replay = [t for t in item["directory_replay"] if t["build"] == route["build"]]
            self.assertEqual({t["scenario"] for t in replay}, {"no invalidate", "page", "block", "other page"})
            self.assertEqual(sum(t["cases"] for t in replay), 128)
            self.assertEqual(self.lookup(replay[0]["netlist_sha256"]).keys(), results.keys())
            expected = 32 if route["variant"] == "sync" else 0
            self.assertEqual({t["scenario"]: t["failures"] for t in replay},
                             {"no invalidate": 0, "page": expected, "block": expected, "other page": 0})
            self.assertEqual(sum(t["unknowns"] for t in replay), 24 if route["variant"] == "local" else 0)

    def test_directory_restarts_retain_the_actual_checkpoint_source(self):
        results = self.lookup("eco12-dir-drive", True)
        item = results["need/read_status"]
        routes = {r["build"]: r for r in item["directory_routes"]}
        restarts = {r["build"]: r for r in item["directory_restarts"]}
        drive, local = restarts["eco12-dir-drive"], restarts["eco12-dir-local"]
        self.assertIsNone(local["predecessor"])
        self.assertEqual(local["archive"], local["source_archive"])
        self.assertEqual(drive["predecessor"], "eco12-dir-host")
        self.assertEqual(drive["source_archive"], routes[drive["predecessor"]]["archive"])
        self.assertNotEqual(drive["archive"], drive["source_archive"])
        for field in ("version", "mapped_sha256"):
            self.assertEqual(routes[drive["build"]][field], routes[drive["predecessor"]][field])
        for field in ("checkpoint_sha256", "recipe_sha256"):
            self.assertEqual(self.lookup(drive[field]).keys(), results.keys())

    def test_controller_replay_does_not_erase_directed_failures(self):
        results = self.lookup("gds-eco12-dir-regression", True)
        item = results["nand/N30"]
        batches = [r for r in item["directory_controller"] if r["archive"] == "gds-eco12-dir-regression"]
        self.assertEqual({t["build"] for t in batches}, {"eco12-dir-host", "eco12-dir-sync"})
        for build in ("eco12-dir-host", "eco12-dir-sync"):
            runs = [t for t in batches if t["build"] == build]
            self.assertEqual([t["batch"] for t in runs], list(range(8)))
            self.assertEqual(sum(t["passed"] for t in runs), 8)
            self.assertEqual(sum(t["completed_reads"] for t in runs), 32768)
            self.assertEqual(sum(t["cycles"] for t in runs), 169677)
        self.assertEqual(sum(t["failures"] for t in item["directory_replay"]
                             if t["build"] == "eco12-dir-sync"), 64)
        self.assertEqual(self.lookup(batches[0]["log_sha256"]).keys(), results.keys())

    def test_adapter_tap_experiment_is_a_separate_route_on_the_same_rtl(self):
        results = self.lookup("eco12-adapter-tap", True)
        item = results["UCIE-CRC"]
        tap, = [t for t in item["adapter_taps"] if t["build"] == "eco12-adapter-tap"]
        self.assertEqual(tap["baseline"], "eco11-adapter-syncadapter")
        runs = {x["build"]: x for x in item["parent_pnr"]}
        streams = {x["build"]: x for x in item["adapter_streams"]}
        build, prior = tap["build"], tap["baseline"]
        self.assertEqual(runs[build]["version"], runs[prior]["version"])
        self.assertNotEqual(streams[build]["sha256"], streams[prior]["sha256"])
        self.assertEqual(self.lookup(streams[build]["sha256"]).keys(), results.keys())
        self.assertEqual((streams[build]["in_base_die"], streams[build]["signoff"]), (0, 0))
        self.assertEqual((tap["taps"], tap["fillers"], tap["components"]), (6173, 623247, 702091))
        self.assertEqual((streams[prior]["latchup"], streams[build]["latchup"]), (256953, 0))
        self.assertEqual((streams[build]["router_drc"], streams[build]["violations"]), (0, 37594))
        rules = [x for x in item["adapter_rules"] if x["build"] == build]
        self.assertEqual(self.lookup("ACTIVE.LUP.1").keys(), results.keys())
        self.assertEqual([r["markers"] for r in rules if r["rule"] == "ACTIVE.LUP.1"], [0])
        self.assertEqual(sum(r["markers"] for r in rules), streams[build]["violations"])
        self.assertEqual(sum(r["wire_markers"] for r in rules), streams[build]["wire_markers"])
        corners = [x for x in item["adapter_extraction"] if x["build"] == build]
        self.assertEqual({x["corner"] for x in corners}, {"SS", "FF"})
        self.assertFalse(item["directory_routes"])

    def test_adapter_paths_use_the_selected_build_and_corner(self):
        experiment = "eco12-adapter-tree"
        results = self.lookup(experiment, True)
        item = results["UCIE-CRC"]
        trees = [t for t in item["adapter_trees"] if t["build"] == experiment]
        self.assertEqual(len(trees), 24)
        self.assertEqual(self.lookup(trees[0]["net"]).keys(), results.keys())
        paths = [p for p in item["adapter_paths"] if p["experiment"] == experiment]
        self.assertEqual({(p["build"], p["corner"]) for p in paths},
                         {(b, c) for b in (experiment, "eco12-adapter-tap") for c in ("SS", "FF")})
        self.assertEqual(self.lookup(paths[0]["report_sha256"]).keys(), results.keys())
        self.assertTrue(all(p["buffer_delay_ps"] >= 0 for p in paths))

    def test_die_carries_forward_only_the_previous_layouts(self):
        item = self.lookup("need/retry", True)["need/retry"]
        current, = [u for u in item["upper_revisions"] if u["revision"] == "ECO12"]
        self.assertEqual((current["predecessor"], current["drawn"], current["remaining"]), ("ECO11", 41061, 12947))
        self.assertEqual((current["fully_routed"], current["signoff"]), (0, 0))
        ancestry = {a["predecessor"]: a["predecessor_sha256"] for a in item["upper_ancestry"]
                    if a["revision"] == current["revision"]}
        self.assertEqual(set(ancestry), {"ECO11", "ECO10", "ECO8"})
        self.assertEqual(ancestry["ECO11"], current["base"])
        self.assertEqual(sum(p["added"] for p in item["upper_pairs"] if p["revision"] == "ECO12"), 6517)
        scopes = self.lookup(current["sha256"])
        self.assertEqual(scopes.keys(), self.lookup(current["archive"]).keys())
        self.assertNotIn("nand/N30", scopes)
        successor, = [u for u in item["upper_revisions"] if u["revision"] == "ECO13"]
        self.assertEqual((successor["predecessor"], successor["base"]), ("ECO12", current["sha256"]))
        self.assertEqual((successor["drawn"], successor["remaining"]), (43490, 10518))
        self.assertEqual(successor["endpoints"] - current["endpoints"], 3 * successor["added"])
        mixed, = [u for u in item["upper_revisions"] if u["revision"] == "ECO14"]
        self.assertEqual((mixed["predecessor"], mixed["base"]), ("ECO13", successor["sha256"]))
        self.assertEqual(mixed["drawn"], successor["drawn"] + mixed["added"])
        self.assertEqual(mixed["remaining"], successor["remaining"] - mixed["added"])
        self.assertEqual((mixed["fully_routed"], mixed["signoff"]), (0, 0))
