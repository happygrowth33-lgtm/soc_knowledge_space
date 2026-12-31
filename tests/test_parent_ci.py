"""Mutation checks for parent impact, conditional P&R and archived evidence."""
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest

from tools.engineering import parent_ci as ci


class ParentCITest(unittest.TestCase):
    def setUp(self):
        self.db = ci.open_db(ci.ROOT)
        self.addCleanup(self.db.close)
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.work = Path(work.name)

    def test_offline_reconstruction_rejects_detached_evidence(self):
        with closing(sqlite3.connect(':memory:')) as copy:
            self.db.backup(copy)
            copy.execute("UPDATE eng_parent_step SET instances=0 WHERE build='eco9-dense-reset' AND stage='cts'")
            with self.assertRaisesRegex(ValueError, 'eng_parent_step'):
                ci.verify(copy)

    def test_same_name_different_bytes(self):
        # Reset inherits the ECO8 fill. Lanes has another implementation of that filename.
        earlier = self.work/'prior'
        later = self.work/'review'
        path = 'engineering/gds/eco8/hbf_rd_fill.sv'
        for root in (earlier, later):
            (root/path).parent.mkdir(parents=True)
            (root/path).write_bytes((ci.ROOT/path).read_bytes())
        self.assertEqual(ci.tracked_changes(self.db, self.db, earlier, later), {})
        (later/path).write_text('changed')
        result = ci.tracked_changes(self.db, self.db, earlier, later)
        self.assertTrue({'eco8-read', 'eco9-reset'} <= result.keys())
        self.assertNotIn('eco9-lanes', result)
        self.assertNotIn('eco8-data', result)
        item = ci.plan(self.db, 'eco8-read', edits=result['eco8-read'])
        self.assertEqual(item['decision'], 'simulate and resynthesize')
        self.assertIn('need/read_status', item['requirements'])
        self.assertEqual(item['rebuild'], [])
        self.assertEqual([r['build'] for r in item['conditional_rebuild']],
                         ['eco8-rerun-banks-read', 'eco8-rerun-branch20-banks-read'])
        (later/path).unlink()
        deleted = ci.tracked_changes(self.db, self.db, earlier, later)
        self.assertEqual(ci.plan(self.db, 'eco8-read', edits=deleted['eco8-read'])['decision'], 'missing inputs')

    def test_release_change_requires_same_previous_hash(self):
        with closing(sqlite3.connect(':memory:')) as current:
            self.db.backup(current)
            current.execute("""UPDATE rtl_file SET sha256=?
                               WHERE version IN (SELECT snapshot FROM eng_parent_reference)
                               AND path='rtl/hbf/hbf_scr.sv'""", ('0'*64,))
            changed = ci.tracked_changes(self.db, current, self.work, self.work)
            self.assertTrue({'eco8-read', 'eco8-data'} <= changed.keys())
            self.assertTrue(all(v[0]['origin']=='design snapshot' for v in changed.values()))
            self.assertNotIn('eco7-adapter', changed)

    def test_linked_netlist_gate_recreates_fresh_checkpoints(self):
        original = ci.plan(self.db, 'eco9-reset', edits=[])
        self.assertEqual(original['affected_builds'], [])
        same = ci.plan(self.db, 'eco9-reset', edits=[{'actual': '9'*64}], linked=original['expected_netlist'])
        self.assertEqual(same['rebuild'], [])
        self.assertEqual(same['conditional_rebuild'], [])
        changed = ci.plan(self.db, 'eco9-reset', edits=[], linked='f'*64)
        self.assertEqual(changed['decision'], 'new placement required')
        self.assertEqual(changed['rebuild'][0]['build'], 'eco9-control-reset')
        self.assertEqual({r['build'] for r in changed['rebuild']}, set(changed['affected_builds']))
        for run in changed['rebuild']:
            restart = None
            if run['batch']=='eco9' and run['build']!='eco9-control-reset':
                restart = 'eco9-control-reset'
            elif run['build'] in ('eco11-tap-reset', 'eco11-trunk-reset'):
                restart = 'eco10-wide-reset'
            self.assertEqual((run['recreate_from'],run['stage']),
                             (restart,'placed') if restart else (None,None))
            self.assertEqual(len(run['recipe']), 64)
        external = ci.plan(self.db, 'eco7-adapter', edits=[], linked='f'*64)
        self.assertEqual(external['decision'], 'rebuild external layout')
        self.assertEqual(external['rebuild'], [])

    def test_later_placements_share_rtl_but_do_not_replace_selected_runs(self):
        reset = ci.plan(self.db, 'eco9-reset', edits=[], linked='f'*64)
        self.assertIn('eco10-clean-reset', reset['affected_builds'])
        self.assertEqual(sum(r['batch']=='eco10' for r in reset['rebuild']), 7)
        data = ci.plan(self.db, 'eco8-data', edits=[], linked='f'*64)
        self.assertIn('eco10-tile-data', data['affected_builds'])
        self.assertIn('eco10-iterate-data', data['affected_builds'])
        self.assertEqual([r['build'] for r in data['rebuild']],
                         ['eco8-rerun-banks-data','eco8-rerun-branch20-banks-data'])

    def test_incomplete_design_and_missing_netlist(self):
        result, = ci.checkout(self.db, self.work, ['eco8-read'], {})
        self.assertEqual(result['decision'], 'missing inputs')
        self.assertIn('rtl/hbf/hbf_rd_core.sv', result['missing'])
        self.assertIn('technology/buffer.sv', result['outside_rtl'])
        self.assertEqual(result['rebuild'], [])
        with self.assertRaisesRegex(ValueError, 'Missing or empty'):
            ci.checkout(self.db, self.work, ['eco8-read'], {'eco8-read': self.work/'absent.v'})
        with self.assertRaisesRegex(ValueError, 'Select the parent'):
            ci.checkout(self.db, self.work, ['eco8-read'], {'eco9-lanes': self.work/'wrong.v'})
