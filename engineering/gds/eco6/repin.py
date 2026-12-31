from pathlib import Path
import json,collections,re
model=Path('scripts/channel')
raw=Path('../cts.def').read_text()
views=json.loads((model/'interfaces.json').read_text())
def term(x,y,a,b,c,d):return (x+a,y+b,x+c,y+d)
pins={}
obs=[]
boundaries={}
for m in views:
    x,y,w,h=[round(1000*m[k]) for k in 'xywh']
    body,ob=(model/(m['name']+'.lef')).read_text().split('\n  OBS')
    boundaries[m['inst']]=(x,y,x+w,y+h)
    for pin in body.split('\n  PIN ')[1:]:
        t=pin.split()[0]
        if t in ('VDD','VSS'):continue
        boxes=[term(x,y,*[round(1000*float(z)) for z in coords.split()]) for coords in re.findall(r'\bRECT ([0-9. -]+) *;',pin)]
        assert len(boxes)==1
        pins[m['inst'],t]=boxes[0]
    for l,body in re.findall(r'LAYER (\S+) *;(.*?)(?=\bLAYER|\bEND)',ob,re.S):
        for coords in re.findall(r'\bRECT ([0-9. -]+) *;',body):
            obs.append((l,*term(x,y,*[round(1000*float(z)) for z in coords.split()])))
part=raw.split('\nPINS ')[1].split('END PINS')[0]
for t,x,y in re.findall(r'\s- (\S+) \+ NET \S+ \+ DIRECTION \w+ \+ USE \w+\s+\+ PORT\s+\+ LAYER M5 \( -12 -42 \) \( 12 42 \)\s+\+ FIXED \( (\d+) (\d+) \) N',part):
    pins['PIN',t]=term(int(x),int(y),-12,-42,12,42)
nets=raw.split('\nNETS ')[1].split('END NETS')[0].split('\n    - ')[1:]
pairs=collections.defaultdict(list)
eligible=collections.Counter()
for s in nets:
    ts=sorted(re.findall(r'\( (\S+) (\S+) \)',s))
    if len(ts)!=2 or any(t not in pins for t in ts):continue
    a,b=ts
    p,q=pins[a],pins[b]
    pairs[a[0],b[0]].append((a,b,p,q))
    if p[0]==q[0] or p[1]==q[1]:eligible[a[0],b[0]]+=1
import hashlib,sys
assert hashlib.sha256(raw.encode()).hexdigest()=='dd77cf89c9ed3310b26e67e80bb6c1ff6a77287be53963bb39e59e0659ba61c4'
kind=sys.argv[1]
settings={'control':0,'north':1,'facing':3,'wide':3}
changes={}
report={}
for idx,group in enumerate([('PIN','u_adapter'),('u_adapter','u_link'),('u_channel.u_rd','u_channel.u_route')]):
    rows=pairs[group]
    assert len(rows)==[4118,4102,2440][idx]
    a0=[(b,a,q,p) if idx==0 else (a,b,p,q) for a,b,p,q in rows]
    if idx==0:assert sorted(p[0] for a,b,p,q in a0)==sorted(q[0] for a,b,p,q in a0)
    cross=collections.Counter()
    for a,b,p,q in a0:
        assert p[2]-p[0]==q[2]-q[0]==24 and p[3]-p[1]==q[3]-q[1]==84
        assert (p[0]%48)==(q[0]%48)==0
        if p[0]==q[0]:continue
        x0,x1=sorted([p[0],q[0]])
        cross[x0+24]+=1
        cross[x1]-=1
        if idx<settings[kind]:
            assert a not in changes
            changes[a]=(p,q[0])
    k=peak=at=0
    for x in sorted(cross):
        k+=cross[x]
        if k>peak:peak,at=k,x
    report[' to '.join(group)]=dict(pairs=len(rows),moved=sum(a in changes for a,b,p,q in a0),matched_before=sum(p[0]==q[0] for a,b,p,q in a0),
                                matched_after=sum(a in changes or p[0]==q[0] for a,b,p,q in a0),
                                crossing_before=peak,at_nm=at+0.5)
rewrites=0
for m in views:
    path=model/(m['name']+'.lef')
    assert hashlib.sha256(path.read_bytes()).hexdigest()==m['lef']
    x,y,w,h=[round(1000*m[k]) for k in 'xywh']
    parts=path.read_text().split('\n  PIN ')
    groups=collections.defaultdict(list)
    for i in range(1,len(parts)):
        key=(m['inst'],parts[i].split()[0])
        if key not in pins:continue
        p=pins[key]
        if key in changes:
            assert m['source']=='pin plan'
            old,xx=changes[key]
            assert old==p and x<=xx and xx+24<=x+w
            assert 'LAYER M5 ' in parts[i]
            pins[key]=p=(xx,p[1],xx+24,p[3])
            rect='RECT '+' '.join(f'{value/1000:.4f}' for value in (p[0]-x,p[1]-y,p[2]-x,p[3]-y))+' ;'
            parts[i],count=re.subn(r'\bRECT [0-9. -]+;',rect,parts[i],count=1)
            assert count==1
            rewrites+=1
        if 'LAYER M5 ' in parts[i].split('    END')[0]:groups[p[1]].append(p[0])
    if any(n==m['inst'] for n,t in changes):
        for edge,xs in groups.items():
            xs.sort()
            assert all(v-u>=48 for u,v in zip(xs,xs[1:])),(m['name'],edge)
        path.write_text('\n  PIN '.join(parts))
        m['lef']=hashlib.sha256(path.read_bytes()).hexdigest()
assert rewrites==len(changes)
(model/'interfaces.json').write_text(json.dumps(views,indent=2)+'\n')
Path('plan.json').write_text(json.dumps(dict(mode=kind,moved=rewrites,groups=report),indent=2)+'\n')
print('Pin moves',rewrites)
