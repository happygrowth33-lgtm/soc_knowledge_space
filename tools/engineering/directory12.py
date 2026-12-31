"""Trace the standalone ECO12 read-directory layouts to the previous slot and their own inputs."""
import json
from pathlib import Path

from .history import ROOT, require, sha

EVIDENCE = ROOT/'wiki/evidence'
PRIOR = 'gds-slice0-fit'
SLOT = 'layout/hbf_rd_dir.gds'
PLANE = 'rtl/hbf/hbf_rd_plane.sv'
CASES = {'no invalidate', 'page', 'block', 'other page'}


def register_replay(add, member, key, archive, row):
    test = row['gate']
    net = 'route/ss/routed.v'
    log = 'gate/result.log'
    require(test['v_sha256'] == member(archive, net)
            and test['logic_sha256'] == member(archive, 'gate/logic.v')
            and test['log_sha256'] == member(archive, log)
            and sha((str(test['rc'])+'\n').encode()) == member(archive, 'gate/result.rc'),
            'Directory replay is from a different netlist or run')
    require(test['omitted'] == row['stream']['taps'] + row['stream']['fillers'],
            'Unexpected number of portless cells omitted')
    groups = test['breakdown']
    require({g['scenario'] for g in groups} == CASES and len(groups) == 4, 'Incomplete replay')
    errors = 0
    for g in groups:
        mismatch, unknown = g['failures'], g['unknowns']
        require(g['cases'] == 32 and len(set(mismatch+unknown)) == len(mismatch)+len(unknown)
                and set(mismatch+unknown) <= set(range(32)), 'Invalid plane IDs')
        errors += len(mismatch)+len(unknown)
        add('eng_directory_replay', key, g['scenario'], g['cases'], len(mismatch), len(unknown),
            archive, log, net)
    require((test['rc'] == 0) == (errors == 0), 'Gate replay result disagrees with counts')


def register_timing(add, member, key, archive, row):
    measurements = row['corners']
    require({(r['corner'], r['period_ps']) for r in measurements} ==
            {(c,p) for c in ('SS','FF') for p in (900,3000)} and len(measurements) == 4,
            'Incomplete directory sweep')
    for r in measurements:
        period, corner = r['period_ps'], r['corner']
        if row['variant'] == 'local':
            require(r.get('grid_connected') is False and r['grid_errors'] == ['PSM-0069','PSM-0069']
                    and not row['connectivity']['clean'], 'Unusable local grid incorrectly promoted')
        else:
            require(row['connectivity']['clean'] and not row['route']['drc'],
                    'Unexpected connectivity or detailed route failure')
        prefix = 'route/'+('3000/' if period == 3000 else '')+corner.lower()+'/'
        spef = 'route/'+corner.lower()+'/routed.spef'
        require(r['root'] == prefix and member(archive, prefix+'route.rc') == sha(b'0\n'),
                'Directory timing check did not finish')
        expected = {'route.log','hold.rpt','setup.rpt','electrical.rpt','power.rpt','applied.sdc','routed.spef'}
        if period == 3000:
            expected.add('sta.tcl')
        require(set(r['reports']) == expected, 'Incomplete timing evidence')
        for file, h in r['reports'].items():
            path = spef if file == 'routed.spef' else prefix+file
            require(h == member(archive, path), 'Changed timing input or report '+path)
        a, b = r['setup'], r['hold']
        require(all((p['slack_ps'] < 0) == (p['tns_ps'] < 0) for p in (a,b)),
                'Inconsistent negative slack')
        add('eng_directory_corner', key, corner, period, a['slack_ps'], b['slack_ps'],
            a['tns_ps'], b['tns_ps'], r['electrical'], r['power_mw'], int(r['power_converged']),
            a['start'], a['end'], b['start'], b['end'], archive, prefix+'route.log', spef, prefix+'applied.sdc')


def register_restart(add, member, key, archive, row):
    """A post-placement physical change must refer to its actual global checkpoint."""
    r = row['restart']
    source = 'gds-'+r['predecessor'] if r['predecessor'] else archive
    require(r['checkpoint'] == 'route/ss/eco.odb' and r['recipe'] == 'route/resume.tcl'
            and r['checkpoint_sha256'] == member(source, r['checkpoint']) == member(archive, r['checkpoint'])
            and r['recipe_sha256'] == member(archive, r['recipe'])
            and r['launcher_sha256'] == member(archive, r['launcher'])
            and r['archiver'] == member(archive, 'route/store_resumed.py'), 'Unpinned directory restart')
    if row['variant'] == 'drive':
        require(r['predecessor'] == 'eco12-dir-host' and r['threads'] == 2 and r['end_iteration'] == 40
                and r['driver'] == 'place9489' and r['net'] == 'net9489'
                and r['before'] == 'BUFx10_ASAP7_75t_R' and r['after'] == 'BUFx16f_ASAP7_75t_R'
                and r['resized_odb'] == member(archive, 'route/ss/resized.odb')
                and r['ff_recipe'] == member(archive, 'route/ff.tcl')
                and r['finalization'] == member(archive, 'route/finalize.sh'), 'Wrong buffer trial')
        change = 'Resize place9489 from BUFx10 to BUFx16f, legalize and reroute.'
    else:
        require(row['variant'] == 'local' and not r['predecessor'] and r['threads'] == r['end_iteration'] == 5
                and r['snapshot'] == member(archive, 'route/full_route_snapshot.log')
                and r['blocked_analysis'] == member(archive, 'route/blocked_extract.py')
                and r['original_log'] == r['snapshot'] == member(archive, 'route/original/route.log')
                and r['original_rc'] == 143 and member(archive, 'route/original/route.rc') == sha(b'143\n')
                and r['full_iterations'][r['end_iteration']] == row['route']['drc']
                and r['full_iterations'][-1] > 10000 and row['route']['drc_report_entries'] > 0
                and r['resumed_at'] > row['route']['started'],
                'Missing bounded routing snapshot')
        change = 'Bounded replay after global routing. Original DRT stopped at high congestion. Supply shorts block use.'
    add('eng_directory_restart', key, r['predecessor'], source, r['checkpoint'], r['checkpoint_sha256'],
        archive, r['recipe'], r['threads'], r['end_iteration'], change)


def register_controller(add, member):
    """Use the original controller-managed workload without merging it with the host test."""
    arc = 'gds-eco12-dir-regression'
    evidence = 'evidence/controller.json'
    raw = (EVIDENCE/'eco12/directory/controller.json').read_bytes()
    require(member(arc, evidence) == sha(raw), 'Changed controller replay evidence')
    report = json.loads(raw)
    require(report['reference'] == member(arc, 'reference.hex') == member(PRIOR, 'reference.hex'),
            'Different directory workload')
    for name in ('cells.v','ff.v','gate_tb.sv','probe.sv'):
        require(member(arc, 'bench/'+name) == member(PRIOR, 'bench/'+name),
                'Directory testbench changed '+name)
    require(set(report['results']) == {'host','sync'}, 'Missing controller replay')
    for variant, result in report['results'].items():
        key = 'eco12-dir-'+variant
        source = 'gds-'+key
        require(result['variant'] == variant and len(result['groups']) == 8
                and member(arc, variant+'/replay.json') == sha((json.dumps(result, indent=2, sort_keys=True)+'\n').encode())
                and result['logic'] == member(source, 'gate/logic.v')
                and result['netlist'] == member(source, 'route/ss/routed.v'),
                'Controller replay used a different netlist')
        add('eng_storage_link', key, arc, 'Controller-managed read replay')
        for i, group in enumerate(result['groups']):
            path = variant+'/'+str(i)+'/'
            original = 'replay/'+str(i)+'/'
            require(group['group'] == i and group['seeds'] == 64 and group['passed']
                    and member(arc, path+'run.rc') == sha(b'0\n')
                    and group['vectors'] == member(arc, path+'vectors.hex') == member(PRIOR, original+'vectors.hex')
                    and group['log'] == member(arc, path+'run.log')
                    and member(arc, path+'compared.log') == member(PRIOR, original+'run.log'),
                    'Controller outputs or timing counts differ from the reference')
            add('eng_directory_controller', key, i, group['seeds'], group['seeds']*64, group['cycles'],
                int(group['passed']), arc, path+'vectors.hex', path+'run.log', evidence)
        require(result['passed'] and result['seeds'] == 512
                and result['cycles'] == sum(g['cycles'] for g in result['groups']) == 169677,
                'Controller-managed read totals disagree')


def populate(db, add, member, ids, version, build):
    prior = (EVIDENCE/'eco7/slot.json').read_bytes()
    require(json.loads(prior)['sha256'] == member(PRIOR, SLOT), 'Wrong reference GDS')
    base = dict(db.execute("""SELECT s.source,s.version FROM eng_parent_synthesis s
                              WHERE s.archive='gds-eco11-synthesis' AND s.block='hbf_rd_dir'"""))
    require(set(base) == {'sdd','worktree','slice0'}, 'Missing directory synthesis baseline')
    libraries = {'platform/'+corner.lower()+'/'+path:h for corner,path,h in
                 db.execute('SELECT corner,path,sha256 FROM eng_aligned_liberty')}
    require(len(libraries) == 10, 'Incomplete SS and FF library set')
    expected_platform = None
    for variant, source in [('host','sdd'), ('sync','sdd'), ('local','worktree'), ('drive','sdd')]:
        key = 'eco12-dir-'+variant
        arc = 'gds-'+key
        evidence = 'evidence/summary.json'
        raw = (EVIDENCE/'eco12/directory'/(variant+'.json')).read_bytes()
        require(member(arc, evidence) == sha(raw), 'Directory evidence changed '+variant)
        row = json.loads(raw)
        require(row['variant'] == variant and row['build'] == key, 'Mislabeled directory')
        mapping, route, stream = row['mapping'], row['route'], row['stream']
        files = mapping['sources']
        require(member(arc, 'synth/map.json') == sha((json.dumps(mapping, indent=2, sort_keys=True)+'\n').encode())
                and member(arc, 'synth/rtl.json') == sha((json.dumps(files, indent=2, sort_keys=True)+'\n').encode())
                and member(arc, 'synth/synth.ys') == mapping['recipe']
                and member(arc, 'synth/synth.rc') == sha(b'0\n')
                and member(arc, 'synth/synth.log') == mapping['synth_log']
                and member(arc, 'synth/mapped.v') == member(arc, 'route/ss/mapped.v') == mapping['netlist'],
                'Mismatched directory synthesis '+variant)
        expected = dict(db.execute('SELECT path,sha256 FROM rtl_file WHERE version=?', (base[source],)))
        ref = db.execute("""SELECT recipe,netlist_sha256,logic FROM eng_parent_synthesis
                            WHERE version=? AND block='hbf_rd_dir' AND archive='gds-eco11-synthesis'""", (base[source],)).fetchone()
        require(ref[0] == mapping['recipe'], 'Different directory synthesis recipe')
        if variant in ('host','drive'):
            expected[PLANE] = sha((ROOT/'engineering/gds/eco11/host/hbf_rd_plane.sv').read_bytes())
            require(expected[PLANE].startswith('29080b58') and ref[1] != mapping['netlist'],
                    'Missing host invalidation change')
            if variant == 'drive':
                uid = ids['eco12-dir-host']
                require(mapping['netlist'] == member('gds-eco12-dir-host', 'synth/mapped.v')
                        and 'restart' in row, 'The drive experiment must reuse host synthesis')
            else:
                uid = version('eco12-directory-host', files, 'read child synthesis / directory',
                              'Host invalidation only on the synchronized directory. Standalone routed replacement.')
                db.execute('INSERT INTO rtl_requirement SELECT ?,requirement,basis FROM rtl_requirement WHERE version=?',
                           (uid, base['sdd']))
        else:
            uid = base[source]
            require((ref[1],ref[2]) == (mapping['netlist'],mapping['cells']), 'Control remapped')
        ids[key] = uid
        require(len(files) == 5 and files == expected, 'Directory source mismatch '+key)
        for name, h in files.items():
            require(h == member(arc, 'synth/src/'+Path(name).name), 'Changed RTL '+name)
        for name, h in row['methods'].items():
            require(h == member(arc, name), 'Changed directory physical method or check '+name)
        for name, h in route['reports'].items():
            require(h == member(arc, 'route/'+name), 'Changed directory route object '+name)
        methods = {n:h for n,h in row['methods'].items() if not n.startswith('layout/')}
        platform = dict(openroad=row['openroad'], flow=route['reports']['run.tcl'],
                        routing_lef=route['reports']['routing.lef'], methods=methods, kit=stream['kit'])
        if expected_platform is None:
            expected_platform = platform
        require({n:h for n,h in methods.items() if n.endswith('.lib')} == libraries, 'Physical library mismatch')
        require(platform == expected_platform and methods['methods/prior.json'] == sha(prior)
                and platform['routing_lef'] == member(PRIOR, 'route/routing.lef'),
                'Directory controls do not share the physical boundary')
        require(stream['top'] == 'hbf_rd_dir' and stream['status'] == 'pass'
                and stream['gds_sha256'] == member(arc, SLOT)
                and stream['def_sha256'] == member(arc, 'route/ss/routed.def')
                and stream['matched_labels'] == stream['pins'] == 398
                and stream['bounds_um'] == [[0,0],[86.4,86.4]], 'Invalid directory stream')
        fit, conn, deck = row['compatibility'], row['connectivity'], row['public_deck']
        # Reconstruct the pin report byte for byte from the old slot, changing only the GDS identity.
        pins = dict(json.loads(prior), sha256=stream['gds_sha256'])
        require(sha((json.dumps(pins, indent=2, sort_keys=True)+'\n').encode()) == member(arc, 'layout/pincheck.json'),
                'Signal location, power stripe polarity or outline differs from the old slot')
        require(fit['prior_gds'] == member(PRIOR, SLOT) and fit['signal_matches'] == 396-len(fit['signal_differences'])
                and fit['same_boundary'] and not fit['signal_differences'] and not fit['extra_signals']
                and fit['rail_matches'] == {'VDD':32, 'VSS':32}
                and conn['ports'] == 396 and deck['violations'] == sum(deck['by_rule'].values()),
                'Invalid compatibility or geometry evidence')
        config = dict(platform, period_ps=900, top='hbf_rd_dir', recipe=mapping['recipe'],
                      mapped_sha256=mapping['netlist'], prior=PRIOR, threads=3)
        if 'restart' in row:
            config.update(threads=row['restart']['threads'], restart=row['restart'])
        build(key, uid, 'hbf_rd_dir', 'GDS', variant, config, stream['gds_sha256'], arc)
        add('eng_parent_synthesis', key, uid, 'hbf_rd_dir', variant, arc, 'synth/', mapping['recipe'],
            mapping['netlist'], mapping['cells'], 0, 396, row['mapped_area_um2'], 900)
        add('eng_layout', key, member(arc, 'route/ss/routed.v'), member(arc, 'route/ss/routed.spef'))
        add('eng_directory_route', key, variant, PRIOR, base['sdd'], arc, evidence, SLOT,
            mapping['netlist'], stream['gds_sha256'], mapping['cells'], stream['components'],
            stream['fillers'], stream['taps'], route['area_um2'], route['wire_um'], fit['signal_matches'],
            sum(fit['rail_matches'].values()), int(fit['same_boundary']), route['drc'], int(conn['clean']),
            deck['rules_checked'], deck['violations'], deck['wires'])
        if 'restart' in row:
            register_restart(add, member, key, arc, row)
        register_timing(add, member, key, arc, row)
        register_replay(add, member, key, arc, row)
    register_controller(add, member)
