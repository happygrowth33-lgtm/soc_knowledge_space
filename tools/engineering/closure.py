"""Connect the physical experiments to the archived bytes and the physical board run."""
from pathlib import Path
from .history import ENG, ROOT, canonical, load, manifest, require, sha


def populate(db, add):
    def member(archive, path):
        result = db.execute('SELECT sha256 FROM eng_member WHERE archive=? AND path=?',
                            (archive, path)).fetchone()
        require(result, 'Missing archive member ' + archive + '/' + path)
        return result[0]

    kit = {p:h for p,h in load('gds/kit.json').items() if p.endswith('.lib')}
    cloud = manifest((ROOT/'runs/2026-12-30-cloud/cloud/INPUTS.sha256').read_text())
    for lib in load('records/conditions.json'):
        path = lib['file']
        require(lib['sha256'] == kit.pop(path) == cloud['./flow/' + path],
                'Mismatched Liberty input ' + path)
        require(lib['corner'] == {'lib':'SS','ff':'FF'}[path.split('/')[0]], 'Wrong Liberty corner')
        add('eng_liberty',path,lib['sha256'],lib['corner'],lib['nominal_v'],lib['nominal_c'],lib['default'])
    require(not kit, 'Missing Liberty inputs')

    for build, in db.execute("""SELECT build FROM rtl_build
                              WHERE json_extract(configuration,'$.baseline') IS NOT NULL"""):
        require(db.execute('SELECT 1 FROM eng_gds_delta WHERE build=?', (build,)).fetchone(),
                'Incompatible route baseline ' + build)

    # Validate matching design inputs before showing cross-platform results together.
    def check_board(variant, job, builds):
        board = load(f'records/builds/kv260-{variant}.json')
        fp = board['archive']
        run = ROOT/f'runs/2026-12-31-{variant}'
        inputs = (run/'fpga/inputs.sha256').read_bytes()
        require(sha(inputs) == board['config']['inputs_manifest'] == member(fp, f'results/fpga_{variant}/inputs.sha256'),
                'Different FPGA inputs')
        expected = {Path(p).name: h for p, h in board['files'].items()}
        expected.update({'probe.sv': board['config']['probe_sha256'],
                         'build.tcl': board['config']['constraints_sha256'],
                         'kv260_probe.v': member(fp, 'fpga/kv260_probe.v')})
        require(expected == manifest(inputs.decode()), 'Incomplete FPGA build manifest')
        for p, h in expected.items():
            prefix = f'stages/{variant}/' if p.startswith('hbf_') else 'fpga/'
            require(member(fp, prefix + p) == h, 'Different board input ' + p)
        for build in builds:
            route = load('records/builds/' + build + '.json')
            require(route['files'] == board['files'] and all(route['config'][key] == board['config'][key]
                    for key in ('probe_sha256','parameters')), 'Different probe inputs ' + build)
        package = f'results/fpga_{variant}/out/package/'
        require(member(fp, package + 'SHA256SUMS') == sha((run/'fpga/MANIFEST').read_bytes()),
                'Wrong board manifest')
        for p, h in manifest((run/'fpga/MANIFEST').read_text()).items():
            require(member(fp, package + p) == h, 'Wrong FPGA payload ' + p)
        require(member(fp, f'{job}/run.log') == sha((run/'fpga/board.log').read_bytes())
                == sha((ENG/f'records/jobs/{job}/run.log').read_bytes()), 'Different board evidence')
        for sim in ('verilator.log', 'xsim.log'):
            require(member(fp, sim) == sha((run/sim).read_bytes())
                    == load(f'records/jobs/{job}/job.json')['reference_sha256'], 'Simulator mismatch ' + sim)

    check_board('reset', 'KV-003', ('gds-reset', 'gds-reset-eco', 'gds-reset-guard-p2via'))
    check_board('direct', 'KV-004', ('gds-direct-guard-p2via',))

    check_board('tile', 'KV-005', ('gds-tile-near',))
    check_board('tileq', 'KV-006', ())
    check_board('duoq', 'KV-007', ())
    check_board('tagq', 'KV-008', ())
    check_board('capq', 'KV-010', ())
    check_board('pick0', 'KV-011', ())
    check_board('sliceq', 'KV-012', ())
    check_board('slice0', 'KV-013', ())
    queued = load('records/builds/gds-tileq-base.json')
    board = load('records/builds/kv260-tileq.json')
    require(queued['files'] == board['files'] and queued['block']=='hbf_rd_dir'
            and set(queued['config']['parameters']) == {'PL_LG=7','NP_Q=1','LAT_Q=1'}
            and set(board['config']['parameters']) == {'PL_LG=7','BLK_LG=10','NP_Q=1','LAT_Q=1'},
            'Different queued DUT or parameters')

    die = load('records/die-detail.json')
    refs = load('records/die-placements.json')
    require(die['source'] == refs['source'] and die['sha256'] == refs['sha256']
            and len(refs['placements']['hbf_base_die_ch']) == die['channels'], 'Wrong hierarchy references')
    label = 'gds-die-detail'
    require(sha((ENG/'records/die-detail.json').read_bytes()) == member(label, 'die/integrated.json')
            and member(label, 'die/original.gds.gz') == die['source']
            and member(label, 'die/' + die['file']) == die['sha256'], 'Die archive mismatch')
    require(die['status'] == 'partial hierarchy' and die['unimplemented'], 'No full-die signoff evidence')
    add('eng_die', die['top'], label, 'die/' + die['file'], die['sha256'], die['channels'],
        die['cells'], die['status'], ', '.join(die['unimplemented']))
    count = 0
    for macro in die['macros']:
        delta = macro['delta_dbu2']
        require(set(map(int,delta)) == {40,45,50,55,60,65,70,75,80,235} and min(delta.values()) >= 0,
                'Missing or invalid matching layers')
        require(len(refs['placements'][macro['cell']]) == macro['per_channel']
                and macro['placements'] == die['channels'] * macro['per_channel']
                and member(label, 'die/' + macro['file']) == macro['sha256'], 'Macro mismatch')
        if macro['replaced']:
            require(not any(delta.values()) and macro['reopened'], 'Invalid macro replacement')
            count += macro['placements']
        add('eng_die_macro', die['top'], macro['cell'], label, 'die/' + macro['file'],
            macro['per_channel'], macro['placements'], int(macro['replaced']), canonical(delta), macro['outline_um'])
    require(count == die['macro_placements'], 'Wrong number of placements')

    for row in load('records/grid.json') + load('records/pvt-grid.json'):
        build, corner, label = row['build'], row['corner'], row['archive']
        path = 'power/' + corner.lower() + '/'
        aligned = label.startswith('gds-pvt-grid-')
        prefix = 'gds-pvt-grid-' if aligned else 'gds-grid-'
        expected_v = 0.63 if corner == 'SS' else (0.77 if aligned else 0.70)
        require(label == prefix + build.removeprefix('gds-') and row['voltage_v'] == expected_v
                and row['odb'] == member(build,'route/ss/routed.odb')
                and row['spef'] == member(build,'route/' + corner.lower() + '/routed.spef'),
                'Wrong grid inputs ' + build)
        reports = dict(db.execute('SELECT path,sha256 FROM eng_member WHERE archive=? AND path LIKE ?',
                                  (label, path + '%')))
        require(row['reports'] == reports and all(path + p in reports for p in
                ('power.rpt','ir.log','power.tcl','VDD.csv','VSS.csv','VDD-em.rpt','VSS-em.rpt')),
                'Missing grid evidence ' + build)
        if row['seeds']:
            for f in ('activity.vcd','vectors.hex','sim.log','logic.v'):
                member(label, 'power/' + f)
            require(row['seeds'] == 8 and path + 'activity.rpt' in reports, 'Missing activity evidence')
        add('eng_grid_history', build, corner, label, row['voltage_v'], 'VCD' if row['seeds'] else 'vectorless',
            row['seeds'], row['annotated'], row['unannotated'], row['warning'], *row['power_mw'],
            *row['drop_mv'], *row['peak_ua'], path + 'power.rpt', path + 'ir.log')
        db.execute("INSERT OR IGNORE INTO eng_storage_link VALUES(?,?,'Power and IR drop')", (build,label))
    require(not db.execute('SELECT archive FROM eng_grid_history GROUP BY archive HAVING count(*)<>2').fetchone(),
            'Expected two grid corners per build')
