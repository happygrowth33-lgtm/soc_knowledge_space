"""Update the full die assembly from measured macro views. No synthetic wires or terminals."""
from pathlib import Path
import klayout.db as db
import hashlib,collections,json,sys
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def read(p):
 g=db.Layout();g.read(str(p));return g
def region(c,k,d=0):
 return db.Region(c.begin_shapes_rec(c.layout().layer(k,d))).merged()
def outline(c):
 return c.bbox_per_layer(c.layout().layer(235,0))
def refs(c,swap=None):
 return sorted(((swap or {}).get(i.cell.name,i.cell.name),str(i.trans),str(i.a),str(i.b),i.na,i.nb) for i in c.each_inst())
def save(g,path):
 s=db.SaveLayoutOptions();s.gds2_write_timestamps=False;g.write(str(path),s)
def pins(c):
 l=c.layout()
 return sorted((str(l.get_info(k)),s.text.string,s.text.trans.disp.x,s.text.trans.disp.y) for k in l.layer_indexes() for s in c.shapes(k).each() if s.is_text())
def checked(c,name):
 terminals=pins(c)
 want=json.loads((root/(name+'.pins.json')).read_text())['labels']
 assert terminals and sorted([tuple(x) for x in want])==terminals,name
 by_layer=collections.defaultdict(db.Region)
 for k,n,x,y in terminals:
  if n not in ('VDD','VSS'):by_layer[int(k.split('/')[0])].insert(db.Box(x-2,y-2,x+2,y+2))
 for k,points in by_layer.items():
  missing=points-region(c,k)
  assert missing.is_empty(),(name,k,missing.count())
 return len(terminals)-2
def children(c,child):
 return [str(i.trans) for i in c.each_inst() if i.cell.name==child]
root=Path('s4')
d=root/'input'
dest=root/'die'
dest.mkdir(exist_ok=True)
meta=json.loads((d/'die.json').read_text())
review=json.loads((root/'interface.json').read_text())
assert len(review)==6 and all(x['errors']==0 for x in review)
original=Path('s2/die/hbf_base_die_partial.gds.gz')
g=read(original);top=g.top_cell()
ch=g.cell('hbf_base_die_ch')
assert top.name=='hbf_base_die' and len(children(top,ch.name))==16
toprefs=refs(top);bounds=str(top.dbbox())
expected=refs(ch,{'hbf_ecc_dec_M4_up':'hbf_ecc_dec_detail'})
report=dict(source=sha(original),pin_check=sha(root/'interface.json'),top=top.name,bounds_um=bounds,dbu=g.dbu,channels=16,macros=[])
def real_box(r):return db.Box(*[round(x/g.dbu) for x in [r[1],r[2],r[1]+r[3],r[2]+r[4]]])
for a in review:
 name=a['cell']
 path=(Path('s2/die') if name=='hbf_ecc_dec' else d)/(name+'_7nm_asap7.gds.gz')
 assert sha(path)==a['layout_sha256']
 layout=read(path);m=layout.top_cell();b=outline(m)
 assert m.name==name and g.dbu==layout.dbu and not b.empty() and b.left==b.bottom==0
 count=checked(m,name)
 assert count==a['signals']
 info=dict(cell=name,file=path.name,sha256=sha(path),signals=count,outline=str(b),pins_on_metal=count)
 ip=g.create_cell(name+'_detail')
 ip.copy_tree(m)
 assert pins(ip)==pins(m) and outline(ip)==b
 if name=='hbf_die_pins':
  old=g.cell(name)
  assert outline(old)==b and len(children(top,name))==128
  # The old pin-chain placeholders are M5 rectangles. Check complete rectangles, not just centers.
  cover=region(old,50)-region(ip,50)
  info.update(old_m5=region(old,50).count(),old_m5_uncovered_dbu2=cover.area(),placements=128)
  assert info['old_m5']==count and cover.is_empty(),info
  for i in list(top.each_inst()):
   if i.cell.name==name:i.cell_index=ip.cell_index()
  assert old.parent_cells()==0
  g.prune_cell(old.cell_index(),-1)
  toprefs=sorted((name+'_detail' if r[0]==name else r[0],*r[1:]) for r in toprefs)
 else:
  places=[r for r in meta['inside'] if r[0]==name]
  assert places
  boxes=[real_box(p) for p in places]
  for box in boxes:
   assert box.width()==b.width() and box.height()==b.height()
   assert box.inside(outline(ch))
   # All these sites are clear of the parent's M5 edge contacts. Parent PDN is on M8.
   assert (db.Region(box)&db.Region(ch.shapes(g.layer(50,0)))).is_empty()
   for k in (30,35,40,45,55,60,65,70,75):
    assert ch.shapes(g.layer(k,0)).size()==0
  info.update(placements=16*len(boxes),locations=[str(r) for r in boxes])
  if name=='hbf_ecc_dec':
   old=g.cell(name+'_M4_up')
   assert outline(old)==b and len(children(ch,old.name))==4 and not pins(old)
   assert sorted(str(i.trans*b) for i in ch.each_inst() if i.cell.name==old.name)==sorted(str(r) for r in boxes)
   pts=db.Region()
   for k,n,x,y in pins(ip):
    if n not in ('VDD','VSS'):pts.insert(db.Box(x-2,y-2,x+2,y+2))
   original_pins=pts-region(old,50)
   info['previous_signal_centers_without_metal']=original_pins.count()
   info['old_named_pins']=len(pins(old))
   info['parent_m3_m7_contacts']=0
   # Rebuild the abstract from the selected detailed source, retain the old one separately.
   view=db.Layout();view.dbu=g.dbu;cell=view.create_cell('hbf_ecc_dec_M4_up')
   for layer in (40,45,50,55,60,65,70,75,80,235):
    cell.shapes(view.layer(layer,0)).insert(region(ip,layer))
   for dt in [2,251]:
    for s in ip.shapes(g.layer(50,dt)).each():cell.shapes(view.layer(50,dt)).insert(s)
   abstract=dest/'hbf_ecc_dec_M4_up.gds.gz'
   save(view,abstract)
   view=read(abstract);cell=view.top_cell()
   info['new_view_xor_dbu2']={k:(region(ip,k)^region(cell,k)).area() for k in (40,45,50,55,60,65,70,75,80,235)}
   assert not any(info['new_view_xor_dbu2'].values()) and pins(ip)==pins(cell)
   info['abstract_sha256']=sha(abstract)
   for i in list(ch.each_inst()):
    if i.cell.name==old.name:i.cell_index=ip.cell_index()
   assert old.parent_cells()==0
   g.prune_cell(old.cell_index(),-1)
  else:
   # There was only a floorplan annotation at the site. Leave annotations on layer 240.
   assert not children(ch,name) and not children(ch,ip.name)
   for box in boxes:
    trans=db.Trans(box.left,box.bottom)
    ch.insert(db.CellInstArray(ip.cell_index(),trans))
    expected.append((ip.name,str(trans),'0,0','0,0',0,0))
 report['macros'].append(info)
 print(name,info,flush=True)
 del m,layout
expected.sort()
assert refs(top)==toprefs and refs(ch)==expected, (set(refs(ch))-set(expected),set(expected)-set(refs(ch)))
assert len(g.top_cells())==1 and str(top.dbbox())==bounds
out=dest/'hbf_base_die_assembly.gds.gz'
save(g,out)
g=read(out)
top=g.top_cell();ch=g.cell('hbf_base_die_ch')
assert len(g.top_cells())==1 and str(top.dbbox())==bounds and refs(ch)==expected and refs(top)==toprefs
for a in report['macros']:
 n=a['cell'];c=g.cell(n+'_detail')
 assert checked(c,n)==a['signals']
 copies=len(children(top,c.name))+len(children(ch,c.name))*16
 assert copies==a['placements']
 a['reopened']=True
placements=collections.Counter(i.cell.name for i in ch.each_inst())
detailed=sum(v for k,v in placements.items() if k.endswith('_detail'))*16
report.update(sha256=sha(out),file=out.name,bytes=out.stat().st_size,cells=g.cells(),top_references=len(toprefs),
              placements_per_channel=dict(placements),detailed_channel_placements=detailed,pin_chain_placements=128,
              open=['channel signal routing','channel power hookup and extraction','read-core and data logic around the macros','UCIe adapter wrapper and PHY','odd band','stack pads, analog and vertical interfaces','top-level LVS, DRC and timing'])
(dest/'assembly.json').write_text(json.dumps(report,indent=2)+'\n')
print('REOPENED',report['sha256'],detailed,flush=True)
