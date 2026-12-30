"""Populate the drawing only where the archived macro's full upper geometry matches it."""
from pathlib import Path
import hashlib,json,collections
import klayout.db as db
d=Path('s2/die')
ref=Path('stage/hbf_base_die_drawing_7nm_asap7.gds.gz')
keys=(40,45,50,55,60,65,70,75,80,235)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    g=db.Layout()
    g.read(str(p))
    return g
def region(c,l):
    return db.Region(c.begin_shapes_rec(c.layout().layer(l,0)))
def delta(c,b):
    return {str(l):(region(c,l)^region(b,l)).area() for l in keys}
def census(c):
    return collections.Counter((i.cell.name,str(i.trans),str(i.a),str(i.b),i.na,i.nb) for i in c.each_inst())
def parts(c):
    return sum(max(1,i.na)*max(1,i.nb) for i in c.each_inst())
def sub(g,name):return g.cell(name)
g=read(ref)
top=g.top_cell()
ch=sub(g,'hbf_base_die_ch')
base=dict(source=sha(ref),top=top.name,bounds_um=str(top.dbbox()),channels=sum(1 for i in top.each_inst() if i.cell==ch),
          top_instances=parts(top),unimplemented=['UCIe PHY','vertical interconnect','analog and stack pads','channel top routing','unfilled outlines'],macros=[])
top_before=census(top)
assert base['channels']==16
for path in sorted(d.glob('hbf_*_7nm_asap7.gds.gz')):
    src=read(path)
    real=src.top_cell()
    key=real.name+'_M4_up'
    abstract=g.cell(key)
    assert abstract and src.dbu==g.dbu,(key,src.dbu,g.dbu)
    copies=sum(1 for i in ch.each_inst() if i.cell==abstract)
    assert copies>0
    info=dict(cell=real.name,file=path.name,sha256=sha(path),per_channel=copies,placements=copies*base['channels'],
              instances=parts(real),outline_um=str(real.dbbox_per_layer(src.layer(235,0))),
              delta_dbu2=delta(real,abstract),replaced=False)
    print(key,info,flush=True)
    if not any(info['delta_dbu2'].values()):
        assert info['instances']>0
        assert not any(i.cell.name==real.name for i in top.each_inst())
        full=g.create_cell(real.name+'_detail')
        full.copy_tree(real)
        assert parts(full)==info['instances']
        # Reuse the exact transforms of the matched outline. No new terminals or top wires.
        for i in list(ch.each_inst()):
            if i.cell==abstract:i.cell_index=full.cell_index()
        assert sum(1 for i in ch.each_inst() if i.cell==full)==copies
        assert abstract.parent_cells()==0
        g.prune_cell(abstract.cell_index(),-1)
        info['replaced']=True
    base['macros'].append(info)
    del src
assert any(a['replaced'] for a in base['macros'])
assert len(g.top_cells())==1 and census(top)==top_before
out=d/'hbf_base_die_partial.gds.gz'
opts=db.SaveLayoutOptions()
opts.gds2_write_timestamps=False
g.write(str(out),opts)
del g
outg=read(out)
head=outg.top_cell()
assert census(head)==top_before and str(head.dbbox())==base['bounds_um']
assert len(outg.top_cells())==1 and head.name==base['top']
for info in base['macros']:
    if not info['replaced']:continue
    c=outg.cell(info['cell']+'_detail')
    src=read(d/info['file'])
    real=src.top_cell()
    assert c and parts(c)==parts(real) and not any(delta(real,c).values())
    assert sum(i.cell==c for i in outg.cell('hbf_base_die_ch').each_inst())==info['per_channel']
    for layer in (19,20,30):
        assert c.dbbox_per_layer(outg.layer(layer,0))==real.dbbox_per_layer(src.layer(layer,0))
    info['reopened']=True
    del src
base.update(file=out.name,bytes=out.stat().st_size,sha256=sha(out),cells=outg.cells(),macro_placements=sum(x['placements'] for x in base['macros'] if x['replaced']),status='partial hierarchy')
(d/'integrated.json').write_text(json.dumps(base,indent=2)+'\n')
print('CHECKED',base['macro_placements'],base['cells'],base['sha256'],flush=True)
