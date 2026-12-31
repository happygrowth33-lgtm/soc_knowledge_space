"""Route facing two-terminal pins. Verify each selected wire after DEF readback."""
import klayout.db as k
from pathlib import Path
import collections, re, json, hashlib
d=Path('channel/aligned')
out=Path('channel/detailDirect')
out.mkdir(exist_ok=True)
source=Path('../cts.def')
data=source.read_text()
views=json.loads(Path('scripts/channel/interfaces.json').read_text())
pins={}
for m in views:
    x,y,w,h=[round(1000*m[b]) for b in ['x','y','w','h']]
    modules=Path('scripts/channel')/(m['name']+'.lef')
    assert hashlib.sha256(modules.read_bytes()).hexdigest()==m['lef']
    for p in modules.read_text().split('\n  PIN ')[1:]:
        if p.split()[0] in ('VDD','VSS'):continue
        typ=re.search('LAYER (M[45]) ',p)
        boxes=re.findall('RECT ([0-9. ]+);',p)
        if not typ or len(boxes)!=1:continue
        a,b,c,e=[round(float(i)*1000) for i in boxes[0].split()]
        if (a==0 or c==w) and typ[1]=='M4' and e-b==24:
            loc=('M4',y+(b+e)//2,x+(a+c)//2,1 if c==w else -1)
        elif (b==0 or e==h) and typ[1]=='M5' and c-a==24:
            loc=('M5',x+(a+c)//2,y+(b+e)//2,1 if e==h else -1)
        else:continue
        pins[m['inst'],p.split()[0]]=(*loc,m['source'])
part=data.split('\nPINS ')[1].split('END PINS')[0]
for name,x,y in re.findall(r'\s- (\S+) \+ NET \S+ \+ DIRECTION \w+ \+ USE \w+\s+\+ PORT\s+\+ LAYER M5 \( -12 -42 \) \( 12 42 \)\s+\+ FIXED \( (\d+) (\d+) \) N',part):
    pins['PIN',name]=('M5',int(x),int(y),1 if int(y)==42 else -1,'port')
assert sum(i[0]=='PIN' for i in pins)==9418
nets=data.split('\nNETS ')[1].split('END NETS')[0]
total=int(nets.split()[0])
ts=k.Technology()
import os
tech=Path(os.environ['ORFS_FLOW'])/'platforms/asap7'
files=[(tech/'lef'/f).resolve() for f in ('asap7_tech_1x_201209.lef','asap7sc7p5t_28_R_1x_220121a.lef')]
files.extend(sorted(Path('scripts/channel').resolve().glob('*.lef')))
options=re.sub(r'<lef-files>[^<]+</lef-files>',lambda m:'\n'.join('<lef-files>'+str(i)+'</lef-files>' for i in files),(tech/'KLayout/asap7.lyt').read_text())
model=out/'model.lyt'
model.write_text(options)
ts.load(str(model))
l=k.Layout()
l.read(str(source),ts.load_layout_options)
u=l.cell('hbf_base_die_ch')
assert abs(l.dbu-.00025)<1e-10
macros={m['name'] for m in views}
for i in list(u.each_inst()):
    if i.cell.name in macros:i.delete()
wires={'M4':{},'M5':{}}
for desc in nets.split('\n    - ')[1:]:
    pair=re.findall(r'\( (\S+) (\S+) \)',desc)
    if len(pair)!=2 or any(p not in pins for p in pair):continue
    a,b=sorted([pins[p] for p in pair],key=lambda x:x[2])
    if a[:2]!=b[:2] or (a[3],b[3])!=(1,-1):continue
    layer,t,lo=a[:3]
    hi=b[2]
    # The two pins face each other across a single gap.
    box=k.Box(t-12,lo,t+12,hi) if layer=='M5' else k.Box(lo,t-12,hi,t+12)
    blocked=False
    for m in views:
        x,y,w,h=[round(1000*m[r]) for r in ['x','y','w','h']]
        if box.overlaps(k.Box(x+84,y+84,x+w-84,y+h-84)):
            blocked=True
            break
    if blocked:continue
    key=(box*4).to_s()
    assert key not in wires[layer]
    wires[layer][key]=(desc.split()[0],box*4,layer,t,lo,hi,pair,'pin plan' in (a[-1],b[-1]))
print('Faced', {layer:len(rows) for layer,rows in wires.items()},flush=True)
picked={}
for layer,num in [('M4',40),('M5',50)]:
    tracks=wires[layer]
    if not tracks:continue
    obstacles=k.Region()
    for lid in (num-5,num,num+5):
        obstacles+=k.Region(u.begin_shapes_rec(l.layer(lid,0)))
    # Keep 24 nm of sidewall clearance from pre-existing wires and cut layers.
    routes=k.Region()
    for _,box,*_ in tracks.values():routes.insert(box)
    routes.merge()
    rects=routes.not_interacting(obstacles.sized(95))
    for rect in rects.each():
        key=rect.bbox().to_s()
        if key not in tracks:continue
        name,box,layer,t,lo,hi,pair,planned=tracks[key]
        if layer=='M4':a,b,c,e=lo,t,hi,t
        else:a,b,c,e=t,lo,t,hi
        picked[name]=dict(layer=layer,start=[a,b],end=[c,e],terminals=pair,abstract=planned)
print('clear corridors',len(picked),flush=True)
assert picked
def draw(match):
    name=match[1]
    if name not in picked:return match[0]
    r=picked[name]
    x,y=r['start']
    z,w=r['end']
    return match[0][:-2]+f' + ROUTED {r["layer"]} ( {x} {y} ) ( {z} {w} ) ;'
routed=re.sub(r'(?m)^    - (\S+) .*? ;$',draw,nets)
assert routed.count(' + ROUTED ')==len(picked)
p=out/'routed.def'
p.write_text(data.replace(nets,routed))
assert len(set(t for t in picked))==len(picked)
test=k.Layout()
test.read(str(p),ts.load_layout_options)
c=test.cell('hbf_base_die_ch')
counts={}
for layer,num in [('M4',40),('M5',50)]:
    before=k.Region(u.shapes(l.layer(num,0)))
    after=k.Region(c.shapes(test.layer(num,0)))
    desired=k.Region()
    group=[r for r in picked.values() if r['layer']==layer]
    for r in group:
        a,b=r['start']
        x,y=r['end']
        desired.insert(k.Box((a-12)*4,(b-12)*4,(x+12)*4,(y+12)*4))
    assert (desired^(after-before)).is_empty(),(layer,(desired^(after-before)).area())
    assert desired.merged().count()==len(group)
    counts[layer]=len(group)
(out/'wires.json').write_text(json.dumps(picked,sort_keys=True,indent=1)+'\n')
record=dict(nets=total,drawn=len(picked),layers=counts,with_plan=sum(r['abstract'] for r in picked.values()),
            length_um=round(sum(sum(i-j for i,j in zip(r['end'],r['start'])) for r in picked.values())/1000,3),
            wire_xor_dbu2=0,scope='Two-terminal straight routes only')
(out/'status.json').write_text(json.dumps(record,indent=2)+'\n')
print(record)
