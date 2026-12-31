"""Import ECO15 and distinguish replacement geometry from new I/O connections."""
import re
from collections import Counter

from .history import require
from .overlay12 import CHANNEL, populate_revision
from .overlay14 import check_geometry as check_trees

PORTS = 'cell group to PIN'
# Parent stage, residual net count, retired pairs and blocked south-edge pins.
SURVEYS = {
    'gds-eco15-assembly': ('s16', 7798, 8, 1994),
    'gds-eco16-assembly': ('s18', 6426, 13, 535),
    'gds-eco18-assembly': ('s20', 5477, 14, 127),
    'gds-eco19-assembly': ('s22', 5134, 80, 127),
}


def populate(db, add, member):
    populate_revision(db, add, member, revision='ECO15', predecessor='ECO14', degree=None,
                      prior_root='s16', prior_contacts='channel/final/contacts.json',
                      coverage=check_coverage, geometry=check_geometry, movement=check_movement)


def port_targets(m):
    for name, move in m['moves'].items():
        require(re.fullmatch(r'ni_data\[\d+\]', name)
                and move['terminals'][1] == ['PIN', name] and move['prior'][1][1] == 42,
                'Changed an I/O endpoint')
    return {PORTS: len(m['moves'])}


def check_movement(receipt, member, archive, a, b, c, s, *, targets=port_targets):
    """Verify both the source delta and the old-to-new pin map for every retired route."""
    m = receipt('movement.json')
    survey = receipt('diagnosis.json', 'channel/diagnosis/')
    check_survey(survey, m, archive, member)
    retired = len(m['moves'])
    by_interface = targets(m)
    if archive == 'gds-eco16-assembly':
        earlier = receipt('movement.json', CHANNEL, 'eco15')
        require(earlier['def_sha256'] == m['source_def']
                and set(earlier['moves']).isdisjoint(m['moves']),
                'ECO16 attempted to retire a route already replaced in ECO15')
    source = 'ECO11' if archive == 'gds-eco19-assembly' else 'ECO12'
    require(m['source'] == source and m['original_additions_sha256'] ==
            member('gds-' + source.lower() + '-assembly', CHANNEL + 'additions.json')
            and m['source_def'] == s['source_def'] and m['def_sha256'] == s['sha256']
            and m['additions_sha256'] == s['additions_sha256']
            and m['removed_sha256'] == a['removed_sha256'] == s['removed_sha256']
            == member(archive, CHANNEL + 'removed.json')
            and m['retained_def'] == s['retained_def'] == member(archive, CHANNEL + 'retained.def')
            and m['restores_exact_def'], 'Route replacement inputs changed')
    require(retired == m['retired'] == m['replaced'] == c['retired'] == c['replaced']
            == s['retired'] == s['replaced'] == a['retired'] == c['methods']['replace'] == SURVEYS[archive][2]
            and m['retired_endpoints'] == 2 * retired
            and m['retired_port_contacts'] == a['retired_port_contacts'] == by_interface.get(PORTS, 0)
            and sum(by_interface.values()) == retired
            and m['retired_vias'] == s['retired_vias'] == a['retired_vias'] == 4 * retired
            and m['retired_wire_um'] == s['retired_wire_um'] > 0
            and m['unchanged'] == c['retained'] and m['unique_gain'] == c['new']
            and m['inserted'] == c['inserted'] == s['inserted'] == a['inserted'] == c['new'] + retired,
            'Route insertion and retirement counts disagree')
    layers = {'19': 1, '20': 3, '21': 1, '25': 1, '30': 3, '35': 1, '40': 3, '45': 1, '50': 2}
    if source == 'ECO11':
        layers = {'19': 2, '20': 6, '21': 2, '25': 2, '30': 3}
    require(m['retired_boxes'] == a['retired_boxes'] == {key: qty * retired for key, qty in layers.items()}
            and b['retired_boxes'] == sum(m['retired_boxes'].values())
            and a['retained_overlay'] == 'hbf_channel_' + source + '_retained_' + archive.split('-')[1].upper()
            and a['replacement_xor_dbu2'] == b['replacement_xor_dbu2'] == 0,
            'Changed retained routing overlay')
    pins = set()
    for name, move in m['moves'].items():
        terminals = move['terminals']
        require(len(terminals) == 2
                and terminals[0][0] != 'PIN'
                and move['prior'] == move['final'] and len(move['prior']) == 2
                and all(len(p) == 2 and 0 < p[0] < 643680 and 0 < p[1] < 2488320 for p in move['prior'])
                and 0 < move['new_m2_nm'] < move['old_m2_nm']
                and re.fullmatch('[0-9a-f]{64}', move['old_def_row_sha256']),
                'Routing ECO moved a pin or changed the named nets')
        pins.update(tuple(t) for t in terminals)
    require(len(pins) == 2 * retired, 'Routing ECO reused a terminal')
    return by_interface, m


def check_coverage(c, gap, prior, assembly):
    """Deduct only the newly wired pairs and triples from the prior open inventory."""
    require(prior['sha256'] == assembly['def_sha256'] and prior['remaining'] == assembly['remaining'],
            'Routing ECO requires the recorded prior residual inventory')
    fanout = c['new_by_degree']
    pairs = fanout['2'] - c['retired']
    triples = fanout['3']
    require(set(fanout) == {'2', '3'} and pairs > 0 and triples > 0 and pairs + triples == c['new']
            and c['port_contacts'] == c['macro_or_port_matches'] == c['inserted']
            and c['new_by_interface'] == {PORTS: c['inserted']}
            and c['new_by_kind'] == {'cell group to port': c['inserted']}
            and c['target_layers'] == {'M5': c['inserted']}
            and c['physical_gds_pin_pad_matches'] == c['named_lef_pin_pad_matches']
            == c['landed'] - c['inserted'] and c['pair_groups'] == {'IO to cell': fanout['2']}
            and not c['pair_macros'], 'I/O endpoint count changed')
    groups = prior['groups'].copy()
    groups['IO to cell'] -= pairs
    groups['multiple terminals'] -= triples
    terminals = prior['terminals'].copy()
    terminals['2'] -= pairs
    terminals['3'] -= triples
    key = 'cell_macro_pairs_including_nondefault'
    require(groups == gap['groups'] and terminals == gap['terminals'] and prior[key] == gap[key],
            'Routing ECO residual nets do not match the unique gain')


def check_geometry(a, b, c, s, tips, spacing, reread):
    """All inserted trees, including all replacements, need physical checks."""
    trees = dict(c, new=c['inserted'], target_layers=Counter(c['target_layers']))
    trees['new_by_interface'] = dict(c['new_by_interface'], **{'standard cells only': 0})
    check_trees(a, b, trees, s, tips, spacing, reread)



def check_survey(survey, movement, archive, member):
    """Validate the access bottleneck estimate separately from measured connectivity."""
    root, remaining, replaced, blocked = SURVEYS[archive]
    source = 11 if archive == 'gds-eco19-assembly' else 12
    original = 's12' if source == 11 else 's14'
    totals = survey['cell_totals']
    regions = survey['regions']
    require(member(archive, 'channel/diagnosis/diagnose.py')
            and survey['files'][root + '/channel/final/routed.def'] == movement['source_def']
            and survey['files'][original + '/channel/final/additions.json'] == movement['original_additions_sha256']
            and survey['site_check_mismatches'] == 0
            and survey['open'] == sum(g['nets'] for g in survey['groups'].values()) == remaining,
            'Rerouting diagnosis used a different layout or open-net set')
    for key in ('candidate_sites', 'clear_sites', 'clear_pin_rows', 'cell_pins', 'blocked_pins',
                'sampled_M3_pins', 'no_sampled_M3_pins'):
        require(totals[key] == sum(item.get(key, 0) for item in regions.values()),
                'Prior pin survey mismatch in ' + key)
    require(totals['blocked_pins'] + totals['sampled_M3_pins'] + totals['no_sampled_M3_pins']
            == totals['cell_pins'] and sum(survey['blockers'].values()) == totals['blocked_pins']
            and totals['nets_with_blocked_cell_pins'] ==
            sum(g.get('nets_blocked_at_M2', 0) for g in survey['groups'].values())
            and regions['south-edge']['blocked_pins'] == blocked
            and regions['south-edge']['cell_pins'] == sum(regions['south-edge'].get(k, 0) for k in
                ('blocked_pins', 'no_sampled_M3_pins', 'sampled_M3_pins')),
            'Prior access diagnosis changed')
    kind = {'gds-eco18-assembly': 'macro', 'gds-eco19-assembly': 'cell'}.get(archive, 'io')
    length = 'max_m2_nm' if source == 11 else 'old_m2_nm'
    choices = survey[kind + '_selective_move'][:len(movement['moves'])]
    require({v['blocker'] for v in choices} == set(movement['moves'])
            and all(v['eco'] == source and v['degree'] == 2
                    and v['max_m2_nm'] == movement['moves'][v['blocker']][length] for v in choices)
            and choices[-1]['now_eligible'] == survey[kind + '_selective_estimates'][str(replaced)],
            'Routing ECO moved different routes from the diagnosed blockers')
