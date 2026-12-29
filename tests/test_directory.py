"""Cross-check the directory experiment against the captured measurements."""
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import unittest

from tools.context import collect
from tools.v8 import directory_outcome

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "runs/2026-12-30-directory"


def read(path):
    return (RUN / path).read_text()


def responses(path):
    pairs = re.findall(r"^DIR_CASE seed=([a-f0-9]{4}) status=([a-f0-9]{8})$", read(path), re.M)
    return [(int(seed, 16), int(word, 16)) for seed, word in pairs]


class Directory(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = sqlite3.connect((ROOT / "db/soc.sqlite").as_uri() + "?mode=ro", uri=True)
        cls.db.row_factory = sqlite3.Row

    @classmethod
    def tearDownClass(cls):
        cls.db.close()

    def test_directory_replay(self):
        vectors = responses("sim/xsim.log")
        self.assertEqual([s for s, _ in vectors], [(0x15a3 + i * 0x9e37) & 0xffff for i in range(64)])
        self.assertTrue(all(word >> 15 == 0x10040 for _, word in vectors))
        self.assertEqual(sum(word & 0x7fff for _, word in vectors), 12482)
        for path in ("sim/verilator.log", "fpga/board.log", "sim/onehot_gate.log",
                     "sim/eco_gate.log", "sim/focus_gate.log"):
            self.assertEqual(responses(path), vectors, path)
        for name in ("xsim", "verilator"):
            self.assertIn("DIR_PASS seeds=64 completions=4096 cycles=12418 queued=1984 bypass=2112 stalls=3966",
                          read(f"sim/{name}.log"))
        for name in ("onehot", "eco", "focus"):
            self.assertIn("GATE_PASS seeds=64 completions=4096 cycles=12482", read(f"sim/{name}_gate.log"))
        self.assertIn("XF diverged", read("sim/negative.log"))
        self.assertNotIn("DIR_PASS", read("sim/negative.log"))

    def test_fpga_implementation_and_restore(self):
        for token in ("BOARD_PASS seeds=64 completions=4096 cycles=12482",
                      "RESTORE_CHECK k26-starter-kits.bit.bin operating", "BOOT_UNCHANGED", "PACKAGE_REMOVED"):
            self.assertIn(token, read("fpga/board.log"))
        self.assertRegex(read("fpga/timing.rpt"), r"4\.100\s+0\.000\s+0\s+9350\s+0\.021\s+0\.000\s+0\s+9350")
        self.assertIn("Violations found: 0", read("fpga/drc.rpt"))
        for label, count in (("routable nets", 9493), ("fully routed nets", 9493), ("nets with routing errors", 0)):
            self.assertRegex(read("fpga/route.rpt"), rf"{label}\.+\s*:\s*{count}\s*:")

    def test_full_regressions(self):
        before, after = read("sim/reset.log").split("After")
        self.assertIn("Assertion failed in a_ck_row", before)
        self.assertIn("TESTS=1 PASS=1 FAIL=0", after)
        log = read("sim/read.log")
        self.assertEqual(re.findall(r"Seeding Python random module with (\d+)", log), list("1234"))
        self.assertEqual(log.count("TESTS=30 PASS=30 FAIL=0 SKIP=0"), 4)
        results = json.loads(read("sim/hbf_read_tests.json"))
        sweep = results["SEED=1-4 python tb/hbf/run.py read PL_LG=7"]
        self.assertEqual((sweep["passed"], sweep["failed"]), (120, []))
        self.assertIn("bch_dec.sv", sweep["decoder"])
        top = json.loads(read("sim/hbf_top_tests.json"))
        self.assertEqual(len(top), 2)
        for suite in top.values():
            self.assertEqual((suite["passed"], suite["failed"]), (9, []))
        self.assertIn("64 changed beats checked, 0 stale, 0 lost", read("sim/move.log"))
        cold = [r for r in json.loads(read("sim/hbf_read_latency.json"))
                if r["read"] == "4 KiB burst" and r["case"] == "from the array"]
        self.assertEqual(len(cold), 2)
        for row in cold:
            self.assertEqual((row["planes"], row["tr_ns"], row["last_beat_ns"]), (128, 2000, [149, 149]))
            self.assertLess(max(row["last_beat_ns"]), 150)

    def test_trace_and_timing(self):
        runs = self.db.execute("select * from experiment where id like 'DIR-%'").fetchall()
        self.assertEqual(len(runs), 11)
        for run in runs:
            self.assertTrue((ROOT / run["log"]).is_file())
            self.assertEqual((ROOT / run["report"]).resolve(), RUN / "README.md")
            self.assertEqual(run["passed"], run["total"])
        links = self.db.execute("select count(*),count(distinct requirement) from requirement_run where id like 'DIR-%'").fetchone()
        self.assertEqual(tuple(links), (42, 13))
        linked = collect(self.db, "DIR-KV260")["requirements"]
        self.assertEqual({r["id"] for r in linked}, {"nand/N29", "need/retry", "NAND-BW-02"})
        for req in linked:
            check, = [e for e in req["experiments"] if e["id"] == "DIR-KV260"]
            self.assertEqual(check["passed"], 4096)
            self.assertEqual((ROOT / check["log"]).resolve(), RUN / "fpga/board.log")
            self.assertIn("fpga/board.log", (ROOT / "wiki/trace" / (req["verification"] + ".md")).read_text())
            rows = self.db.execute("""select * from linked_trial where requirement=?
                                and name in ('focus_ss','focus_ff')""", (req["id"],)).fetchall()
            self.assertEqual({(t["name"], t["setup_ps"], t["hold_ps"], t["electrical"]) for t in rows},
                             {("focus_ss", -712.413, 32.840, 18), ("focus_ff", -189.682, 8.127, 14)})
            self.assertTrue(all(t["result"] == "Setup open" and t["drc"] == 0 for t in rows))
            trace, = self.db.execute("""select * from architecture_trace
                where id=? and block='hbf_rd_dir'""", (req["id"],)).fetchall()
            self.assertIn("DIR-KV260", trace["experiment_ids"])
            for t in req["physical_trials"]:
                if t["block"] == "hbf_rd_dir":
                    self.assertIn(t["name"], trace["latest_layout"])
        self.assertEqual(self.db.execute("select count(*) from architecture_trace").fetchone()[0], 425)

    def test_evidence(self):
        hashes = {}
        for line in read("SHA256SUMS").splitlines():
            digest, path = line.split("  ", 1)
            hashes[path] = digest
            self.assertEqual(hashlib.sha256((RUN / path).read_bytes()).hexdigest(), digest, path)
        self.assertEqual(set(hashes), {str(p.relative_to(RUN)) for p in RUN.rglob("*")
                                      if p.is_file() and p.name not in {".gitattributes", "SHA256SUMS"}})
        for link in re.findall(r"\]\(([^)]+)\)", read("README.md")):
            if not link.startswith("https://"):
                self.assertTrue((RUN / link.split("#")[0]).exists(), link)

    def test_v8_reads_each_measurement_only_for_its_declared_requirements(self):
        links = {(r["requirement"], r["log"], r["id"])
                 for r in self.db.execute("select * from requirement_run where id like 'DIR-%'")}
        rows = self.db.execute("select * from v8_result where run=?", (RUN.name,)).fetchall()
        self.assertEqual(len(rows), len(links))
        self.assertEqual({(r["id"], r["path"], r["test"].split(" · ")[0]) for r in rows}, links)
        for r in rows:
            self.assertEqual(r["outcome"], "pass")
            self.assertIn(r["validity"], ("variant", "scenario"))
            self.assertEqual(r["sha256"], hashlib.sha256((ROOT / r["path"]).read_bytes()).hexdigest())
        self.assertFalse(self.db.execute(
            "select 1 from v8_unmapped where path='data/experiments.json'").fetchone())

    def test_v8_rejects_an_inconsistent_hardware_observation(self):
        seed_words = re.findall(r"^DIR_CASE seed=(\w+) status=(\w+)", read("sim/xsim.log"), re.M)
        ref = (("64", "4096", "12418"), seed_words)
        probe = {"log":"fpga/board.log", "passed":4096, "total":4096}
        log = read("fpga/board.log")
        self.assertEqual(directory_outcome(probe, log, ref, True), "pass")
        self.assertEqual(directory_outcome(probe, log, ref, False), "unknown")
        wrong = log.replace(seed_words[0][1], "80200000", 1)
        self.assertEqual(directory_outcome(probe, wrong, ref, True), "unknown")
        self.assertEqual(directory_outcome(dict(probe, passed=4095), log, ref, True), "fail")
