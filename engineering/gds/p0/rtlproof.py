from pathlib import Path
from hashlib import sha256
import json,re
def sha(p):return sha256(p.read_bytes()).hexdigest()
def vectors(p):
 v=re.findall(r'^DIR_CASE seed=([\da-f]{4}) status=([\da-f]{8})',p.read_text(),re.M)
 assert len(v)==64
 return v
s=Path('s4')
reports={}
for t in ('tile','tree','tileq','treeq'):
    dir='job' if t=='tile' else t
    a=s/dir/'verilator'
    b=s/'out'/dir/'results'/('xsim_'+t)
    logs=[]
    lines=[]
    for i in range(8):
        x=b/('x%d.log'%i)
        y=a/('v%d.log'%i)
        assert x.read_bytes()==y.read_bytes(),(t,i)
        assert x.read_text().count('DIR_PASS seeds=64 completions=4096')==1
        logs.append(sha(x))
        lines+=vectors(x)
    assert len(set(seed for seed,_ in lines))==512
    for line in (b/'inputs.sha256').read_text().splitlines():
        h,name=line.split()
        f=s/dir/'fpga'/name
        if not f.exists():f=Path('stage/new')/t/'src'/name
        assert sha(f)==h
    reference=s/(t+'.hex')
    reference.write_text(''.join(seed+word+'\n' for seed,word in lines))
    if not t.endswith('q'):assert reference.read_bytes()==Path('stage/bench/reference.hex').read_bytes()
    else:assert reference.read_bytes()!=(s/'tile.hex').read_bytes()
    reports[t]=dict(sha256=sha(reference),inputs=sha(b/'inputs.sha256'),logs=logs,reads=32768,seeds=512,queue=int(t.endswith('q')),cycles=sum(int(w,16)&32767 for _,w in lines))
    print(t,reports[t]['cycles'])
assert reports['tileq']['sha256']==reports['treeq']['sha256']
sim=s/'out/compare'
assert sha(sim/'measured.txt')==sha(s/'compare/verilator.txt')==sha(Path('s3/compare/measured.txt'))
assert sha(sim/'stimuli.sha256')==sha(s/'compare/stimuli.sha256')==sha(Path('s3/compare/stimuli.sha256'))
reports['rx']=dict(sha256=sha(sim/'measured.txt'),stimuli=sha(sim/'stimuli.sha256'),seeds=8,cycles=32768)
(s/'rtlproof.json').write_text(json.dumps(reports,indent=2)+'\n')
