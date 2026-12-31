"""Scope, timing and source checks for the one-hot read-directory trial."""
import json
import sqlite3
import unittest
from tools.engineering import directory13 as sense
from tools.engineering.history import ROOT, sha


class SenseEvidence(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro', uri=True)
        self.addCleanup(self.db.close)

    def rows(self, sql, params=()):
        return self.db.execute(sql,params).fetchall()

    def member(self, archive, path):
        return self.rows('SELECT sha256 FROM eng_member WHERE archive=? AND path=?',(archive,path))[0][0]

    def test_standalone_build_has_one_source_change(self):
        host, candidate = self.rows("""SELECT version, mapped_sha256, gds_sha256, integration, signoff
            FROM eng_directory_status WHERE build IN (?,?) ORDER BY build""",(sense.HOST,sense.KEY))
        self.assertTrue(all(host[i] != candidate[i] for i in range(3)))
        self.assertEqual(candidate[3:],('standalone','not assessed'))
        self.assertEqual(self.rows("""SELECT path FROM rtl_file h JOIN rtl_file c USING(path)
                    WHERE h.version=? AND c.version=? AND h.sha256<>c.sha256""",(host[0],candidate[0])),
                    [(sense.DIRECTORY,)])
        self.assertEqual(self.rows('SELECT count(*) FROM eng_directory_restart WHERE build=?',(sense.KEY,)),[(0,)])
        self.assertEqual(self.rows('SELECT requirement FROM eng_build_scope WHERE build=? ORDER BY requirement',
                    (sense.KEY,)),[('nand/N30',),('need/read_status',),('need/retry',)])
        self.assertEqual(self.member(sense.ARC,sense.SUMMARY),sha(sense.EVIDENCE.read_bytes()))

    def test_rtl_and_gate_workloads_remain_separate(self):
        self.assertEqual(self.rows("""SELECT previous,selector_inputs,directed_cases,controller_seeds,
            controller_reads,controller_cycles FROM eng_directory_equivalence WHERE build=?""",(sense.KEY,)),
            [(sense.HOST,98,128,512,32768,169677)])
        self.assertEqual(self.rows("""SELECT sum(cases),sum(failures),sum(unknowns)
                    FROM eng_directory_replay WHERE build=?""",(sense.KEY,)),[(128,0,0)])
        self.assertEqual(self.rows("""SELECT count(*),sum(seeds),sum(completed_reads),sum(cycles),sum(passed)
                    FROM eng_directory_controller WHERE build=?""",(sense.KEY,)),[(8,512,32768,169677,8)])

    def test_frequency_and_input_regression(self):
        self.assertEqual(self.rows("""SELECT timing,worst_setup_ps,worst_hold_ps,max_electrical,route_drc,
              connected,wire_markers,routed_cells FROM eng_directory_status WHERE build=?""",(sense.KEY,)),
              [('open',-824.374,7.324,0,0,1,58,34779)])
        self.assertEqual(self.rows("""SELECT period_ps,min(setup_ps),sum(power_converged)
                    FROM eng_directory_corner WHERE build=? GROUP BY period_ps ORDER BY period_ps""",(sense.KEY,)),
                    [(900,-824.374,0),(3000,-26.374,0)])
        self.assertEqual(self.rows("""SELECT build,count(*),count(DISTINCT port_group) FROM eng_directory_input_path
                   WHERE archive=? GROUP BY build ORDER BY build""",(sense.ARC,)),[(sense.HOST,10,5),(sense.KEY,10,5)])
        self.assertEqual(self.rows("""SELECT build,startpoint,setup_ps FROM eng_directory_input_path
                   WHERE archive=? AND corner='SS' AND port_group='np_idle' ORDER BY build""",(sense.ARC,)),
                   [(sense.HOST,'np_idle[7]',-725.337),(sense.KEY,'np_idle[6]',-824.374)])

    def test_reject_substituted_evidence(self):
        row = json.loads(sense.EVIDENCE.read_bytes())
        for check,arc,name in [(sense.verify_rtl,sense.ARC,'formal/miter.sv'),
                               (sense.verify_controller,sense.ARC,'controller/3/run.log'),
                               (sense.verify_inputs,sense.PREV,'ss/routed.spef'),
                               (sense.verify_inputs,sense.ARC,'route/inputs/ff/path0.rpt')]:
            path = 'route/'+name if arc == sense.PREV else name
            def altered(a,p):
                return '0'*64 if (a,p) == (arc,path) else self.member(a,p)
            with self.subTest(path=path), self.assertRaises(ValueError):
                check(lambda *args: None, altered, row)
