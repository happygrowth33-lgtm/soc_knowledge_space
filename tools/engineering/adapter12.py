"""Reconcile a fresh adapter layout with its unchanged ECO11 synthesis and two extracted corners."""
from collections import Counter
from dataclasses import dataclass
import json
from pathlib import Path

from .history import ROOT, build_identity, canonical, require, sha

EVIDENCE = ROOT / 'wiki/evidence/eco12/adapter'
ARCHIVE = 'gds-eco12-adapter'
BUILD = 'eco12-adapter-tap'
BASE = 'eco11-adapter-syncadapter'
TOP = 'ucie_adapter_wrap'
STREAM = 'layout/ucie_adapter_wrap_ECO12.gds.gz'
LUP = 'ACTIVE.LUP.1'


@dataclass(frozen=True)
class Trial:
    build: str
    base: str
    archive: str
    stream: str
    evidence: Path
    restart_stage: str | None = None

    @property
    def parent(self):
        return self.base if self.restart_stage else None


TAP = Trial(BUILD, BASE, ARCHIVE, STREAM, EVIDENCE)
TREE = Trial('eco12-adapter-tree', BUILD, 'gds-eco12-adapter-tree',
             'layout/ucie_adapter_wrap_ECO12_tree.gds.gz', EVIDENCE / 'tree', 'placed')
HOLD = Trial('eco12-adapter-hold', TREE.build, 'gds-eco12-adapter-hold',
             'layout/ucie_adapter_wrap_ECO12_hold.gds.gz', EVIDENCE / 'hold', 'cts')


def populate(db, add, member):
    for trial in (TAP, TREE, HOLD):
        load_trial(db, add, member, trial)


def load_trial(db, add, member, trial):
    def read(name):
        raw = (trial.evidence / (name + '.json')).read_bytes()
        require(member(trial.archive, 'layout/' + name + '.json') == sha(raw), 'Changed adapter ' + name)
        return json.loads(raw)

    summary, stream, deck, check = map(read, ('summary', 'stream', 'deck', 'connect'))
    require((summary['build'], summary['baseline']) == (trial.build, trial.base), 'Wrong adapter experiment')
    files = summary['source']
    for path, digest in files.items():
        require(member(trial.archive, path) == digest, 'Adapter member changed ' + path)
    for prefix in ('run/', 'run/ff/', 'run/detail/', 'run/fast/'):
        require(files[prefix + 'run.rc'] == sha(b'0\n'), 'Failed OpenROAD stage ' + prefix)
    prior = (ROOT / 'wiki/evidence/eco11/adapter-stream.json').read_bytes()
    require(sha(prior) == files['check/eco11.json'] == member('gds-eco11-adapter', 'adapter_local/stream.json'),
            'Adapter baseline mismatch')
    reference = json.loads(prior)
    for name in ('top', 'mapped_netlist', 'mapped_logic', 'period_ps', 'rtl', 'pins_sha256',
                 'bounds_um', 'power_shapes', 'signal_pins', 'kit', 'sram'):
        require(stream[name] == reference[name], 'Changed adapter input ' + name)
    for path, digest in files.items():
        if path.startswith(('variants/syncadapter/', 'variants/common/')):
            require(digest == member('gds-eco11-models', path), 'Changed physical input ' + path)
    require(stream['mapped_netlist'] == files['variants/syncadapter/locked.v']
            and stream['route_inputs_sha256'] == files['inputs.sha256']
            and stream['pins_sha256'] == files['check/ports.json']
            and stream['synthesis'] == files['check/audit.json'], 'Changed adapter model')
    load_run(trial, db, add, summary, stream)
    load_stream(trial, add, summary, stream, deck, check)
    if trial.parent:
        previous = TAP if trial == TREE else TREE
        verify_restart(db, member, summary, previous, trial)
        if trial == TREE:
            load_trees(add, summary)
        else:
            load_hold(db, add, member, summary)
        load_paths(add, member, summary, previous, trial)


def load_run(trial, db, add, summary, stream):
    row = db.execute("""SELECT r.version, b.status, b.configuration, i.mapped_by,
                               i.placement_sha256, r.tool, r.netlist_sha256, r.period_ps
                          FROM eng_parent_history r JOIN rtl_build b USING(build)
                          JOIN eng_parent_inputs i USING(build)
                         WHERE r.build=? AND r.block=? AND r.label='eco11-adapter'""", (trial.base, TOP)).fetchone()
    require(row is not None, 'Missing ECO11 adapter baseline')
    version, status, config, mapped_by, floor, tool, netlist, period = row
    files = summary['source']
    require(tool == summary['tool'] and netlist == stream['mapped_netlist']
            and floor == files['variants/syncadapter/placement.tcl'] and period == stream['period_ps'] == 950
            and mapped_by and dict(db.execute('SELECT path,sha256 FROM rtl_file WHERE version=?', (version,))) == stream['rtl'],
            'Wrong synthesis or constraints')
    cfg = json.loads(config)
    recipe = summary['recipe']
    flow = dict(recipe, block=TOP, buffering='adapter', platform=files['platform.sha256'],
                input_set=files['inputs.sha256'], script=files['recipe/run.tcl'],
                sdc=cfg['flow']['sdc'], ff_sdc=cfg['flow']['ff_sdc'])
    restart = summary['restart']['odb'] if trial.parent else None
    cfg.update(attempt=trial.build, batch='eco12', flow=flow, restart=restart)
    stage, digest = 'global route', files['run/run.log']
    add('eng_build', trial.build, TOP, stage, recipe['arm'], None, 'archived output', digest)
    add('rtl_build', trial.build, version, build_identity(version, TOP, stage, cfg, digest), canonical(cfg), status)
    add('eng_storage_link', trial.build, trial.archive, 'originals')
    db.execute('INSERT INTO eng_build_scope SELECT ?,requirement FROM rtl_requirement WHERE version=?', (trial.build, version))
    steps = summary['steps']
    start = {TAP: ('floor', 'global', 'placed', 'repaired', 'cts'),
             TREE: ('branched', 'repaired', 'cts'), HOLD: ('hold',)}
    order = start[trial] + ('guides', 'prefill', 'routed')
    epochs = [steps[n]['epoch'] for n in order]
    require(set(steps) == set(order) and sorted(epochs) == epochs and summary['overflow'] == 0
            and steps['guides']['instances'] == steps['prefill']['instances']
            == stream['std_cells'] + stream['taps'] + stream['sram']['instances']
            and steps['routed']['instances'] == steps['prefill']['instances'] + stream['fillers']
            == stream['components'], 'Inconsistent adapter checkpoints')
    add('eng_parent_run', trial.build, 'eco12', recipe['arm'], sha(canonical(flow).encode()), None,
        trial.parent, trial.restart_stage, restart, recipe['density'], flow['buffering'], recipe['cluster'], recipe['extra_iterations'], tool,
        stream['std_cells'], summary['control'], summary['fanout'], summary['nets'], summary['wire_um'],
        summary['overflow'], trial.archive, 'run/run.log', 'run/guides.odb', 'run/guides.def')
    for stage in order:
        prefix = ('run/detail/' if stage in ('prefill', 'routed') else 'run/') + stage
        add('eng_parent_step', trial.build, stage, steps[stage]['epoch'], steps[stage]['instances'], trial.archive,
            prefix + '.odb', prefix + '.def')
    load_corners(trial, db, add, summary)
    add('eng_parent_inputs', trial.build, mapped_by, files['inputs.sha256'], floor, 0, recipe.get('threshold') if trial == TREE else None, 'OK', 'OK')
    add('eng_parent_placement', trial.build, trial.base, files['inputs.sha256'], floor, 0, 0, None, 'OK', 'OK')


def load_corners(trial, db, add, summary):
    files = summary['source']
    router_report = summary.get('router_report', '')
    require(summary['router_drc'][-1] == router_report.count('violation type:')
            and files['run/detail/drc.rpt'] == sha(router_report.encode()),
            'Inconsistent router report')
    require(set(summary['estimated']) == set(summary['extracted']) == {'SS', 'FF'}, 'Unknown adapter corners')
    for corner, gr, rc in (('SS', 'run/', 'run/detail/'), ('FF', 'run/ff/', 'run/fast/')):
        g = summary['estimated'][corner]
        x = summary['extracted'][corner]
        normalized, = db.execute('SELECT constraints_sha256 FROM eng_parent_estimate WHERE build=? AND corner=?',
                                 (trial.base, corner)).fetchone()
        for prefix, c in ((gr, g), (rc, x)):
            require(c['normalized_sdc'] == normalized and c['io_latency_ps'] == 375
                    and c['timing_met'] == (min(c['setup_ps'], c['hold_ps']) >= 0),
                    'Adapter corner constraints or slack changed ' + prefix)
        p = gr + ('global-' if corner == 'SS' else '')
        add('eng_parent_estimate', trial.build, corner, g['setup_ps'], g['hold_ps'], g['electrical'],
            g['power_mw'], g['io_latency_ps'], normalized, trial.archive, gr + 'run.log', gr + 'applied.sdc',
            p + 'setup.rpt', p + 'hold.rpt', p + 'electrical.rpt', gr + 'power.rpt')
        path = g['worst']['max']
        add('eng_parent_timing_path', trial.build, corner, path['start'], path['end'], g['setup_tns_ps'],
            g['hold_tns_ps'], path['asynchronous_ps'], trial.archive, gr + 'paths-max.rpt', gr + 'paths-min.rpt')
        require(x['routed'] == 1 and x['vdd'] == x['vss'] == 'OK', 'Incomplete adapter route or grid')
        add('eng_adapter_extraction', trial.build, corner, x['setup_ps'], x['hold_ps'], x['power_mw'],
            x['electrical'], x['routed'], trial.archive, rc + 'routed.spef', rc + 'run.log',
            x['vdd'], x['vss'], summary['router_drc'][-1])
        for stage, prefix, c in (('global route', gr, g), ('extracted', rc, x)):
            report = prefix + 'power.rpt'
            add('eng_parent_power_report', trial.build, corner, stage, 'vectorless', c['power_mw'],
                c['power_warning'], trial.archive, report, files[report])


def load_stream(trial, add, summary, stream, deck, check):
    files = summary['source']
    checked = sha((stream['gds_sha256'] + '  ' + stream['gds_file'] + '\n').encode())
    require(stream['top'] == check['top'] == deck['top'] == TOP and stream['stage'] == 'detailed_route'
            and not stream['signoff'] and not stream['in_base_die'] and stream['dbu_um'] == 0.00025
            and stream['unresolved'] == stream['empty'] == 0 and stream['source_def'] == files['run/detail/routed.def']
            and files['layout/checked.sha256'] == checked and trial.stream == 'layout/' + stream['file']
            and files[trial.stream] == stream['sha256'], 'Bad standalone adapter readback')
    ram = stream['sram']
    stripes = sum(stream['power_shapes'].values())
    require(check['instances'] == check['of_them_in_netlist'] == stream['components']
            and ram['instances'] == check['macros'][ram['master']]['placed'] == 16 and not ram['bitcell_layout']
            and check['ports'] == stream['signal_pins'] == 8631 and stream['labels'] == stream['signal_pins'] + 2
            and stripes == 202 and check['own_pins_in_lef'] == stream['signal_pins'] + stripes,
            'Adapter cell or terminal mismatch')
    require(check['clean'] and not check['faults'] and check['pieces_vdd'] == check['pieces_vss'] == 1
            and check['vias_without_metal'] == check['wires_with_another_name'] == check['of_them_without_a_wire'] == 0
            and files['layout/connect.rc'] == files['layout/deck.rc'] == sha(b'0\n'),
            'Incomplete geometry checks')
    counts = Counter()
    for items in deck['origin'].values():
        counts.update(items)
    latchup = counts[LUP]
    require(deck['rules_checked'] == 266 and deck['windows'] == 45 and not deck['upper_metals_only']
            and counts == deck['by_rule'] and sum(counts.values()) == deck['violations']
            == latchup + summary['geometry_items'] and sum(deck['origin']['wires'].values()) == deck['wires']
            and files['kit/asap7_drc.py'] == '82bfbbb72fd1f7dd447dcbb6fbcf162f16708d41d16110f6e25dadd93e15a6cd',
            'Changed adapter rule set or marker counts')
    n, p = deck['latchup']['nmos'], deck['latchup']['pmos']
    recipe = summary['recipe']
    require(recipe['master'] == 'TAPCELL_ASAP7_75t_R' and recipe['tap_distance_um'] == 20
            and recipe['fill_after_route'] and stream['fillers'] > 0 and stream['taps'] == summary['taps'] > 0
            and n['beyond_30_um'] + p['beyond_30_um'] == latchup
            and all(x['taps'] > 0 and (x['farthest_um'] <= 30) == (x['beyond_30_um'] == 0) for x in (n, p)),
            'Missing tap coverage or inconsistent per-device checks')
    add('eng_adapter_stream', trial.build, TOP, trial.archive, trial.stream, stream['sha256'], stream['gds_sha256'],
        stream['source_def'], files['run/detail/routed.v'], 'layout/summary.json', 'layout/deck.json',
        'layout/connect.json', 'layout/deck.lyrdb.gz', stream['cells'], stream['std_cells'],
        ram['instances'], stream['signal_pins'], stripes, check['nets'], check['pins'], stream['vias'],
        int(check['clean']), check['crumbs'], summary['router_drc'][-1], deck['rules_checked'],
        deck['violations'], deck['wires'], latchup, summary['geometry_items'],
        int(stream['in_base_die']), int(stream['signoff']))
    add('eng_adapter_tap', trial.build, trial.base, recipe['master'], recipe['tap_distance_um'], stream['taps'],
        stream['fillers'], stream['components'], n['devices'], p['devices'], n['farthest_um'], p['farthest_um'],
        n['beyond_30_um'], p['beyond_30_um'])
    for name in sorted(set(counts) | {LUP}):
        add('eng_adapter_rule', trial.build, name, counts[name], deck['origin']['wires'].get(name, 0))


def verify_restart(db, member, summary, previous, trial):
    restart = summary['restart']
    digest, = db.execute('SELECT sha256 FROM eng_archive WHERE label=?', (previous.archive,)).fetchone()
    require(restart['archive'] == previous.archive and restart['archive_sha256'] == digest
            and restart['stage'] == trial.restart_stage, 'Wrong adapter restart source')
    for field, ext in [('layout_def', 'def'), ('odb', 'odb')]:
        path = 'run/' + trial.restart_stage + '.' + ext
        require(restart[field] == summary['source'][path] == member(previous.archive, path),
                'Adapter checkpoint changed ' + path)


def load_trees(add, summary):
    restart, files = summary['restart'], summary['source']
    raw = (TREE.evidence / 'proof.json').read_bytes()
    require(sha(raw) == files['run/proof.json'], 'Changed endpoint proof')
    proof = json.loads(raw)
    a, b = proof['before'], proof['after']
    require(a['sha256'] == restart['layout_def'] and b['sha256'] == files['run/branched.def']
            and proof['stage'] == 'branched' and a['buffers'] == 0 and b['buffers'] > 0
            and b['nets'] - a['nets'] == b['buffers']
            and all(a[key] == b[key] for key in ('digest', 'signals', 'terminals'))
            and proof['original_instances'] + b['buffers'] == summary['steps']['branched']['instances'],
            'Original adapter endpoints changed')
    add('eng_parent_connectivity', TREE.build, b['buffers'], b['signals'], b['terminals'], b['digest'])
    trees = summary['trees']
    require(sum(x['buffers'] for x in trees.values()) == b['buffers'] and len(trees) == 24
            and sum(x['bypass'] for x in trees.values()) == 3
            and trees['_000063_']['sinks'] == 2047 and trees['_035002_']['sinks'] == 4083,
            'Adapter tree count mismatch')
    for name, tree in sorted(trees.items()):
        add('eng_adapter_tree', TREE.build, name, tree['sinks'], tree['buffers'], tree['bypass'])
def load_paths(add, member, summary, previous, experiment):
    files = summary['source']
    raw = (experiment.evidence / 'terminal-proof.json').read_bytes()
    require(sha(raw) == files['layout/terminal-proof.json'], 'Changed postroute terminal proof')
    final = json.loads(raw)
    a = json.loads((TREE.evidence / 'proof.json').read_bytes())['before']
    pair = (previous, experiment)
    names = tuple(t.build.rsplit('-', 1)[1] for t in pair)
    require(final['placed'] == a['sha256'] and final[names[0]]['digest'] == final[names[1]]['digest']
            and set(names) == set(summary['focus']), 'Postroute terminal groups or timing sources differ')
    for name, trial in zip(names, pair):
        result = final[name]
        require(result['sha256'] == member(trial.archive, 'run/detail/routed.def')
                and result['signals'] == a['signals'] and result['terminals'] == a['terminals'],
                'Incomplete final terminal coverage')
        require(set(summary['focus'][name]) == {'SS', 'FF'}, 'Missing control path timing')
        for corner, measurements in summary['focus'][name].items():
            folder = 'detail' if corner == 'SS' else 'fast'
            report = 'layout/focus/' + name + '/' + corner + '/focus.rpt'
            require(measurements['odb'] == member(trial.archive, 'run/detail/routed.odb')
                    and measurements['spef'] == member(trial.archive, 'run/' + folder + '/routed.spef')
                    and files[report] == member(experiment.archive, report), 'Wrong control path source')
            add('eng_adapter_path', experiment.build, trial.build, corner, '_110848_', '_112017_',
                measurements['slack_ps'], measurements['buffers'], measurements['buffer_delay_ps'],
                experiment.archive, report)


def load_hold(db, add, member, summary):
    files = summary['source']
    raw = (HOLD.evidence / 'm4.json').read_bytes()
    require(sha(raw) == files['layout/m4.json'], 'Changed M4 measurement')
    access = json.loads(raw)
    region = summary['recipe']['access_keepout_nm']
    require(access['rect_nm'] == region == [235296, 54912, 235320, 54936]
            and access['tree']['overlap_nm2'] > 0 and access['hold']['overlap_nm2'] == 0
            and access['tree']['access_pin'] == access['hold']['access_pin'],
            'Missing or misplaced M4 access repair')
    for side, trial in (('tree', TREE), ('hold', HOLD)):
        require(access[side]['source_def'] == member(trial.archive, 'run/detail/routed.def')
                and access[side]['stream'] == member(trial.archive, trial.stream), 'Wrong M4 source')
    proof = json.loads((HOLD.evidence / 'terminal-proof.json').read_bytes())
    before = json.loads((TREE.evidence / 'terminal-proof.json').read_bytes())['tree']
    after = proof['hold']
    cts, = db.execute("SELECT instances FROM eng_parent_step WHERE build=? AND stage='cts'",
                      (TREE.build,)).fetchone()
    require(proof['tree'] == before and after['buffers'] - before['buffers'] == summary['inserted']
            == summary['steps']['hold']['instances'] - cts, 'Changed adapter hold count')
    pre, post = (summary['hold_check'][key] for key in ('PRE_REPAIR', 'POST_REPAIR'))
    add('eng_adapter_hold', HOLD.build, TREE.build, summary['inserted'], summary['violators'],
        pre['hold_ps'], post['hold_ps'], pre['hold_tns_ps'], post['hold_tns_ps'], *region,
        after['signals'], after['terminals'], after['digest'], HOLD.archive, 'layout/terminal-proof.json')
    raw = (HOLD.evidence / 'interface.json').read_bytes()
    require(sha(raw) == files['layout/interface.json'], 'Changed M4 interface check')
    interfaces = json.loads(raw)
    for name, trial in [('tap', TAP), ('tree', TREE), ('hold', HOLD)]:
        item = interfaces[name]
        total, = db.execute("SELECT markers FROM eng_adapter_rule WHERE build=? AND rule='M4.S.2'",
                            (trial.build,)).fetchone()
        require(item['rule'] == 'M4.S.2' and item['min_horizontal_nm'] == 40
                and item['gaps_nm'] == {'24': 135} and item['macros'] == 16
                and item['predicted_edges'] == item['per_macro_pairs'] * item['macros'] * 2
                == item['matched_edges'] + item['missing_edges']
                and item['measured_edges'] == item['matched_edges'] + item['extra_edges'] == total
                and item['markers_sha256'] == member(trial.archive, 'layout/deck.lyrdb.gz')
                and item['lef_sha256'] == member(trial.archive, 'variants/syncadapter/models/ram2p_64x127.lef')
                and item['placement_sha256'] == member(trial.archive, 'variants/syncadapter/placement.tcl'),
                'Inconsistent M4 interface markers ' + name)
