from pathlib import Path as P
import klayout.db as db,collections,json,hashlib
d=P('s8/fitview')
d.mkdir(exist_ok=True)
def read(block):
    g=db.Layout()
    f=P('s8/out/final/slice0-fit/hbf_rd_dir.gds')
    g.read(str(f))
    c=g.top_cell()
    b=c.bbox_per_layer(g.layer(235,0))
    r=dict(cell=c.name,size=[round(i*g.dbu,6) for i in (b.width(),b.height())],sha256=hashlib.sha256(f.read_bytes()).hexdigest(),pins={},power={'VDD':[],'VSS':[]})
    miss=[]
    for l in list(g.layer_indexes()):
        layer=g.get_info(l).layer
        for s in c.shapes(l).each():
            if not s.is_text():continue
            pin=s.text.string
            xy=s.text.trans.disp
            box=db.Box(xy.x-2,xy.y-2,xy.x+2,xy.y+2)
            hit=[h.box for h in c.shapes(g.layer(layer,0)).each_overlapping(box) if h.is_box() and box.inside(h.box)]
            if not hit:
                miss.append(pin);continue
            b=(max if pin in r['power'] else min)(hit,key=lambda z:z.area())
            p=['M'+str(layer//10),[round(k*g.dbu,6) for k in (b.left,b.bottom,b.right,b.top)]]
            if pin in r['power']:
                if p not in r['power'][pin]:r['power'][pin].append(p)
            else:
                assert pin not in r['pins'],pin
                r['pins'][pin]=p
    print(r['cell'],r['size'],len(r['pins']),[len(z) for z in r['power'].values()],len(miss),miss[:3],flush=True)
    assert not miss
    boxes=[s.box for s in c.shapes(g.layer(50,0)).each() if s.is_box() and s.box.height()*g.dbu>r['size'][1]*0.8]
    for net,rails in r['power'].items():
        first=rails[0][1]
        rails[:]=[['M5',[round(k*g.dbu,6) for k in (b.left,b.bottom,b.right,b.top)]] for b in boxes if (round(b.left*g.dbu*1000)-round(first[0]*1000))%2688==0]
        assert len(rails)==len(boxes)//2 and all(v[1][1]==first[1] and v[1][3]==first[3] for v in rails)
        rails.sort()
    (d/(block+'.json')).write_text(json.dumps(r,sort_keys=True)+'\n')
read('hbf_rd_dir')
prev=json.loads(P('s8/children/hbf_rd_dir.json').read_text())
new=json.loads((d/'hbf_rd_dir.json').read_text())
for k in ('size','pins','power'):
    print(k,new[k]==prev[k],len(new[k]),len(prev[k]))
    if k=='pins':print('mismatches',sum(new[k].get(n)!=v for n,v in prev[k].items()))
    if k=='power':print(new[k]['VDD'][:1],prev[k]['VDD'][:1])
