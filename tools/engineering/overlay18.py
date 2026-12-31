"""Measure ECO18 net gains after preserving fourteen read/data macro contacts."""
from collections import Counter

from .history import require
from .overlay12 import populate_revision
from .overlay14 import check_geometry as check_trees
from .overlay15 import check_movement as check_replacements

RETIRED = {'u_channel.u_dat': 7, 'u_channel.u_rd': 7}


def populate(db, add, member):
    populate_revision(db, add, member, revision='ECO18', predecessor='ECO17', degree=None,
                      prior_root='s20', prior_contacts='channel/final/contacts.json',
                      coverage=check_coverage, geometry=check_geometry, movement=check_movement)


def macro_targets(m):
    by_macro = Counter()
    for move in m['moves'].values():
        macro, pin = move['terminals'][1]
        require(macro in RETIRED and pin and move['prior'][1][1] == 129642,
                'ECO18 replacement changed the read or data macro contact')
        by_macro[macro] += 1
    require(by_macro == RETIRED == m['retired_macro_contacts'], 'ECO18 macro retirement counts differ')
    return {'cell group to ' + macro: count for macro, count in by_macro.items()}


def check_movement(receipt, member, archive, a, b, c, s):
    require(a['retired_macro_contacts'] == RETIRED, 'ECO18 stream changed retired macro counts')
    return check_replacements(receipt, member, archive, a, b, c, s, targets=macro_targets)


def check_coverage(c, gap, prior, assembly):
    """Subtract the seven restored contacts per macro before counting new pairs."""
    require(prior['sha256'] == assembly['def_sha256'] and prior['remaining'] == assembly['remaining'],
            'ECO18 requires the ECO17 residual inventory')
    by_macro = c['pair_macros']
    inserted = c['inserted']
    require(inserted == c['new'] + c['retired'] and set(by_macro) == set(RETIRED)
            and sum(by_macro.values()) == sum(c['target_layers'].values()) == inserted
            and c['new_by_degree'] == {'2': inserted}
            and c['new_by_interface'] == {'cell group to ' + k: v for k, v in by_macro.items()}
            and c['new_by_kind'] == {'cell group to placed': inserted}
            and c['pair_groups'] == {'cell to macro': inserted}
            and set(c['target_layers']) == {'M3', 'M5'} and c['port_contacts'] == 0
            and c['landed'] == 2 * inserted
            and c['physical_gds_pin_pad_matches'] == c['named_lef_pin_pad_matches']
            == c['macro_or_port_matches'] == inserted, 'ECO18 macro endpoint totals changed')
    key = 'cell_macro_pairs_including_nondefault'
    remaining = prior[key].copy()
    for macro, count in by_macro.items():
        require(RETIRED[macro] <= count <= RETIRED[macro] + remaining[macro],
                'ECO18 net gain outside the open macro inventory')
        remaining[macro] -= count - RETIRED[macro]
    groups = prior['groups'].copy()
    groups['cell to macro'] -= c['new']
    terminals = prior['terminals'].copy()
    terminals['2'] -= c['new']
    require(groups == gap['groups'] and terminals == gap['terminals'] and gap[key] == remaining,
            'ECO18 unique connections disagree with the residual inventory')


def check_geometry(a, b, c, s, tips, spacing, reread):
    trees = dict(c, new=c['inserted'], target_layers=Counter(c['target_layers']))
    trees['new_by_interface'] = {**c['new_by_interface'], 'standard cells only': 0}
    check_trees(a, b, trees, s, tips, spacing, reread, allowed_layers=('M3', 'M5'))
