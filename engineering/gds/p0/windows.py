"""Audit the channel-facing signal labels against the committed pin windows."""
import re,fnmatch,json,hashlib,collections,sys
from pathlib import Path
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def key(n):return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)',n)]
def inspect(p,src):
 r=json.loads(p.read_text())
 n=r['name']
 pitch=r['dbu']
 w,h=r['bounds']
 pins={k:('M'+l.split('/')[0][:-1],x,y) for l,k,x,y in r['labels'] if k not in ('VDD','VSS')}
 assert len(pins)==len(r['labels'])-2
 groups=collections.defaultdict(list)
 for k in pins:groups[k.split('[')[0]].append(k)
 for k in groups:groups[k].sort(key=key)
 def expand(s):
    start,parts=0,1
    q=re.fullmatch(r'(.+)\{(\d+)\}@(\d+)',s)
    if q:s,parts,start=q[1],int(q[2]),int(q[3])
    r=re.fullmatch(r'(.+)\[(\d+)(?::(\d+))?\]',s)
    if r:s=r[1]
    out=[]
    for k in sorted(fnmatch.filter(groups,s),key=key):
        bits=groups[k]
        if r:
            a,b=int(r[2]),int(r[3] or r[2])
            step=1 if a<=b else -1
            bits=[f'{k}[{i}]' for i in range(a,b+step,step)]
        assert len(bits)%parts==0
        l=len(bits)//parts
        out+=bits[start*l:(start+1)*l]
    assert out,(n,s)
    return out
 seen=set()
 errors=[]
 windows=0
 if n=='hbf_die_pins':
    spec=src/(n+'.pins')
    for line in spec.read_text().splitlines():
        k,layer,x,y=line.split()
        x,y=[round(float(z)/pitch) for z in [x,y]]
        dx=round(.042/pitch)
        expected=(layer,dx if x==0 else w-dx if x==w else x,dx if y==0 else h-dx if y==h else y)
        if pins.get(k)!=expected:errors.append((k,pins.get(k),expected))
        assert k not in seen
        seen.add(k)
 else:
    spec=src/(n+'.txt')
    for line in spec.read_text().splitlines():
        words=line.split('#')[0].split()
        if not words:continue
        side,layer,a,b,*ps=words
        a,b=[round(float(z)/pitch) for z in [a,b]]
        inc=1 if b>=a else -1
        last=None;windows+=1
        for k in [k for term in ps for k in expand(term)]:
            assert k not in seen,(n,k)
            seen.add(k)
            if k not in pins:errors.append((k,'missing'));continue
            l,x,y=pins[k]
            axis=x if side in ('top','bottom') else y
            off={'top':h-y,'bottom':y,'left':x,'right':w-x}[side]
            if off!=round(.042/pitch) or l!=layer or not min(a,b)<=axis<=max(a,b) or (last is not None and (axis-last)*inc<=0):
                errors.append([k,side,layer,l,axis,last,off])
            last=axis
 errors.extend((k,'not in window') for k in sorted(set(pins)-seen))
 print(n,len(pins),len(errors),errors[:2],flush=True)
 return dict(cell=n,layout_sha256=r['sha256'],labels_sha256=digest(p),spec=spec.name,spec_sha256=digest(spec),signals=len(pins),windows=windows,errors=len(errors),first_errors=errors[:4])
if __name__=='__main__':
 base=Path(sys.argv[1])
 result=[inspect(base/(n+'.pins.json'),Path('s4/input')) for n in ['hbf_ecc_dec','hbf_link_dev','hbf_mgt','hbf_boot','hbf_route','hbf_die_pins']]
 (base/'interface.json').write_text(json.dumps(result,indent=2)+'\n')
