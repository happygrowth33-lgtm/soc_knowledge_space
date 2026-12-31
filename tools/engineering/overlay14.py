"""Check ECO14 wire trees using each net's measured terminal count."""
from collections import Counter

from .history import require
from .overlay12 import check_layers, populate_revision


def populate(db, add, member):
    populate_revision(db, add, member, revision='ECO14', predecessor='ECO13', degree=None,
                      prior_root='s15', prior_contacts='channel/final/contacts.json',
                      coverage=check_coverage, geometry=check_geometry)


def check_coverage(c, gap, prior, assembly):
    """Only the exact new fanouts and corresponding pair groups may leave the open set."""
    require(prior['sha256'] == assembly['def_sha256'] and prior['remaining'] == assembly['remaining'],
            'ECO14 requires the ECO13 open net inventory')
    degrees = prior['terminals'].copy()
    counts = c['new_by_degree']
    for k, qty in counts.items():
        require(int(k) >= 2 and 0 < qty <= degrees[k], 'Invalid terminal count in ECO14')
        degrees[k] -= qty
    groups = prior['groups'].copy()
    for group, qty in c['pair_groups'].items():
        require(group in {'cell to cell', 'IO to cell', 'cell to macro'} and 0 < qty <= groups[group],
                'Invalid ECO14 pair class')
        groups[group] -= qty
    groups['multiple terminals'] -= c['new'] - counts['2']
    key = 'cell_macro_pairs_including_nondefault'
    macros = prior[key].copy()
    for name, qty in c['pair_macros'].items():
        require(0 < qty <= macros[name], 'ECO14 macro count out of range')
        macros[name] -= qty
    require(groups == gap['groups'] and degrees == gap['terminals'] and macros == gap[key]
            and sum(c['pair_macros'].values()) == c['pair_groups']['cell to macro']
            and sum(c['pair_groups'].values()) == counts['2'] and sum(counts.values()) == c['new']
            and c['port_contacts'] == c['new_by_interface']['cell group to PIN']
            == c['new_by_kind']['cell group to port']
            and c['macro_or_port_matches'] == c['new'] - c['new_by_interface']['standard cells only']
            and c['named_lef_pin_pad_matches'] == c['physical_gds_pin_pad_matches']
            == c['landed'] - c['macro_or_port_matches'], 'ECO14 pin or open-net attribution changed')


def check_geometry(a, b, c, s, tips, spacing, reread, *, allowed_layers=('M1', 'M4', 'M5')):
    """Recover via counts using the number of connections to each metal segment."""
    degrees = c['new_by_degree']
    branches = sum((int(k) - 2) * qty for k, qty in degrees.items())
    require(s['new_by_degree'] == degrees and c['junctions'] == s['junctions']
            and branches == sum(c['junctions'].values())
            and c['trees_verified'] == s['trees_verified'] == c['new'] == sum(c['methods'].values())
            and s['methods'] == c['methods'] and c['leaves'] == s['leaves'] == c['landed']
            and c['landed'] == branches + 2 * c['new'], 'ECO14 junction count changed')
    segments, lengths = Counter(), Counter()
    require(c['sequences'] == s['sequences'] and sum(c['sequences'].values()) == c['new'],
            'ECO14 tree inventory changed')
    for sequence, qty in c['sequences'].items():
        metals = sequence.split()
        require(qty > 0 and metals and set(metals) <= {'M2', 'M3', 'M4', 'M5', 'M6'},
                'Unknown ECO14 metal')
        lengths[str(len(metals))] += qty
        for metal in metals:
            segments[metal] += qty
    targets = c['target_layers']
    require(set(targets) <= set(allowed_layers) and sum(targets.values()) == c['new'],
            'ECO14 pin layers changed')
    # Each segment has two ends. Each internal junction adds a via connection.
    # Subtract the actual leaf pins and cuts from below to recover the cuts above.
    lower = c['physical_gds_pin_pad_matches']
    cuts = Counter(VIA12=lower)
    for i in range(2, 7):
        layer = f'M{i}'
        upper = 2 * segments[layer] + c['junctions'].get(layer, 0) - targets.get(layer, 0) - lower
        if i < 6:
            require(upper > 0, 'Missing ECO14 cuts at ' + layer)
            cuts[f'VIA{i}{i+1}'] = upper
        else:
            require(upper == 0, 'ECO14 M6 connections do not balance')
        lower = upper
    edges = sum(segments.values()) + sum(cuts.values()) + branches
    require(c['tree_edges'] == edges and c['tree_nodes'] == edges + c['new'],
            'ECO14 tree structure changed')
    check_layers(a, b, c, s, tips, spacing, reread, segments, cuts, lengths, targets,
                 c['new_by_interface']['standard cells only'])
