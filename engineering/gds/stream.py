"""Convert a routed ASAP7 block DEF to full GDS, then check the serialized layout with another reader."""
from pathlib import Path
import sys, os, re, hashlib, json, math, gzip, struct, collections
import klayout.db as k
import gdstk
flow=Path(os.environ['ORFS_FLOW']).resolve()
platform=flow/'platforms/asap7'
sys.path.insert(0,str(flow/'util'))
from def2stream import merge_gds
d=Path(sys.argv[1]).resolve()
deff=d/'routed.def'
if not deff.exists():deff=d/'ss/routed.def'
assert deff.exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def txt(p):return p.read_text(encoding='utf-8')
files=[platform/'lef'/f for f in ('asap7_tech_1x_201209.lef','asap7sc7p5t_28_R_1x_220121a.lef')]
for p in files:assert sha(p)==sha(Path(__file__).parent/'flow/kit'/p.name)
master=platform/'gds/asap7sc7p5t_28_R_220121a.gds'
tech=platform/'KLayout/asap7.lyt'
opts=re.sub(r'<lef-files>[^<]+</lef-files>',lambda m:'\n'.join('<lef-files>'+str(i)+'</lef-files>' for i in files),txt(tech))
(d/'asap7.lyt').write_text(opts)
content=txt(deff)
top=re.search(r'^DESIGN (\S+)',content,re.M)[1]
w,h=[int(s) for s in re.search(r'^DIEAREA \( 0 0 \) \( (\d+) (\d+) \)',content,re.M).groups()]
units=int(re.search(r'UNITS DISTANCE MICRONS (\d+)',content)[1])
ninst=int(re.search(r'^COMPONENTS (\d+) ;',content,re.M)[1])
pins=int(re.search(r'^PINS (\d+) ;',content,re.M)[1])
macros=collections.Counter(re.findall(r'^\s*-\s+\S+\s+(\S+)',content.split('\nCOMPONENTS ')[1].split('END COMPONENTS')[0],re.M))
assert ninst==sum(macros.values()),(ninst,sum(macros.values()))
out=d/(top+'.gds')
errors=merge_gds(k,str(d/'asap7.lyt'),'',str(deff),top,str(master),'',str(out))
assert errors==0,errors
import subprocess
subprocess.run([sys.executable,str(Path(__file__).parent/'checks/mdrc.py'),'pins',str(out)],check=True)
layout=k.Layout()
layout.read(str(out))
assert [c.name for c in layout.top_cells()]==[top]
assert abs(layout.dbu-.00025)<1e-11,layout.dbu
empty=[c.name for c in layout.each_cell() if c.is_empty()]
assert not empty,empty
opts=k.SaveLayoutOptions()
opts.gds2_write_timestamps=False
layout.write(str(out),opts)
g=gdstk.read_gds(out)
assert [c.name for c in g.top_level()]==[top]
t=g.top_level()[0]
assert math.isclose(g.precision/g.unit,layout.dbu)
assert all(not isinstance(r.cell,str) for c in g.cells for r in c.references)
rct=collections.Counter(r.cell_name for r in t.references)
assert all(rct[k]==v for k,v in macros.items()),(rct-macros,macros-rct)
cells={c.name:c for c in g.cells}
assert all(cells[m].polygons or cells[m].references for m in macros)
b=t.bounding_box()
print('GDS bounds',b,'DEF',w/units,h/units,'Pin labels',len(t.labels),'nets',ninst,flush=True)
assert max(abs(v) for v in [*b[0],b[1][0]-w/units,b[1][1]-h/units])<.002
layers=collections.Counter(f'{p.layer}/{p.datatype}' for p in t.polygons)
layers.update(f'{ly}/{dt}' for line in t.paths for ly,dt in zip(line.layers,line.datatypes))
assert all(layers[f'{k}/0']>0 for k in (19,20,30,40,50)),layers
pintext=content.split('\nPINS ')[1].split('END PINS')[0]
defpins=set(re.findall(r'^\s*-\s+(\S+)',pintext,re.M))
labelpins={l.text for l in t.labels}
miss=sorted(defpins-labelpins)
print('Missing labels',len(miss),miss[:5],flush=True)
assert len(defpins)==pins and not miss,(len(defpins),pins,miss[:4])
r=dict(top=top,def_sha256=sha(deff),gds_file=out.name,gds_sha256=sha(out),gds_bytes=out.stat().st_size,
       kit={f.name:sha(f) for f in [tech,master,*files,flow/'util/def2stream.py',platform/'drc/asap7_drc.py']},
       klayout=k.__version__,gdstk=gdstk.__version__,dbu_um=layout.dbu,bounds_um=b,components=ninst,pins=pins,masters=len(macros),
       matched_labels=len(defpins),unresolved=0,empty=0,cells=len(g.cells),fillers=sum(n for k,n in macros.items() if k.startswith('FILLER')),
       taps=sum(n for k,n in macros.items() if k.startswith('TAPCELL')),layers=dict(layers),status='pass')
(d/'stream.json').write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
print('STREAM_PASS',top,r['gds_sha256'])
