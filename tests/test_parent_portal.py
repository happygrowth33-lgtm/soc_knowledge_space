"""Keep the partial upper wiring, its source checkpoints and probe evidence distinct."""
import json
import sqlite3
import unittest
from unittest.mock import Mock

from tools.engineering import portal


class ParentPortalTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((portal.ROOT/'db/soc.sqlite').as_uri()+'?mode=ro', uri=True)
        self.addCleanup(self.db.close)

    def test_overlay_requires_the_same_stream_and_base(self):
        layout = json.loads((portal.ROOT/'wiki/evidence/eco10/assembly.json').read_text())
        db = Mock(wraps=self.db)
        stream = Mock()
        stream.fetchone.return_value = (layout['sha256'],)
        base = self.db.execute("""SELECT a.sha256,l.open_per_channel FROM eng_candidate_layout l
                JOIN eng_member a ON l.archive=a.archive AND l.member=a.path
                WHERE l.revision='ECO8'""").fetchone()
        original = Mock()
        original.fetchone.return_value = base
        db.execute.side_effect = [stream, original]
        report = portal.upper_overlay(db)
        self.assertEqual(report['remaining'] + report['added'], base[1])
        self.assertEqual(report['added'], sum(report['interfaces'].values()))
        self.assertEqual(report['drawn'] + report['remaining'], layout['upper_nets'])
        self.assertEqual(report['member'], 'delivery/'+layout['file'])
        for actual, prior in [(('0'*64,), base), ((layout['sha256'],), ('0'*64,base[1]))]:
            stream.fetchone.return_value = actual
            original.fetchone.return_value = prior
            db.execute.side_effect = [stream, original]
            with self.assertRaisesRegex(ValueError, 'Inconsistent upper wiring'):
                portal.upper_overlay(db)

    def test_run_order_and_receipt_links(self):
        data = portal.data(self.db)
        runs = data['parentRuns']
        batches = [int(r['batch'][3:]) if r['batch'].startswith('eco') else 0 for r in runs]
        self.assertEqual(batches, sorted(batches,reverse=True))
        expected = json.loads((portal.ROOT/'wiki/evidence/eco10/runs.json').read_text())
        self.assertEqual({r['build'] for r in runs if r['batch']=='eco10'}, {r['id'] for r in expected})
        overlay = data['upperOverlay']
        self.assertNotEqual(overlay['sha256'],data['candidateLayout']['sha256'])
        self.assertEqual({x['revision'] for x in data['candidateParents']}, {'ECO8'})
        retry = data['retryProbe']
        self.assertEqual(retry['build'],'kv260-retry')
        self.assertEqual({s['requirement'] for s in data['scope'] if s['build']==retry['build']},
                         {'need/retry','nand/N30'})
        pages = portal.outputs(self.db)
        self.assertIn('[KV-016](evidence/eco10/kv260.json)',pages[portal.ROOT/'wiki/V10.md'])
