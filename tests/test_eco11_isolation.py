"""Validate the read-plane control, patch and simulator-only evidence."""
import difflib
import sqlite3
import unittest

from tools.context import ROOT, collect
from tools.engineering.retry_isolation import words, compare


class RetryIsolation(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((ROOT / 'db/soc.sqlite').as_uri()+'?mode=ro', uri=True)
        self.addCleanup(self.db.close)

    def test_patch_matches_the_published_single_file_substitution(self):
        folder = ROOT / 'engineering/gds/eco11'
        old = (folder / 'hbf_rd_plane.sv').read_text().splitlines(True)
        new = (folder / 'host/hbf_rd_plane.sv').read_text().splitlines(True)
        path = 'rtl/hbf/hbf_rd_plane.sv'
        patch = ''.join(difflib.unified_diff(old, new, 'a/'+path, 'b/'+path, n=1))
        self.assertEqual((folder / 'host/retry.patch').read_text(), patch)
        self.assertEqual(self.db.execute("""SELECT t.variant,count(*),sum(f.sha256<>o.sha256),
               sum(f.sha256<>o.sha256 AND f.path=?)
            FROM eng_retry_isolation t JOIN eng_eco11_regression b ON b.attempt=t.baseline
            JOIN rtl_file f ON f.version=t.version JOIN rtl_file o ON o.version=b.version AND f.path=o.path
            WHERE t.variant<>'sdd' GROUP BY t.variant ORDER BY t.variant""", (path,)).fetchall(),
            [(tag, 17, 1, 1) for tag in ('both', 'host', 'internal', 'localplane')])

    def test_board_controls_require_all_ordered_words(self):
        controls = ROOT / 'wiki/evidence'
        golden = words((controls / 'eco10/board.log').read_text())
        replay = (controls / 'eco11/board.log').read_text()
        self.assertEqual(compare(replay, golden), [64, 64, 0, 64, 0, 0, 0, 0])
        with self.assertRaises(ValueError):
            words(replay.replace('SYNC_CASE seed=15a3', 'SYNC_CASE seed=b3da', 1))
        with self.assertRaises(ValueError):
            words(replay.replace('SYNC_CASE', 'MISSING', 1))

    def test_isolation_scope_and_read_outcomes(self):
        items = {r['id']: r for r in collect(self.db, 'eco11-isolate-host', True)['requirements']}
        self.assertEqual(set(items), {'nand/N30', 'need/retry', 'need/read_status'})
        rows = items['nand/N30']['retry_isolation']
        self.assertEqual({r['variant']: (r['passed'], r['failed_tests'], r['mismatches']) for r in rows},
                         {'sdd': (29, 'anything', 192), 'host': (30, '', 0),
                          'internal': (29, 'anything', 192), 'both': (30, '', 0), 'localplane': (30, '', 0)})
        self.assertTrue(all(r['simulation_only'] and r['reference_job']=='KV-016' for r in rows))
        host, = [r for r in rows if r['variant']=='host']
        for key in ('trace_sha256', 'trace', 'read_xml', 'plane_sha256'):
            result = collect(self.db, host[key], False)
            self.assertEqual(set(items), {r['id'] for r in result['requirements']})
        self.assertFalse(set(r['version'] for r in rows) &
                         set(r[0] for r in self.db.execute("SELECT DISTINCT version FROM rtl_build")))
