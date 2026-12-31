"""Cell-only ECO19 recovers known pin locations and never recounts prior wires."""
import json
import unittest

from tools.engineering import overlay19
from tools.engineering.overlay12 import BASE


class CellCornerReplacement(unittest.TestCase):
    def read(self, key, revision='eco19'):
        return json.loads((BASE / revision / (key + '.json')).read_bytes())

    def check(self, c, gap):
        overlay19.check_coverage(c, gap, self.read('residual', 'eco18'),
                                 self.read('assembly', 'eco18'))

    def test_net_gain_and_all_endpoints(self):
        c = self.read('contacts')
        before = self.read('contacts', 'eco18')
        self.check(c, self.read('residual'))
        self.assertEqual(c['inserted'] - c['retired'], 205)
        self.assertEqual(c['nets'] - before['nets'], 205)
        self.assertEqual(c['pins'] - before['pins'], 784)
        self.assertEqual(c['pins'] - before['pins'], c['leaves'] - 2 * c['retired'])
        self.assertEqual(c['tree_nodes'] - c['tree_edges'], c['inserted'])
        self.assertEqual(c['leaves'] - 2 * c['inserted'], sum(c['junctions'].values()))

    def test_eco11_only_and_identical_pin_locations(self):
        movement = self.read('movement')
        self.assertEqual(movement['source'], 'ECO11')
        self.assertEqual(movement['original_additions_sha256'], self.read('summary', 'eco11')['additions_sha256'])
        self.assertEqual(overlay19.cell_targets(movement), {'standard cells only': 80})
        self.assertEqual(movement['retired_vias'], 320)
        self.assertEqual(sum(movement['retired_boxes'].values()), 1200)
        for entry in movement['moves'].values():
            self.assertEqual(entry['prior'], entry['final'])
            self.assertLess(entry['new_m2_nm'], entry['old_m2_nm'])

    def test_diagnosis_points_to_the_moved_wires(self):
        survey = self.read('diagnosis')
        movement = self.read('movement')
        choices = survey['cell_selective_move']
        self.assertEqual({x['blocker'] for x in choices}, set(movement['moves']))
        self.assertEqual(choices[-1]['now_eligible'], 452)
        self.assertEqual(survey['site_check_mismatches'], 0)

    def test_reject_recounted_pairs(self):
        gap = self.read('residual')
        gap['groups']['cell to cell'] -= 80
        gap['terminals']['2'] -= 80
        with self.assertRaises(ValueError):
            self.check(self.read('contacts'), gap)

    def test_reject_boundary_target(self):
        movement = self.read('movement')
        next(iter(movement['moves'].values()))['terminals'][1][0] = 'PIN'
        with self.assertRaises(ValueError):
            overlay19.cell_targets(movement)
