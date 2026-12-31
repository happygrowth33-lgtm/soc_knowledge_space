"""Check routed endpoints independently against GDS pin observations, LEFs and the die map."""
import hashlib,json,re
from collections import Counter,defaultdict
from pathlib import Path
s=Path('s6')
p=s/'out/facing'
prev=Path('s5')
def sha(f):
    with f.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def load(f):return json.loads(f.read_text())
def nm(v):return round(1000*float(v))
data={}
inputs={}
observed=Counter()
for m in load(p/'scripts/channel/interfaces.json'):
    name=m['name']
    pinset={}
    if m['source']=='GDS':
        src=prev/'out/views'/(name+'.json')
        inputs['pins/'+name+'.json']=sha(src)
        reading=load(src)
        assert reading['sha256']==m['layout']
        pinset=reading['pins']
    else:
        src=p/'scripts/channel'/(name+'.lef')
        if not src.exists():src=prev/'channel'/(name+'.lef')
        assert m['lef']==sha(src)
        inputs['models/'+src.name]=sha(src)
        for body in src.read_text().split('\n  PIN ')[1:]:
            t=body.split()[0]
            if t in ('VDD','VSS'):continue
            layer=re.search(r'LAYER (\S+) ;',body)[1]
            coords=re.findall(r'RECT ([\d. ]+);',body)
            assert len(coords)==1
            pinset[t]=[layer,coords[0].split()]
    assert len(pinset)==m['pins']
    for pin,(l,rect) in pinset.items():
        a,b,c,d=map(nm,rect)
        x,y=nm(m['x']),nm(m['y'])
        data[m['inst'],pin]=(l,x+a,y+b,x+c,y+d,'layout' if m['source']=='GDS' else 'plan')
layout=prev/'channel/boundary.tcl'
inputs['models/boundary.tcl']=sha(layout)
for name,side,pos in re.findall(r'^pw_put \{([^}]+)\} (\w+) M5 ([\d.]+)$',layout.read_text(),re.M):
    x=nm(pos)
    y=2488278 if side=='top' else 42
    data['PIN',name]=('M5',x-12,y-42,x+12,y+42,'port')
assert len(data)==25462+19879+9418
src=p/'channel/detailDirect'
wires=load(src/'wires.json')
routed=(src/'routed.def').read_text().split('\nNETS ')[1].split('END NETS')[0]
total=0
by_pair=Counter()
by_kind=Counter()
contacts=Counter()
tracks=defaultdict(list)
for raw in routed.split('\n    - ')[1:]:
    if ' + ROUTED ' not in raw:continue
    net=raw.split()[0]
    desc,metal=raw.rsplit(' + ROUTED ',1)
    tips=re.findall(r'\( (\S+) (\S+) \)',desc)
    assert len(tips)==2
    layer=metal.split()[0]
    ends=[tuple(map(int,xy)) for xy in re.findall(r'\( (\d+) (\d+) \)',metal)]
    assert len(ends)==2
    spec=wires[net]
    assert {tuple(z) for z in spec['terminals']}==set(tips) and spec['layer']==layer
    assert ends==[tuple(spec['start']),tuple(spec['end'])]
    kinds=[]
    seen=set()
    for t in tips:
        l,a,b,c,d,kind=data[t]
        assert layer==l
        landed=[(x,y) for x,y in ends if a<x<c and b<y<d]
        assert len(landed)==1,(net,t,ends,data[t])
        x,y=landed[0]
        assert (a+c,b+d)==(2*x,2*y)
        seen.add((x,y))
        kinds.append(kind)
        contacts[kind]+=1
    assert len(seen)==2 and ('plan' in kinds)==spec['abstract']
    by_pair[' to '.join(sorted(t[0] for t in tips))]+=1
    by_kind[' to '.join(sorted(kinds))]+=1
    axis=0 if layer=='M5' else 1
    assert ends[0][axis]==ends[1][axis]
    track=ends[0][axis]
    tracks[layer,track].append(tuple(sorted(x[1-axis] for x in ends)))
    total+=1
assert total==len(wires)
for (layer,x),lines in tracks.items():
    lines.sort()
    for m,n in zip(lines,lines[1:]):assert n[0]-m[1]>=48
    for step in range(1,48):
        for a,b in tracks.get((layer,x+step),[]):
            assert all(d+48<=a or b+48<=c for c,d in lines)
report=dict(def_sha256=sha(src/'routed.def'),wires=sha(src/'wires.json'),inputs=inputs,
            endpoints=sum(contacts.values()),nets=total,terminals=dict(contacts),pairs=dict(by_kind),interfaces=dict(by_pair))
(s/'contacts.json').write_text(json.dumps(report,indent=2)+'\n')
print(report['endpoints'],by_kind,contacts,by_pair)
