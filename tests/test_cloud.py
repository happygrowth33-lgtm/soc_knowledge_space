"""Check published FPGA coverage and P&R claims against physical and simulation logs."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import unittest

from tools.context import collect

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / 'runs/2026-12-30-cloud'
LATEST = {'nand/N29', 'need/retry', 'need/read_status', 'NAND-BW-02'}
RECEIVER = {'UCIE-CRC', 'UCIE-HDR', 'UCIE-CANCEL', 'ucie/1014', 'ucie/999_2'}
EARLIER = RECEIVER | {'nand/N30', 'NAND-ECC-03', 'need/ucie'}


def cases(path):
    return re.findall(r'^DIR_CASE seed=([0-9a-f]{4}) status=([0-9a-f]{8})$', path.read_text(), re.M)


class Cloud(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = sqlite3.connect((ROOT / 'db/soc.sqlite').as_uri() + '?mode=ro', uri=True)
        cls.db.row_factory = sqlite3.Row

    @classmethod
    def tearDownClass(cls):
        cls.db.close()

    def test_published_inputs_and_logs(self):
        hashes = (RUN / 'SHA256SUMS').read_text().splitlines()
        for line in hashes:
            digest, name = line.split('  ', 1)
            self.assertEqual(hashlib.sha256((RUN / name).read_bytes()).hexdigest(), digest, name)
        paths = {str(f.relative_to(RUN)) for f in RUN.rglob('*')
                 if f.is_file() and f.name not in {'.gitattributes', 'SHA256SUMS'}}
        self.assertEqual({line.split('  ', 1)[1] for line in hashes}, paths)
        for name in ['README.md', 'wiki/FPGA.md', 'wiki/cloud.md', 'runs/2026-12-30-cloud/README.md']:
            doc = ROOT / name
            for target in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
                if not target.startswith(('http', '#', 'mailto:')):
                    self.assertTrue((doc.parent / target.split('#')[0]).exists(), (doc, target))

    def test_hardware_evidence(self):
        rows = list(self.db.execute('SELECT * FROM fpga_status'))
        self.assertEqual(len({r['id'] for r in rows}), 262)
        self.assertEqual(Counter(r['fpga_status'] for r in rows),
                         {'Latest board run': 4, 'Earlier board run': 8, 'No board record': 250})
        self.assertEqual({r['id'] for r in rows if r['board_runs']}, LATEST | EARLIER)
        probes = list(self.db.execute('SELECT * FROM fpga_evidence WHERE board_log IS NOT NULL'))
        self.assertEqual(len(probes), 60)
        for row in self.db.execute("SELECT * FROM fpga_run ORDER BY run_order DESC"):
            clock, = [s for s in (ROOT/row['timing_report']).read_text().splitlines()
                      if s.startswith('clk_pl_0 ') and '{' in s]
            self.assertEqual(float(clock.split()[-1]),row['clock_mhz'])
        self.assertEqual({r['requirement'] for r in probes if r['latest']}, LATEST)
        self.assertEqual({r['requirement'] for r in probes if r['latest'] and r['coverage']=='Scenario'},
                         {'need/retry','nand/N29'})
        directory = {r['requirement'] for r in probes if r['probe']=='K26-TAGQ' and r['coverage']=='Scenario'}
        self.assertEqual(directory, {'nand/N29', 'need/retry'})
        latest = collect(self.db, 'K26-EVTBND', full=True)['requirements']
        self.assertEqual({r['id'] for r in latest},RECEIVER)
        self.assertTrue(all(r['fpga']['evidence'][0]['probe']=='K26-EVTBND' for r in latest))
        for r in probes:
            log = ROOT / r['board_log']
            self.assertIn('PASS', log.read_text())
            self.assertIn(r['bitstream_sha256'] + '  kv260-hbf-probe.bit.bin',
                          log.with_name('MANIFEST').read_text())
            self.assertTrue((ROOT / r['timing_report']).is_file())
            self.assertTrue((ROOT / r['route_report']).is_file())
            self.assertTrue(r['tested'] and r['remaining'])
        context = collect(self.db, 'K26-STRESS', full=True)['requirements']
        self.assertEqual(len(context), 4)
        for r in context:
            self.assertEqual(r['fpga']['evidence'][0]['probe'], 'K26-SLICE0')
            self.assertEqual([e['probe'] for e in r['fpga']['evidence'][:5]], ['K26-SLICE0','K26-SLICEQ','K26-PICK0','K26-CAPQ','K26-TAGQ'])
            self.assertTrue({'K26-TILE','K26-DIRECT','K26-TILEQ','K26-DUOQ'} <= {e['probe'] for e in r['fpga']['evidence']})
            self.assertIn('K26-RESET', {e['probe'] for e in r['fpga']['evidence']})
            self.assertIn('K26-STRESS', {e['probe'] for e in r['fpga']['evidence']})
        self.assertEqual(self.db.execute('SELECT count(*) FROM architecture_trace').fetchone()[0], 425)

    def test_physical_vectors(self):
        board = RUN / 'fpga/board.log'
        expected = cases(board)
        self.assertEqual([int(k,16) for k,v in expected],
                         [(0x15a3+i*0x9e37) & 0xffff for i in range(512)])
        self.assertTrue(all(int(v,16) >> 15 == 0x10040 for k,v in expected))
        self.assertEqual(sum(int(v,16) & 0x7fff for k,v in expected), 169677)
        for marker in ['BOARD_PASS seeds=512 completions=32768 cycles=169677',
                       'RESTORED k26-starter-kits.bit.bin operating', 'BOOT_UNCHANGED', 'PACKAGE_REMOVED']:
            self.assertIn(marker, board.read_text())
        for sim in ['verilator', 'xsim', 'xsim_fill', 'xsim_predecode']:
            self.assertEqual(cases(RUN / f'sim/{sim}.log'), expected, sim)
        for variant in ['predecode', 'fill', 'both']:
            totals = Counter()
            for i in range(8):
                path = RUN / f'sim/{variant}/x{i}.log'
                self.assertEqual(cases(path), expected[i*64:(i+1)*64])
                for field, value in re.findall(r'([a-z_]+)=(\d+)', path.read_text()):
                    totals[field] += int(value)
            for field in ['invalidations', 'cancelled', 'retries', 'completions']:
                self.assertEqual(totals[field], 32768, (variant,field))
            self.assertEqual((totals['fills'],totals['simultaneous_inv_fill'],totals['stalls']),
                             (65536,8312,45785))
        for fault, ns in [('cancel',110),('retry',550)]:
            log = (RUN / f'sim/negative_{fault}.log').read_text()
            self.assertRegex(log, r'Fatal: .* diverged')
            self.assertIn(f'Time: {ns} ns', log)
            self.assertNotIn('DIR_PASS', log)

    def test_layouts_and_gate_replay(self):
        expected = cases(RUN / 'fpga/board.log')
        trials = {r['name']:r for r in self.db.execute('SELECT * FROM physical_trial')}
        self.assertEqual(len(trials), 46)
        routes = sorted((RUN / 'asap7').glob('*/period.jsonl'))
        self.assertEqual(len(routes), 12)
        samples = 0
        for path in routes:
            route = path.parent.name
            log = RUN / f'sim/{route}_gate.log'
            self.assertEqual(cases(log), expected, route)
            self.assertIn('GATE_PASS seeds=512 completions=32768 cycles=169677', log.read_text())
            self.assertEqual(len((path.parent / 'gates.sha256').read_text().splitlines()), 8)
            periods = {d['period_ps']:d for d in map(json.loads, path.read_text().splitlines())}
            samples += len(periods)
            for corner in ['ss','ff']:
                trial = trials[f'cloud_{route}_{corner}']
                self.assertEqual(periods[900][corner],
                                 [trial['setup_ps'],trial['hold_ps'],trial['setup_tns_ps']])
                self.assertEqual(trial['drc'], 0)
                self.assertLess(trial['setup_ps'], 0)
                self.assertEqual(bool(trial['selected']), route=='local_both')
                if trial['selected']:
                    self.assertEqual(trial['electrical'], 0)
                    self.assertGreater(trial['hold_ps'], 0)
        self.assertEqual(self.db.execute('SELECT count(*) FROM layout_window').fetchone()[0], samples)
        crossing = self.db.execute("""SELECT period_ps, timing_met FROM layout_window
            WHERE routing_report LIKE '%/local_both/%' AND period_ps IN (2525,2550)
            ORDER BY period_ps""")
        self.assertEqual([tuple(x) for x in crossing], [(2525,0),(2550,1)])
