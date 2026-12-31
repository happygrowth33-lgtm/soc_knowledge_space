"""Guard the scope and provenance of the KV-018 host-only retry result."""
import json
import unittest
from tools.engineering import runner,host_probe


class HostRetryPatch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory=runner.reference('kv260-host').parent
        cls.raw=(cls.directory/'board.log').read_bytes()
        cls.job=json.loads((cls.directory/'kv260.json').read_bytes())
        cls.rows=(cls.directory/'seeds.jsonl').read_bytes()

    def test_same_responses_as_kv016_on_a_different_bitstream(self):
        old=(self.directory.parent/'eco10/board.log').read_bytes()
        package=json.loads((self.directory.parent/'eco10/kv260.json').read_bytes())
        self.assertNotEqual(self.job['input_sha256'],package['input_sha256'])
        self.assertEqual(self.job['vectors_sha256'],package['vectors_sha256'])
        self.assertEqual(runner.compare(self.raw,True,'kv260-host'),runner.compare(old,True,'kv260-retry'))
        with self.assertRaises(ValueError):
            runner.compare(old,True,'kv260-host')
        self.assertEqual(self.job['log_sha256'],runner.sha(self.raw))
        self.assertEqual(self.job['build'],'kv260-host')
        self.assertEqual(self.job['state'],'pass')
        self.assertEqual(self.job['restored'],'k26-starter-kits.bit.bin operating')
        self.assertEqual((self.job['seeds'],self.job['check_steps']),(512,32768))

    def test_firmware_restore_and_exact_image_are_required(self):
        for marker in (self.job['input_sha256'].encode(),b'BEFORE',b'LOADED',b'RETRY_CASE',b'RETRY_PASS',
                       b'802051e2',b'RESTORED',b'BOOT_UNCHANGED',b'PACKAGE_REMOVED'):
            with self.subTest(marker=marker), self.assertRaises(ValueError):
                runner.compare(self.raw.replace(marker,b'BAD',1),True,'kv260-host')
        for marker in (b'BOOT_UNCHANGED',b'RETRY_PASS',b'N30_FAIL',b'HOST_IMAGE'):
            with self.subTest(marker=marker), self.assertRaises(ValueError):
                runner.compare(self.raw+b'\n'+marker+b'\n',True,'kv260-host')

    def test_recovered_and_unchanged_seed_groups(self):
        records=[json.loads(line) for line in self.rows.splitlines()]
        self.assertEqual(len(records),512)
        self.assertEqual(len({r['seed'] for r in records}),512)
        self.assertTrue(all(r['required']==r['observed'] for r in records))
        self.assertEqual([sum(r['recovered'] for r in records if r['case']==k) for k in range(8)],
                         [64,64,0,64,0,0,0,0])
        self.assertEqual(sum(r['previous']==r['observed'] for r in records),320)
        self.assertEqual((records[0]['seed'],records[0]['previous'],records[0]['observed']),
                         ('15a3','812051e0','802051e2'))
        trace=runner.reference('kv260-host').read_bytes()
        with self.assertRaisesRegex(ValueError,'Wrong per-seed'):
            host_probe.check_recovery(trace,self.rows.replace(b'812051e0',b'812051e1',1),lambda p:None)
        with self.assertRaisesRegex(ValueError,'Wrong recovery counts or senses'):
            host_probe.check_recovery(trace,self.rows,lambda p:'0'*64)
