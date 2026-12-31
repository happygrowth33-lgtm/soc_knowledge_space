"""Pin results to the same routed netlist and frames for each simulator."""
from pathlib import Path
import json,re,hashlib
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
o=Path('s5/out')
r={}
for k in [p.name for p in (o/'s5/xg').glob('evt*')]:
    src=o/'stage/runs'/k/'ss/routed.v'
    x=o/'s5/xg'/k
    logic,count=re.subn(r'^[ \t]*(?:FILLER\w*|TAPCELL\w*)\s+\S+\s*\(\s*\);','',src.read_text(),flags=re.M)
    assert logic==(x/'logic.v').read_text()
    inp={n:h for h,n in (line.split() for line in (x/'inputs.sha256').read_text().splitlines())}
    assert inp['logic.v']==sha(x/'logic.v')
    for name in ('cells.v','ff.v','rx_gates.sv'):
        assert inp[name]==sha(Path('s3/compare' if name.endswith('.sv') else 'stage/bench',name))
    assert (o/'s5'/(k+'-xg.rc')).read_text().strip()=='0'
    frames=[sha(Path('s3/compare/frames_'+str(i)+'.hex')) for i in range(1,9)]
    expected='GATE_RX_PASS cycles=4096 pins=2075\n'
    for i in range(1,9):
        assert (x/str(i)/'run.log').read_text()==expected and expected in (x/str(i)/'xsim.log').read_text()
    assert (x/'measured.txt').read_text()==expected*8
    data=dict(key=k,removed_fill_tap=count,net_sha256=sha(src),frames=frames,cycles=32768,status='pass')
    r[k]=dict(inputs=inp,net=sha(src),frames=frames,cycles=32768,xsim='pass')
    (x/"result.json").write_text(json.dumps(data,indent=2)+chr(10))
    print(k,r[k]['xsim'])
