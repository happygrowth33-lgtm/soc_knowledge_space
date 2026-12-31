"""Directory boundary, provenance and negative checks for the two replay modes."""
import hashlib
import json
import sqlite3
import unittest

from tools.engineering import directory12
from tools.engineering.history import ROOT


class DirectoryEvidence(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro', uri=True)
        self.addCleanup(self.db.close)

    def member(self, archive, path):
        return self.db.execute('SELECT sha256 FROM eng_member WHERE archive=? AND path=?',
                               (archive, path)).fetchone()[0]

    def summary(self, key):
        raw = (ROOT/'wiki/evidence/eco12/directory'/(key+'.json')).read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(),
                         self.member('gds-eco12-dir-'+key, 'evidence/summary.json'))
        return json.loads(raw)

    def test_host_source_change_and_physical_reuse(self):
        host = self.summary('host')
        sync = self.summary('sync')
        drive = self.summary('drive')
        self.assertEqual({p for p,v in host['mapping']['sources'].items() if v != sync['mapping']['sources'][p]},
                         {'rtl/hbf/hbf_rd_plane.sv'})
        self.assertEqual(host['mapping'], drive['mapping'])
        self.assertEqual(host['route']['reports']['ss/eco.odb'], drive['restart']['checkpoint_sha256'])
        self.assertNotEqual(host['route']['reports']['ss/routed.odb'], drive['route']['reports']['ss/routed.odb'])
        self.assertEqual(self.db.execute("""SELECT count(*),count(DISTINCT version),count(DISTINCT build_sha256)
                   FROM rtl_build WHERE build IN (SELECT build FROM eng_directory_route WHERE build LIKE 'eco12-dir-%')""").fetchone(), (4,3,4))
        for key in ('host','sync','drive','local'):
            row = self.summary(key)
            self.assertEqual(row['compatibility']['prior_gds'], self.member('gds-slice0-fit', directory12.SLOT))
            self.assertEqual(row['compatibility']['signal_differences'], [])
            self.assertEqual(row['compatibility']['rail_matches'], {'VDD':32, 'VSS':32})
            self.assertEqual(row['gate']['v_sha256'], row['route']['reports']['ss/routed.v'])
            self.assertGreater(row['public_deck']['violations'], 0)

    def test_separate_controller_workload(self):
        rows = self.db.execute("""SELECT build,sum(passed),sum(seeds),sum(completed_reads),sum(cycles)
                                  FROM eng_directory_controller WHERE build LIKE 'eco12-dir-%' GROUP BY build ORDER BY build""").fetchall()
        self.assertEqual(rows, [('eco12-dir-host',8,512,32768,169677), ('eco12-dir-sync',8,512,32768,169677)])
        def replaced(archive, path):
            if path == 'host/6/compared.log':
                return self.member(archive, 'host/7/compared.log')
            return self.member(archive, path)
        with self.assertRaisesRegex(ValueError, 'Controller outputs'):
            directory12.register_controller(lambda *args: None, replaced)

    def test_reject_report_or_checkpoint_from_another_build(self):
        key = 'eco12-dir-drive'
        arc = 'gds-'+key
        for register, path in [(directory12.register_timing, 'route/ff/routed.spef'),
                               (directory12.register_restart, 'route/ss/eco.odb'),
                               (directory12.register_replay, 'route/ss/routed.v')]:
            with self.subTest(path=path):
                def replaced(archive, name):
                    if archive == arc and name == path:
                        return self.member('gds-eco12-dir-sync', name)
                    return self.member(archive, name)
                with self.assertRaises(ValueError):
                    register(lambda *args: None, replaced, key, arc, self.summary('drive'))
