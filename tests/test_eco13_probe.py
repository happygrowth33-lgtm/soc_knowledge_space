"""Guard KV-019 against mixed RTL, reused traces and unsupported board claims."""
import json
import unittest
from collections import Counter

from tools.engineering import directory13, history, runner, sense_probe as probe


class DirectoryStimulus(unittest.TestCase):
    def test_every_plane_and_pattern(self):
        groups = Counter()
        total = 0
        for i in range(512):
            seed = (0x15a3 + i*0x9e37) & 0xffff
            group = (seed >> 7) & 3
            requests = list(probe.senses(seed))
            groups[group,seed & 31] += 1
            total += len(requests)
            self.assertEqual(requests[0][2:],(seed & 31,1,1))
            self.assertEqual(len(requests)-1,(1,4,6,8)[group])
            if group == 0:
                self.assertEqual(requests[1][2:],(seed & 31,0,(4,0,0,4)[(seed >> 5) & 3]))
            else:
                winners = [(r[2]-requests[0][2])%32 for r in requests[1:]]
                self.assertEqual(winners,sorted(set(winners)))
                self.assertNotIn(0,winners)
        self.assertEqual(total,2944)
        self.assertEqual(groups,{(g,p):4 for p in range(32) for g in range(4)})

    def test_first_seed_wraps_from_plane_29_to_plane_1(self):
        sequence = list(probe.senses(0x15a3))
        self.assertEqual([r[2] for r in sequence],[3,5,9,13,17,21,25,29,1])
        self.assertEqual(probe.signature(sequence),0x80206361)
        self.assertNotEqual(probe.signature(sequence[:-1]),0x80206361)


class DirectoryBoard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory = runner.reference(probe.BUILD).parent
        cls.raw = (cls.directory/'board.log').read_bytes()
        cls.job = json.loads((cls.directory/'kv260.json').read_bytes())
        cls.cases = (cls.directory/'xsim.log').read_bytes()
        cls.files = json.loads(directory13.EVIDENCE.read_bytes())['mapping']['sources']
        cls.members = {(rec['label'],p):h for rec in history.catalogs()
                       if rec['label'] in {probe.ARCHIVE,probe.PRIOR,directory13.ARC} for p,_,h in rec['members']}

    def digest(self,name):
        return self.members[probe.ARCHIVE,name]

    def test_pin_rtl_profile_and_all_five_design_files(self):
        def member(archive,path):
            return self.members[archive,path]
        inputs = probe.verify_sources(self.files,member)
        self.assertEqual(set(inputs),set(probe.SOURCES)|{'build.tcl','probe.sv','kv260_probe.v'})
        for path in self.files:
            with self.subTest(path=path), self.assertRaisesRegex(ValueError,'Directory sources'):
                probe.verify_sources({**self.files,path:'0'*64},member)
        with self.assertRaisesRegex(ValueError,'profile'):
            probe.verify_sources(self.files,lambda a,p: '0'*64 if p == 'fpga/fpga/probe.sv' else member(a,p))

    def test_dsp_trial_has_its_own_products_and_no_board_credit(self):
        def member(a,p):
            return self.members[a,p]
        inputs = probe.verify_sources(self.files,member)
        trial = probe.verify_prior(member,inputs,self.cases)
        self.assertFalse(trial['board_tested'])
        self.assertEqual(trial['summary']['drc'],3)
        self.assertNotEqual(trial['reports'][probe.IMAGE],self.job['input_sha256'])
        with self.assertRaisesRegex(ValueError,'mapping'):
            probe.verify_prior(member,dict(inputs,**{'build.tcl':trial['tcl']}),self.cases)
        with self.assertRaisesRegex(ValueError,'input differs'):
            probe.verify_prior(member,dict(inputs,**{'hbf_rr.sv':'0'*64}),self.cases)

    def test_implementation_and_image_match_the_board(self):
        inputs = probe.verify_sources(self.files,lambda a,p:self.members[a,p])
        summary = json.loads((self.directory/'fpga.json').read_bytes())
        package,_ = probe.verify_package(self.digest,inputs,self.job,summary)
        self.assertEqual(package[probe.IMAGE],self.job['input_sha256'])
        with self.assertRaisesRegex(ValueError,'manifest'):
            probe.verify_package(self.digest,dict(inputs,extra='0'*64),self.job,summary)
        with self.assertRaisesRegex(ValueError,'report'):
            probe.verify_package(self.digest,inputs,self.job,dict(summary,setup_ns=-0.01))
        with self.assertRaisesRegex(ValueError,'image'):
            probe.verify_package(self.digest,inputs,dict(self.job,input_sha256='0'*64),summary)

    def test_512_ordered_status_words_and_restoration(self):
        probe.verify_board(self.job,self.raw,self.cases,self.digest)
        self.assertEqual(len({s[-8:] for s in self.cases.splitlines()}),507)
        self.assertEqual(self.job['vectors_sha256'],runner.compare(self.raw,True,probe.BUILD))
        old = (self.directory.parent/'eco12/board.log').read_bytes()
        with self.assertRaises(ValueError):
            runner.compare(old,True,probe.BUILD)
        for marker in (self.job['input_sha256'].encode(),b'SENSE_IMAGE',b'BEFORE',b'LOADED',
                       b'80206361',b'RETRY_PASS',b'RESTORED',b'BOOT_UNCHANGED',b'PACKAGE_REMOVED'):
            with self.subTest(marker=marker), self.assertRaises(ValueError):
                runner.compare(self.raw.replace(marker,b'BAD',1),True,probe.BUILD)
        with self.assertRaises(ValueError):
            runner.compare(self.raw+b'\nHOST_IMAGE\n',True,probe.BUILD)

    def test_statuses_do_not_replace_raw_simulation_evidence(self):
        with self.assertRaisesRegex(ValueError,'signature'):
            probe.check_vectors(self.cases.replace(b'80206361',b'80206362',1),self.digest)
        for path in ('fpga/seeds.jsonl','fpga/reference/senses.log','fpga/monitor/grants.log',
                     'fpga/negative.log',probe.EVENTS,'fpga/portable/senses.log',probe.XSM+'senses.log'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                probe.check_vectors(self.cases,lambda p: '0'*64 if p==path else self.digest(p))
