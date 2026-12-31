"""Verify ECO18 macro replacements and distinguish them from fresh routing."""
import json
import unittest

from tools.engineering import overlay18
from tools.engineering.overlay12 import BASE


class MacroReroute(unittest.TestCase):
    def read(self, key, revision='eco18'):
        return json.loads((BASE / revision / (key + '.json')).read_bytes())

    def check(self, c, gap):
        overlay18.check_coverage(c, gap, self.read('residual', 'eco17'),
                                 self.read('assembly', 'eco17'))

    def test_only_unique_pairs_count_as_net_gain(self):
        c = self.read('contacts')
        before = self.read('contacts', 'eco17')
        self.check(c, self.read('residual'))
        self.assertEqual(c['inserted'] - c['retired'], 343)
        self.assertEqual(c['nets'] - before['nets'], 343)
        self.assertEqual(c['pins'] - before['pins'], 686)
        self.assertEqual(c['target_layers'], {'M3': 177, 'M5': 180})
        self.assertEqual(c['port_contacts'], 0)

    def test_every_retired_eco12_pair_keeps_its_endpoints(self):
        movement = self.read('movement')
        self.assertEqual(overlay18.macro_targets(movement), {
            'cell group to u_channel.u_dat': 7, 'cell group to u_channel.u_rd': 7})
        for revision in ('eco15', 'eco16'):
            self.assertTrue(set(movement['moves']).isdisjoint(self.read('movement', revision)['moves']))
        for change in movement['moves'].values():
            self.assertEqual(change['prior'], change['final'])
            self.assertLess(change['new_m2_nm'], change['old_m2_nm'])

    def test_reject_incorrect_macro_attribution(self):
        gap = self.read('residual')
        gap['cell_macro_pairs_including_nondefault']['u_channel.u_dat'] += 1
        gap['cell_macro_pairs_including_nondefault']['u_channel.u_rd'] -= 1
        with self.assertRaises(ValueError):
            self.check(self.read('contacts'), gap)

    def test_reject_retiring_a_port(self):
        movement = self.read('movement')
        row = next(iter(movement['moves'].values()))
        row['terminals'][1][0] = 'PIN'
        with self.assertRaises(ValueError):
            overlay18.macro_targets(movement)
