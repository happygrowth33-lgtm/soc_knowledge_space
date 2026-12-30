"""Version, observation, storage and review boundaries of the V10 database."""
from contextlib import closing
import copy
import hashlib
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from tools.context import collect
from tools.engineering import advice,archive,history,ledger,runner

ROOT=Path(__file__).resolve().parents[1]
ENG=ROOT/'engineering'


class Engineering(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        with closing(sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro',uri=True)) as src:
            src.backup(self.db)
        self.db.execute('pragma foreign_keys=on')

    def rows(self,sql):
        return self.db.execute(sql).fetchall()

    def test_joins_preserve_original_counts(self):
        self.assertEqual(self.rows('pragma user_version'),[(13,)])
        self.assertEqual(self.rows('pragma foreign_key_check'),[])
        self.assertEqual(self.rows('select count(*),count(distinct id) from eng_release_trace'),[(262,262)])
        self.assertEqual(self.rows('select count(*) from architecture_trace'),[(425,)])
        self.assertEqual(self.rows('select count(*),count(cells) from eng_original_layout'),[(53,52)])
        self.assertEqual(self.rows('select count(*) from eng_trial_archive'),[(46,)])
        self.assertEqual(self.rows('select count(*) from eng_route_summary where corner_count=2'),[(12,)])
        self.db.executescript((ROOT/'db/engineering_queries.sql').read_text())

    def test_identity_and_scope(self):
        delta=advice.compare(self.db,'onehot','both')
        self.assertTrue(delta['comparable'])
        self.assertEqual([c['path'] for c in delta['changes']],
                         ['rtl/hbf/hbf_rd_dir.sv','rtl/hbf/hbf_rd_plane.sv'])
        self.assertEqual(len(advice.compare(self.db,'fill','both')['changes']),1)
        self.assertFalse(advice.compare(self.db,'ECC archive','both')['comparable'])
        self.assertEqual(len(self.rows("select build from eng_history where label='both' and stage='routed'")),5)
        params=('id','block','route')
        self.assertNotEqual(history.build_identity(*params,{'clock':900},'a'),
                            history.build_identity(*params,{'clock':901},'a'))
        for key in ('P-01','L-02','GC-001','KV-002','route-local_both'):
            trace=collect(self.db,key,full=True)['requirements']
            self.assertEqual(len(trace),4,key)
        self.assertIn('F-01',[x['id'] for x in advice.retrieve(self.db,'nand/N30')['advice']])

    def test_diff_has_one_row_per_corner_and_no_silent_signoff(self):
        self.assertEqual(self.rows('select corner,delta_setup_ps,before_hold_ps,after_hold_ps from eng_route_delta order by corner'),
                         [('FF',3.22,-7.139,14.454),('SS',-35.773,28.58,48.708)])
        self.assertEqual(self.rows('select eco,before_result,after_result from eng_change_checks order by eco'),
                         [('F-01','fail','pass'),('F-01','fail','pass'),('P-01','pass','pass')])
        self.assertEqual(self.rows("select status from eng_review where eco='P-01'"),[('failed checks',)])
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE eng_eco SET after_id='route-local_both' WHERE id='F-01'")
        for target,outcome in [('plane-before','approved'),('plane-after','waived')]:
            with self.assertRaises(sqlite3.IntegrityError):
                self.db.execute("""insert into eng_decision values('F-01',?,'release',?,'test',
                             '2026-12-30T00:00:00Z','test','retry-report',null)""",(target,outcome))
        self.db.execute("""insert into eng_decision values('P-01','route-local_both','release','approved',
                         'test','2030-01-01T00:00:00Z','example','cloud-report',null)""")
        self.assertEqual(self.rows("select status from eng_review where eco='P-01'"),[('failed checks',)])

    def test_power_is_scoped(self):
        self.assertEqual(self.rows("""select distinct requirement,block,parent_block,instance_path
                         from eng_power_by_requirement"""),[('need/ecc','bch_dec','hbf_ecc_dec','u_dec')])
        self.assertEqual(self.rows("select total_mw,pj_per_word from eng_power where mode='idle'"),[(7.1959,None)])
        self.assertEqual(self.rows('select delta_percent from eng_power_comparison order by bit_error_rate'),[(-9.66,),(-4.91,)])
        self.db.execute("""insert into eng_power_budget values('test','ecc-ber-0.001','HOLD1','need/ecc',0.04,
                         'test','ecc-power')""")
        self.assertEqual(self.rows("select comparison from eng_power_budget_status where id='test'"),[('incomplete provenance',)])
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute('update eng_power_sample set switching_w=-1')

    def test_run_matches_all_vectors_and_restoration(self):
        for key,board in [('KV-002',True),('GC-001',False)]:
            folder=ENG/'records/jobs'/key
            r=json.loads((folder/'job.json').read_text())
            log=(folder/'run.log').read_bytes()
            self.assertEqual(hashlib.sha256(log).hexdigest(),r['log_sha256'])
            self.assertEqual(runner.compare(log,board),r['vectors_sha256'])
            with self.assertRaises(ValueError):
                runner.compare(log.replace(b'DIR_CASE',b'MISSING',1),board)
            if board:
                with self.assertRaises(ValueError):
                    runner.compare(log.replace(b'BOOT_UNCHANGED',b'UNKNOWN'),True)
        self.assertEqual(self.rows("select outcome from eng_attempt where id='KV-001'"),[('failed',)])
        self.assertEqual(self.rows("select count(distinct proof_sha256) from eng_attempt where id in ('KV-002','GC-001')"),[(1,)])
        self.assertEqual(self.rows("select covered,total from eng_coverage where metric='branch'"),[(89,110)])
        self.assertEqual(self.rows("select covered,total from eng_coverage where metric='assertion_activation'"),[(11,11)])

    def test_archive_integrity_and_safe_restore(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            log=root/'route.log'
            log.write_bytes(b'pin\n'*20000)
            files={'ss/route.log':log}
            rec=archive.pack(files,root,'sample')
            self.assertEqual(rec,archive.pack(files,root,'sample'))
            out=root/'copy'
            archive.restore(rec,'ss/route.log',out,cache=root)
            self.assertEqual(out.read_bytes(),log.read_bytes())
            with self.assertRaises(FileExistsError):
                archive.restore(rec,'ss/route.log',out,cache=root)
            with self.assertRaises(ValueError):
                archive.pack({'../escape.log':log},root,'unsafe')
            bad=copy.deepcopy(rec)
            bad['members'][0][2]='0'*64
            with self.assertRaises(ValueError):
                archive.restore(bad,'ss/route.log',root/'bad',cache=root)
            self.assertFalse((root/'bad').exists())
            with patch.object(archive,'gcs',return_value='{}'),self.assertRaises(ValueError):
                archive.check_bucket('gs://example-private')
            with self.assertRaises(ValueError):
                archive.address('gs://example-private',dict(rec,key='wrong'))

    def test_register_build_requires_archived_output(self):
        def add(table,*row):
            self.db.execute('insert into '+table+' values ('+','.join('?' for _ in row)+')',row)
        with tempfile.TemporaryDirectory() as t,patch.object(ledger,'ENG',Path(t)):
            p=Path(t)/'records/builds'
            h,=self.rows("select sha256 from eng_member where archive='synthesis' and path='both/mapped.v'")[0]
            cfg={'target':'ASAP7','tool':'example 1','parameters':{'width':32},'constraints_sha256':'2'*64}
            r={'id':'NEW-1','origin':'working','base':'0'*40,'block':'block','files':{'rtl/a.sv':'1'*64},
               'requirements':['need/retry'],'stage':'synthesis','archive':'synthesis','member':'both/mapped.v',
               'artifact_sha256':h,'config':cfg}
            ledger.publish(r,p)
            ledger.register(self.db,add,{})
            self.assertEqual(self.rows("select stage from eng_history where build='NEW-1'"),[('synthesis',)])
            self.assertEqual(self.rows("select requirement from eng_build_scope where build='NEW-1'"),[('need/retry',)])
            ledger.publish(dict(r,id='BAD-0',artifact_sha256='2'*64),p)
            with self.assertRaisesRegex(ValueError,'archived bytes'):
                ledger.register(self.db,add,{})

    def test_append_only_records_and_real_source_change(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)
            cfg={'target':'K26','tool':'example 1','parameters':{'width':32},'constraints_sha256':'2'*64}
            r={'id':'NEW-1','origin':'working','base':'0'*40,'block':'block','files':{'rtl/a.sv':'1'*64},
               'requirements':['need/retry'],'stage':'synthesis','archive':'synthesis','member':'both/mapped.v',
               'artifact_sha256':'3'*64,'config':cfg}
            path=ledger.publish(r,p)
            self.assertEqual(path,ledger.publish(r,p))
            with self.assertRaises(ValueError):
                ledger.publish(dict(r,files={'rtl/a.sv':'2'*64}),p)
            with self.assertRaises(ValueError):
                ledger.validate(dict(r,files={'../dummy.sv':'2'*64}))
            with self.assertRaises(ValueError):
                ledger.validate(dict(r,id='../bad'))
            self.assertNotEqual(ledger.validate(r),ledger.validate(dict(r,files={'rtl/a.sv':'2'*64})))
