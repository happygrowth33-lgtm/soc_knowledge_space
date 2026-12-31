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

    def test_matching_replay_cannot_promote_a_failed_design(self):
        receipt=json.loads((portal.ROOT/'wiki/evidence/eco11/kv260.json').read_text())
        job=dict(id='KV-017',build=receipt['build'],log_sha256=receipt['log_sha256'],
                 restored=receipt['restored'],outcome=receipt['design_state'])
        self.assertEqual(portal.sync_probe([job])['design_state'],'failed')
        self.assertEqual(receipt['state'],'pass')
        self.assertIsNone(portal.sync_probe([]))
        for change in (dict(outcome=receipt['state']),dict(log_sha256='0'*64),dict(build='kv260-retry')):
            with self.subTest(change=change),self.assertRaisesRegex(ValueError,'KV-017 design failure'):
                portal.sync_probe([dict(job,**change)])

    def test_retry_isolation_keeps_read_checks_separate_from_board_runs(self):
        data=portal.data(self.db)
        runs=data['retryIsolation']
        self.assertEqual([r['variant'] for r in runs],['sdd','host','internal','both','localplane'])
        self.assertEqual({r['archive'] for r in runs},{'gds-eco11-isolation'})
        self.assertTrue(all(r['simulation_only'] and r['reference_job']=='KV-016' for r in runs))
        self.assertEqual({r['passed']+r['failed'] for r in runs},{30})
        self.assertEqual({r['seeds'] for r in runs},{512})
        self.assertEqual([r['mismatches'] for r in runs],[192,0,192,0,0])
        planes={(f['version'],f['sha256']) for f in data['files'] if f['path']=='rtl/hbf/hbf_rd_plane.sv'}
        self.assertTrue({(r['version'],r['plane_sha256']) for r in runs} <= planes)
        self.assertTrue({r['attempt'] for r in runs}.isdisjoint(a['id'] for a in data['attempts']))
        self.assertTrue({r['version'] for r in runs}.isdisjoint(
            h['rtl'] for h in data['history'] if h['stage']=='FPGA'))

    def test_latest_layout_uses_the_previous_partial_gds(self):
        latest=portal.upper_overlay(self.db,'ECO11')
        previous=portal.upper_overlay(self.db,'ECO10')
        self.assertEqual(latest['base'],previous['sha256'])
        self.assertEqual(latest['added']+latest['remaining'],previous['remaining'])
        self.assertEqual(sum(latest['pending'].values()),latest['remaining'])
        self.assertEqual(latest['drawn']-latest['added'],previous['drawn'])
        self.assertNotEqual(latest['archive'],previous['archive'])

    def test_synchronized_and_local_synthesis_use_matching_targets(self):
        mappings={r['build']:r for r in portal.parent_synthesis(self.db)}
        for target in ('read','data','adapter','directory','plane0','plane1','rtl-adapter'):
            prefix='eco11-map-'+('rtl-' if target.startswith('rtl-') else '')
            cut=target.split('-')[-1]
            pair=mappings[prefix+'sdd-'+cut]
            self.assertEqual(pair['local_build'],prefix+'worktree-'+cut)
            local=mappings[pair['local_build']]
            self.assertEqual((local['period_ps'],local['block']),(pair['period_ps'],pair['block']))
        self.assertEqual(mappings['eco11-map-sdd-read']['label'],'eco7-read')
        self.assertEqual(mappings['eco11-map-worktree-read']['label'],'eco8-read')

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
        latest = json.loads((portal.ROOT/'wiki/evidence/eco11/runs.json').read_text())
        self.assertEqual({r['build'] for r in runs if r['batch']=='eco11'}, {r['id'] for r in latest})
        planner={r['capture']:r for r in data['checkoutReview']
                 if r['label']=='eco8-data' and r['path']=='rtl/hbf/hbf_wr_pln.sv'}
        self.assertEqual(planner['ECO10']['comparison'],'same')
        self.assertEqual(planner['ECO11']['comparison'],'changed')
        self.assertNotEqual(planner['ECO11']['observed_sha256'],planner['SDD-adbdae87']['observed_sha256'])
        overlay = data['upperOverlay']
        self.assertNotEqual(overlay['sha256'],data['candidateLayout']['sha256'])
        self.assertEqual({x['revision'] for x in data['candidateParents']}, {'ECO8'})
        retry = data['retryProbe']
        self.assertEqual(retry['build'],'kv260-retry')
        self.assertEqual({s['requirement'] for s in data['scope'] if s['build']==retry['build']},
                         {'need/retry','nand/N30'})
        sync=data['syncProbe']
        self.assertEqual(sync['design_state'],'failed')
        self.assertEqual(sync['n30_failures'],192)
        self.assertEqual({s['requirement'] for s in data['scope'] if s['build']==sync['build']},
                         {'need/retry','nand/N30'})
        self.assertEqual(data['upperOverlay']['revision'],'ECO11')
        self.assertEqual(data['previousUpper']['revision'],'ECO10')
        adapter=data['adapterStream']
        self.assertEqual(adapter['member'],'adapter_local/ucie_adapter_wrap_ECO11.gds.gz')
        self.assertNotEqual(adapter['sha256'],data['upperOverlay']['sha256'])
        self.assertEqual(adapter['router_drc'],0)
        self.assertGreater(adapter['wire_markers'],0)
        self.assertEqual(adapter['violations'],adapter['geometry_markers']+adapter['latchup'])
        self.assertFalse(adapter['in_base_die'] or adapter['signoff'])
        self.assertEqual({r['corner'] for r in data['adapterExtraction'] if r['build']=='eco11-adapter-syncadapter'},
                         {'SS','FF'})
        evidence=json.loads((portal.ROOT/'wiki/evidence/eco11/simulations.json').read_text())['runs']
        self.assertEqual({r['attempt']:(r['passed'],r['failed']) for r in data['eco11Regressions']},
                         {'eco11-'+key:(item['passed'],len(item['failed'])) for key,item in evidence.items()})
        self.assertEqual({(r['attempt'],r['test']) for r in data['eco11Failures']},
                         {('eco11-'+key,test) for key,item in evidence.items() for test in item['failed']})
        pages = portal.outputs(self.db)
        wiki=pages[portal.ROOT/'wiki/V10.md']
        self.assertIn('[KV-016](evidence/eco10/kv260.json) | kv260-retry | pass |',wiki)
        self.assertIn('[KV-017](evidence/eco11/kv260.json) | kv260-sync | failed |',wiki)
        self.assertIn('#archive/gds-eco11-assembly',wiki)
        self.assertIn('#archive/gds-eco11-adapter',wiki)
