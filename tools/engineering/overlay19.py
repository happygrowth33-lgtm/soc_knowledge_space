"""Import ECO19 cell routing and measure net gain after ECO11 replacements."""
from .history import require
from .overlay12 import populate_revision
from .overlay14 import check_geometry as check_trees
from .overlay15 import check_movement as check_replacements


def populate(db, add, member):
    populate_revision(db, add, member, revision='ECO19', predecessor='ECO18', degree=None,
                      prior_root='s22', prior_contacts='channel/final/contacts.json',
                      coverage=check_coverage, geometry=check_geometry, movement=check_movement)


def cell_targets(m):
    count = len(m['moves'])
    require(m['retired_cell_pairs'] == count and m['retired_port_contacts'] == 0,
            'ECO19 retired a different class of route')
    for row in m['moves'].values():
        require(all(i != 'PIN' and not i.startswith('u_channel.') for i, _ in row['terminals'])
                and row['max_m2_nm'] <= row['old_m2_nm'] <= 2 * row['max_m2_nm'],
                'ECO19 route changed the original standard-cell terminals')
    return {'standard cells only': count}


def check_movement(receipt, member, archive, a, b, c, s):
    require(a['retired_cell_pairs'] == c['retired'] and a['retired_macro_contacts'] == 0
            and a['retained_eco12_overlay'] == 'hbf_channel_ECO12_retained_ECO18'
            and member(archive, 'channel/diagnosis/corners.py')
            and member(archive, 'channel/diagnosis/replacement.json'),
            'ECO19 did not preserve the earlier macro overlay or lacks the cell reroute records')
    return check_replacements(receipt, member, archive, a, b, c, s, targets=cell_targets)


def check_coverage(c, gap, prior, assembly):
    """Only cell pairs and larger all-cell trees may leave the open-net inventory."""
    inserted = c['inserted']
    require(prior['sha256'] == assembly['def_sha256'] and prior['remaining'] == assembly['remaining'],
            'ECO19 requires the ECO18 residual inventory')
    require(inserted == c['new'] + c['retired'] and not c['pair_macros']
            and c['new_by_interface'] == c['new_by_kind'] == {'standard cells only': inserted}
            and c['target_layers'] == {'M1': inserted} and not c['port_contacts']
            and c['macro_or_port_matches'] == 0
            and c['physical_gds_pin_pad_matches'] == c['named_lef_pin_pad_matches'] == c['landed'],
            'ECO19 observed non-cell contacts')
    counts = c['new_by_degree'].copy()
    require(c['pair_groups'] == {'cell to cell': counts['2']}, 'ECO19 pair class changed')
    counts['2'] -= c['retired']
    degrees = prior['terminals'].copy()
    for degree, qty in counts.items():
        require(int(degree) >= 2 and 0 < qty <= degrees[degree], 'Invalid ECO19 degree')
        degrees[degree] -= qty
    groups = prior['groups'].copy()
    groups['cell to cell'] -= counts['2']
    groups['multiple terminals'] -= c['new'] - counts['2']
    macros = 'cell_macro_pairs_including_nondefault'
    require(sum(counts.values()) == c['new'] and groups == gap['groups']
            and degrees == gap['terminals'] and prior[macros] == gap[macros],
            'ECO19 open counts include restored routes or incorrect groups')


def check_geometry(a, b, c, s, tips, spacing, reread):
    check_trees(a, b, dict(c, new=c['inserted']), s, tips, spacing, reread)
