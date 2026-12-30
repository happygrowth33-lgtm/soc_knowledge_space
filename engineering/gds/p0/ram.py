"""Complete missing references with named LEF physical abstracts, never device geometry."""
import klayout.db as db
import json,re,hashlib
from pathlib import Path
d=Path('s4/die')
src=Path('s4/input/ram')
a=json.loads((d/'assembly.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    l=db.Layout();l.read(str(p));return l
g=read(d/a['file'])
missing=sorted(c.name for c in g.each_cell() if c.is_empty())
assert len(missing)==21 and all(n.startswith('ram2p_') for n in missing),missing
rams=[]
for name in missing:
    p=src/(name+'.lef')
    data=p.read_text().split('  OBS')[0]
    assert 'MACRO '+name+'\n' in data
    c=g.cell(name)
    w,h=[float(x) for x in re.search(r'SIZE ([\d.]+) BY ([\d.]+)',data).groups()]
    outline=db.DBox(0,0,w,h).to_itype(g.dbu)
    c.shapes(g.layer(235,0)).insert(outline)
    pins=[];rects=0
    for group in data.split('\n  PIN ')[1:]:
        pin=group.split()[0]
        assert pin not in pins and set(re.findall(r'LAYER (\w+)',group))=={'M4'}
        pins.append(pin)
        parts=re.findall(r'RECT ([\d. ]+);',group)
        assert parts
        for j,coords in enumerate(parts):
            r=db.DBox(*map(float,coords.split())).to_itype(g.dbu)
            assert r.inside(outline) and r.area()>0
            c.shapes(g.layer(40,2)).insert(r)
            if not j:c.shapes(g.layer(40,251)).insert(db.Text(pin,db.Trans(r.center())))
            rects+=1
    assert len(pins)>5 and 'clk' in pins and 'VDD' in pins and 'VSS' in pins
    rams.append(dict(name=name,lef=sha(p),size_um=[w,h],pins=len(pins),rectangles=rects))
print('RAM_LEF',len(rams),flush=True)
out=d/'hbf_base_die_ram.gds.gz'
o=db.SaveLayoutOptions(); o.gds2_write_timestamps=False;g.write(str(out),o)
del g
g=read(out)
assert not [c for c in g.each_cell() if c.is_empty()]
assert g.top_cell().name==a['top'] and str(g.top_cell().dbbox())==a['bounds_um'] and g.cells()==a['cells']
for r in rams:
    c=g.cell(r['name'])
    assert c.shapes(g.layer(40,2)).size()==r['rectangles'] and c.shapes(g.layer(40,251)).size()==r['pins']
a['prior_sha256']=a['sha256']
a['open'].append('memory compiler GDS for 21 LEF abstracts')
a.update(ram_abstracts=rams,sha256=sha(out),file=out.name,bytes=out.stat().st_size)
(d/'resolved.json').write_text(json.dumps(a,indent=2)+'\n')
print('RAM_RESOLVED',a['sha256'])
