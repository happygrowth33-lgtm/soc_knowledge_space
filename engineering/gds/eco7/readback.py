"""Use a second parser on the written stream and recompute hierarchy and port coverage."""
import gdstk,hashlib,collections,json,gzip,shutil,tempfile
from pathlib import Path as P
d=P('s8/delivery')
a=json.loads((d/'assembly.json').read_text())
src=d/a['file']
assert hashlib.sha256(src.read_bytes()).hexdigest()==a['sha256']
with tempfile.NamedTemporaryFile(suffix='.gds',dir=d) as tmp:
    with gzip.open(src,'rb') as f:shutil.copyfileobj(f,tmp,4<<20)
    tmp.flush()
    g=gdstk.read_gds(tmp.name)
m={c.name:c for c in g.cells}
top,=g.top_level()
assert top.name==a['top'] and len(m)==a['cells']==len(g.cells)
assert all(i.cell_name in m for c in g.cells for i in c.references)
ch=m['hbf_base_die_ch']
def counts(cell):
    n=collections.Counter()
    for r in cell.references:n[r.cell_name]+=max(r.repetition.size,1)
    return n
t,b=counts(top),counts(ch)
assert t[ch.name]==16 and len(ch.references)==10 and b['hbf_upper_detailDirect']==1
def std(c):return sum(k for n,k in counts(c).items() if 'ASAP7' in n)
upper=m['hbf_upper_detailDirect']
assert len(set(x.text for x in upper.labels if x.layer==50))==9418
assert std(upper)==a['upper_std_cells']
abstracts=[c for c in m if c.startswith('ram2p_')]
assert len(abstracts)==29
pins=0
for part in a['parents']:
    name=part['block']+'_ECO7'
    assert b[name]==1
    c=m[name]
    assert std(c)==part['std_cells']
    assert sum(k for n,k in counts(c).items() if n.startswith('ram2p_'))==part['sram_instances']
    pinmap=json.loads((P('s8/macro')/part['tag']/'ports.json').read_text())
    actual={l.text:(l.layer,l.origin) for l in c.labels if l.layer in (30,40,50,60)}
    for pin,(layer,(x,y,x2,y2)) in pinmap.items():
        metal,(a1,b1)=actual[pin]
        assert metal==int(layer[1:])*10 and x<1000*a1<x2 and y<1000*b1<y2
        pins+=1
assert pins==19879
reader=m['hbf_rd_core_ECO7']
sub=counts(reader)
assert all(sub[n+'_detail']==4 for n in ('hbf_rd_dir','hbf_rd_port','hbf_ecc_dec'))
slot=m['hbf_rd_dir_detail']
slotpins=json.loads(P('s8/fitview/hbf_rd_dir.json').read_text())
assert len(slotpins['pins'])==a['directory_pins']==396 and a['directory_sha256']==slotpins['sha256']
slotlabels={(l.text,l.layer):l.origin for l in slot.labels}
for n,(metal,(x0,y0,x1,y1)) in slotpins['pins'].items():
    x,y=slotlabels[n,int(metal[1:])*10]
    assert x0<x<x1 and y0<y<y1
assert t[ch.name]*b[reader.name]*sub[slot.name]==a['directory_positions']==64
r=dict(directory_positions=64,directory_pins=396,directory_sha256=a['directory_sha256'],reader='gdstk '+gdstk.__version__,top=top.name,sha256=a['sha256'],channels=16,unresolved=0,abstract_types=len(abstracts),pins=pins,cells=len(m),child_counts=dict(b),read_children=12,upper_std_cells=std(upper),top_references=len(top.references),status='pass')
(d/'independent.json').write_text(json.dumps(r,indent=2)+'\n')
print(r)
