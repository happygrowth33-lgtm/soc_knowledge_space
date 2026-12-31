"""Version and evidence boundaries for the ECO8 parent experiments."""
from pathlib import Path
import sqlite3
import unittest
from tools.context import collect
from tools.engineering.runner import bank_compare

ROOT=Path(__file__).resolve().parents[1]


class ParentHistoryTest(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro',uri=True)
        self.addCleanup(self.db.close)

    def rows(self,sql):
        return list(self.db.execute(sql))

    def test_affected_scope(self):
        self.assertEqual(self.rows("""SELECT block,generation,mapped_cells FROM eng_parent_model
                          WHERE generation IN ('ECO7','ECO8') ORDER BY block,generation"""),[
            ('hbf_dat','ECO7',82394),('hbf_dat','ECO8',83727),('hbf_rd_core','ECO7',61679),
            ('hbf_rd_core','ECO8',62065),('ucie_adapter_wrap','ECO7',62367)])
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT path) FROM eng_parent_change
                          WHERE path LIKE 'rtl/%' AND version IN
                          (SELECT version FROM eng_parent_model WHERE generation='ECO8')"""),[(4,4)])
        self.assertEqual(self.rows("""SELECT v.label,p.stage,p.build IS NULL FROM eng_candidate_parent p
                          JOIN rtl_version v ON p.version=v.id ORDER BY v.label"""),
                          [('eco7-adapter','routed',1),('eco8-data','cts',0),('eco8-read','cts',0)])

    def test_snapshot_comparison(self):
        self.assertEqual(self.rows("""SELECT label,verified_inputs,compared_inputs,changed_inputs,outside_snapshot
                    FROM eng_parent_review s JOIN rtl_version v ON s.version=v.id
                    WHERE label IN ('eco8-data','eco8-read') ORDER BY label"""),
                    [('eco8-data',19,17,3,2),('eco8-read',10,7,2,3)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_history
                    WHERE label IN ('eco8-data','eco8-read') AND inputs_vs_snapshot='different'
                    AND placed_logic>0 AND layout_cells IS NULL AND build LIKE 'eco8-%'"""),[(20,)])

    def test_replay_identity(self):
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT build_sha256),count(DISTINCT recipe),
             count(DISTINCT netlist_sha256),count(replay_of),count(guide_odb),count(detailed_drc)
             FROM eng_parent_history WHERE status='congested' AND batch IN ('initial','rerun')"""),[(30,30,14,4,9,24,0)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_parent_history a JOIN eng_parent_history b
             ON a.replay_of=b.build AND a.build_sha256<>b.build_sha256 AND a.recipe=b.recipe
             AND a.version=b.version AND a.overflow=b.overflow AND a.ff_hold_ps=b.ff_hold_ps
             AND a.ss_setup_ps=b.ss_setup_ps"""),[(9,)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_parent_run r JOIN eng_parent_step s
             ON s.build=r.parent AND s.stage=r.restart_stage JOIN eng_member p
             ON p.archive=s.archive AND p.path=s.odb AND p.sha256=r.restart_sha256
             WHERE r.batch IN ('initial','rerun')"""),[(18,)])
        self.assertEqual(self.rows("SELECT count(*) FROM eng_parent_connectivity WHERE build LIKE 'eco8-%'"),[(6,)])
        self.assertEqual(self.rows("SELECT count(*) FROM eng_parent_estimate WHERE build LIKE 'eco8-%'"),[(60,)])
        self.assertEqual(self.rows("SELECT count(*) FROM eng_parent_comparison WHERE candidate LIKE 'eco8-%'"),[(7,)])
        self.assertEqual(self.rows("""SELECT block,overflow_delta,round(ss_setup_delta_ps,3)
             FROM eng_parent_comparison WHERE candidate LIKE '%branch20%' ORDER BY block"""),
             [('hbf_dat',-306906,2095.628),('hbf_rd_core',235293,-1624.886)])

    def test_component_check_does_not_promote_requirements(self):
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT board_job),max(passed)
                         FROM eng_parent_check WHERE test='KV260' AND board_job='KV-014'"""),[(2,1,32768)])
        self.assertEqual(self.rows("SELECT count(*) FROM fpga_status WHERE fpga_status!='No board record'"),[(12,)])
        self.assertEqual(self.rows('SELECT open_per_channel,fully_routed,signoff FROM eng_candidate_layout'),[(40895,0,0)])
        raw=(ROOT/'wiki/evidence/eco8/board.log').read_bytes()
        self.assertEqual(self.rows("SELECT proof_sha256 FROM eng_attempt WHERE id='KV-014'"),[(bank_compare(raw),)])
        for invalid in (raw.replace(b'BOOT_UNCHANGED',b''),raw.replace(b'BANK_CASE',b'SKIP',1)):
            with self.assertRaises(ValueError):
                bank_compare(invalid)

    def test_reverse_lookup(self):
        digest=self.rows("SELECT netlist_sha256 FROM eng_parent_history WHERE label='eco8-read' LIMIT 1")[0][0]
        for key in (digest,'rtl/hbf/hbf_rd_fill.sv','eco8-rerun-branch20-banks-read','KV-014'):
            items=collect(self.db,key,True)['requirements']
            read=next(i for i in items if i['id']=='need/read_status')
            self.assertTrue(any(x['label']=='eco8-read' for x in read['parent_pnr']))
            self.assertTrue(any(x['board_job']=='KV-014' for x in read['parent_checks']))
            self.assertTrue(any(x['stage']=='cts' for x in read['candidate_layouts']))
