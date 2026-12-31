"""Cross-check component scope, paired P&R and failed regression retention."""
import sqlite3
import tempfile
import unittest
from pathlib import Path

from tools.context import collect
from tools.engineering.impact import impact
from tools.engineering.runner import compare

ROOT=Path(__file__).resolve().parents[1]


class ParentLineageTest(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro',uri=True)
        self.addCleanup(self.db.close)

    def rows(self,sql):
        return list(self.db.execute(sql))

    def test_independent_builds(self):
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT build_sha256),count(DISTINCT version),
                        count(DISTINCT netlist_sha256),count(DISTINCT recipe),count(detailed_drc)
                        FROM eng_parent_history WHERE batch='eco9' AND status='congested'"""),
                         [(16,16,4,4,8,0)])
        self.assertEqual(dict(self.rows("""SELECT start_reason,count(*) FROM eng_parent_lineage
                            WHERE batch='eco9' AND in_candidate=0 GROUP BY start_reason""")),
                         {'physical restart':12,'unchanged RTL control':2,'RTL change':2})
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT c.recipe)
                      FROM eng_parent_comparison c JOIN eng_parent_history a ON a.build=c.baseline
                      JOIN eng_parent_history b ON b.build=c.candidate
                      WHERE a.label='eco8-read' AND b.batch='eco9' AND a.arm=b.arm
                        AND a.netlist_sha256<>b.netlist_sha256 AND a.recipe=b.recipe"""),[(8,4)])
        self.assertEqual(self.rows("""SELECT round(ss_setup_delta_ps,3),overflow_delta FROM eng_parent_comparison
                                      WHERE candidate='eco9-dense-reset'"""),[(314.535,-72190)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_parent_history r JOIN eng_parent_history p
            ON r.parent=p.build AND r.version=p.version AND r.netlist_sha256=p.netlist_sha256
            JOIN eng_parent_step s ON s.build=p.build AND r.restart_stage=s.stage
            JOIN eng_member a ON a.archive=s.archive AND a.path=s.odb AND a.sha256=r.restart_sha256
            WHERE r.batch='eco9' AND r.restart_stage='placed'"""),[(12,)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_parent_timing_path WHERE build LIKE 'eco9-%' AND setup_tns_ps<0
                    AND hold_tns_ps<0 AND startpoint IS NOT NULL AND endpoint IS NOT NULL"""),[(32,)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_parent_connectivity WHERE build LIKE 'eco9-%'
                                       AND terminals>100000"""),[(16,)])

    def test_checker_revision(self):
        self.assertEqual(self.rows("""SELECT current,status,count(*) FROM eng_parent_test_history
                                      GROUP BY current,status ORDER BY current,status"""),
                         [(0,'failed',2),(0,'passed',3),(1,'passed',5)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_parent_test_history a JOIN eng_parent_test_history b
                    ON a.attempt=b.supersedes AND a.command=b.command AND a.version=b.version
                    AND a.checker_sha256<>b.checker_sha256 WHERE b.current AND b.passed=30"""),[(5,)])
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT trace_sha256),count(DISTINCT nand_sha256)
                            FROM eng_parent_test_history WHERE current GROUP BY command ORDER BY command"""),
                         [(2,1,1),(3,1,1)])
        self.assertEqual(self.rows("SELECT count(*) FROM eng_candidate_parent WHERE build LIKE 'eco9-%'"),[(0,)])

    def test_region_probe(self):
        raw=(ROOT/'wiki/evidence/eco9/board.log').read_bytes()
        key='kv260-region'
        self.assertEqual(self.rows("SELECT proof_sha256 FROM eng_attempt WHERE id='KV-015'"),
                         [(compare(raw,True,key),)])
        for token in (b'BOOT_UNCHANGED',b'RESTORED',b'PACKAGE_REMOVED',b'REGION_CASE',b'check_steps=32768'):
            with self.assertRaises(ValueError):
                compare(raw.replace(token,b'missing',1),True,key)
        with self.assertRaises(ValueError):
            compare(raw,True,'kv260-banks')
        self.assertEqual(self.rows("""SELECT label,unit FROM eng_parent_check JOIN rtl_version ON version=id
                                 WHERE board_job='KV-015' ORDER BY label"""),
                         [('eco9-lanes','check steps'),('eco9-reset','check steps')])

    def test_version_lookup_and_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            design=Path(tmp)
            core=design/'rtl/hbf/hbf_rd_core.sv'
            core.parent.mkdir(parents=True)
            core.write_bytes((ROOT/'engineering/gds/eco9'/core.name).read_bytes())
            r=impact(self.db,'eco9-reset',design)
            self.assertEqual(r['matched'],['rtl/hbf/hbf_rd_core.sv'])
            self.assertEqual((len(r['missing']),len(r['outside_rtl'])),(6,3))
            earlier=impact(self.db,'eco8-read',design)
            self.assertEqual(earlier['changed'][0]['path'],'rtl/hbf/hbf_rd_core.sv')
            self.assertIn('need/read_status',earlier['requirements'])
        retry=collect(self.db,'nand/N30',True)['requirements'][0]
        self.assertEqual(len(retry['parent_regressions']),4)
        self.assertTrue(all(x['scenario'] and 'PL_LG=5' in x['command'] for x in retry['parent_regressions']))
        self.assertFalse(any(x['board_job']=='KV-015' for x in retry['parent_checks']))
        for key in ('KV-015','eco9-final-run','eco9-dense-reset'):
            rows=collect(self.db,key,True)['requirements']
            item=next(x for x in rows if x['id']=='need/read_status')
            self.assertTrue(any(x['board_job']=='KV-015' for x in item['parent_checks']))
            self.assertTrue(any(x['attempt']=='eco9-final-run' for x in item['parent_regressions']))
            self.assertTrue(any(x['build']=='eco9-dense-reset' and x['restart_stage']=='placed'
                                and not x['in_candidate'] for x in item['parent_pnr']))
