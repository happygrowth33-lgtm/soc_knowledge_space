"""Keep physical-only adapter changes and independent layout checks separate from RTL changes."""
import sqlite3
import unittest

from tools.engineering.adapter12 import ARCHIVE, BASE, BUILD
from tools.engineering.history import ROOT


class AdapterTap(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((ROOT / 'db/soc.sqlite').as_uri() + '?mode=ro', uri=True)
        self.addCleanup(self.db.close)

    def test_shared_synthesis_and_distinct_runs(self):
        self.assertEqual(self.db.execute("""SELECT count(DISTINCT h.version),count(DISTINCT h.netlist_sha256),
            count(DISTINCT i.mapped_by),count(DISTINCT i.placement_sha256),count(DISTINCT e.constraints_sha256),
            count(DISTINCT h.recipe),count(DISTINCT h.build_sha256),min(h.period_ps),max(h.period_ps)
            FROM eng_parent_history h JOIN eng_parent_inputs i USING(build)
            JOIN eng_parent_estimate e USING(build) WHERE h.build IN (?,?)""", (BASE, BUILD)).fetchone(),
            (1, 1, 1, 1, 1, 2, 2, 950, 950))
        self.assertEqual(self.db.execute("""SELECT count(*),min(instances),max(instances) FROM eng_parent_step
            WHERE build=?""", (BUILD,)).fetchone(), (8, 68455, 702091))

    def test_independent_checks_and_scope(self):
        self.assertEqual(self.db.execute("""SELECT t.baseline,t.taps,t.fillers,t.components,s.std_cells,
            t.nmos_farthest_um,t.pmos_farthest_um,s.router_drc,s.latchup,s.violations,s.wire_markers,
            s.connected,s.crumbs,s.in_base_die,s.signoff
            FROM eng_adapter_tap t JOIN eng_adapter_stream s USING(build)
            JOIN eng_member m ON m.archive=s.archive AND m.path=s.member AND m.sha256=s.sha256
            WHERE t.build=? AND s.archive=?""", (BUILD, ARCHIVE)).fetchone(),
            (BASE, 6173, 623247, 702091, 72655, 9.96, 9.96, 0, 0, 37594, 14749, 1, 2, 0, 0))
        self.assertEqual(self.db.execute("""SELECT count(*),sum(markers),sum(wire_markers)
            FROM eng_adapter_rule WHERE build=? AND markers>0""", (BUILD,)).fetchone(), (12, 37594, 14749))

    def test_extracted_timing_and_power(self):
        self.assertEqual(self.db.execute("""SELECT corner,setup_ps,hold_ps,violations,power_mw,grid_vdd,grid_vss
            FROM eng_adapter_extraction WHERE build=? ORDER BY corner""", (BUILD,)).fetchall(),
            [('FF', -404.144, -32.186, 0, 89.7, 'OK', 'OK'), ('SS', -1940.369, -166.194, 181, 74.6, 'OK', 'OK')])
        self.assertEqual(self.db.execute("""SELECT count(*) FROM eng_parent_power_report
            WHERE build=? AND activity='vectorless' AND power_warning='STA-2402'""", (BUILD,)).fetchone(), (4,))


class AdapterTree(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((ROOT / 'db/soc.sqlite').as_uri() + '?mode=ro', uri=True)
        self.addCleanup(self.db.close)

    def test_control_tree_restart_and_pre_repair_proof(self):
        self.assertEqual(self.db.execute("""SELECT t.parent,t.restart_stage,t.version=b.version,
               t.netlist_sha256=b.netlist_sha256,t.recipe<>b.recipe,t.restart_sha256=m.sha256,
               c.buffers,c.signals,c.terminals,t.overflow
            FROM eng_parent_history t JOIN eng_parent_history b ON b.build=t.parent
            JOIN eng_parent_connectivity c ON c.build=t.build
            JOIN eng_parent_step s ON s.build=t.parent AND s.stage=t.restart_stage
            JOIN eng_member m ON m.archive=s.archive AND m.path=s.odb
            WHERE t.build='eco12-adapter-tree'""").fetchone(),
            (BUILD, 'placed', 1, 1, 1, 1, 4020, 68453, 209452, 0))
        self.assertEqual(self.db.execute("""SELECT count(*),sum(sinks),sum(buffers),sum(bypass)
            FROM eng_adapter_tree WHERE build='eco12-adapter-tree'""").fetchone(), (24, 27171, 4020, 3))

    def test_timing_tradeoff_is_preserved(self):
        self.assertEqual(self.db.execute("""SELECT t.corner,round(t.setup_ps-b.setup_ps,3),
            round(t.hold_ps-b.hold_ps,3),t.drc_markers,b.drc_markers
            FROM eng_adapter_extraction t JOIN eng_adapter_extraction b USING(corner)
            WHERE t.build='eco12-adapter-tree' AND b.build=? ORDER BY t.corner""", (BUILD,)).fetchall(),
            [('FF', 135.267, -2.166, 1, 0), ('SS', 1193.433, -11.453, 1, 0)])
        self.assertEqual(self.db.execute("""SELECT count(*),sum(t.buffers<b.buffers),sum(t.slack_ps>b.slack_ps)
            FROM eng_adapter_path t JOIN eng_adapter_path b USING(experiment,corner)
            WHERE t.build='eco12-adapter-tree' AND b.build=?""", (BUILD,)).fetchone(), (2, 2, 2))

    def test_control_tree_gds_scope(self):
        self.assertEqual(self.db.execute("""SELECT s.std_cells,t.taps,t.fillers,s.connected,s.crumbs,
            s.latchup,s.router_drc,s.violations,s.in_base_die,s.signoff
            FROM eng_adapter_stream s JOIN eng_adapter_tap t USING(build)
            WHERE s.build='eco12-adapter-tree'""").fetchone(),
            (72138, 6173, 610766, 1, 3, 0, 1, 38372, 0, 0))


class AdapterHold(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect((ROOT / 'db/soc.sqlite').as_uri() + '?mode=ro', uri=True)
        self.addCleanup(self.db.close)

    def test_hold_restart_and_proof(self):
        self.assertEqual(self.db.execute("""SELECT h.baseline,h.buffers,h.placement_violators,h.signals,h.terminals,
            e.restart_stage,e.restart_sha256=m.sha256,p.instances-s.instances,length(h.digest)
            FROM eng_adapter_hold h JOIN eng_parent_run e USING(build)
            JOIN eng_parent_step s ON s.build=h.baseline AND s.stage=e.restart_stage
            JOIN eng_parent_step p ON p.build=h.build AND p.stage='hold'
            JOIN eng_member m ON m.archive=s.archive AND m.path=s.odb
            WHERE h.build='eco12-adapter-hold'""").fetchone(),
            ('eco12-adapter-tree', 5595, 4873, 68453, 209452, 'cts', 1, 5595, 64))
        self.assertEqual(self.db.execute("""SELECT a.version=b.version,a.netlist_sha256=b.netlist_sha256,
            a.build_sha256<>b.build_sha256,a.period_ps,a.overflow
            FROM eng_parent_history a JOIN eng_parent_history b ON b.build=a.parent
            WHERE a.build='eco12-adapter-hold'""").fetchone(), (1, 1, 1, 950, 0))

    def test_hold_gds_and_adjacent_terminal_check(self):
        self.assertEqual(self.db.execute("""SELECT t.taps,t.fillers,s.std_cells,s.router_drc,s.violations,s.latchup,
            s.connected,s.crumbs,s.in_base_die,s.signoff FROM eng_adapter_stream s
            JOIN eng_adapter_tap t USING(build) WHERE s.build='eco12-adapter-hold'""").fetchone(),
            (6173, 591732, 77733, 0, 39018, 0, 1, 1, 0, 0))
        self.assertEqual(self.db.execute("""SELECT m4_x_min_nm,m4_y_min_nm,m4_x_max_nm,m4_y_max_nm
            FROM eng_adapter_hold WHERE build='eco12-adapter-hold'""").fetchone(), (235296, 54912, 235320, 54936))

    def test_hold_times_in_each_corner(self):
        self.assertEqual(self.db.execute("""SELECT corner,setup_ps,hold_ps,grid_vdd,grid_vss
            FROM eng_adapter_extraction WHERE build='eco12-adapter-hold' ORDER BY corner""").fetchall(),
            [('FF', -271.663, -31.956, 'OK', 'OK'), ('SS', -781.658, -120.715, 'OK', 'OK')])
        self.assertEqual(self.db.execute("""SELECT count(*),count(DISTINCT corner),count(DISTINCT build)
            FROM eng_adapter_path WHERE experiment='eco12-adapter-hold'""").fetchone(), (4, 2, 2))
