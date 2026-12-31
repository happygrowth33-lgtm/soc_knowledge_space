"""Validate the ECO13 three-terminal DEF trees against the ECO12 stream."""
from collections import Counter

from .history import require
from .overlay12 import check_layers, populate_revision


def populate(db, add, member):
    populate_revision(db, add, member, revision='ECO13', predecessor='ECO12', degree=3,
                      prior_root='s14', prior_contacts='channel/final/contacts.json',
                      coverage=check_coverage, geometry=check_geometry)


def check_coverage(c, gap, prior, assembly):
    """Preserve every two-terminal group and debit only the three-terminal bucket."""
    require(prior['sha256'] == assembly['def_sha256'] and prior['remaining'] == assembly['remaining'],
            'ECO13 requires an intact ECO12 residual inventory')
    counts = prior['groups'].copy()
    counts['multiple terminals'] -= c['new']
    degree = prior['terminals'].copy()
    degree['3'] -= c['new']
    key = 'cell_macro_pairs_including_nondefault'
    cell_only = c['new_by_interface']['three cells']
    require(gap['groups'] == counts and gap['terminals'] == degree and gap[key] == prior[key]
            and c['landed'] == c['leaves'] == c['new'] * 3
            and c['named_lef_pin_pad_matches'] == c['physical_gds_pin_pad_matches'] == c['new'] * 2 + cell_only
            and c['macro_or_port_matches'] == c['new'] - cell_only
            and c['new_by_kind']['three cells'] == cell_only
            and c['new_by_kind']['two cells and port'] == c['new_by_interface']['two cells and PIN'],
            'ECO13 contact classification or remaining net count changed')


def check_geometry(a, b, c, s, tips, spacing, reread):
    """Count metal branches and cuts independently of the manifest's layer totals."""
    # Each ordered segment list names a tree template. The following values describe its
    # central junction layer, third leaf layer and multiplicities of VIA12/23/34/45.
    templates = {
        'M2 M2 M2 M3': ('M3', 'M1', (3, 3, 0, 0)),
        'M2 M2 M3': ('M3', 'M3', (2, 2, 0, 0)),
        'M2 M2 M3 M4': ('M3', 'M4', (2, 2, 1, 0)),
        'M2 M2 M3 M4 M5': ('M3', 'M5', (2, 2, 1, 1)),
        'M2 M3 M2 M3 M2 M3 M2': ('M2', 'M1', (3, 6, 0, 0)),
        'M2 M3 M2 M3 M2 M3 M4': ('M4', 'M1', (3, 3, 3, 0)),
    }
    segments, cuts, lengths, targets, junctions = (Counter() for _ in range(5))
    require(c['sequences'] == s['sequences'] and sum(c['sequences'].values()) == c['new'],
            'ECO13 branch inventory changed')
    for sequence, count in c['sequences'].items():
        require(sequence in templates and count > 0, 'Unknown ECO13 routing tree')
        junction, target, via_counts = templates[sequence]
        junctions[junction] += count
        targets[target] += count
        layers = sequence.split()
        lengths[str(len(layers))] += count
        for layer in layers:
            segments[layer] += count
        for via, qty in zip(('VIA12', 'VIA23', 'VIA34', 'VIA45'), via_counts):
            cuts[via] += count * qty
    # Splitting every trunk at its interior junction gives one more graph edge per tree.
    edges = sum(segments.values()) + sum(cuts.values()) + c['new']
    require(c['trees_verified'] == s['trees_verified'] == c['new'] == sum(junctions.values())
            and c['leaves'] == s['leaves'] == c['new'] * 3
            and junctions == c['junctions'] == s['junctions']
            and c['tree_edges'] == edges and c['tree_nodes'] == edges + c['new'],
            'ECO13 tree, branch or leaf count changed')
    check_layers(a, b, c, s, tips, spacing, reread, segments, cuts, lengths, targets,
                 c['new_by_interface']['three cells'])
