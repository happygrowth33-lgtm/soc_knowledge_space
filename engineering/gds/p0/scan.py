from pathlib import Path
import json,klayout.db as db,hashlib,sys,collections
src=Path('s4/input')
meta=json.load(open(src/'die.json'))
def read(p):g=db.Layout();g.read(str(p));return g
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def info(p):
 g=read(p)
 top=g.top_cell()
 box=top.bbox_per_layer(g.layer(235,0))
 pins=[(str(g.get_info(k)),s.text.string,s.text.trans.disp.x,s.text.trans.disp.y) for k in g.layer_indexes() for s in top.shapes(k).each() if s.is_text()]
 print(top.name,box.to_dtype(g.dbu),len(pins),collections.Counter(t[0] for t in pins),pins[:1],flush=True)
 return dict(name=top.name,source=p.name,sha256=sha(p),dbu=g.dbu,bounds=[box.width(),box.height()],labels=pins)
if __name__=='__main__':
 ps=[Path('s2/die/hbf_ecc_dec_7nm_asap7.gds.gz')] if sys.argv[1]=='ecc' else sorted(src.glob('*.gds.gz'))
 for p in ps:
  r=info(p)
  (Path('s4')/(r['name']+'.pins.json')).write_text(json.dumps(r,indent=1)+'\n')
