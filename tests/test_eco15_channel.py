"""Physical ECOs retire old geometry without double counting routed nets."""
import json
import unittest

from tools.engineering import overlay15, overlay16
from tools.engineering.overlay12 import BASE


class ChannelReroute(unittest.TestCase):
    revision = 'eco15'
    predecessor = 'eco14'
    module = overlay15
    retired = 8
    gain = 1372

    def read(self, name, *, prior=False):
        root = BASE / (self.predecessor if prior else self.revision)
        return json.loads((root / (name + '.json')).read_bytes())

    def test_unique_gain_matches_open_inventory_and_endpoints(self):
        contacts = self.read('contacts')
        before = self.read('contacts', prior=True)
        self.module.check_coverage(contacts, self.read('residual'), self.read('residual', prior=True),
                                   self.read('assembly', prior=True))
        self.assertEqual(contacts['retired'], self.retired)
        self.assertEqual(contacts['inserted'] - self.retired, self.gain)
        self.assertEqual(contacts['nets'] - before['nets'], self.gain)
        self.assertEqual(contacts['pins'] - before['pins'], contacts['landed'] - 2 * self.retired)

    def test_reject_recounted_pairs_and_unrelated_macro_changes(self):
        for field in ('pairs', 'macros'):
            with self.subTest(field=field):
                gap = self.read('residual')
                if field == 'pairs':
                    gap['groups']['IO to cell'] -= self.retired
                    gap['terminals']['2'] -= self.retired
                else:
                    gap['cell_macro_pairs_including_nondefault']['u_channel.u_dat'] -= 1
                with self.assertRaises(ValueError):
                    self.module.check_coverage(self.read('contacts'), gap,
                                               self.read('residual', prior=True),
                                               self.read('assembly', prior=True))

    def test_moves_preserve_contact_identity_and_coordinate(self):
        moves = self.read('movement')['moves']
        self.assertEqual(len(moves), self.retired)
        for net, change in moves.items():
            with self.subTest(net=net):
                self.assertEqual(change['terminals'][-1], ['PIN', net])
                self.assertEqual(change['prior'], change['final'])
                self.assertLess(change['new_m2_nm'], change['old_m2_nm'])

    def test_access_count_is_distinct_from_successful_routes(self):
        survey = self.read('diagnosis')
        estimate = survey['io_selective_move'][self.retired - 1]['now_eligible']
        self.assertEqual(estimate, survey['io_selective_estimates'][str(self.retired)])
        self.assertNotEqual(estimate, self.gain)
        self.assertEqual(survey['open'], self.read('residual', prior=True)['remaining'])
        self.assertEqual(survey['site_check_mismatches'], 0)



class SecondChannelReroute(ChannelReroute):
    revision = 'eco16'
    predecessor = 'eco15'
    module = overlay16
    retired = 13
    gain = 347

    def test_distinct_eco12_retirements(self):
        prior = self.read('movement', prior=True)
        current = self.read('movement')
        self.assertEqual(prior['def_sha256'], current['source_def'])
        self.assertTrue(set(current['moves']).isdisjoint(prior['moves']))
