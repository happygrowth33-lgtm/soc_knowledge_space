"""Import the ECO11 channel wiring delta against the recorded ECO10 assembly."""
import json

from .history import ROOT, require, sha

BASE = ROOT / 'wiki/evidence'
LAYOUT = 'gds-eco11-assembly'
PREVIOUS = 'gds-eco10-assembly'
CHANNEL = 'channel/final/'


def populate(db, add, member):
    def receipt(name, folder=CHANNEL, revision='eco11'):
        raw = (BASE / revision / name).read_bytes()
        archive = LAYOUT if revision == 'eco11' else PREVIOUS
        require(sha(raw) == member(archive, folder + name), 'Evidence changed ' + revision + '/' + name)
        return json.loads(raw)

    old = receipt('assembly.json', 'delivery/', 'eco10')
    baseline = db.execute("""SELECT top,archive,sha256,def_sha256,total,drawn,remaining
                             FROM eng_upper_revision WHERE revision='ECO10'""").fetchone()
    require(baseline and tuple(baseline) == (
        old['top'], PREVIOUS, old['sha256'], old['def_sha256'], old['upper_nets'], old['drawn'], old['remaining']
    ), 'ECO11 requires the recorded ECO10 layout and DEF')
    a, b, c = (receipt(name + '.json', 'delivery/') for name in ('assembly', 'independent', 'contacts'))
    s, t, gap, spacing, reread, projection = (receipt(name + '.json') for name in (
        'summary', 'tips', 'residual', 'spacing', 'reread', 'projection'))
    path = 'delivery/hbf_base_die_ECO11_partial.gds.gz'
    require(path == 'delivery/' + a['file'] and a['base'] == old['sha256'] and a['parents'] == old['parents']
            and a['sha256'] == b['sha256'] == member(LAYOUT, path)
            and a['top'] == b['top'] == old['top'] and a['overlay'] == 'hbf_channel_added_ECO11'
            and a['cells'] == b['cells'] == old['cells'] + 1 and a['channels'] == b['channels'] == 16
            and a['upper_std_cells'] == b['upper_std_cells'] == old['upper_std_cells'] == 27377
            and a['signal_pins'] == b['pins'] == 19879 and a['unresolved'] == b['unresolved'] == 0
            and a['directory_sha256'] == b['directory_sha256'] == old['directory_sha256']
            and a['directory_positions'] == b['directory_positions'] == 64 and b['abstract_types'] == 29
            and b['status'] == 'pass' and not a['fully_routed'] and not a['signoff'],
            'Invalid ECO11 assembly or independent readback')
    require(member(LAYOUT, CHANNEL + 'contacts.json') == member(LAYOUT, 'delivery/contacts.json')
            and c['inputs']['s11/delivery/contacts.json'] == member(PREVIOUS, 'delivery/contacts.json')
            and c['inputs']['s11/channel/final/routed.def'] == old['def_sha256'] == s['source_def']
            == member(PREVIOUS, CHANNEL + 'routed.def')
            and s['sha256'] == a['def_sha256'] == c['def_sha256'] == gap['sha256'] == reread['sha256']
            == member(LAYOUT, CHANNEL + 'routed.def') and s['restores_exact_def'] and c['restores_exact_def'],
            'ECO11 changed existing routes or used the wrong source DEF')
    delta = member(LAYOUT, CHANNEL + 'additions.json')
    require(all(item['additions_sha256'] == delta for item in (a, c, s, t, spacing, reread, projection)),
            'ECO11 channel receipts refer to different wire additions')
    for source in ('merge.py', 'readback.py', 'out/odb/drawn.txt', 'out/odb/read.log',
                   'out/odb/inputs.sha256', 'out/odb/upper.odb'):
        require(member(LAYOUT, source), 'Missing ECO11 readback evidence ' + source)

    added = s['additional']
    require(a['upper_nets'] == s['total'] == old['upper_nets'] == 54008
            and a['drawn'] == s['drawn'] == c['nets'] == b['upper_drawn'] == old['drawn'] + added
            and a['remaining'] == s['remaining'] == b['upper_open'] == c['open_per_channel']
            == gap['remaining'] == sum(gap['groups'].values()) == sum(gap['terminals'].values())
            == old['remaining'] - added
            and a['added'] == c['new'] == added == sum(c['new_by_interface'].values())
            and c['new_by_interface'] == s['by_interface'] == {'standard cell to standard cell': added}
            and s['existing'] == c['retained'] == old['drawn'] and c['pins'] == 2 * a['drawn']
            and s['endpoint_checks'] == c['landed'] == c['named_lef_pin_pad_matches']
            == c['physical_gds_pin_pad_matches'] == 2 * added,
            'ECO11 upper net or pin coverage mismatch')
    check_geometry(a, b, c, s, t, spacing, reread, projection)
    add('eng_upper_revision', 'ECO11', 'ECO10', a['top'], LAYOUT, path, a['sha256'], a['base'],
        a['def_sha256'], delta, a['channels'], s['total'], added, a['drawn'], a['remaining'], c['pins'],
        a['added_vias'], s['additional_wire_length_um'], 0, 0)
    for interface, count in sorted(c['new_by_interface'].items()):
        add('eng_upper_pair', 'ECO11', interface, count)


def check_geometry(a, b, c, s, tips, spacing, reread, projection):
    """Derive the segment, landing, cut and GDS rectangle counts from route topology."""
    paths = s['path_segments']
    require(paths == c['by_segments'] and set(paths) == {'1', '3', '5'}
            and sum(paths.values()) == s['additional'], 'Bad ECO11 path inventory')
    m3 = paths['3'] + 2 * paths['5']
    m2 = s['additional'] + m3
    v1, v2 = 2 * s['additional'], 2 * m3
    pieces = {'19': v1, '21': v1, '20': m2, '25': v2, '30': m3}
    boxes = dict(pieces)
    boxes['20'] += v1 + v2
    boxes['30'] += v2
    require(s['additional_segments'] == c['additional_segments'] == {'M2': m2, 'M3': m3}
            and s['additional_wire_length_um'] == c['additional_wire_length_um'] > 0
            and c['additional_vias'] == {'VIA12': v1, 'VIA23': v2}
            and (s['via12'], s['via23']) == (v1, v2)
            and a['added_vias'] == b['overlay_vias'] == s['added_vias'] == v1 + v2
            and a['overlay_xor_dbu2'] == 0 and a['boxes'] == boxes and sum(boxes.values()) == b['overlay_boxes'],
            'ECO11 metal, via or stream geometry mismatch')
    require(s['prior_via12_arrays'] == reread['prior_via12_arrays'] == 13001
            and set(s['checks']) == set(spacing['checks']) == set(reread['checks']) == set(pieces)
            and s['checks']['19']['intended_pin_overlap_dbu2'] == v1 * 18 * 22 * 16,
            'Missing ECO11 power or pin geometry')
    for layer, count in pieces.items():
        record = s['checks'][layer]
        require(record == {**spacing['checks'][layer], **reread['checks'][layer]}
                and record['pieces'] == count and record['spacing_nm'] == 18
                and all(record[key] == 0 for key in ('self_markers', 'existing_markers', 'missing_dbu2',
                    'extra_dbu2', 'overlap_dbu2', 'overlap_original_def_dbu2')),
                'ECO11 spacing or DEF reread mismatch on layer ' + layer)
    require(s['supplemental_tips'] == tips['checks'] and set(tips['checks']) == {'20', '30'},
            'Incomplete ECO11 tip checks')
    for layer, checks in tips['checks'].items():
        require(checks['new_tips'] == pieces[layer] * 2 and checks['existing_tips'] > 0
                and all(checks[kind + '_' + test] == 0 for kind in ('existing', 'new')
                        for test in ('corners', 'facing'))
                and projection[layer + '_new'] == projection[layer + '_existing'] == 0,
                'ECO11 end spacing failed on layer ' + layer)
