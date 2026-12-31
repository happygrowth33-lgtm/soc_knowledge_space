"""Change only the physical recipe for a measured-pin read-core trial."""
from pathlib import Path as P
import json,re,shutil
s=P('s8')
t=(s/'route.py').read_text().replace("'pick0','cap0','capq','pickq'","'pick0','cap0','capq','pickq','slice0','sliceq'")
pins=json.load(open(s/'children/hbf_rd_dir.json'))['pins']
assert len(pins)==396
def convert(a):
    assert abs(1000*a-round(1000*a))<1e-6
    return str(round(1000*a))
placed="""proc fixport {port layer x y a b} {
 set bt [[ord::get_db_block] findBTerm $port]
 if {$bt=="NULL" || [llength [$bt getBPins]]} {error "duplicate or missing $port"}
 set bp [odb::dbBPin_create $bt]
 odb::dbBox_create $bp [[ord::get_db_tech] findLayer $layer] $x $y $a $b
 $bp setPlacementStatus FIRM
}
if {[[ord::get_db_block] getDbUnitsPerMicron] != 1000} {error "wrong units"}
"""
for n,(l,b) in pins.items():placed+='fixport {'+n+'} '+l+' '+' '.join(map(convert,b))+'\n'
(s/'locked.tcl').write_text(placed)
t=t.replace("elif recipe=='core':","elif recipe in ('core','fit'):").replace("else:assert recipe=='base'", """    if recipe=='fit':
        text=text.replace('place_pins -hor_layers M4 -ver_layers M5',Path('scripts/locked.tcl').read_text())
        assert text.count('fixport {')==397
        text=text.replace('-signal M2-M7 -clock M4-M7','-signal M2-M5 -clock M4-M5').replace('adjustment M2-M7 0.3','adjustment M2-M5 0.08')
        text=text.replace('-hold_margin 12','-hold_margin 30')
else:assert recipe=='base'""")
(s/'native.py').write_text(t)
for name in ['sliceq','slice0']:
    d=s/'inputs'/name
    d.mkdir(exist_ok=True)
    for n in ['mapped.v','rtl.json','synth.ys','synth.log','candidate.patch','plane.patch']:
        shutil.copyfile(P('stage/new')/name/n,d/n)
    data=(s/name/'verilator.log').read_text()
    words=[a+b for a,b in re.findall('DIR_CASE seed=(....) status=(........)',data)]
    assert len(words)==512 and words==(s/('cap'+name[-1]+'.hex')).read_text().split()
    (s/(name+'.hex')).write_text('\n'.join(words)+'\n')
go=(s/'go.sh').read_text().replace('capq pickq pick0 cap0','sliceq slice0').replace('capq pick0','slice0 sliceq').replace('capq-base pickq-base cap0-core pick0-core','sliceq-base cap0-fit slice0-fit pick0-fit').replace('scripts/route.py','scripts/native.py').replace('cd -P s8/box','cd -P s8/box\nfor name in slice0 sliceq;do ln -s "$base/s8/inputs/$name" stage/new/;done')
(s/'native.sh').write_text(go)
