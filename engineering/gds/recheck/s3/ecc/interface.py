"""Compare the current decoder with the top-level abstraction in the archived drawing."""
from pathlib import Path
import hashlib, json
import klayout.db as db

def read(p):
    r=db.Layout()
    r.read(str(p))
    return r

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def area(c,n):
    return db.Region(c.begin_shapes_rec(c.layout().layer(n,0))).merged()

src=Path('s2/die/hbf_ecc_dec_7nm_asap7.gds.gz')
floor=Path('s2/die/hbf_base_die_partial.gds.gz')
full,die=read(src),read(floor)
macro=full.top_cell()
abstract=die.cell('hbf_ecc_dec_M4_up')
assert full.dbu == die.dbu
box=macro.bbox_per_layer(full.layer(235,0))
assert box == abstract.bbox_per_layer(die.layer(235,0))
result=dict(source=sha(src),die=sha(floor),dbu_um=full.dbu,outline=str(box),cell=macro.name,layers=[])
for n in (40,45,50,55,60,65,70,75,80,235):
    a,b=area(abstract,n),area(macro,n)
    xor=a ^ b
    delta=dict(layer=n,xor_dbu2=xor.area(),shapes=xor.count(),bounds=str(xor.bbox()),bands=[])
    for width in (0.048,0.144,0.432,1.08,2.16):
        zone=box.enlarged(-round(width/full.dbu))
        delta['bands'].append(dict(band_um=width,changed_dbu2=(xor-db.Region(zone)).area()))
    print(n,delta['xor_dbu2'],delta['bands'][0],delta['bounds'],flush=True)
    result['layers'].append(delta)
Path('s3/ecc/interface.json').write_text(json.dumps(result,indent=2)+'\n')
