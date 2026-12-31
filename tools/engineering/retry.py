"""Trace KV-016 from the two-slot plane sources to the restored board."""
import json

from .history import ENG, ROOT, manifest, require, sha
from .runner import bank_compare

ARCHIVE = 'gds-eco10-fpga'
BUILD = 'kv260-retry'
JOB = 'KV-016'
EVIDENCE = ROOT/'wiki/evidence/eco10'
SOURCE = ENG/'gds/eco10'
IMPL = 'out/retry/results/fpga_retry/'


def populate(add, member, version, build):
    def digest(path):
        return member(ARCHIVE, path)

    def evidence(name, path):
        raw = (EVIDENCE/name).read_bytes()
        require(sha(raw) == digest(path), 'KV-016 evidence mismatch '+name)
        return raw

    job = json.loads(evidence('kv260.json', JOB+'/job.json'))
    raw = evidence('board.log', JOB+'/run.log')
    vectors = evidence('xsim.log', 'out/retry/xsim/cases.log')
    negative = evidence('negative.log', 'retry/negative.log')
    require(job['job'] == 'kv260' and job['build'] == BUILD and job['state'] == 'pass'
            and job['restored'] == 'k26-starter-kits.bit.bin operating'
            and job['seeds'] == 512 and job['check_steps'] == 32768, 'Incomplete KV-016 run')
    require(job['log_sha256'] == sha(raw) and
            bank_compare(raw, BUILD) == job['vectors_sha256'] == digest('retry/package/vectors.txt'),
            'Retry signatures or firmware restoration differ')
    require(sha(vectors) == job['reference_sha256'] == digest('retry/oracle.log')
            == digest('retry/portable/cases.log'), 'Host, Verilator and XSim disagree')
    require(negative.decode().splitlines() == [
        'missing_restart expected=192 detected=192 unexpected=0 scenarios=[0, 1, 3]',
        'drop_younger expected=64 detected=64 unexpected=0 scenarios=[1]',
        'unconditional_restart expected=128 detected=128 unexpected=0 scenarios=[6, 7]',
    ], 'Missing or unexpected retry fault detections')

    # Preserve canonical RTL paths for comparison against the frozen design review.
    files = {}
    inputs = {}
    for name in ('hbf_pkg.sv', 'hbf_rd_plane.sv'):
        files['rtl/hbf/'+name] = inputs[name] = digest('retry/stages/retry/'+name)
    for name in ('probe.sv', 'kv260_probe.v'):
        files['fpga/'+name] = inputs[name] = digest('retry/fpga/'+name)
    inputs['build.tcl'] = digest('retry/fpga/build.tcl')
    for name in ('hbf_rd_plane.sv', 'probe.sv', 'check.sv'):
        expected = inputs[name] if name in inputs else digest('retry/fpga/check.sv')
        require(sha((SOURCE/name).read_bytes()) == expected, 'Published probe differs '+name)

    def verify_manifest(path, entries):
        text = ''.join(f'{h}  {name}\n' for name, h in entries.items())
        require(sha(text.encode()) == digest(path), 'Vivado manifest differs '+path)

    verify_manifest(IMPL+'inputs.sha256', inputs)
    products = {n: digest(IMPL+'out/'+n) for n in (
        'drc.rpt', 'route.rpt', 'timing.rpt', 'utilization.rpt', 'routed.dcp', 'kv260-hbf-probe.bit.bin')}
    verify_manifest(IMPL+'out/manifest.sha256', products)
    require(digest('out/retry/vivado.rc') == digest('out/retry/xsim/xsim.rc') == sha(b'0\n'),
            'Retry probe cloud tool failure')
    package_text = (ENG/'records/board'/(BUILD+'.sha256')).read_text()
    package = manifest(package_text)
    require(sha(package_text.encode()) == digest('retry/package/SHA256SUMS'),
            'Board package manifest differs')
    for name, h in package.items():
        require(h == digest('retry/package/'+name), 'Wrong KV-016 package member '+name)
    image = 'kv260-hbf-probe.bit.bin'
    require(products[image] == job['input_sha256'] == package[image], 'Different retry image on KV260')

    uid = version('eco10-retry-probe', files, 'KV260 two-slot host retry',
                  'One hbf_rd_plane with modeled lookup, sense, transfer and fill responses.')
    add('rtl_requirement', uid, 'nand/N30', 'Resident host retry after page or block invalidation')
    add('rtl_requirement', uid, 'need/retry', 'Host retry level selection only')
    build(BUILD, uid, 'hbf_rd_plane', 'FPGA', 'two-slot host retry',
          dict(package=package, tcl=inputs['build.tcl'], oracle=digest('retry/oracle.py'),
               checker=digest('retry/fpga/check.sv'), reports=products, negative=digest('retry/negative.py')),
          job['input_sha256'], ARCHIVE)
    add('eng_attempt', JOB, BUILD, job['job'], job['started'], job['ended'], job['state'],
        job['input_sha256'], job['vectors_sha256'], 'wiki/evidence/eco10/board.log', job['log_sha256'],
        job['restored'], 'Eight host retry scenarios, 512 seeds, 32,768 clocks and 1,728 modeled senses. '
        'No NAND payload, device retry or product acceptance credit.')
    summary = (EVIDENCE/'fpga.json').read_bytes()
    require(sha(summary)=='c8580d9d62e9986dfd4edb99c410aa79500933d02a88c2182f587fa79c1fa636',
            'KV-016 metrics changed')
    f = json.loads(summary)
    require({n+'.rpt':v for n,v in f['reports'].items()} ==
            {n:v for n,v in products.items() if n.endswith('.rpt')}
            and not any(f[n] for n in ('setup_failing','hold_failing','drc','routing_errors'))
            and min(f['setup_ns'],f['hold_ns'])>=0, 'KV-016 report mismatch')
    add('eng_fpga_implementation',JOB,ARCHIVE,IMPL+'out/manifest.sha256',f['setup_ns'],f['hold_ns'],
        f['clb_luts'],f['clb_registers'],f['drc'],f['routing_errors'])
