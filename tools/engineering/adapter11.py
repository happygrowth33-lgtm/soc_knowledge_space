"""Check the standalone ECO11 adapter against the two separate archive receipts."""
from collections import Counter
import json
from .history import ROOT, require, sha

EVIDENCE = ROOT / 'wiki/evidence/eco11'
BUILD = 'eco11-adapter-syncadapter'
ROUTE = 'gds-' + BUILD
PREFIX = 'runs/adapter/syncadapter/'
ARCHIVE = 'gds-eco11-adapter'
STREAM = 'adapter_local/ucie_adapter_wrap_ECO11.gds.gz'


def populate(db, add, member):
    def evidence(name):
        raw = (EVIDENCE / ('adapter-' + name + '.json')).read_bytes()
        require(sha(raw) == member(ARCHIVE, 'adapter_local/' + name + '.json'),
                'Standalone adapter evidence changed ' + name)
        return json.loads(raw)

    manifest, stream, check, deck = map(evidence, ('manifest', 'stream', 'connect', 'deck'))
    require((manifest['build'], manifest['route_archive'], manifest['archive']) == (BUILD, ROUTE, ARCHIVE),
            'Wrong adapter archive identity')
    for archive, key in ((ROUTE, 'source'), (ARCHIVE, 'members')):
        for path, digest in manifest[key].items():
            require(member(archive, path) == digest, 'Adapter archive mismatch ' + path)
    require(stream['sha256'] == member(ARCHIVE, STREAM)
            and STREAM == 'adapter_local/' + stream['file']
            and member(ARCHIVE, 'adapter_local/checked.sha256') ==
                sha((stream['gds_sha256'] + '  ' + stream['gds_file'] + '\n').encode())
            and stream['source_def'] == member(ROUTE, PREFIX + 'detail/routed.def')
            and stream['route_inputs_sha256'] == member(ROUTE, PREFIX + 'inputs.sha256')
            and manifest['source'][PREFIX + 'detail/routed.v'] == member(ROUTE, PREFIX + 'detail/routed.v'),
            'Adapter stream or source changed')
    row = db.execute('''SELECT label, block, netlist_sha256, mapped_cells, period_ps, archive
                        FROM eng_parent_history WHERE build=?''', (BUILD,)).fetchone()
    require(row and tuple(row) == ('eco11-adapter', stream['top'], stream['mapped_netlist'],
                                   stream['mapped_logic'], stream['period_ps'], ROUTE),
            'Wrong adapter parent')
    synthesis = json.loads((EVIDENCE / 'synthesis.json').read_bytes())['sdd/adapter']
    require(stream['rtl'] == synthesis['rtl'] and stream['mapped_netlist'] == synthesis['linked']
            and stream['pins_sha256'] == synthesis['physical']['ports.json']
            and stream['period_ps'] == manifest['period_ps'] == 950, 'Wrong adapter cut')
    require(stream['top'] == check['top'] == deck['top'] == 'ucie_adapter_wrap'
            and stream['stage'] == 'detailed_route' and not stream['signoff'] and not stream['in_base_die']
            and stream['unresolved'] == stream['empty'] == 0 and stream['dbu_um'] == 0.00025
            and stream['bounds_um'] == [[0, 0], [435.456, 86.4]], 'Bad standalone readback')
    ram = stream['sram']
    stripes = sum(stream['power_shapes'].values())
    require(check['instances'] == check['of_them_in_netlist'] == stream['components']
            == stream['std_cells'] + ram['instances']
            and ram['instances'] == check['macros'][ram['master']]['placed'] == synthesis['macro_count'] == 16
            and not ram['bitcell_layout'] and check['ports'] == stream['signal_pins'] == synthesis['pins']
            and stream['labels'] == stream['signal_pins'] + 2 and stripes == 202
            and check['own_pins_in_lef'] == stream['signal_pins'] + stripes,
            'Adapter instances or terminals changed')
    require(check['clean'] and not check['faults'] and check['pieces_vdd'] == check['pieces_vss'] == 1
            and check['vias_without_metal'] == check['wires_with_another_name'] == 0
            and all(member(ARCHIVE, 'adapter_local/' + k + '.rc') == sha(b'0\n') for k in ('connect', 'deck')),
            'Incomplete adapter geometry checks')
    counts = Counter()
    for by_rule in deck['origin'].values():
        counts.update(by_rule)
    latchup = counts['ACTIVE.LUP.1']
    require(deck['rules_checked'] == 266 and deck['windows'] == 45 and not deck['upper_metals_only']
            and counts == deck['by_rule'] and sum(counts.values()) == deck['violations']
            == latchup + manifest['geometry_items'] and sum(deck['origin']['wires'].values()) == deck['wires']
            and sum(group['beyond_30_um'] for group in deck['latchup'].values()) == latchup
            and member(ARCHIVE, 'adapter_local/flow/platforms/asap7/drc/asap7_drc.py')
            == '82bfbbb72fd1f7dd447dcbb6fbcf162f16708d41d16110f6e25dadd93e15a6cd',
            'Adapter deck scope or counts changed')
    require(manifest['router_drc'][-1] == 0 and member(ROUTE, PREFIX + 'detail/drc.rpt') == sha(b''),
            'Unexpected router DRC report')
    require(set(manifest['extracted']) == {'SS', 'FF'}, 'Missing adapter corner')
    for corner, actual in manifest['extracted'].items():
        require(actual['timing_met'] == (min(actual['setup_ps'], actual['hold_ps']) >= 0),
                'Adapter corner status conflicts with slack')
        folder = 'detail/' if corner == 'SS' else 'fast/'
        require(member(ROUTE, PREFIX + folder + 'run.rc') == sha(b'0\n'), 'Adapter extraction failed')
    add('eng_adapter_stream', BUILD, stream['top'], ARCHIVE, STREAM, stream['sha256'], stream['gds_sha256'],
        stream['source_def'], manifest['source'][PREFIX + 'detail/routed.v'], 'adapter_local/manifest.json',
        'adapter_local/deck.json', 'adapter_local/connect.json', 'adapter_local/deck.lyrdb.gz',
        stream['cells'], stream['std_cells'], ram['instances'], stream['signal_pins'], stripes, check['nets'],
        check['pins'], stream['vias'], int(check['clean']), check['crumbs'], manifest['router_drc'][-1],
        deck['rules_checked'], deck['violations'], deck['wires'], latchup, manifest['geometry_items'],
        int(stream['in_base_die']), int(stream['signoff']))
