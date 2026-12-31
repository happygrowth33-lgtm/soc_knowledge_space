"""Recompute probe differences from board captures and bind the 30-test suites to each cut."""
import json
import re

from .history import ROOT, require, sha
from .regression11 import ARC as READ_ARCHIVE, FOLDER, SCOPE

ARC = 'gds-eco11-isolation'
PLANE = 'rtl/hbf/hbf_rd_plane.sv'
CUTS = ('sdd', 'host', 'internal', 'both', 'localplane')


def serialized(data):
    return (json.dumps(data, indent=2, sort_keys=True)+'\n').encode()


def words(text):
    pairs = re.findall(r'^(?:RETRY|SYNC)_CASE seed=([0-9a-f]{4}) status=([0-9a-f]{8})$', text, re.M)
    require([int(k, 16) for k, _ in pairs] == [(0x15a3+i*0x9e37) & 0xffff for i in range(512)],
            'Missing, reordered or duplicate retry vectors')
    return [int(v, 16) for _, v in pairs]


def compare(trace, golden):
    status = words(trace)
    differences = [i for i, (a, b) in enumerate(zip(status, golden)) if a != b]
    return [sum(((0x15a3+i*0x9e37) & 7) == k for i in differences) for k in range(8)]


def populate(add, member, ids, version):
    def check(path, data):
        require(sha(data) == member(ARC, 'isolation/'+path), 'Changed isolation evidence '+path)

    raw = (FOLDER/'isolation.json').read_bytes()
    check('isolation.json', raw)
    info = json.loads(raw)
    jobs, runs = info['jobs'], info['runs']
    check('jobs.json', serialized(jobs))
    require(set(runs) == set(CUTS) and set(jobs) == {v+'-read' for v in CUTS[1:]}, 'Incomplete retry matrix')
    base = json.loads((FOLDER/'sim_inputs.json').read_bytes())['jobs.json']['sdd-read']
    golden = words((FOLDER.parent/'eco10/board.log').read_text())
    failing = words((FOLDER/'board.log').read_text())
    require(sum(a != b for a, b in zip(golden, failing)) == 192, 'Unexpected board controls')
    excerpts = ROOT/'engineering/gds/eco11'
    check('capture.sv', (excerpts/'capture.sv').read_bytes())
    original = runs['sdd']['read']
    for tag in CUTS:
        key = tag+'-read'
        cut = runs[tag]
        job = base if tag == 'sdd' else jobs[key]
        read, capture = cut['read'], cut['capture']
        require(job['files'].keys() == base['files'].keys() and job['args'] == base['args']
                and job['env'] == base['env'] and job['tag'] == tag and read['name'] == key
                and read['args'] == base['args'] and read['env']['SEED'] == '909'
                and all(read[k] == original[k] for k in ('verilator', 'python', 'cocotb', 'numpy', 'env', 'cases')),
                'Changed test configuration '+tag)
        delta = {n for n,h in job['files'].items() if base['files'][n] != h}
        require(delta == (set() if tag == 'sdd' else {PLANE}), 'Unexpected RTL substitution '+tag)
        path = excerpts if tag == 'sdd' else (excerpts.parent/'eco10' if tag == 'localplane' else excerpts/tag)
        plane_hash = sha((path/'hbf_rd_plane.sv').read_bytes())
        require(plane_hash == job['files'][PLANE], 'Wrong published plane '+tag)
        expected = {'hbf_rd_plane.sv': plane_hash, 'hbf_pkg.sv': job['files']['rtl/hbf/hbf_pkg.sv'],
                    'probe.sv': sha((excerpts/'probe.sv').read_bytes()),
                    'capture.sv': sha((excerpts/'capture.sv').read_bytes())}
        require(capture['variant'] == tag and capture['files'] == expected
                and capture['args'] == runs['sdd']['capture']['args'], 'Changed probe '+tag)
        for name, digest in expected.items():
            require(member(ARC, 'isolation/probe/'+tag+'/'+name) == digest, 'Probe input mismatch '+name)
        trace = 'isolation/probe/'+tag+'/trace.log'
        trace_hash = sha(cut['trace'].encode())
        require(trace_hash == member(ARC, trace), 'Changed probe trace '+tag)
        cases = compare(cut['trace'], golden)
        require(cases == capture['cases'] and sum(cases) == capture['failures']
                and (tag != 'sdd' or words(cut['trace']) == failing), 'Wrong probe comparison '+tag)

        archive = READ_ARCHIVE if tag == 'sdd' else ARC
        prefix = ('sims/' if tag == 'sdd' else 'isolation/')+'runs/'+key+'/'
        require(member(archive, prefix+'summary.json') == sha(serialized(read))
                and not read['errors'] and not read['skipped']
                and len(read['cases']) == len(set(read['cases'])) == 30
                and set(read['failed']) <= set(read['cases'])
                and read['passed']+len(read['failed']) == 30 and read['rc'] == int(bool(read['failed'])),
                'Incomplete read run '+tag)
        for name, digest in read['evidence'].items():
            require(member(archive, prefix+name) == digest, 'Missing read artifact '+name)
        xml, = [n for n in read['evidence'] if n.endswith('/read.xml')]
        if tag == 'sdd':
            uid = ids['eco11-sim-sdd-read']
        else:
            require(read['manifest'] == member(ARC, 'isolation/jobs.json'), 'Read manifest changed')
            for name, digest in job['files'].items():
                require(member(ARC, prefix+name) == digest, 'Missing input '+name)
            rtl = {n:h for n,h in job['files'].items() if n.startswith('rtl/')}
            uid = version('eco11-isolate-'+tag, rtl, 'whole simulation RTL / read',
                          'Single read plane substitution on adbdae87. Simulation only.')
            for requirement in SCOPE['read']:
                add('rtl_requirement', uid, requirement, 'Retry isolation in simulation only')
        add('eng_retry_isolation', 'eco11-isolate-'+tag, uid, tag, plane_hash,
            read['passed'], len(read['failed']), 512, sum(cases), ARC, 'Simulation only', trace, trace_hash,
            archive, prefix+'run.log', prefix+xml, 909, ', '.join(read['failed']),
            'eco11-sdd-read', 'KV-016', 1)
