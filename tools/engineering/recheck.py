"""Keep the original corner observations and validate the later rechecks against archived inputs."""
from collections import Counter
from .history import ENG, ROOT, load, manifest, require, sha

# A netlist replay and an RTL cross-check can disagree. Show both outcomes.
CANDIDATES = {
    'bank': ('XSim failed', 'Probe, NP_Q=LAT_Q=0', 'XF diverged at 530 ns despite a passing gate replay.', 'Reject'),
    'pick': ('Not tested', 'Directory, NP_Q=LAT_Q=1', 'First grant encoder. No matching functional test.', 'Hold for verification'),
    'direct': ('KV-004 passed', 'Probe, NP_Q=LAT_Q=0', 'Verilator, XSim, gate replay and KV260 agree. Setup regressed.', 'Hold for setup'),
    'select': ('Not tested', 'Directory, NP_Q=LAT_Q=1', 'Different queue parameters from KV-004. Setup remains open.', 'Hold for verification'),
    'rx64': ('RTL matched', 'RX, 64-bit CRC groups', 'Two simulators and gate replay agree. Setup and hold remain open.', 'Hold for timing'),
    'rx128': ('RTL matched', 'RX, 128-bit CRC groups', 'Two simulators and gate replay agree. Setup and electrical checks remain open.', 'Investigate setup'),
}


def populate(db, add):
    def member(archive, path):
        row = db.execute('SELECT sha256 FROM eng_member WHERE archive=? AND path=?', (archive, path)).fetchone()
        require(row, 'Missing archive member ' + archive + '/' + path)
        return row[0]

    def record(name, path):
        filename = 'records/' + name + '.json'
        require(sha((ENG / filename).read_bytes()) == member('gds-pvt', path), 'Report digest mismatch ' + name)
        return load(filename)

    lib = record('pvt-libraries', 'library.json')
    record('ecc-boundary', 'ecc/interface.json')
    require(Counter(r['corner'] for r in lib['libraries']) == {'SS': 5, 'FF': 5}, 'Incomplete library set')
    old = {r[0] for r in db.execute('SELECT sha256 FROM eng_liberty')}
    new = {r['sha256'] for r in lib['libraries']}
    require(old - new == {lib['old']} and new - old == {lib['new']} and lib['matched_cells'] == 56
            and lib['table_bytes_differ'], 'Unexpected library change')
    for r in lib['libraries']:
        require(member('gds-pvt', 'lib/' + r['file']) == r['sha256'], 'Unverified library ' + r['file'])
        add('eng_aligned_liberty', r['file'], r['sha256'], r['corner'], r['nominal_v'], r['nominal_c'], r['default'])

    for group in ('current', 'earlier'):
        for r in record('pvt-' + group, group + '.json'):
            build, corner = r['build'], r['corner']
            name, low = build.removeprefix('gds-'), corner.lower()
            legacy = group == 'earlier'
            old_row = db.execute("""SELECT * FROM eng_gds_corner JOIN eng_gds USING(build)
                                    WHERE build=? AND corner=?""", (build, corner)).fetchone()
            require(old_row and r['top'] == old_row['top'] and r['period_ps'] == old_row['period_ps']
                    and legacy == (old_row['kind'] == 'existing DEF'), 'Different STA target ' + build)
            # The legacy runs extracted only one SPEF and reused it for both library corners.
            inputs = ('ss/routed.odb', 'ss/routed.spef', 'fixed.tcl') if legacy else (
                'route/ss/routed.odb', f'route/{low}/routed.spef', 'route/run.tcl')
            for key, path in zip(('odb', 'spef', 'flow'), inputs):
                require(member(build, path) == r[key], 'Changed recheck input ' + build + '/' + path)
            report = f'sta/{name}/{low}/route.log'
            require(member('gds-pvt', report) == r['log'], 'Wrong timing report ' + build)
            if corner == 'SS':
                require(all(r[k] == old_row[k] for k in ('setup_ps', 'hold_ps', 'electrical')),
                        'Unchanged slow corner did not reproduce ' + build)
            add('eng_retime', build, corner, r['period_ps'], r['setup_ps'], r['hold_ps'],
                r['setup_tns_ps'], r['hold_tns_ps'], r['electrical'], 'gds-pvt', report)
            db.execute("INSERT OR IGNORE INTO eng_storage_link VALUES(?, 'gds-pvt', 'Aligned corners')", (build,))

    run = ROOT / 'runs/2026-12-31-direct'
    for key, assessment in CANDIDATES.items():
        build = 'gds-' + key + '-guard-p2via'
        cfg = load('records/builds/' + build + '.json')['config']
        require(cfg['candidate_patch'] == member(build, 'synth/candidate.patch') == sha((run / (key + '.patch')).read_bytes())
                and cfg['libraries'] == member('gds-pvt', 'library.json'), 'Different candidate inputs ' + build)
        add('eng_candidate', build, cfg['rtl_parent'], *assessment)
        db.execute("INSERT OR IGNORE INTO eng_storage_link VALUES(?, 'gds-pvt', 'Aligned corners')", (build,))
    from .p0 import populate as add_p0
    add_p0(db, add, member)
    from .channel import populate as add_channel
    add_channel(db, add, member)
    require(not db.execute("""SELECT g.build FROM eng_gds g LEFT JOIN eng_candidate c USING(build)
                              LEFT JOIN eng_p0_run p USING(build)
                              LEFT JOIN eng_retime r USING(build) GROUP BY g.build
                              HAVING count(r.corner) <> CASE WHEN c.build IS NULL AND p.build IS NULL THEN 2 ELSE 0 END""").fetchone(),
            'Incomplete corner coverage')
    # Preserve the patch parent for an outline change but never compare it as an equal-area ECO.
    require(not db.execute("""SELECT n.build FROM eng_candidate t JOIN eng_gds_status n USING(build)
                            JOIN eng_gds_status b ON b.build=t.prior JOIN rtl_build r ON r.build=n.build
                            WHERE n.top<>b.top OR n.period_ps<>b.period_ps OR n.version=b.version
                            OR ((n.width_um<>b.width_um OR n.height_um<>b.height_um)
                            AND NOT (coalesce(json_extract(r.configuration,'$.campaign'),'')='ECO7'
                            AND t.prior='gds-tileq-base' AND n.width_um=86.4 AND n.height_um=86.4
                            AND b.width_um=96 AND b.height_um=96))""").fetchone(),'Untracked outline change')
    require(not db.execute("""SELECT d.build FROM eng_candidate_delta d JOIN eng_gds g USING(build)
                            JOIN eng_gds_status b ON b.build=d.prior WHERE d.top<>b.top OR d.period_ps<>b.period_ps
                            OR d.version=d.previous_version OR g.width_um<>b.width_um OR g.height_um<>b.height_um""").fetchone(),
            'Invalid RTL comparison')

    def compare(path):
        return member('gds-rx-compare', 'compare/' + path)

    digest = compare('capture.txt')
    for tool in ('measured.txt', 'verilator.txt'):
        require(digest == compare(tool) == sha((run / ('rx-' + tool)).read_bytes()), 'Different RX results ' + tool)
    lines = (run / 'rx-measured.txt').read_text().splitlines()
    require(len(lines) == 8 and all(line.startswith(f'RX_PASS seed={i} cycles=4096 ')
            for i, line in enumerate(lines, 1)), 'Incomplete RX run')
    stimuli = run / 'rx-stimuli.sha256'
    inputs = manifest(stimuli.read_text())
    require(sha(stimuli.read_bytes()) == compare('stimuli.sha256') and len(set(inputs.values())) == 8
            and inputs == {f'stimulus_{i}.hex': compare(f'stimulus_{i}.hex') for i in range(1, 9)},
            'Repeated or missing RX stimuli')
