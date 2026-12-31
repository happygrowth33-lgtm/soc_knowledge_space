"""Check the serialized hierarchy without the DEF importer."""
import gdstk,sys,collections,json,gzip,shutil,hashlib
from pathlib import Path
root=Path('channel')/sys.argv[1]
a=json.loads((root/'assembly.json').read_text())
old=json.loads(Path('scripts/../s4/die/independent.json').read_text())
src=root/a['file']
assert hashlib.sha256(src.read_bytes()).hexdigest()==a['sha256']
p=root/'reader.gds'
with gzip.open(src,'rb') as f,p.open('wb') as out:shutil.copyfileobj(f,out)
g=gdstk.read_gds(str(p))
top,=g.top_level()
m={c.name:c for c in g.cells}
assert top.name==a['top'] and len(m)==len(g.cells)==a['cells']
assert all(i.cell_name in m for c in g.cells for i in c.references)
ch=m[a['channel']]
def count(c):
    tally=collections.Counter()
    for r in c.references:tally[r.cell_name]+=max(r.repetition.size,1)
    return tally
def locations(c,n):
    return sorted([list(map(lambda v:round(v,5),r.origin)) for r in c.references if r.cell_name==n])
x,y=count(top),count(ch)
assert x[ch.name]==16 and x['hbf_die_pins_detail']==128
assert y.pop(a['glue'])==1 and locations(ch,a['glue'])==[[0,0]]
assert dict(y)==old['channel_children']
assert all(locations(ch,n)==old['locations'][n] for n in y)
glue=m[a['glue']]
std=sum(v for n,v in count(glue).items() if 'ASAP7' in n)
pins=[i for i in glue.labels if i.layer==50]
assert len(set(t.text for t in pins))==len(pins)==9418
assert std==a['std_per_channel'] and len(top.references)==old['top_references']
assert len([c for c in m if c.startswith('ram2p_')])==21
r=dict(reader='gdstk '+gdstk.__version__,sha256=a['sha256'],top=top.name,channels=x[ch.name],
    retained_per_channel=sum(y.values()),std_per_channel=std,upper_signal_labels=len(pins),
    pin_chain=x['hbf_die_pins_detail'],unresolved=0,cells=len(m),ram_abstracts=21,status='pass')
(root/'independent.json').write_text(json.dumps(r,indent=2)+'\n')
print(r)
