from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess as sp, re,hashlib,json,sys

source=Path('s3/compare')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def prepare(k):
    d=Path('s3/gates')/k
    d.mkdir(exist_ok=True,parents=True)
    p=Path('stage/runs')/k/'ss/routed.v'
    logic,count=re.subn(r'^[ \t]*(?:FILLER\w*|TAPCELL\w*)\s+\S+\s*\(\s*\);','',p.read_text(),flags=re.M)
    (d/'logic.v').write_text(logic)
    with (d/'build.log').open('w') as out:
        sp.run(['iverilog','-g2012','-s','rx_gates','-o',d/'run.vvp',source/'rx_gates.sv',
                'stage/bench/ff.v','stage/bench/cells.v',d/'logic.v'],stdout=out,stderr=sp.STDOUT,check=True)
    return dict(key=k,removed_fill_tap=count,net_sha256=sha(p),frames=[],cycles=32768,status='pass')
def replay(arg):
    k,i=arg
    d=Path('s3/gates')/k/str(i)
    d.mkdir(exist_ok=True)
    vectors=source/('frames_'+str(i)+'.hex')
    if not (d/'frames.hex').exists():(d/'frames.hex').symlink_to(vectors.resolve())
    with (d/'run.log').open('w') as out:
        sp.run(['vvp','../run.vvp'],cwd=d,stdout=out,stderr=sp.STDOUT,timeout=920,check=True)
    assert 'GATE_RX_PASS cycles=4096 pins=2075' in (d/'run.log').read_text()
    print(k,i,'OK',flush=True)
    return sha(vectors)
keys=sys.argv[1:]
with ThreadPoolExecutor(16) as pool:
    reports=list(pool.map(prepare,keys))
    jobs=[(k,i) for i in range(1,9) for k in keys]
    tasks={j:pool.submit(replay,j) for j in jobs}
    for r in reports:
        k=r['key']
        r['frames']=[tasks[(k,i)].result() for i in range(1,9)]
        (Path('s3/gates')/k/'result.json').write_text(json.dumps(r,indent=2)+'\n')
