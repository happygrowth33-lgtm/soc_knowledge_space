"""Assemble the routed or placed channel in the measured base die. Preserve the child hierarchy."""
from pathlib import Path
import klayout.db as k
import os,sys,hashlib,re,json,collections,gzip,shutil
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return h.hexdigest()
def refs(c):
    return collections.Counter((i.cell.name,str(i.trans),str(i.a),str(i.b),i.na,i.nb) for i in c.each_inst())
def save(l,f):
    op=k.SaveLayoutOptions()
    op.gds2_write_timestamps=False
    l.write(str(f),op)
def load(f):
    l=k.Layout()
    l.read(str(f))
    return l
stage=sys.argv[1]
d=Path('channel')/stage
src=Path('scripts/../s4/die/hbf_base_die_ram.gds.gz')
topname='hbf_base_die_ch'
physical=stage.startswith('detail')
deff=d/('routed.def' if physical else 'grt.def')
tech=Path(os.environ['ORFS_FLOW'])/'platforms/asap7'
files=[(tech/'lef'/f).resolve() for f in ('asap7_tech_1x_201209.lef','asap7sc7p5t_28_R_1x_220121a.lef')]
files.extend(sorted(Path('scripts/channel').resolve().glob('*.lef')))
options=re.sub(r'<lef-files>[^<]+</lef-files>',lambda m:'\n'.join('<lef-files>'+str(i)+'</lef-files>' for i in files),(tech/'KLayout/asap7.lyt').read_text())
model=d/'model.lyt'
model.write_text(options)
t=k.Technology()
t.load(str(model))
upper=k.Layout()
upper.read(str(deff),t.load_layout_options)
u=upper.cell(topname)
assert abs(upper.dbu-.00025)<1e-11
views=json.loads(Path('scripts/channel/interfaces.json').read_text())
macros={m['name']:m for m in views}
na=collections.Counter()
for i in list(u.each_inst()):
    if i.cell.name in macros:
        m=macros[i.cell.name]
        assert i.trans==k.Trans(round(m['x']/upper.dbu),round(m['y']/upper.dbu)), (i.cell.name,i.trans)
        i.delete()
    else:
        na[i.cell.name]+=1
std=sum(v for n,v in na.items() if 'ASAP7' in n)
component_count=int(re.search('^COMPONENTS (\\d+)',deff.read_text(),re.M)[1])
assert std+9==component_count,(std,component_count,na.most_common(4))
for cell in upper.each_cell():
    if cell!=u and not cell.name.startswith('VIA_'):cell.clear()
upper.read(str(tech/'gds/asap7sc7p5t_28_R_220121a.gds'))
assert all(not i.cell.is_empty() for i in u.each_inst())
print('Components',component_count,'standard',std,'layers',[(str(upper.get_info(x)),u.shapes(x).size()) for x in upper.layer_indexes() if not u.shapes(x).is_empty()][:40],flush=True)
l=load(src)
assert abs(l.dbu-upper.dbu)<1e-11
top=l.top_cell()
ch=l.cell(topname)
parents,children=refs(top),refs(ch)
assert top.name=='hbf_base_die' and sum(children.values())==18
assert sum(1 for i in top.each_inst() if i.cell==ch)==16
for m in views:
    if m['source']=='GDS':
        target=m['name']+'_detail'
        p=[i for i in ch.each_inst() if i.cell.name==target]
        assert len(p)==1 and p[0].trans==k.Trans(round(m['x']/l.dbu),round(m['y']/l.dbu)),(target,p)
# Check inherited contact centers against the imported DEF before removing the old pin-only view.
coverage={}
for layer in (50,80):
    before=k.Region(ch.shapes(l.layer(layer,0))).merged()
    if layer==50:
        # The technology maps pin polygons to 251. Materialize just those terminals as drawn M5.
        pins=k.Region(u.shapes(upper.layer(50,251)))
        assert pins.count()==9418
        u.shapes(upper.layer(50,0)).insert(pins - k.Region(u.shapes(upper.layer(50,0))))
        print('M5 pin XOR', (before ^ pins).area(),flush=True)
        assert (before ^ pins).area()==0
    after=k.Region()
    for datatype in (0,2,10):
        after+=k.Region(u.shapes(upper.layer(layer,datatype)))
    after.merge()
    coverage[str(layer)]={'original':before.count(),'DEF':after.count(),'uncovered_area_dbu2':(before-after).area(),
                          'separate':before.not_interacting(after).count()}
    print('SEAM',layer,coverage[str(layer)],flush=True)
    if after.is_empty() or (before-after).area()>0:raise ValueError('Open seam layer '+str(layer))
    ch.shapes(l.layer(layer,0)).clear()
# Drop the redundant block boundary. Retain the old non-manufacturing hierarchy annotations.
u.shapes(upper.layer(235,0)).clear()
glue=l.create_cell('hbf_upper_'+stage)
glue.copy_tree(u)
assert glue.dbbox().left>=-.1 and glue.dbbox().bottom>=-.1 and glue.dbbox().right<=643.78 and glue.dbbox().top<=2488.42,glue.dbbox()
ch.insert(k.CellInstArray(glue.cell_index(),k.Trans()))
expected=refs(ch)
assert sum(expected.values())==19 and refs(top)==parents
result=d/('hbf_base_die_'+stage+'.gds.gz')
save(l,result)
print('WROTE',result,flush=True)
r=load(result)
assert len(r.top_cells())==1 and refs(r.top_cell())==parents and refs(r.cell(topname))==expected
assert not any(c.is_empty() for c in r.each_cell())
assert str(r.top_cell().dbbox())=='(-5487.5,-8000;5487.5,8000)'
assert sum(1 for i in r.cell(glue.name).each_inst() if 'ASAP7' in i.cell.name)==std
report=dict(top=top.name,channel=ch.name,stage=stage,channels=16,children=18,std_per_channel=std,
    source=sha(src),def_sha256=sha(deff),file=result.name,sha256=sha(result),cells=r.cells(),
    dbu_um=r.dbu,glue=glue.name,bounds=str(top.dbbox()),seams=coverage,ram_abstracts=21,
    state='Detailed routing trial' if physical else 'Placement, clock tree and power distribution',
    missing=['read core logic','data logic','adapter wrapper and PHY','RAM device layouts','odd band','vertical interconnect and analog','die-level timing, DRC, LVS'])
if not physical:report['missing'].insert(0,'channel signal metal')
if stage=='detailDirect':
    rows=json.loads((d/'wires.json').read_text())
    glue2=r.cell(glue.name)
    for layer,num in [('M4',40),('M5',50)]:
        drawn=k.Region(glue2.shapes(r.layer(num,0)))
        must=k.Region()
        for wire in rows.values():
            if wire['layer']!=layer:continue
            (a,b),(x,y)=wire['start'],wire['end']
            must.insert(k.Box((a-12)*4,(b-12)*4,(x+12)*4,(y+12)*4))
        assert (must-drawn).is_empty()
    report['state']='Partial channel signal routes'
    report['partial']=json.loads((d/'status.json').read_text())
    report['partial']['readback']=len(rows)
    report['missing'].insert(0,'remaining upper channel signals')
(d/'assembly.json').write_text(json.dumps(report,indent=2)+'\n')
print(report,flush=True)
