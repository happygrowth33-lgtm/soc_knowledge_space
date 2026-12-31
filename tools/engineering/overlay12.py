"""Import the ECO12 channel wiring delta against the recorded ECO11 assembly."""
import json
from collections import Counter

from .history import ROOT, require, sha

BASE = ROOT / 'wiki/evidence'
CHANNEL = 'channel/final/'


def populate(db, add, member):
    populate_revision(db, add, member, revision='ECO12', predecessor='ECO11', degree=2,
                      prior_root='s12', prior_contacts='delivery/contacts.json',
                      coverage=check_coverage, geometry=check_geometry)


def populate_revision(db, add, member, *, revision, predecessor, degree, prior_root,
                      prior_contacts, coverage, geometry, movement=None):
    """Validate the archived predecessor, stream and channel before inserting any rows."""
    archive = f'gds-{revision.lower()}-assembly'
    previous = f'gds-{predecessor.lower()}-assembly'

    def receipt(name, folder=CHANNEL, version=revision.lower()):
        raw = (BASE / version / name).read_bytes()
        key = archive if version == revision.lower() else previous
        require(sha(raw) == member(key, folder + name), 'Evidence changed ' + version + '/' + name)
        return json.loads(raw)

    old = receipt('assembly.json', 'delivery/', predecessor.lower())
    baseline = db.execute("""SELECT top,archive,sha256,def_sha256,total,drawn,remaining,endpoints
                             FROM eng_upper_revision WHERE revision=?""", (predecessor,)).fetchone()
    prior = receipt('contacts.json', 'delivery/', predecessor.lower())
    require(baseline and tuple(baseline) == (
        old['top'], previous, old['sha256'], old['def_sha256'], old['upper_nets'], old['drawn'], old['remaining'], prior['pins']
    ), revision + ' requires the recorded predecessor layout and DEF')
    a, b, c = (receipt(name + '.json', 'delivery/') for name in ('assembly', 'independent', 'contacts'))
    s, t, gap, spacing, reread = (receipt(name + '.json') for name in (
        'summary', 'tips', 'residual', 'spacing', 'reread'))
    path = f'delivery/hbf_base_die_{revision}_partial.gds.gz'
    require(path == 'delivery/' + a['file'] and a['base'] == old['sha256'] and a['parents'] == old['parents']
            and a['sha256'] == b['sha256'] == member(archive, path)
            and a['top'] == b['top'] == old['top'] and a['overlay'] == 'hbf_channel_added_' + revision
            and a['cells'] == b['cells'] == old['cells'] + 1 and a['channels'] == b['channels'] == 16
            and a['upper_std_cells'] == b['upper_std_cells'] == old['upper_std_cells'] == 27377
            and a['signal_pins'] == b['pins'] == 19879 and a['unresolved'] == b['unresolved'] == 0
            and a['directory_sha256'] == b['directory_sha256'] == old['directory_sha256']
            and a['directory_positions'] == b['directory_positions'] == 64 and b['abstract_types'] == 29
            and b['status'] == 'pass' and not a['fully_routed'] and not a['signoff'],
            'Invalid upper-layer assembly or independent readback')
    require(member(archive, CHANNEL + 'contacts.json') == member(archive, 'delivery/contacts.json')
            and c['inputs'][prior_root + '/' + prior_contacts] == member(previous, 'delivery/contacts.json')
            and c['inputs'][prior_root + '/channel/final/routed.def'] == old['def_sha256'] == s['source_def']
            == member(previous, CHANNEL + 'routed.def')
            and s['sha256'] == a['def_sha256'] == c['def_sha256'] == gap['sha256'] == reread['sha256']
            == member(archive, CHANNEL + 'routed.def') and s['restores_exact_def'] and c['restores_exact_def'],
            'Upper layer changed existing routes or used the wrong source DEF')
    delta = member(archive, CHANNEL + 'additions.json')
    require(all(item['additions_sha256'] == delta for item in (a, c, s, t, spacing, reread)),
            'Channel receipts refer to different wire additions')
    for source in ('merge.py', 'readback.py', 'out/odb/drawn.txt', 'out/odb/read.log',
                   'out/odb/inputs.sha256', 'out/odb/upper.odb'):
        require(member(archive, source), 'Missing upper-layer readback evidence ' + source)

    added = s['additional']
    # Replacement routes count toward inserted geometry. Only fresh connections
    # increase the cumulative net and endpoint totals.
    retired, changes = movement(receipt, member, archive, a, b, c, s) if movement else ({}, None)
    removed = sum(retired.values())
    if degree is None:
        endpoints = sum(int(k) * count for k, count in c['new_by_degree'].items())
        ports = c['port_contacts']
    else:
        endpoints = degree * added
        ports = c['new_by_interface']['standard cell to PIN' if degree == 2 else 'two cells and PIN']
    require(a['upper_nets'] == s['total'] == old['upper_nets'] == 54008
            and a['drawn'] == s['drawn'] == c['nets'] == b['upper_drawn'] == old['drawn'] + added
            and a['remaining'] == s['remaining'] == b['upper_open'] == c['open_per_channel']
            == gap['remaining'] == sum(gap['groups'].values()) == sum(gap['terminals'].values())
            == old['remaining'] - added
            and a['added'] == c['new'] == added == sum(c['new_by_interface'].values()) - removed
            and c['new_by_interface'] == s['by_interface']
            and s['existing'] == c['retained'] + removed == old['drawn']
            and c['pins'] == prior['pins'] + endpoints - 2 * removed
            and s['endpoint_checks'] == c['landed'] == endpoints,
            'Upper net or pin coverage mismatch')
    prior_gap = receipt('residual.json', CHANNEL, predecessor.lower())
    source = (BASE / 'eco10/contacts.json').read_bytes()
    require(sha(source) == member('gds-eco10-assembly', 'delivery/contacts.json')
            and json.loads(source)['inputs'] == c['pins_source'], 'Macro or boundary pins changed')
    require(a['port_contacts'] == ports, 'Boundary contact total changed')
    coverage(c, gap, prior_gap, old)
    geometry(a, b, c, s, t, spacing, reread)
    add('eng_upper_revision', revision, predecessor, a['top'], archive, path, a['sha256'], a['base'],
        a['def_sha256'], delta, a['channels'], s['total'], added, a['drawn'], a['remaining'], c['pins'],
        a['added_vias'], s['additional_wire_length_um'], 0, 0)
    if changes:
        add('eng_upper_movement', revision, changes['inserted'], removed, changes['replaced'],
            changes['unique_gain'], changes['retired_vias'], changes['retired_wire_um'],
            changes['removed_sha256'], changes['retained_def'], member(archive, CHANNEL + 'movement.json'),
            member(archive, 'channel/diagnosis/diagnosis.json'))
    for interface, count in sorted(c['new_by_interface'].items()):
        fresh = count - retired.get(interface, 0)
        require(fresh >= 0, 'More replaced than inserted in ' + interface)
        if fresh:
            add('eng_upper_pair', revision, interface, fresh)


def check_coverage(contacts, gap, previous, assembly):
    """Every newly wired pair must disappear from exactly one earlier open-net group."""
    require(previous['sha256'] == assembly['def_sha256']
            and previous['remaining'] == assembly['remaining'], 'Wrong ECO11 residual inventory')
    by_pin = contacts['new_by_interface']
    cells = by_pin['standard cell to standard cell']
    ports = by_pin['standard cell to PIN']
    groups = previous['groups'].copy()
    groups['cell to cell'] -= cells
    groups['IO to cell'] -= ports
    groups['cell to macro'] -= contacts['new'] - cells - ports
    degree = previous['terminals'].copy()
    degree['2'] -= contacts['new']
    key = 'cell_macro_pairs_including_nondefault'
    by_macro = {name: count - by_pin.get('standard cell to ' + name, 0)
                for name, count in previous[key].items()}
    require(groups == gap['groups'] and degree == gap['terminals'] and by_macro == gap[key]
            and sum(by_macro.values()) == groups['cell to macro']
            and contacts['macro_or_port_matches'] == contacts['new'] - cells
            and contacts['named_lef_pin_pad_matches'] == contacts['physical_gds_pin_pad_matches']
            == contacts['new'] + cells, 'ECO12 contact groups or residual counts changed')


def check_geometry(a, b, c, s, tips, spacing, reread):
    """Reconstruct all nine rectangle counts from the ordered routing layers."""
    segments, cuts, lengths, targets = Counter(), Counter(), Counter(), Counter()
    require(c['sequences'] == s['sequences'] and sum(c['sequences'].values()) == s['additional'],
            'Invalid ECO12 route sequences')
    for sequence, qty in c['sequences'].items():
        path = sequence.split()
        require(path[0] == 'M2' and qty > 0 and set(path) <= {'M2', 'M3', 'M4', 'M5'},
                'Invalid ECO12 metal path')
        lengths[str(len(path))] += qty
        for metal in path:
            segments[metal] += qty
        # A return to M2 ends with a VIA12 down to a second cell pin.
        if path[-1] == 'M2':
            path.append('M1')
        targets[path[-1]] += qty
        for start, end in zip(['M1'] + path, path):
            low, high = sorted((int(start[1]), int(end[1])))
            require(high == low + 1, 'ECO12 path skips a metal layer')
            cuts[f'VIA{low}{high}'] += qty
    check_layers(a, b, c, s, tips, spacing, reread, segments, cuts, lengths, targets,
                 c['new_by_interface']['standard cell to standard cell'])


def check_layers(a, b, c, s, tips, spacing, reread, segments, cuts, lengths, targets, cell_only):
    """Validate physical layer counts against the independent topology calculation."""
    require(segments == c['additional_segments'] == s['additional_segments']
            and lengths == s['path_segments'] == c['by_segments']
            and targets == c['target_layers'] and targets['M1'] == cell_only
            and cuts == c['additional_vias'] and cuts['VIA12'] == c['physical_gds_pin_pad_matches']
            and all(s[name.lower()] == qty for name, qty in cuts.items())
            and sum(cuts.values()) == s['added_vias'] == a['added_vias'] == b['overlay_vias']
            and s['additional_wire_length_um'] == c['additional_wire_length_um'] > 0,
            'Channel wire, endpoint or cut inventory changed')
    numbers = {'M1': '19', 'M2': '20', 'M3': '30', 'M4': '40', 'M5': '50', 'M6': '60',
               'VIA12': '21', 'VIA23': '25', 'VIA34': '35', 'VIA45': '45', 'VIA56': '55'}
    pieces = {numbers[key]: qty for key, qty in (segments | cuts).items()}
    pieces['19'] = cuts['VIA12']
    boxes = pieces.copy()
    for via, qty in cuts.items():
        for digit in via[-2:]:
            if digit != '1':
                boxes[numbers['M' + digit]] += qty
    require(a['boxes'] == boxes and sum(boxes.values()) == b['overlay_boxes'] and a['overlay_xor_dbu2'] == 0,
            'Channel stream readback changed')
    limits = {'19': 18, '20': 18, '21': 18, '25': 18, '30': 18, '35': 34, '40': 24, '45': 34, '50': 24}
    if 'M6' in segments:
        limits.update({'55': 34, '60': 32})
        require(s['checks']['60']['wide_rail_markers'] == 0, 'M6 power rail clearance changed')
    require(set(pieces) == set(limits) == set(s['checks']) == set(spacing['checks']) == set(reread['checks'])
            and s['prior_via12_arrays'] == reread['prior_via12_arrays'] == 13001
            and s['checks']['19']['intended_pin_overlap_dbu2'] == cuts['VIA12'] * 18 * 22 * 16,
            'Incomplete channel layer or power grid inventory')
    for layer, count in pieces.items():
        record = s['checks'][layer]
        require(record == {**spacing['checks'][layer], **reread['checks'][layer]}
                and record['pieces'] == count and record['spacing_nm'] == limits[layer]
                and all(record[key] == 0 for key in ('self_markers', 'existing_markers', 'missing_dbu2',
                        'extra_dbu2', 'overlap_dbu2', 'overlap_original_def_dbu2',
                        'macro_intrusion_dbu2', 'macro_halo_dbu2')),
                'Channel metal or cut verification failed on layer ' + layer)
    require(s['supplemental_tips'] == tips['checks'] and set(tips['checks']) == {numbers[k] for k in segments}
            and s['checks']['50']['wide_rail_markers'] == 0, 'Missing channel tip or rail checks')
    for layer, checks in tips['checks'].items():
        require(s['checks'][layer]['area_markers'] == 0 and checks['new_tips'] == pieces[layer] * 2
                and checks['existing_tips'] > 0 and all(checks[kind + '_' + test] == 0
                    for kind in ('existing', 'new') for test in ('corners', 'facing')),
                'Channel area or end spacing failed on layer ' + layer)
