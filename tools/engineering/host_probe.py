"""Trace KV-018 from the two-slot plane sources to the restored board."""
import json

from .history import ENG, ROOT, manifest, require, sha
from .runner import bank_compare

ARCHIVE = 'gds-eco12-fpga'
BUILD = 'kv260-host'
JOB = 'KV-018'
EVIDENCE = ROOT/'wiki/evidence/eco12'
SOURCE = ENG/'gds/eco11/host'
IMPL = 'fpga/cloud/results/fpga_host/'


def check_recovery(vectors, rows, digest):
    """Verify each result against KV-017 and all 1,728 passive sense events."""
    previous = (EVIDENCE.parent/'eco11/seeds.jsonl').read_bytes().splitlines()
    cases = vectors.splitlines(keepends=True)
    records = rows.splitlines()
    require(len(previous) == len(records) == len(cases) == 512, 'Incomplete host retry comparison')
    counts = [0]*8
    events = []
    for i, (old_line, line, record) in enumerate(zip(previous, cases, records)):
        old = json.loads(old_line)
        seed = (0x15a3+i*0x9e37)&0xffff
        case = seed%8
        level = old['required_level']
        changed = old['synchronized'] != old['required']
        require(old['index'] == i and old['seed'] == f'{seed:04x}' and old['case'] == case
                and changed == old['mismatch'] and sha(line) == old['required_sha256']
                and line == f"RETRY_CASE seed={seed:04x} status={old['required']}\n".encode(),
                'Unexpected baseline or host retry status')
        expected = dict(index=i, seed=old['seed'], case=case, recovered=changed,
                        required=old['required'], previous=old['synchronized'], observed=old['required'],
                        previous_sha256=old['synchronized_sha256'], observed_sha256=sha(line))
        require(json.loads(record) == expected, 'Wrong per-seed recovery record')
        counts[case] += changed
        trace = [(4, seed^1, 0), (16, seed, 1+(seed//8)%4)]
        if case in (1, 2):
            trace.append((32, seed^1024, 0))
        if case == 2:
            trace.append((44, seed^2048, 0))
        trace.append((56, seed, level))
        for clock, page, stage in trace:
            events.append(f'SENSE seed={seed:04x} step={clock:02d} row={page:04x} level={stage}\n')
    require(counts == [64,64,0,64,0,0,0,0] and len(events) == 1728 and
            sha(''.join(events).encode()) == digest('fpga/observer/senses.log'), 'Wrong recovery counts or senses')


def populate(add, member, version, build):
    def digest(path):
        return member(ARCHIVE, path)

    def evidence(name, path):
        raw = (EVIDENCE/name).read_bytes()
        require(sha(raw) == digest(path), 'KV-018 evidence mismatch '+name)
        return raw

    job = json.loads(evidence('kv260.json', 'fpga/'+JOB+'/job.json'))
    raw = evidence('board.log', 'fpga/'+JOB+'/run.log')
    vectors = evidence('xsim.log', 'fpga/cloud/xsim/cases.log')
    rows = evidence('seeds.jsonl', 'fpga/seeds.jsonl')
    require(job['job'] == 'kv260' and job['build'] == BUILD and job['state'] == 'pass'
            and job['restored'] == 'k26-starter-kits.bit.bin operating'
            and job['seeds'] == 512 and job['check_steps'] == 32768, 'Incomplete KV-018 run')
    require(job['log_sha256'] == sha(raw) and
            bank_compare(raw, BUILD) == job['vectors_sha256'] == digest('fpga/package/vectors.txt'),
            'Retry signatures or firmware restoration differ')
    require(sha(vectors) == job['reference_sha256'] == digest('fpga/oracle.log')
            == digest('fpga/portable/cases.log'), 'Host, Verilator and XSim disagree')
    require(vectors == (EVIDENCE.parent/'eco10/xsim.log').read_bytes()
            and sha(vectors) == digest('fpga/observer/cases.log'), 'Host recovery differs from KV-016')
    check_recovery(vectors, rows, digest)

    # Preserve canonical RTL paths for comparison against the frozen design review.
    files = {}
    inputs = {}
    for name in ('hbf_pkg.sv', 'hbf_rd_plane.sv'):
        files['rtl/hbf/'+name] = inputs[name] = digest('fpga/stages/host/'+name)
    for name in ('probe.sv', 'kv260_probe.v'):
        files['fpga/'+name] = inputs[name] = digest('fpga/fpga/'+name)
    inputs['build.tcl'] = digest('fpga/fpga/build.tcl')
    require(inputs['hbf_rd_plane.sv'] == sha((SOURCE/'hbf_rd_plane.sv').read_bytes())
            == '29080b58293233debc37946c579fe49703a6a35056a055644f9c38d1453a9577'
            and digest('fpga/stages/host/retry.patch') == sha((SOURCE/'retry.patch').read_bytes()),
            'Wrong host-only ECO')
    snapshot = json.loads((EVIDENCE.parent/'eco10/sdd.json').read_bytes())
    require(inputs['hbf_pkg.sv'] == snapshot['files']['rtl/hbf/hbf_pkg.sv'], 'HBF package changed')
    host = json.loads((EVIDENCE.parent/'eco11/isolation.json').read_bytes())['runs']['host']
    trial = [s for s in host['trace'].splitlines() if s.startswith('RETRY_CASE')]
    require(all(inputs[n] == host['capture']['files'][n] for n in ('hbf_rd_plane.sv','hbf_pkg.sv','probe.sv'))
            and trial == vectors.decode().splitlines(), 'Host-only isolation trial crossed RTL versions')
    for name in ('probe.sv', 'check.sv'):
        require(sha((ENG/'gds/eco10'/name).read_bytes()) == digest('fpga/fpga/'+name),
                'Original KV-016 checker changed '+name)

    def verify_manifest(path, entries):
        text = ''.join(f'{h}  {name}\n' for name, h in entries.items())
        require(sha(text.encode()) == digest(path), 'Vivado manifest differs '+path)

    verify_manifest(IMPL+'inputs.sha256', inputs)
    products = {n: digest(IMPL+'out/'+n) for n in (
        'drc.rpt', 'route.rpt', 'timing.rpt', 'utilization.rpt', 'routed.dcp', 'kv260-hbf-probe.bit.bin')}
    verify_manifest(IMPL+'out/manifest.sha256', products)
    require(digest('fpga/cloud/vivado.rc') == digest('fpga/cloud/xsim/xsim.rc') == sha(b'0\n'),
            'Retry probe cloud tool failure')
    package_text = (ENG/'records/board'/(BUILD+'.sha256')).read_text()
    package = manifest(package_text)
    require(sha(package_text.encode()) == digest('fpga/package/SHA256SUMS'),
            'Board package manifest differs')
    for name, h in package.items():
        require(h == digest('fpga/package/'+name), 'Wrong KV-018 package member '+name)
    image = 'kv260-hbf-probe.bit.bin'
    require(products[image] == job['input_sha256'] == package[image], 'Different retry image on KV260')

    previous = manifest((ENG/'records/board/kv260-retry.sha256').read_text())
    require(set(package) == set(previous) and {n for n in package if package[n]!=previous[n]} == {image},
            'The board image alone should differ from the KV-016 package')
    uid = version('eco12-host-probe', files, 'KV260 host-only retry patch',
                  'Minimal host retry patch on the synchronized read plane. Same checker as KV-016.')
    add('rtl_requirement', uid, 'nand/N30', 'Resident host retry after page or block invalidation')
    add('rtl_requirement', uid, 'need/retry', 'Host retry level selection only')
    build(BUILD, uid, 'hbf_rd_plane', 'FPGA', 'host-only retry patch',
          dict(package=package, tcl=inputs['build.tcl'], oracle=digest('fpga/oracle.py'),
               checker=digest('fpga/fpga/check.sv'), reports=products,
               observer=digest('fpga/observer/observe.sv'), patch=digest('fpga/stages/host/retry.patch'),
               recovery_sha256=sha(rows)),
          job['input_sha256'], ARCHIVE)
    add('eng_attempt', JOB, BUILD, job['job'], job['started'], job['ended'], job['state'],
        job['input_sha256'], job['vectors_sha256'], 'wiki/evidence/eco12/board.log', job['log_sha256'],
        job['restored'], 'Host retry patch restored 192 failing seeds and preserved 320 passing seeds. '
        'No NAND payload, device retry or product acceptance credit.')
    summary = evidence('fpga.json', 'fpga/summary.json')
    f = json.loads(summary)
    require({n+'.rpt':v for n,v in f['reports'].items()} ==
            {n:v for n,v in products.items() if n.endswith('.rpt')}
            and not any(f[n] for n in ('setup_failing','hold_failing','drc','routing_errors'))
            and min(f['setup_ns'],f['hold_ns'])>=0, 'KV-018 report mismatch')
    add('eng_fpga_implementation',JOB,ARCHIVE,IMPL+'out/manifest.sha256',f['setup_ns'],f['hold_ns'],
        f['clb_luts'],f['clb_registers'],f['drc'],f['routing_errors'])
