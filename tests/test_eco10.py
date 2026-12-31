"""Prevent cross-version reuse and false GDS or FPGA credit."""
import sqlite3
import unittest
from tools.context import collect
from tools.engineering.history import ROOT
from tools.engineering.runner import compare


class PhysicalTrials(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro',uri=True)
        self.addCleanup(self.db.close)

    def rows(self,sql):
        return list(self.db.execute(sql))

    def test_source_versions_and_restarts(self):
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT version),count(DISTINCT netlist_sha256),
              count(DISTINCT build_sha256),count(DISTINCT recipe),count(detailed_drc)
              FROM eng_parent_history WHERE batch='eco10' AND status='congested'"""),[(18,3,3,18,11,0)])
        self.assertEqual(self.rows("""SELECT start_reason,count(*),sum(in_candidate),count(matched_rtl_baseline)
              FROM eng_parent_lineage WHERE batch='eco10' GROUP BY start_reason ORDER BY start_reason"""),
              [('physical experiment',17,0,7),('physical restart',1,0,0)])
        self.assertEqual(self.rows("""SELECT p.reference_run,p.overflow_delta,round(p.ss_setup_delta_ps,3)
              FROM eng_parent_physical_delta p JOIN eng_parent_run r USING(build)
              JOIN eng_parent_step s ON s.build=p.reference_run AND s.stage=r.restart_stage
              JOIN eng_member m ON m.archive=s.archive AND m.path=s.odb AND m.sha256=r.restart_sha256
              WHERE p.build='eco10-iterate-data'"""),[('eco10-tile-data',41706,-2191.072)])
        self.assertEqual(self.rows("""SELECT count(*),sum(vdd='OK' AND vss='OK'),sum(narrow_rows_removed)
                                      FROM eng_parent_physical_delta WHERE build LIKE 'eco10-%'"""),[(18,8,4)])
        for table,n in [('step',103),('displacement',51),('timing_path',36),('connectivity',17)]:
            self.assertEqual(self.rows("SELECT count(*) FROM eng_parent_"+table+" WHERE build LIKE 'eco10-%'"),[(n,)])

    def test_observed_tree_and_review_snapshot_are_distinct(self):
        self.assertEqual(self.rows("""SELECT label,sum(comparison='same'),sum(comparison='changed')
              FROM eng_parent_checkout_review WHERE capture='ECO10'
              AND label IN ('eco8-read','eco8-data','eco9-reset','eco9-lanes','eco10-retry-probe')
              GROUP BY label ORDER BY label"""),
              [('eco10-retry-probe',2,0),('eco8-data',17,0),('eco8-read',7,0),
               ('eco9-lanes',5,2),('eco9-reset',6,1)])
        self.assertEqual(self.rows("""SELECT count(*),sum(a.sha256<>b.sha256)
              FROM eng_parent_checkout_file a JOIN eng_parent_checkout_file b USING(path)
              WHERE a.capture='ECO10' AND b.capture='SDD-adbdae87'"""),[(28,7)])
        self.assertEqual(self.rows("""SELECT path FROM eng_parent_checkout_review
              WHERE capture='SDD-adbdae87' AND label='eco10-retry-probe' AND comparison='changed'"""),
              [('rtl/hbf/hbf_rd_plane.sv',)])
        self.assertEqual(self.rows("""SELECT setup_ns,hold_ns,clb_luts,clb_registers,drc,routing_errors
              FROM eng_fpga_implementation WHERE job='KV-016'"""),[(6.684,0.017,940,1259,0,0)])

    def test_upper_layer_keeps_original_placements(self):
        row,=self.rows("""SELECT u.sha256,u.drawn,u.remaining,u.added,sum(p.added),u.signoff,u.fully_routed
             FROM eng_upper_revision u JOIN eng_upper_pair p USING(revision)
             JOIN eng_candidate_layout c ON u.predecessor=c.revision
             JOIN eng_member m ON c.archive=m.archive AND c.member=m.path AND m.sha256=u.base
             WHERE u.revision='ECO10' GROUP BY u.sha256""")
        self.assertEqual(row[1:],(21830,32178,8717,8717,0,0))
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_candidate_parent
                                     WHERE build LIKE 'eco10-%'"""),[(0,)])
        lookup=collect(self.db,row[0],False)['requirements']
        self.assertEqual({r['id'] for r in lookup},{x[0] for x in self.rows("SELECT requirement FROM eng_upper_scope WHERE revision='ECO10'")})
        self.assertTrue(lookup and all(any(u['revision']=='ECO10' and u['sha256']==row[0]
                                           for u in r['upper_revisions']) for r in lookup))

    def test_retry_probe_needs_full_log_and_firmware_restore(self):
        raw=(ROOT/'wiki/evidence/eco10/board.log').read_bytes()
        self.assertEqual(self.rows("SELECT proof_sha256 FROM eng_attempt WHERE id='KV-016' AND outcome='pass'"),
                         [(compare(raw,True,'kv260-retry'),)])
        for token in (b'RETRY_CASE',b'RESTORED',b'BOOT_UNCHANGED',b'PACKAGE_REMOVED'):
            with self.assertRaises(ValueError):
                compare(raw.replace(token,b'BAD',1),True,'kv260-retry')
        self.assertEqual({r['id'] for r in collect(self.db,'KV-016',False)['requirements']},
                         {'nand/N30','need/retry'})
