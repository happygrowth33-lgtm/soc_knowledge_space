"""A source change, a change to the physical recipe and a restart are different decisions."""
import json
import sqlite3
import unittest
from tools.engineering.history import ROOT


class ParentReruns(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro',uri=True)
        self.addCleanup(self.db.close)

    def rows(self,sql):
        return self.db.execute(sql).fetchall()

    def test_physical_controls_have_the_same_rtl_and_netlist(self):
        self.assertEqual(self.rows("""SELECT r.arm,r.start_reason,r.restart_stage,count(*),
                 sum(r.same_rtl),sum(r.same_netlist),sum(r.in_candidate),count(DISTINCT b.build_sha256)
              FROM eng_parent_rerun r JOIN eng_parent_history b USING(build)
              WHERE r.batch='eco12' AND r.arm IN ('libaware','resize') GROUP BY 1,2,3 ORDER BY 1"""),
              [('libaware','physical experiment',None,4,4,4,0,4),
               ('resize','physical restart','branched',4,4,4,0,4)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_parent_lineage l
              JOIN eng_parent_step s ON s.build=l.resumed_from AND s.stage=l.restart_stage
              JOIN eng_member m ON m.archive=s.archive AND m.path=s.odb AND m.sha256=l.restart_sha256
              JOIN eng_parent_lineage p ON p.build=l.resumed_from
              WHERE l.batch='eco12' AND l.arm='resize' AND l.version=p.version
              AND l.netlist_sha256=p.netlist_sha256 AND l.recipe<>p.recipe"""),[(4,)])
        self.assertEqual(self.rows("""SELECT arm,count(*) FROM eng_parent_history h
              JOIN eng_parent_inputs i USING(build) JOIN eng_parent_synthesis s ON s.build=i.mapped_by
              AND s.version=h.version AND s.netlist_sha256=h.netlist_sha256
              WHERE h.batch='eco12' AND arm IN ('libaware','resize') AND h.overflow>0
              AND max(h.ss_setup_ps,h.ss_hold_ps,h.ff_setup_ps,h.ff_hold_ps)<0
              AND h.detailed_drc IS NULL GROUP BY arm ORDER BY arm"""),[('libaware',4),('resize',4)])

    def test_placement_and_resize_are_different_tradeoffs(self):
        self.assertEqual(self.rows("""SELECT build,reference_run,overflow_delta,ss_setup_delta_ps
             FROM eng_parent_rerun WHERE build IN ('eco12-libaware-data','eco12-resize-data')
             ORDER BY build"""),[
                ('eco12-libaware-data','eco11-combo-data',-475619,234.24),
                ('eco12-resize-data','eco11-combo-data',627806,1852.009)])
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT build),sum(timed_pins)
             FROM eng_parent_macro_timing t JOIN eng_member m ON m.archive=t.archive AND m.path=t.liberty
             WHERE build LIKE 'eco12-libaware-%' AND t.setup_groups>0 AND t.clock_to_q_groups>0"""),
             [(18,4,30922)])
        self.assertEqual(self.rows("""SELECT r.build,r.inserted,r.changed_cells FROM eng_parent_repair r
             JOIN eng_parent_connectivity c USING(build)
             WHERE r.build LIKE 'eco12-resize-%' AND c.buffers=r.inserted AND c.terminals>c.signals
             AND r.stage='resized' AND r.source_def<>r.result_def ORDER BY r.build"""),[
             ('eco12-resize-baseline',75450,9083),('eco12-resize-data',25531,4015),
             ('eco12-resize-drain',38535,6291),('eco12-resize-syncdata',24215,3604)])

    def test_power_and_checkpoints_have_restorable_sources(self):
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT p.build),count(p.power_warning)
            FROM eng_parent_power_report p JOIN eng_parent_history h USING(build)
            JOIN eng_member m ON m.archive=p.archive AND m.path=p.report AND m.sha256=p.sha256
            WHERE h.batch='eco12' AND h.arm IN ('libaware','resize')
            AND p.stage='global route' AND p.activity='vectorless'"""),[(16,8,16)])
        self.assertEqual(self.rows("""SELECT h.arm,count(*),count(DISTINCT s.archive)
            FROM eng_parent_step s JOIN eng_parent_history h USING(build)
            JOIN eng_member m ON m.archive=s.archive AND m.path=s.odb
            JOIN eng_member d ON d.archive=s.archive AND d.path=s.layout_def
            WHERE h.batch='eco12' AND h.arm IN ('libaware','resize') GROUP BY h.arm ORDER BY h.arm"""),
            [('libaware',24,4),('resize',12,4)])
        runs=json.loads((ROOT/'wiki/evidence/eco12/runs.json').read_text())
        for r in runs:
            self.assertEqual(self.db.execute('SELECT recipe FROM eng_parent_history WHERE build=?',
                                             (r['id'],)).fetchone(),(r['recipe'],))

    def test_refresh_is_scoped_to_the_observed_paths(self):
        self.assertEqual(self.rows("""SELECT b.capture,count(*),sum(a.sha256<>b.sha256)
              FROM eng_parent_checkout_file a JOIN eng_parent_checkout_file b USING(path)
              WHERE a.capture='ECO12' AND b.capture IN ('ECO11','SDD-adbdae87')
              GROUP BY b.capture ORDER BY b.capture"""), [('ECO11',28,0),('SDD-adbdae87',28,7)])
        self.assertEqual(self.rows("""SELECT count(*),sum(r.same_rtl),sum(r.same_netlist),
                  sum(c.constraints_sha256=p.constraints_sha256),sum(r.in_candidate)
              FROM eng_parent_rerun r JOIN eng_parent_estimate c USING(build)
              JOIN eng_parent_estimate p ON p.build=r.reference_run AND p.corner=c.corner
              WHERE r.batch='eco12' AND r.arm IN ('resize','libaware','spread')"""),
              [(24,24,24,24,0)])
        self.assertEqual(self.rows("""SELECT count(*),sum(s.moved),sum(r.overflow_delta<0)
              FROM eng_parent_spread s JOIN eng_parent_rerun r USING(build)
              JOIN eng_parent_lineage l USING(build)
              WHERE r.reference_run LIKE 'eco12-resize-%' AND l.resumed_from LIKE 'eco11-%'
              AND l.restart_stage='branched'"""), [(4,257002,4)])

    def test_routing_only_replays_do_not_inherit_prior_sta(self):
        self.assertEqual(self.rows("""SELECT r.build,r.overflow_delta,r.ss_setup_delta_ps
              FROM eng_parent_rerun r JOIN eng_parent_history h USING(build)
              JOIN eng_parent_history src ON src.build=r.reference_run AND src.nets=h.nets
              JOIN eng_parent_step s ON s.build=src.build AND s.stage='cts'
              JOIN eng_member m ON m.archive=s.archive AND m.path=s.odb AND m.sha256=r.restart_sha256
              WHERE r.arm='negotiate' AND r.block='hbf_dat' AND h.iterations=12 AND r.cell_delta=0
              AND r.same_rtl AND r.same_netlist AND r.restart_stage='cts' ORDER BY r.build"""),[
              ('eco12-negotiate-data',-14323,-9328.533),
              ('eco12-negotiate-drain',90116,-15641.002),
              ('eco12-negotiate-syncdata',-34872,-4962.271)])
