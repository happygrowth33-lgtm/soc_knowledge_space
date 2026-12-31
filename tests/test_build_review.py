"""One inventory across stages. Keep trial, measurement and control identities separate."""
import csv
from pathlib import Path
import sqlite3
import unittest

ROOT=Path(__file__).resolve().parents[1]


class BuildReviewTest(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro',uri=True)
        self.addCleanup(self.db.close)
        self.db.row_factory=sqlite3.Row

    def get(self,build):
        row,=self.db.execute("SELECT * FROM eng_build_review WHERE build=?",(build,))
        return dict(row)

    def test_inventory_and_export(self):
        expected=list(self.db.execute('SELECT * FROM eng_build_review ORDER BY block,label,build'))
        with (ROOT/'wiki/build-history.csv').open(newline='') as f:
            got=list(csv.DictReader(f))
        self.assertEqual(len(got),len(expected))
        self.assertEqual({row['build'] for row in got},
                         {r[0] for r in self.db.execute('SELECT build FROM rtl_build')})
        for row,actual in zip(expected,got):
            self.assertEqual({k:'' if v is None else str(v) for k,v in dict(row).items()},actual)
        self.assertFalse(list(self.db.execute("""SELECT k.build FROM eng_build_control k
            JOIN eng_build a ON k.build=a.id JOIN eng_build b ON k.control=b.id
            WHERE a.block<>b.block OR a.stage<>b.stage""")))

    def test_physical_restart_is_separate_from_rtl(self):
        row=self.get('eco12-spread-data')
        self.assertEqual((row['control'],row['resumed_from'],row['same_rtl'],row['same_netlist']),
                         ('eco12-resize-data','eco11-combo-data',1,1))
        self.assertEqual(len(row['restart_sha256']),64)
        self.assertIsNone(row['die_parent_stage'])
        selected=self.get('eco8-rerun-branch20-banks-data')
        self.assertEqual((selected['die_parent_stage'],selected['matched'],selected['changed']),
                         ('cts',16,1))
        self.assertIsNone(selected['layout_cells'])

    def test_extracted_measurements_and_regressions(self):
        a=self.get('eco12-adapter-hold')
        self.assertEqual((a['timing_basis'],a['setup_ps'],a['hold_ps'],a['router_drc'],a['deck_markers']),
                         ('extracted',-781.658,-120.715,0,39018))
        host,drive,sense,sync=map(self.get,('eco12-dir-host','eco12-dir-drive','eco13-dir-sense','eco12-dir-sync'))
        self.assertEqual((host['same_rtl'],host['same_netlist'],drive['same_rtl'],drive['same_netlist']),
                         (0,0,1,1))
        self.assertEqual((sense['control'],sense['same_rtl'],sense['same_netlist'],
                          sense['setup_ps'],sense['mapped_cells'],sense['layout_cells']),
                         ('eco12-dir-host',0,0,-824.374,26187,34779))
        self.assertEqual((sync['directed_failures'],host['directed_failures'],sense['directed_cases'],
                          sense['controller_seeds'],sense['board_trials']),(64,0,128,512,0))
        self.assertIsNone(sense['fpga_setup_ns'])

    def test_board_reports_never_transfer_between_builds(self):
        first=self.get('kv260-sense-dsp')
        board=self.get('kv260-sense')
        self.assertEqual((board['control'],board['same_rtl'],board['same_netlist']),
                         ('kv260-sense-dsp',1,None))
        self.assertEqual((board['board_jobs'],board['board_passes'],first['board_trials']),('KV-019',1,0))
        self.assertNotEqual(board['build_sha256'],first['build_sha256'])
        self.assertEqual((first['fpga_drc'],board['fpga_drc']),(3,0))
        self.assertIsNone(board['setup_ps'])
        self.assertGreater(board['fpga_setup_ns'],0)
        self.assertEqual(self.get('kv260-sync')['board_failures'],1)
        self.assertEqual(self.get('kv260-host')['board_passes'],1)
        self.assertEqual(self.get('kv260-stress')['board_trials'],2)
