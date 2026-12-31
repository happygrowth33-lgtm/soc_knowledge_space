"""KV-017 records an exact replay of a known N30 failure on synchronized RTL."""
import json
import unittest
from unittest.mock import patch
from tools.engineering import runner


class SynchronizedRetry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        prior=runner.reference('kv260-retry').parent
        current=runner.reference('kv260-sync').parent
        cls.prior=(prior/'board.log').read_bytes()
        cls.current=(current/'board.log').read_bytes()
        cls.job=json.loads((current/'kv260.json').read_bytes())
        cls.rows=(current/'seeds.jsonl').read_bytes()

    def test_reproduction_and_design_outcomes_are_separate(self):
        proof,rows,counts=runner.sync_evidence(self.current)
        self.assertEqual(self.job['state'],'pass')
        self.assertEqual(self.job['design_state'],'failed')
        self.assertEqual(self.job['n30_failures'],192)
        self.assertEqual(self.job['case_failures'],counts)
        self.assertEqual(counts,[64,64,0,64,0,0,0,0])
        self.assertEqual(self.job['seeds_sha256'],runner.sha(rows))
        self.assertEqual(rows,self.rows)
        self.assertEqual(self.job['restored'],'k26-starter-kits.bit.bin operating')
        self.assertEqual((self.job['seeds'],self.job['check_steps']),(512,32768))
        self.assertIn(self.job['input_sha256']+'  kv260-hbf-probe.bit.bin',
                      (runner.ROOT/'engineering/records/board/kv260-sync.sha256').read_text().splitlines())
        self.assertEqual(self.job['vectors_sha256'],proof)
        self.assertEqual(self.job['log_sha256'],runner.sha(self.current))
        self.assertEqual(self.job['reference_sha256'],runner.sha(runner.reference('kv260-sync').read_bytes()))
        self.assertEqual(self.job['required_sha256'],runner.sha(runner.reference('kv260-retry').read_bytes()))
        self.assertEqual(runner.compare(self.current,True,'kv260-sync'),proof)

    def test_per_seed_evidence_links_each_raw_word(self):
        records=[json.loads(line) for line in runner.sync_evidence(self.current)[1].splitlines()]
        self.assertEqual(len(records),512)
        self.assertEqual(sum(r['senses'] for r in records),1728)
        for key,log,prefix in [('required',self.prior,b'RETRY_CASE'),('synchronized',self.current,b'SYNC_CASE')]:
            lines=[line for line in log.splitlines(keepends=True) if line.startswith(prefix)]
            self.assertEqual(len(lines),512)
            for i,row in enumerate(records):
                self.assertEqual(i,row['index'])
                self.assertEqual(row[key+'_sha256'],runner.sha(lines[i]))
                self.assertEqual(row['mismatch'],row['required']!=row['synchronized'])
                self.assertEqual(row['mismatch'],row['requested_level']!=row['required_level'])
        self.assertEqual(records[0]['seed'],'15a3')
        self.assertEqual(records[0]['required'],'802051e2')
        self.assertEqual(records[0]['synchronized'],'812051e0')

    def test_missing_or_misleading_board_evidence_is_rejected(self):
        for marker in (b'BEFORE',b'LOADED',b'SYNC_CASE',b'N30_FAIL',b'SYNC_REPLAY',
                       b'RESTORED',b'BOOT_UNCHANGED',b'PACKAGE_REMOVED',b'812051e0',b'cases=64,64,0'):
            with self.subTest(marker=marker),self.assertRaises(ValueError):
                runner.sync_compare(self.current.replace(marker,b'BAD',1))
        for extra in (b'SYNC_PASS',b'N30_PASS',b'N30_FAIL',b'SYNC_CASE',b'BOOT_UNCHANGED'):
            with self.subTest(extra=extra),self.assertRaises(ValueError):
                runner.sync_compare(self.current+b'\n'+extra+b'\n')

    def test_correlated_xsim_and_board_errors_are_rejected(self):
        original=runner.reference
        synced=original('kv260-sync').read_text()
        with patch.object(runner,'reference') as source:
            source.side_effect=lambda key: source.return_value if key=='kv260-sync' else original(key)
            for word in ('802051e2','812051e2','812051e1','8120d1e0'):
                source.return_value.read_text.return_value=synced.replace('812051e0',word,1)
                with self.subTest(word=word),self.assertRaisesRegex(ValueError,'Unexpected synchronized'):
                    runner.sync_compare(self.current.replace(b'812051e0',word.encode(),1))

    def test_prior_profile_does_not_accept_failure_flags(self):
        self.assertEqual(runner.compare(self.prior,True,'kv260-retry'),
                         runner.bank_compare(self.prior,'kv260-retry'))
        with self.assertRaises(ValueError):
            runner.compare(self.prior.replace(b'802051e2',b'812051e0',1),True,'kv260-retry')
        with self.assertRaises(ValueError):
            runner.compare(self.current,True,'kv260-retry')
        with self.assertRaises(ValueError):
            runner.compare(self.prior,True,'kv260-sync')
