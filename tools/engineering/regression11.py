"""Load same-bench whole-RTL comparisons without transferring their results to parent P&R."""
import json

from .history import ROOT, canonical, require, sha

ARC = 'gds-eco11-simulation'
FOLDER = ROOT/'wiki/evidence/eco11'
SCOPE = {
    'read': ('nand/N30', 'need/retry', 'need/read_status'),
    'write': ('need/pending', 'need/write_answer', 'need/write_order', 'nand/N04'),
}


def populate(db, add, member, ids, version):
    def checked(path, digest):
        require(member(ARC, 'sims/'+path) == digest, 'Unverified ECO11 simulation input or output '+path)

    raw = (FOLDER/'simulations.json').read_bytes()
    checked('comparison.json', sha(raw))
    evidence = json.loads(raw)
    manifests = json.loads((FOLDER/'sim_inputs.json').read_bytes())
    jobs = {}
    for name, manifest in manifests.items():
        raw = (json.dumps(manifest, indent=2, sort_keys=True)+'\n').encode()
        checked(name, sha(raw))
        for key, job in manifest.items():
            require(key not in jobs, 'Duplicate simulation '+key)
            jobs[key] = job
            result = evidence['runs'][key]
            require(result['manifest']==name and result['manifest_hash']==sha(raw),
                    'Simulation manifest mismatch '+key)
    expected = {tag+'-read' for tag in ('local','sdd')}
    expected.update(tag+suffix+'-write' for tag in ('local','sdd','repair','single','drain')
                    for suffix in ('','2'))
    require(set(jobs)==set(evidence['runs'])==expected, 'Incomplete read/write comparison')
    for suite, pair in evidence['pairs'].items():
        local, remote = (jobs[tag+'-'+suite]['files'] for tag in ('local','sdd'))
        changed = {n:dict(local=h,sdd=remote[n]) for n,h in local.items() if h!=remote[n]}
        require(local.keys()==remote.keys() and changed==pair['changed'] and len(changed)==4
                and all(n.startswith('rtl/') for n in changed), 'Unexpected snapshot delta '+suite)

    # The original write runner removes individual successful test traces. Its transcript
    # records worst overhead for those runs. A failed limit_edge keeps the full raw trace.
    inputs = {}
    for key, job in sorted(jobs.items()):
        r = evidence['runs'][key]
        variant, suite, files = job['tag'], job['kind'], job['files']
        seed = int(job['env']['SEED'])
        expected_cmd = (['tb/hbf/run.py','read','PL_LG=5','SCR=0','LAY=1'] if suite=='read'
                        else ['tb/hbf_wr/run.py','write'])
        require(job['args']==expected_cmd and (variant,suite)==(r['variant'],r['suite'])
                and all(r['settings'][k]==v for k,v in job['env'].items())
                and (seed==909 if suite=='read' else seed in (1,2) and job['env']['DAT']=='1'),
                'Runner mismatch '+key)
        for path, h in files.items():
            source = variant if path.startswith('rtl/') else 'common'
            checked('inputs/'+source+'/'+path,h)
        rtl = {n:h for n,h in files.items() if n.startswith('rtl/')}
        local = jobs['local-'+suite]['files']
        require(files.keys()==local.keys() and all(files[n]==local[n] for n in files if n.startswith('tb/')),
                'Bench mismatch '+key)
        if variant in ('repair','single','drain'):
            require({n for n in files if files[n]!=local[n]}=={'rtl/hbf/hbf_wr_pln.sv'},
                    'Unexpected candidate edits '+key)
        if seed==2:
            require(job['reuse']==variant+'-write' and jobs[job['reuse']]['files']==files and
                    len(job['executable_sha256'])==64, 'Wrong seed replay '+key)
        if variant=='drain':
            candidate = ROOT/'engineering/gds/eco11/hbf_wr_pln.sv'
            require(sha(candidate.read_bytes())==rtl['rtl/hbf/hbf_wr_pln.sv'],
                    'Published drain scheduler differs from the simulated RTL')
        tag = 'eco11-sim-'+variant+'-'+suite
        if tag not in inputs:
            uid = ids[tag] = version(tag,rtl,'whole simulation RTL / '+suite,job['source'])
            inputs[tag] = (uid,rtl)
            for requirement in SCOPE[suite]:
                add('rtl_requirement',uid,requirement,'Component regression context only')
        uid, seen = inputs[tag]
        require(rtl==seen, 'Seed changed RTL '+key)
        root = 'runs/'+key+'/'
        checked(root+'summary.json',r['summary'])
        for path,h in r['evidence'].items():
            checked(root+path,h)
        require(r['evidence']['run.rc']==sha((str(r['rc'])+'\n').encode()) and
                {r['results'],r['xml'],'run.log','start.json',*r['trace']}<=r['evidence'].keys(),
                'Incomplete artifacts '+key)
        n = 30 if suite=='read' else 46
        require(n==r['cases']==r['passed']+len(r['failed']) and set(r['failed'])==set(r['errors'])
                and set(r['failed'])<=set(evidence['pairs'][suite]['cases'])
                and int(bool(r['failed']))==r['rc'], 'Invalid case counts '+key)
        attempt = 'eco11-'+key
        checker = files['tb/hbf/ref.py' if suite=='read' else 'tb/hbf_wr/ref_wr.py']
        add('eng_eco11_regression',attempt,uid,variant,suite,seed,r['passed'],len(r['failed']),n,
            r['simulated_ns'],'failed' if r['failed'] else 'passed',ARC,'sims/'+root+'run.log',
            'sims/'+root+r['xml'],checker,sha(canonical(rtl).encode()),r['tools']['verilator'],
            r['command'],'sims/'+root+r['results'])
        for test,detail in sorted(r['errors'].items()):
            add('eng_eco11_failure',attempt,test,detail)
        if suite=='write':
            event = r['latency']
            require(event['bound']==200 and (event['overhead']>200)==('limit_edge' in r['failed'])
                    and event['trace'] in r['evidence'], 'Incorrect plane hold result '+key)
            add('eng_eco11_plane_latency',attempt,event['plane'],*event['interval'],event['released'],
                event['overhead'],event['bound'],ARC,'sims/'+root+event['trace'])
    for tag, failed in evidence['parser_failure'].items():
        checked('unsupported046/'+tag+'-write/run.log',failed['log'])
    for tag,digest in evidence['edge'].items():
        checked('edge/'+tag+'/summary.json',digest)
