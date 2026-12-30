from pathlib import Path
import subprocess as sp, re, sys, hashlib, json, concurrent.futures as cf
key=sys.argv[1]
root=Path('stage')
src=root/'bench'
dest=Path('replay')/key
dest.mkdir(parents=True)
net=root/'runs'/key/'ss/routed.v'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
data,physical=re.subn(r'^[ \t]*(?:FILLER\w*|TAPCELL\w*)\s+\S+\s*\(\s*\);', '',net.read_text(),flags=re.M)
(dest/'logic.v').write_text(data)
args=[src/'gate_tb.sv',src/'ff.v',src/'cells.v',dest/'logic.v']
if key.split('-')[0].endswith('q'):args.append(src/'probe.sv')
sp.run(['iverilog','-g2012','-s','gate_tb','-o',dest/'run.vvp',*args],check=True)
ref=(Path('scripts')/(key.split('-')[0]+'.hex')).read_text().lower().split()
assert len(ref)==len(set(x[:4] for x in ref))==512
def run(i):
    d=dest/str(i)
    d.mkdir()
    cases=ref[64*i:64*(i+1)]
    (d/'vectors.hex').write_text('\n'.join(cases)+'\n')
    with (d/'run.log').open('w') as out:
        sp.run(['vvp','../run.vvp'],cwd=d,stdout=out,stderr=sp.STDOUT,timeout=1500,check=True)
    log=(d/'run.log').read_text()
    assert [a+b for a,b in re.findall(r'DIR_CASE seed=(\w+) status=(\w+)',log)]==cases
    cycles=int(re.search('GATE_PASS seeds=64 completions=4096 cycles=(\\d+)',log)[1])
    assert cycles==sum(int(x[4:],16)&32767 for x in cases)
    print(i,'PASS',cycles,flush=True)
    return cycles
with cf.ThreadPoolExecutor(max_workers=4) as ex: cycles=sum(ex.map(run,range(8)))
report=dict(key=key,net_sha256=sha(net),omitted_no_port_fill_or_tap=physical,reference_sha256=sha(Path('scripts')/(key.split('-')[0]+'.hex')),seeds=512,completions=32768,cycles=cycles,status='pass')
(dest/'result.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
