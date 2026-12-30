"""Read the serialized assembly with gdstk without flattening the die."""
from pathlib import Path
import gdstk,json,hashlib,collections,gzip,shutil,time
d=Path('s4/die')
for _ in range(150):
 if (d/'resolved.json').exists():break
 time.sleep(5)
a=json.loads((d/'resolved.json').read_text())
src=d/a['file']
assert hashlib.sha256(src.read_bytes()).hexdigest()==a['sha256']
buf=Path('s4/box/independent.gds')
with gzip.open(src,'rb') as f,buf.open('wb') as o:shutil.copyfileobj(f,o)
g=gdstk.read_gds(str(buf))
top,=g.top_level()
assert top.name==a['top'] and len(g.cells)==a['cells']
m={c.name:c for c in g.cells}
for r in a['ram_abstracts']:
 c=m[r['name']]
 assert len(c.labels)==r['pins'] and len(c.polygons)==r['rectangles']+1 and not c.references
assert all(i.cell_name in m for c in g.cells for i in c.references)
ch=m['hbf_base_die_ch']
def count(c):
 tally=collections.Counter()
 for i in c.references:tally[i.cell_name]+=max(i.repetition.size,1)
 return tally
def locations(c,n):
 return sorted([list(map(lambda v:round(v,5),r.origin)) for r in c.references if r.cell_name==n])
x,y=count(top),count(ch)
assert x[ch.name]==16 and x['hbf_die_pins_detail']==128
assert dict(y)==a['placements_per_channel'] and y['hbf_ecc_dec_detail']==4 and 'hbf_ecc_dec_M4_up' not in m
assert sum(y.values())==18 and len(top.references)==a['top_references']
old=json.load(open('s4/input/die.json'))
for name in y:
 expected=sorted([[i[1],i[2]] for i in old['inside'] if i[0]==name.removesuffix('_detail')])
 assert locations(ch,name)==expected,(name,locations(ch,name),expected)
for block in a['macros']:
 c=m[block['cell']+'_detail']
 assert len([i for i in c.labels if i.text not in ('VSS','VDD')])==block['signals']
 assert len(c.references)>0
outline=[r.bounding_box() for r in top.polygons if r.layer==235]
assert len(outline)==1 and outline[0]==((-5487.5,-8000.),(5487.5,8000.))
report=dict(unresolved=0,ram_abstracts=len(a['ram_abstracts']),file=src.name,sha256=a['sha256'],reader='gdstk '+gdstk.__version__,top=top.name,cells=len(g.cells),top_references=len(top.references),channels=x[ch.name],pin_chain=x['hbf_die_pins_detail'],channel_children=dict(y),outline=outline[0],locations={name:locations(ch,name) for name in y},status='pass')
(d/'independent.json').write_text(json.dumps(report,indent=2)+'\n')
print('GDS_REOPEN_OK',len(g.cells),flush=True)
