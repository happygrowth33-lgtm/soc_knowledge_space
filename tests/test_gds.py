"""Cross-check physical, functional and archive boundaries against the 31 December run."""
import json
from pathlib import Path
import shutil
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from tools.context import collect
from tools.engineering import archive

ROOT=Path(__file__).resolve().parents[1]


class StreamTest(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro',uri=True)
        self.addCleanup(self.db.close)

    def rows(self,sql,*args):
        return self.db.execute(sql,args).fetchall()

    def test_scope_and_verdict(self):
        self.assertEqual(self.rows('SELECT kind,count(*),sum(faults) FROM eng_gds_status GROUP BY kind ORDER BY kind'),
                         [('existing DEF',12,0),('new route',13,0)])
        self.assertEqual(self.rows("""SELECT count(DISTINCT gds_sha256),sum(router_drc),sum(markers>0),
              sum(signoff='not assessed'),sum(matched_labels=pins) FROM eng_gds_status"""),[(25,0,25,25,25)])
        self.assertEqual(self.rows("SELECT build FROM eng_gds_status WHERE timing='met' ORDER BY build"),
                         [('gds-link',),('gds-plane',)])
        self.assertEqual(self.rows('SELECT count(*) FROM eng_gds_corner'),[(50,)])
        self.assertEqual(self.rows('SELECT count(DISTINCT requirement) FROM eng_gds_trace'),[(27,)])
        self.assertEqual(self.rows('SELECT standard_cells FROM ppa_package_totals'),[(1485861708,)])
        self.assertEqual(self.rows('PRAGMA foreign_key_check'),[])

    def test_target_is_separate_from_sweep(self):
        self.assertEqual(self.rows("""SELECT period_ps,timing,replay,seeds,max_electrical,worst_setup_ps FROM eng_gds_status
                          WHERE build='gds-reset'"""),[(900,'open','pass',512,13,-206.361)])
        self.assertEqual(self.rows("""SELECT period_ps,setup_ps,electrical FROM eng_gds_sweep
            WHERE build='gds-reset' AND corner='SS' ORDER BY period_ps"""),[(900,-206.361,13),(1150,43.639,13)])
        self.assertEqual(self.rows("""SELECT build,replay FROM eng_gds_status WHERE replay!='not run' ORDER BY build"""),
                         [('gds-probe','fail'),('gds-probe-eco','fail'),('gds-read','pass'),('gds-reset','pass')])

    def test_context_reverse_lookup(self):
        h=self.rows("SELECT gds_sha256 FROM eng_gds_status WHERE build='gds-reset'")[0][0]
        for name in ['gds-reset',h,'need/retry']:
            results=collect(self.db,name,True)['requirements']
            r=next(x for x in results if x['id']=='need/retry')
            m=next(x for x in r['gds'] if x['build']=='gds-reset')
            self.assertEqual(m['gds_sha256'],h)
            self.assertEqual(m['member'],'layout/probe.gds')
            self.assertTrue(any(x['period_ps']==1150 for x in r['gds_sensitivity']))
        rx=collect(self.db,'UCIE-HDR')['requirements'][0]
        self.assertEqual({x['top'] for x in rx['gds']},{'ucie_adapter_rx'})

    def test_composite_object_rechecks_generation_and_body(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            data=base/'top.gds'
            data.write_bytes(b'archive test')
            obj=archive.pack({'layout/top.gds':data},base,'sample')
            saved=base/Path(obj['key']).name
            info=json.dumps(dict(size=saved.stat().st_size,generation='42',component_count=4))
            def fake(*args):
                if args[0]=='objects':return info
                self.assertEqual(args[:2],('cp','gs://example-private/'+obj['key']+'#42'))
                shutil.copyfile(saved,args[-1])
            with patch.object(archive,'gcs',side_effect=fake):
                rec=archive.receipt('gs://example-private',saved,obj)
                self.assertEqual(rec['verification'],'generation download and SHA-256')
            with patch.object(archive,'gcs',return_value=json.dumps(dict(size=obj['bytes'],generation='42'))):
                with self.assertRaisesRegex(ValueError,'verification failed'):
                    archive.receipt('gs://example-private',saved,obj)
            def corrupt(*args):
                if args[0]=='objects':return info
                Path(args[-1]).write_bytes(bytes(obj['bytes']))
            with patch.object(archive,'gcs',side_effect=corrupt):
                with self.assertRaisesRegex(ValueError,'digest mismatch'):
                    archive.receipt('gs://example-private',saved,obj)
