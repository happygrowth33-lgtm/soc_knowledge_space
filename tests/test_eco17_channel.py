"""The ECO17 physical bridge overlay must preserve the entire prior design."""
import json
import unittest

from tools.engineering import overlay17
from tools.engineering.overlay12 import BASE


class CellBridges(unittest.TestCase):
    def read(self, key, revision='eco17'):
        return json.loads((BASE / revision / (key + '.json')).read_bytes())

    def check(self, contacts, gap):
        overlay17.check_coverage(contacts, gap, self.read('residual', 'eco16'),
                                 self.read('assembly', 'eco16'))

    def test_retains_previous_routes_and_counts_every_cell_pin(self):
        c = self.read('contacts')
        before = self.read('contacts', 'eco16')
        self.check(c, self.read('residual'))
        self.assertTrue(c['restores_exact_def'])
        self.assertEqual(c['retained'], before['nets'])
        self.assertEqual(c['new'], 602)
        self.assertEqual(c['trees_verified'], c['tree_nodes'] - c['tree_edges'])
        self.assertEqual(c['leaves'], sum(int(k) * v for k, v in c['new_by_degree'].items()))
        self.assertEqual(c['pins'], before['pins'] + c['leaves'])
        self.assertEqual(c['leaves'], c['physical_gds_pin_pad_matches'])
        self.assertEqual(c['leaves'], c['additional_vias']['VIA12'])

    def test_rejects_invented_contacts(self):
        for field in ('port_contacts', 'macro_or_port_matches', 'physical_gds_pin_pad_matches'):
            with self.subTest(field=field):
                c = self.read('contacts')
                c[field] += 1
                with self.assertRaises(ValueError):
                    self.check(c, self.read('residual'))

    def test_rejects_reclassifying_a_pair(self):
        gap = self.read('residual')
        gap['groups']['cell to cell'] += 1
        gap['groups']['cell to macro'] -= 1
        with self.assertRaises(ValueError):
            self.check(self.read('contacts'), gap)
