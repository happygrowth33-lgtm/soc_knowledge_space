"""Build a new multi-channel snapshot without replacing the six earlier layouts."""
from layer import *
import gc
dest=s/'delivery'
dest.mkdir(exist_ok=True)
def refs(c):
    return collections.Counter((i.cell.name,str(i.trans),str(i.a),str(i.b),i.na,i.nb) for i in c.each_inst())
def at(a,b):return k.Trans(round(a*4000),round(b*4000))
def one(ch,name):
    p=[i for i in ch.each_inst() if i.cell.name==name]
    assert len(p)==1,(name,len(p))
    return p[0]
def verify(ch,part,views):
    name=part['block']
    obj=one(ch,name+'_ECO7')
    v=views[name]
    assert obj.trans==at(v['x'],v['y'])
    assert (part['width'],part['height'])==(v['w'],v['h'])
    c=obj.cell
    tally=collections.Counter()
    for a in c.each_inst():tally[a.cell.name]+=max(1,a.na*a.nb)
    assert sum(x for n,x in tally.items() if 'ASAP7' in n)==part['std_cells'],(name,'cells')
    assert sum(x for n,x in tally.items() if n.startswith('ram2p_'))==part['sram_instances']
    pinmap=get(s/'macro'/part['tag']/'ports.json')
    found=0
    for n in (30,40,50,60):
        drawn=region(ch.layout(),c,n)
        pins=k.Region()
        labels={t.text.string:(t.text.trans.disp.x,t.text.trans.disp.y) for t in c.shapes(ch.layout().layer(n,2)).each() if t.is_text()}
        for p,(layer,a) in pinmap.items():
            if n!=int(layer[1:])*10:continue
            r=k.Box(*[x*4 for x in a])
            assert p in labels and r.contains(k.Point(*labels[p])), (name,p)
            pins.insert(r)
            found+=1
        assert (pins-drawn).is_empty(),name
    assert found==part['signal_pins']
    print('Reopened',name,found,flush=True)
src=P('s6/delivery/hbf_base_die_ECO6_partial.gds.gz')
views={m['name']:m for m in get(P('s6/out/facing/scripts/channel/interfaces.json'))}
parts=[get(gds/(t+'.json')) for t in ['adapter','data','read']]
l=read(src)
assert abs(l.dbu-.00025)<1e-11
top=l.top_cell()
ch=l.cell('hbf_base_die_ch')
upper=one(ch,'hbf_upper_detailDirect').cell
base=refs(top)
old=refs(ch)
old_locs=collections.Counter((i.cell.name,i.trans.disp.x,i.trans.disp.y) for i in ch.each_inst() if i.cell.name.startswith(('hbf_rd_port_','hbf_rd_dir_','hbf_ecc_dec_')))
assert len(old_locs)==12 and sum(old.values())==19
assert sum(i.cell==ch for i in top.each_inst())==16
kept=collections.Counter(x for x in old if not x[0].startswith(('hbf_rd_port_','hbf_rd_dir_','hbf_ecc_dec_')))
assert sum(kept.values())==7
for part in parts:
    nm=part['block']
    m=views[nm]
    assert m['source']=='pin plan' and part['signal_pins']==m['pins']
    new_src=gds/(part['tag']+'.gds.gz')
    assert h(new_src)==part['sha256']
    new=read(new_src)
    nt=new.top_cell()
    assert nt.name==nm+'_ECO7' and abs(new.dbu-l.dbu)<1e-11
    cc=l.create_cell(nt.name)
    cc.copy_tree(nt)
    for name,x,y in part['read_children']:
        target=name+'_detail'
        expected=at(m['x'],m['y'])*k.Trans(x,y)
        orig=[i for i in ch.each_inst() if i.cell.name==target and i.trans==expected]
        assert len(orig)==1,(target,expected)
        cc.insert(k.CellInstArray(orig[0].cell_index,k.Trans(x,y)))
        orig[0].delete()
    ch.insert(k.CellInstArray(cc.cell_index(),at(m['x'],m['y'])))
    print('Inserted',nm,cc.child_instances(),flush=True)
# Replace the one master shared by all 64 positions only after the two independent
# layout measurements agree. The surrounding timing models remain estimates.
ref=get(s/'children/hbf_rd_dir.json')
candidate=get(s/'fitview/hbf_rd_dir.json')
assert all(candidate[t]==ref[t] for t in ('pins','power','size'))
directory=o/'final/slice0-fit/hbf_rd_dir.gds'
assert candidate['sha256']==h(directory)
fresh=read(directory)
assert fresh.top_cell().name=='hbf_rd_dir'
target=l.cell('hbf_rd_dir_detail')
target.prune_subcells(-1)
target.clear()
target.copy_tree(fresh.top_cell())
assert target.child_instances()==fresh.top_cell().child_instances()
assert not any(c.is_empty() for c in l.each_cell())
path=dest/'hbf_base_die_ECO7_partial.gds.gz'
save(l,path)
print('Saved',path,path.stat().st_size,flush=True)
del upper,cc,ch,top,nt,new,l
gc.collect()
l=read(path)
top=l.top_cell()
ch=l.cell('hbf_base_die_ch')
assert refs(top)==base and kept<=refs(ch) and sum(refs(ch).values())==10
obj=one(ch,'hbf_rd_core_ECO7')
locations=collections.Counter((i.cell.name,(obj.trans*i.trans).disp.x,(obj.trans*i.trans).disp.y) for i in obj.cell.each_inst() if i.cell.name.endswith('_detail'))
assert locations==old_locs
assert not any(c.is_empty() for c in l.each_cell())
for p in parts:verify(ch,p,views)
slot=l.cell('hbf_rd_dir_detail')
for layer in [40,50]:
    tips={p:(q[0],q[1]) for p,q in ref['pins'].items() if q[0]=='M'+str(layer//10)}
    labels={t.text.string:(t.text.trans.disp.x,t.text.trans.disp.y) for t in slot.shapes(l.layer(layer,2)).each() if t.is_text()}
    shapes=region(l,slot,layer)
    required=k.Region()
    for pin,(_,a) in tips.items():
        box=k.DBox(*a).to_itype(l.dbu)
        assert pin in labels and box.contains(k.Point(*labels[pin])),pin
        required.insert(box)
    assert (required-shapes).is_empty()
info=dict(directory='gds-slice0-fit',directory_sha256=h(directory),directory_pins=len(ref['pins']),directory_stripes=sum(map(len,ref['power'].values())),directory_positions=64,file=path.name,sha256=h(path),bytes=path.stat().st_size,base=h(src),reader='KLayout '+k.__version__,top=top.name,cells=l.cells(),channels=16,upper_nets=54008,straight=13113,remaining=40895,previously_abstract=11234,upper_std_cells=27377,retained_blocks=6,read_reparented=12,signal_pins=sum(x['signal_pins'] for x in parts),new_std_cells=sum(x['std_cells'] for x in parts),new_sram_instances=sum(x['sram_instances'] for x in parts),new_sram_types=8,planned_power_stripes=sum(sum(x['power_shapes'].values()) for x in parts),physical_stripes=sum(x['physical_stripes'] for x in parts),parents=parts,unresolved=0,fully_routed=False,signoff=False)
(dest/'assembly.json').write_text(json.dumps(info,indent=2)+'\n')
print(path,info['sha256'],l.cells())
