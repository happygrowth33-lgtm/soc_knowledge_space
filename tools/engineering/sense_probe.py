"""Check the KV-019 board signatures against the exact one-hot directory revision."""
import json

from . import directory13
from .history import ENG, ROOT, manifest, require, sha
from .runner import bank_compare

ARCHIVE = 'gds-eco13-fpga'
BUILD = 'kv260-sense'
FIRST = BUILD+'-dsp'
PRIOR = ARCHIVE+'-dsp'
JOB = 'KV-019'
EVIDENCE = ROOT/'wiki/evidence/eco13'
IMPL = 'fpga/cloud/results/fpga_sense/'
IMAGE = 'kv260-hbf-probe.bit.bin'
XSM = 'fpga/cloud/xsim/'
EVENTS = 'fpga/events.log'
SUMMARY = 'fpga/summary.json'
SOURCES = ('hbf_fifo.sv', 'hbf_pkg.sv', 'hbf_rd_dir.sv', 'hbf_rd_plane.sv', 'hbf_rr.sv')


def senses(seed):
    """Expected order by circular distance once all contenders are ready."""
    pivot, kind, group = seed & 31, (seed >> 5) & 3, (seed >> 7) & 3
    row = 0xb866 ^ ((seed % 128 * 0xd55b) & 0xffff)
    yield 8, row, pivot, 1, 1
    if group == 0:
        yield (23 if kind == 0 else 26), row, pivot, 0, (0 if kind in (1, 2) else 4)
    else:
        first = 1 + (kind % 2 if group == 3 else kind)
        stride = 1 << (group - 1)
        for i in range(2 + 2*group):
            plane = (pivot + first + i*stride) % 32
            yield 40 + 2*i, row ^ 0x4000 ^ plane, plane, 1, 1 + i % 4


def signature(events):
    """Fold sense and transfer once per active clock, even if both buses carry data."""
    words = {}
    for tick, row, plane, slot, level in events:
        tag = 2*plane + slot
        page = (row & 0x7fff) ^ ((row >> 15) << 14)
        words[tick] = words.get(tick, 0) ^ page ^ (tag << 3) ^ level ^ tick
        words[tick + 2] = page ^ (tag << 8) ^ (level << 5) ^ 25 ^ ((tick + 2) << 8)
    sig = 0x6243
    for tick in sorted(words):
        sig = ((sig << 4) & 0x7fff) ^ (sig >> 11) ^ words[tick]
    return 0x80200000 | sig


def check_vectors(vectors, digest):
    """Verify the complete simulation traces separately from board signature checks."""
    cases = vectors.splitlines(keepends=True)
    require(len(cases) == 512, 'Incomplete directory probe')
    events, directed, rows, grants = [], {}, [], []
    wraps = [0]*4
    for i, line in enumerate(cases):
        seed = (0x15a3 + i*0x9e37) & 0xffff
        group, case = (seed >> 7) & 3, seed % 128
        ordered = list(senses(seed))
        word = signature(ordered)
        require(line == f'RETRY_CASE seed={seed:04x} status={word:08x}\n'.encode(),
                'Unexpected directory signature at index '+str(i))
        trace = ''.join(f'SENSE seed={seed:04x} tick={t:02d} row={row:04x} plane={p:02d} slot={s} level={l}\n'
                        for t,row,p,s,l in ordered)
        events.append(trace)
        # The passive RTL monitor samples one clock before each emitted sense.
        sequence = [entry[2] for entry in ordered[1:]]
        wraps[group] += sequence != sorted(sequence)
        mask = sum(1 << plane for plane in sequence)
        for j,(tick, _, plane, _, _) in enumerate(ordered):
            winner = 1 << plane
            requests = mask if j else winner
            grants.append(f'GRANT seed={seed:04x} tick={tick-1:02d} requests={requests:08x} winner={winner:08x}\n')
            if j:
                mask &= ~winner
        if group == 0:
            directed[case] = ''.join(f'SENSE id={case} request={req} expected={e[-1]} observed={e[-1]:03b}\n'
                                     for req,e in zip((1,4),ordered))
        record = dict(index=i, seed=f'{seed:04x}', group=group, case=case, pivot=seed%32, senses=len(ordered),
                      status=f'{word:08x}', events_sha256=sha(trace.encode()), status_sha256=sha(line))
        rows.append(json.dumps(record,sort_keys=True)+'\n')
    require(sha(''.join(rows).encode()) == digest('fpga/seeds.jsonl'), 'Per-seed probe record changed')
    require(len(directed) == 128 and sha(''.join(directed[i] for i in range(128)).encode())
            == digest('fpga/reference/senses.log'), 'Directed retry levels differ')
    require(sha(''.join(grants).encode()) == digest('fpga/monitor/grants.log')
            and sha(vectors) == digest('fpga/monitor/cases.log'), 'Simulated grant trace differs')
    fault = f'FIXED_PRIORITY_FAULT detected={sum(wraps)} unexpected=0 cases={wraps}\n'
    require(wraps == [0,12,40,112] and sha(fault.encode()) == digest('fpga/negative.log'),
            'Fixed-priority simulation control differs')
    raw = ''.join(events).encode()
    require(len(raw.splitlines()) == 2944 and sha(raw) == digest(EVENTS)
            == digest('fpga/portable/senses.log') == digest(XSM+'senses.log'), 'Simulated sense trace differs')


def verify_sources(files, member):
    """The FPGA and ASIC share only the five design files. Preserve their canonical paths."""
    inputs = {n: member(ARCHIVE,'fpga/stages/sense/'+n) for n in SOURCES}
    require(files == {'rtl/hbf/'+n: h for n,h in inputs.items()} and
            all(h == member(directory13.ARC,'synth/src/'+n) for n,h in inputs.items()),
            'Directory sources differ between FPGA and GDS')
    for before, now in (('methods/directed.sv','template.sv'), ('rtl/directed/directed.sv','directed.sv')):
        require(member(ARCHIVE,'fpga/reference/'+now) == member(directory13.ARC,before),
                'Different retry reference '+now)
    for n in ('probe.sv','kv260_probe.v','build.tcl'):
        inputs[n] = member(ARCHIVE,'fpga/fpga/'+n)
    # This probe instantiates PL_LG=7, NP_Q=0, LAT_Q=0 and 32 planes.
    require(inputs['probe.sv'] == '1bd83727d5d17c12b3f9dbe8526b24e068dc37352bea9925d528ad1882724c3c',
            'Unexpected directory profile or checker')
    return inputs


def check_manifest(digest, path, entries):
    text = ''.join(f'{h}  {name}\n' for name,h in entries.items())
    require(sha(text.encode()) == digest(path), 'Vivado manifest differs '+path)


def verify_route(digest, inputs, summary, expected_drc=0):
    check_manifest(digest, IMPL+'inputs.sha256', inputs)
    products = {n: digest(IMPL+'out/'+n) for n in (
        'drc.rpt', 'route.rpt', 'timing.rpt', 'utilization.rpt', 'routed.dcp', IMAGE)}
    check_manifest(digest, IMPL+'out/manifest.sha256', products)
    require(digest('fpga/cloud/vivado.rc') == digest(XSM+'xsim.rc') == sha(b'0\n'),
            'KV-019 cloud tool failure')
    require({n+'.rpt':v for n,v in summary['reports'].items()} ==
            {n:v for n,v in products.items() if n.endswith('.rpt')}
            and not any(summary[n] for n in ('setup_failing','hold_failing','routing_errors'))
            and summary['drc'] == expected_drc
            and min(summary['setup_ns'],summary['hold_ns']) >= 0
            and min(summary['clb_luts'],summary['clb_registers']) > 0, 'KV-019 report mismatch')

    return products


def verify_prior(member, inputs, vectors):
    def first(name):
        return member(PRIOR,'fpga/initial/'+name.removeprefix('fpga/'))

    old = dict(inputs)
    old['build.tcl'] = first('fpga/fpga/build.tcl')
    require(old['build.tcl'] == '5c17f65fc95f09aea7fe8ffd2b30cdcab4a1204c84a73fd3b6df9aa9ca294975'
            and inputs['build.tcl'] == 'b32ff10f81928f7c1e8d72923d041df74eabd67f929b9ad41b6e9289ac51a2e4',
            'Unverified DSP mapping options')
    for name,h in old.items():
        path = ('fpga/stages/sense/' if name in SOURCES else 'fpga/fpga/') + name
        require(first(path) == h, 'First implementation input differs '+name)
    require(first('fpga/fpga/check.sv') == member(ARCHIVE,'fpga/fpga/check.sv')
            and first(XSM+'cases.log') == sha(vectors) and first(XSM+'senses.log') == member(ARCHIVE,EVENTS),
            'XSim workload changed between implementation trials')
    raw = (EVIDENCE/'initial.json').read_bytes()
    require(sha(raw) == first(SUMMARY)
            and sha((EVIDENCE/'initial.sha256').read_bytes()) == first(IMPL+'out/manifest.sha256'),
            'First implementation evidence mismatch')
    summary = json.loads(raw)
    products = verify_route(first,old,summary,expected_drc=3)
    require(products['drc.rpt'] == 'da127a2808f43e3651185039349ffb7e6eb9c2d2c0b04b99cd2c94fd6fd8d79e',
            'Unexpected DSP warnings')
    return dict(tcl=old['build.tcl'],reports=products,summary=summary,board_tested=False,
                directory=directory13.KEY,PL_LG=7,NP_Q=0,LAT_Q=0)


def verify_package(digest, inputs, job, summary):
    products = verify_route(digest,inputs,summary)
    records = ENG/'records/board'
    current = (records/(BUILD+'.sha256')).read_bytes()
    package = manifest(current.decode())
    require(sha(current) == digest('fpga/package/SHA256SUMS'), 'Different board package manifest')
    previous = manifest((records/'kv260-host.sha256').read_text())
    require(package.keys() == previous.keys() and {n for n in package if package[n] != previous[n]}
            == {IMAGE,'vectors.txt'}, 'Expected only a new image and reference vectors')
    for name,h in package.items():
        require(h == digest('fpga/package/'+name), 'KV-019 package member differs '+name)
    require(package[IMAGE] == products[IMAGE] == job['input_sha256'], 'Different FPGA image on KV260')
    return package,products


def verify_board(job, raw, vectors, digest):
    require(job['job'] == 'kv260' and job['build'] == BUILD and job['state'] == 'pass'
            and job['restored'] == 'k26-starter-kits.bit.bin operating'
            and job['seeds'] == 512 and job['check_steps'] == 32768, 'Incomplete KV-019 run')
    require(job['log_sha256'] == sha(raw) and bank_compare(raw, BUILD)
            == job['vectors_sha256'] == digest('fpga/package/vectors.txt'),
            'Directory signatures or restoration differ')
    require(sha(vectors) == job['reference_sha256'] == digest('fpga/oracle.log')
            == digest('fpga/portable/cases.log'), 'Model, Verilator and XSim disagree')
    check_vectors(vectors,digest)


def populate(db,add,member,ids,version,build):
    def digest(path):
        return member(ARCHIVE,path)

    def evidence(name,path):
        raw = (EVIDENCE/name).read_bytes()
        require(sha(raw) == digest(path), 'KV-019 evidence mismatch '+name)
        return raw

    job = json.loads(evidence('kv260.json','fpga/'+JOB+'/job.json'))
    raw = evidence('board.log','fpga/'+JOB+'/run.log')
    vectors = evidence('xsim.log',XSM+'cases.log')
    f = json.loads(evidence('fpga.json',SUMMARY))
    verify_board(job,raw,vectors,digest)
    files = dict(db.execute('SELECT path,sha256 FROM rtl_file WHERE version=?',(ids[directory13.KEY],)))
    inputs = verify_sources(files,member)
    package,products = verify_package(digest,inputs,job,f)
    first = verify_prior(member,inputs,vectors)
    require(first['reports'][IMAGE] != job['input_sha256'], 'Board reused the DSP implementation')
    for name in ('probe.sv','kv260_probe.v'):
        files['fpga/'+name] = inputs[name]
    uid = version('eco13-sense-probe',files,'KV260 read-directory probe',
                  'All five one-hot directory RTL files with a seed sequencer and status checker.')
    add('rtl_requirement',uid,'nand/N30','Host retry after page or block invalidation with modeled array responses')
    add('rtl_requirement',uid,'need/retry','Retry level selection and sense arbitration under contention')
    build(FIRST,uid,'hbf_rd_dir','FPGA','DSP warnings, implementation only',first,
          first['reports'][IMAGE],PRIOR)
    initial = first['summary']
    add('eng_fpga_trial',FIRST,PRIOR,'fpga/initial/summary.json',initial['setup_ns'],initial['hold_ns'],
        initial['clb_luts'],initial['clb_registers'],initial['drc'],initial['routing_errors'])
    cfg = dict(previous=FIRST,board_tested=True,package=package,tcl=inputs['build.tcl'],oracle=digest('fpga/oracle.py'),
               checker=digest('fpga/fpga/check.sv'),reports=products,monitor=digest('fpga/monitor/check.sv'),
               grants=digest('fpga/monitor/grants.log'),records=digest('fpga/seeds.jsonl'),
               fault_test=digest('fpga/negative.py'),fault_log=digest('fpga/negative.log'),
               directory=directory13.KEY,PL_LG=7,NP_Q=0,LAT_Q=0)
    build(BUILD,uid,'hbf_rd_dir','FPGA','one-hot sense arbitration',cfg,job['input_sha256'],ARCHIVE)
    add('eng_attempt',JOB,BUILD,job['job'],job['started'],job['ended'],job['state'],
        job['input_sha256'],job['vectors_sha256'],'wiki/evidence/eco13/board.log',job['log_sha256'],
        job['restored'],'512 board signatures with modeled array responses, including 128 retry and '
        '384 contention cases. Simulation captured 2,944 grants. No real NAND or ASIC timing credit.')
    add('eng_fpga_implementation',JOB,ARCHIVE,IMPL+'out/manifest.sha256',f['setup_ns'],f['hold_ns'],
        f['clb_luts'],f['clb_registers'],f['drc'],f['routing_errors'])
    add('eng_directory_probe',JOB,directory13.KEY,len(SOURCES),32,job['seeds'],job['check_steps'],
        128,384,2944,ARCHIVE,XSM+'cases.log',EVENTS,SUMMARY)
