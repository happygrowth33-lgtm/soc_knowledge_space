"""Bind KV-017 to the synchronized read plane and preserve its N30 failure."""
import json

from .history import ENG, ROOT, manifest, require, sha
from .runner import sync_evidence

ARCHIVE = 'gds-eco11-fpga'
BUILD = 'kv260-sync'
JOB = 'KV-017'
COMMIT = 'adbdae87028454664a39f33ec55fdc32b1b54b9e'
EVIDENCE = ROOT/'wiki/evidence/eco11'
SOURCE = ENG/'gds/eco11'
IMPL = 'out/probe/results/fpga_probe/'


def check_replay(digest, records, vectors, job):
    """Rebuild the two passive Verilator traces independently of the folded signatures."""
    prior = sha((EVIDENCE.parent/'eco10/xsim.log').read_bytes())
    require(prior == job['required_sha256'] == digest('probe/replay/oracle.log')
            == digest('probe/replay/prior/cases.log'), 'KV-016 replay differs')
    require(sha(vectors.replace(b'SYNC_CASE', b'RETRY_CASE')) == digest('probe/replay/sync/cases.log'),
            'KV-017 replay differs')
    for mode, rc in [('prior', b'0\n'), ('sync', b'1\n')]:
        folder = 'probe/replay/'+mode+'/'
        require(digest(folder+'check.rc') == sha(rc) and digest(folder+'observe.rc') == sha(b'0\n'),
                'Wrong result for original or passive checker')
        senses = []
        for row in records:
            seed = int(row['seed'], 16)
            case = row['case']
            trace = [(4, seed ^ 1, 0), (16, seed, 1+(seed//8)%4)]
            if case in (1, 2):
                trace.append((32, seed ^ 1024, 0))
            if case == 2:
                trace.append((44, seed ^ 2048, 0))
            trace.append((56, seed, row['required_level' if mode == 'prior' else 'requested_level']))
            for tick, page, level in trace:
                senses.append(f'SENSE seed={seed:04x} step={tick:02d} row={page:04x} level={level}\n')
        require(len(senses) == 1728 and sha(''.join(senses).encode()) == digest(folder+'senses.log'),
                'Passive sense port trace differs '+mode)


def populate(add, member, version, build):
    def digest(path):
        return member(ARCHIVE, path)

    def evidence(name, path):
        raw = (EVIDENCE/name).read_bytes()
        require(sha(raw) == digest(path), 'KV-017 evidence mismatch '+name)
        return raw

    job = json.loads(evidence('kv260.json', JOB+'/job.json'))
    raw = evidence('board.log', JOB+'/run.log')
    vectors = evidence('xsim.log', 'out/probe/xsim/cases.log')
    rows = evidence('seeds.jsonl', JOB+'/seeds.jsonl')
    proof, expected, counts = sync_evidence(raw)
    require(job['job'] == 'kv260' and job['build'] == BUILD and job['state'] == 'pass'
            and job['design_state'] == 'failed' and job['n30_failures'] == sum(counts) == 192
            and job['case_failures'] == counts == [64,64,0,64,0,0,0,0]
            and job['restored'] == 'k26-starter-kits.bit.bin operating'
            and job['seeds'] == 512 and job['check_steps'] == 32768, 'Incomplete KV-017 reproduction')
    require(job['log_sha256'] == sha(raw) and proof == job['vectors_sha256'] == digest('probe/package/vectors.txt')
            and rows == expected and sha(rows) == job['seeds_sha256'] == digest('probe/comparison.jsonl'),
            'Different board diagnostics or per-seed proof')
    require(sha(vectors) == job['reference_sha256'] == digest('probe/oracle.log')
            == digest('probe/portable/cases.log'), 'Synchronized model, Verilator and XSim disagree')
    check_replay(digest, [json.loads(line) for line in rows.splitlines()], vectors, job)

    snapshot = json.loads((EVIDENCE.parent/'eco10/sdd.json').read_bytes())
    prior = json.loads((EVIDENCE.parent/'eco10/worktree.json').read_bytes())
    require(snapshot['base_commit'] == COMMIT, 'Unexpected synchronized source revision')
    inputs = {}
    files = {}
    for name in ('hbf_pkg.sv', 'hbf_rd_plane.sv'):
        path = 'rtl/hbf/'+name
        files[path] = inputs[name] = digest('probe/stages/probe/'+name)
        require(snapshot['files'][path] == inputs[name] and
                prior['files'][path] == digest('probe/replay/prior/'+name), 'Wrong plane revision '+name)
    for name in ('probe.sv', 'kv260_probe.v'):
        files['fpga/'+name] = inputs[name] = digest('probe/fpga/'+name)
    inputs['build.tcl'] = digest('probe/fpga/build.tcl')
    for name in ('probe.sv', 'check.sv'):
        require(sha((SOURCE.parent/'eco10'/name).read_bytes()) == digest('probe/replay/'+name),
                'Original KV-016 checker changed')
    for name in ('hbf_rd_plane.sv', 'probe.sv', 'check.sv'):
        expected = inputs[name] if name in inputs else digest('probe/fpga/check.sv')
        require(sha((SOURCE/name).read_bytes()) == expected, 'Published probe differs '+name)
    require(inputs['probe.sv'] == digest('probe/replay/probe.sv'), 'On-chip checker changed')

    def verify_manifest(path, entries):
        text = ''.join(f'{h}  {name}\n' for name, h in entries.items())
        require(sha(text.encode()) == digest(path), 'Vivado manifest differs '+path)

    verify_manifest(IMPL+'inputs.sha256', inputs)
    products = {n: digest(IMPL+'out/'+n) for n in (
        'drc.rpt', 'route.rpt', 'timing.rpt', 'utilization.rpt', 'routed.dcp', 'kv260-hbf-probe.bit.bin')}
    verify_manifest(IMPL+'out/manifest.sha256', products)
    require(digest('out/probe/vivado.rc') == digest('out/probe/xsim/xsim.rc') == sha(b'0\n'),
            'KV-017 cloud tool failure')
    package_text = (ENG/'records/board'/(BUILD+'.sha256')).read_text()
    package = manifest(package_text)
    require(sha(package_text.encode()) == digest('probe/package/SHA256SUMS'), 'Board package manifest differs')
    for name, h in package.items():
        require(h == digest('probe/package/'+name), 'Wrong KV-017 package member '+name)
    image = 'kv260-hbf-probe.bit.bin'
    require(products[image] == job['input_sha256'] == package[image], 'Different image on KV260')

    summary = (EVIDENCE/'fpga.json').read_bytes()
    require(sha(summary) == '7fce33fc4bf79e7f811e43ee5fab8768c9720ebe0eda33ea2dfd86a1ff2cd754', 'KV-017 metrics changed')
    f = json.loads(summary)
    require({n+'.rpt':v for n,v in f['reports'].items()} ==
            {n:v for n,v in products.items() if n.endswith('.rpt')}
            and not any(f[n] for n in ('setup_failing','hold_failing','drc','routing_errors'))
            and min(f['setup_ns'],f['hold_ns']) >= 0, 'KV-017 report mismatch')

    uid = version('eco11-sync-probe', files, 'KV260 synchronized host retry',
                  'Read plane and package from '+COMMIT+' with the original KV-016 on-chip checker.')
    add('rtl_requirement', uid, 'nand/N30', '192 failed host retries after page or block invalidation')
    add('rtl_requirement', uid, 'need/retry', 'Host retry level selection only')
    build(BUILD, uid, 'hbf_rd_plane', 'FPGA', 'synchronized host retry',
          dict(package=package, tcl=inputs['build.tcl'], source_commit=COMMIT, reports=products,
               checker=digest('probe/fpga/check.sv'), oracle=digest('probe/oracle.py'),
               baseline=digest('probe/replay/oracle.py'), observer=digest('probe/replay/observe.sv'),
               seeds_sha256=sha(rows)), job['input_sha256'], ARCHIVE)
    add('eng_attempt', JOB, BUILD, job['job'], job['started'], job['ended'], job['design_state'],
        job['input_sha256'], proof, 'wiki/evidence/eco11/board.log', job['log_sha256'], job['restored'],
        'N30 failed on 192 of 512 seeds. The board reproduced the synchronized design defect '
        'in cases 0, 1 and 3. Firmware restored. Host retry only.')
    add('eng_fpga_implementation', JOB, ARCHIVE, IMPL+'out/manifest.sha256', f['setup_ns'], f['hold_ns'],
        f['clb_luts'], f['clb_registers'], f['drc'], f['routing_errors'])
