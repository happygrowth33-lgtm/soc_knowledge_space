"""Extract metal rectangles carrying signal labels from the six routed masters."""
import klayout.db as db, json,hashlib,collections
from pathlib import Path
d=Path('s5/views')
d.mkdir(exist_ok=True)
for name in ('hbf_wr_ctl','hbf_blk','hbf_link_dev','hbf_route','hbf_boot','hbf_mgt'):
 f=Path('s2/die' if name in ['hbf_wr_ctl','hbf_blk'] else 's4/input')/(name+'_7nm_asap7.gds.gz')
 g=db.Layout();g.read(str(f));c=g.top_cell()
 result={};miss=[]
 for l in g.layer_indexes():
    layer=g.get_info(l).layer
    for s in c.shapes(l).each():
        if not s.is_text():continue
        pin=s.text.string
        if pin in ('VDD','VSS'):continue
        assert pin not in result
        xy=s.text.trans.disp;box=db.Box(xy.x-2,xy.y-2,xy.x+2,xy.y+2)
        hit=[h.box for h in c.shapes(g.layer(layer,0)).each_overlapping(box) if h.is_box() and box.inside(h.box)]
        if not hit:
            miss.append(pin);continue
        b=min(hit,key=lambda r:r.area())
        result[pin]=['M'+str(layer//10),[round(k*g.dbu,6) for k in (b.left,b.bottom,b.right,b.top)]]
 print(name,len(result),len(miss),miss[:3],flush=True)
 assert not miss
 r=dict(cell=name,pins=result,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),outline=str(c.bbox_per_layer(g.layer(235,0)).to_dtype(g.dbu)))
 (d/(name+'.json')).write_text(json.dumps(r,sort_keys=True)+'\n')
 del c,g
