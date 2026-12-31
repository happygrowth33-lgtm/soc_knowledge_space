"""Keep hardware, physical, and simulation evidence scoped to the exact ECO11 cut."""
import hashlib
import sqlite3
import unittest

from tools.engineering.history import ROOT


class EvidenceLineage(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((ROOT / "db/soc.sqlite").as_uri() + "?mode=ro", uri=True)
        self.addCleanup(self.db.close)

    def rows(self, query):
        return self.db.execute(query).fetchall()

    def test_synthesis_and_rebuild_reasons(self):
        self.assertEqual(self.rows("""SELECT count(*),count(DISTINCT recipe),count(DISTINCT version),
            count(DISTINCT netlist_sha256),count(DISTINCT build_sha256),count(detailed_drc)
            FROM eng_parent_history WHERE batch='eco11'
            AND ss_setup_ps<0 AND ff_setup_ps<0 AND ss_hold_ps<0 AND ff_hold_ps<0"""),
            [(18, 13, 7, 7, 18, 0)])
        self.assertEqual(self.rows("""SELECT start_reason,count(*),sum(in_candidate)
            FROM eng_parent_lineage WHERE batch='eco11' GROUP BY start_reason ORDER BY start_reason"""),
            [('RTL change', 9, 0), ('physical experiment', 2, 0),
             ('physical restart', 5, 0), ('remapped identical logic', 2, 0)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_parent_synthesis
            WHERE build LIKE 'eco11-%'"""), [(20,)])
        self.assertEqual(self.rows("""SELECT count(*) FROM eng_parent_lineage l
            JOIN eng_parent_step s ON s.build=l.resumed_from AND s.stage=l.restart_stage
            JOIN eng_member m ON m.archive=s.archive AND m.path=s.odb AND m.sha256=l.restart_sha256
            JOIN eng_parent_lineage p ON p.build=l.resumed_from AND p.netlist_sha256=l.netlist_sha256
            WHERE l.batch='eco11' AND l.restart_stage='placed'"""), [(5,)])
        for table, count in [('step', 93), ('connectivity', 17), ('timing_path', 36)]:
            self.assertEqual(self.rows("SELECT count(*) FROM eng_parent_" + table +
                                       " WHERE build LIKE 'eco11-%'"), [(count,)])
        self.assertEqual(self.rows("""SELECT baseline,mapped_delta,overflow_delta,round(ss_setup_delta_ps,3)
            FROM eng_parent_comparison WHERE candidate='eco11-combo-drain'"""),
            [('eco11-combo-data', 306, 921071, -2458.933)])

    def test_local_capture_and_simulated_scheduler(self):
        self.assertEqual(self.rows("""SELECT b.capture,count(*),sum(a.sha256<>b.sha256)
            FROM eng_parent_checkout_file a JOIN eng_parent_checkout_file b USING(path)
            WHERE a.capture='ECO11' AND b.capture IN ('ECO10','SDD-adbdae87')
            GROUP BY b.capture ORDER BY b.capture"""), [('ECO10', 28, 1), ('SDD-adbdae87', 28, 7)])
        digest = hashlib.sha256((ROOT / 'engineering/gds/eco11/hbf_wr_pln.sv').read_bytes()).hexdigest()
        self.assertEqual(self.rows("""SELECT label,expected FROM eng_parent_checkout_review
            WHERE capture='ECO11' AND path='rtl/hbf/hbf_wr_pln.sv' AND comparison='same'
            AND label IN ('eco11-drain','eco11-sim-drain-write') ORDER BY label"""),
            [('eco11-drain', digest), ('eco11-sim-drain-write', digest)])
        self.assertEqual(self.rows("""SELECT count(*),sum(passed),sum(failed),sum(tests)
            FROM eng_eco11_regression"""), [(12, 515, 5, 520)])
        self.assertEqual(self.rows("""SELECT count(DISTINCT seed),count(DISTINCT version),sum(passed),
            sum(failed),min(overhead_cycles),max(overhead_cycles),min(bound_cycles),max(bound_cycles)
            FROM eng_eco11_scheduler"""), [(6, 1, 276, 0, 146, 170, 200, 200)])
        self.assertEqual(self.rows("""SELECT test FROM eng_eco11_failure
            WHERE attempt='eco11-sdd-read'"""), [('anything',)])

    def test_power_reports_keep_stage_and_activity_warnings(self):
        self.assertEqual(self.rows("""SELECT count(*),sum(p.stage='extracted'),
            sum(p.power_warning LIKE '%STA-2402%'),sum(p.power_warning LIKE '%STA-2403%')
            FROM eng_parent_power_report p JOIN eng_member m
            ON m.archive=p.archive AND m.path=p.report AND m.sha256=p.sha256
            WHERE p.build LIKE 'eco11-%' AND p.activity='vectorless'"""), [(38, 2, 38, 18)])

    def test_timing_does_not_qualify_the_board_result(self):
        self.assertEqual(self.rows("""SELECT a.id,a.outcome,i.setup_ns,i.hold_ns,i.drc,i.routing_errors
            FROM eng_attempt a JOIN eng_fpga_implementation i ON i.job=a.id
            WHERE a.id IN ('KV-016','KV-017') ORDER BY a.id"""),
            [('KV-016', 'pass', 6.684, 0.017, 0, 0), ('KV-017', 'failed', 6.529, 0.019, 0, 0)])

    def test_streams_and_independent_design_rule_checks(self):
        self.assertEqual(self.rows("""SELECT channels,total,added,drawn,remaining,fully_routed,signoff
            FROM eng_upper_revision u JOIN eng_stream_digest d ON d.revision=u.predecessor
            JOIN eng_member m ON m.archive=u.archive AND m.path=u.member AND m.sha256=u.sha256
            WHERE u.revision='ECO11' AND d.sha256=u.base"""), [(16, 54008, 12714, 34544, 19464, 0, 0)])
        self.assertEqual(self.rows("""SELECT p.revision,p.stage,count(*) FROM eng_upper_ancestry u
            JOIN eng_candidate_parent p ON u.predecessor=p.revision
            WHERE u.revision='ECO11' GROUP BY p.revision,p.stage ORDER BY p.stage"""),
            [('ECO8', 'cts', 2), ('ECO8', 'routed', 1)])
        self.assertEqual(self.rows("""SELECT router_drc,rules_checked,violations,latchup,wire_markers,
            connected,crumbs,in_base_die,signoff FROM eng_adapter_stream
            WHERE build='eco11-adapter-syncadapter'"""), [(0, 266, 301081, 256953, 14706, 1, 1, 0, 0)])
        self.assertEqual(self.rows("""SELECT corner,setup_ps,hold_ps,drc_markers FROM eng_adapter_extraction
            WHERE build='eco11-adapter-syncadapter' ORDER BY corner"""),
            [('FF', -377.278, -36.891, 0), ('SS', -1769.841, -162.091, 0)])
