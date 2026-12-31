"""Check ECO17 standard-cell bridge routing against the ECO16 assembly."""
from .history import require
from .overlay12 import populate_revision
from .overlay14 import check_geometry


def populate(db, add, member):
    populate_revision(db, add, member, revision='ECO17', predecessor='ECO16', degree=None,
                      prior_root='s19', prior_contacts='channel/final/contacts.json',
                      coverage=check_coverage, geometry=check_geometry)


def check_coverage(c, gap, prior, assembly):
    require(prior['sha256'] == assembly['def_sha256'] and prior['remaining'] == assembly['remaining'],
            'ECO17 requires the recorded ECO16 residual inventory')
    require(c['new_by_interface'] == c['new_by_kind'] == {'standard cells only': c['new']}
            and c['target_layers'] == {'M1': c['new']} and not c['pair_macros']
            and c['port_contacts'] == c['macro_or_port_matches'] == 0
            and c['landed'] == c['named_lef_pin_pad_matches'] == c['physical_gds_pin_pad_matches'],
            'ECO17 adds only routes between standard cells')
    counts = c['new_by_degree']
    degrees = prior['terminals'].copy()
    for degree, qty in counts.items():
        require(int(degree) >= 2 and 0 < qty <= degrees[degree], 'Invalid ECO17 degree')
        degrees[degree] -= qty
    groups = prior['groups'].copy()
    groups['cell to cell'] -= counts['2']
    groups['multiple terminals'] -= c['new'] - counts['2']
    macros = 'cell_macro_pairs_including_nondefault'
    require(sum(counts.values()) == c['new'] and c['pair_groups'] == {'cell to cell': counts['2']}
            and groups == gap['groups'] and degrees == gap['terminals'] and prior[macros] == gap[macros],
            'ECO17 residual classes disagree with new cell connections')
