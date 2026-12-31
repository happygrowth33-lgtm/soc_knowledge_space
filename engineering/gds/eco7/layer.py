from pathlib import Path as P
import klayout.db as k,re,sys,collections,json,hashlib,gzip
s=P('s8')
o=s/'out'
gds=s/'layers'
gds.mkdir(exist_ok=True)
stdlib=o/'gds/asap7sc7p5t_28_R_220121a.gds'
def h(p):
    d=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(4<<20),b''):d.update(b)
    return d.hexdigest()
def get(f):return json.loads(f.read_text())
def save(l,f):
    op=k.SaveLayoutOptions()
    op.gds2_write_timestamps=False
    l.write(str(f),op)
def read(f):
    l=k.Layout();l.read(str(f));return l
def region(l,c,n,d=0):return k.Region(c.shapes(l.layer(n,d)))
def build(tag,folder,stage,check=False):
    m=s/'macro'/tag
    d=o/folder/tag
    view=get(m/'interface.json')
    name=view['name']
    f=d/(stage+'.def')
    files=[P('stage/flow/kit')/n for n in ('asap7_tech_1x_201209.lef','asap7sc7p5t_28_R_1x_220121a.lef')]+sorted((m/'models').glob('*.lef'))
    options=re.sub(r'<lef-files>[^<]+</lef-files>',lambda m:'\n'.join('<lef-files>'+str(i.resolve())+'</lef-files>' for i in files),(o/'KLayout/asap7.lyt').read_text())
    model=gds/(tag+'.lyt')
    model.write_text(options)
    t=k.Technology();t.load(str(model))
    l=k.Layout();l.read(str(f),t.load_layout_options)
    u=l.cell(name)
    assert abs(l.dbu-.00025)<1e-11
    counts=collections.Counter(i.cell.name for i in u.each_inst())
    comp=int(re.search(r'^COMPONENTS (\d+)',f.read_text(),re.M)[1])
    nstd=sum(v for q,v in counts.items() if 'ASAP7' in q)
    print(tag,stage,nstd,comp,{q:v for q,v in counts.items() if 'ASAP7' not in q and not q.startswith('VIA_')},flush=True)
    assert comp==nstd+sum(view['macros'].values())
    print('layers',[(str(l.get_info(i)),u.shapes(i).size()) for i in l.layer_indexes() if not u.shapes(i).is_empty()][:45])
    for n in (40,50,60,70):
        print(n,[str(x)[:75] for x in list(u.shapes(l.layer(n,2)).each())[:1]])
    if check:return
    macros=[]
    for i in list(u.each_inst()):
        if i.cell.name in view['macros']:
            if not i.cell.name.startswith('ram'):
                macros.append([i.cell.name,i.trans.disp.x,i.trans.disp.y])
                assert i.trans==k.Trans(i.trans.disp)
                i.delete()
    for q,v in view['macros'].items():assert counts[q]==v
    pins=get(m/'ports.json')
    assert len(pins)==view['pins']
    power=P('s6/out/facing/scripts/channel')/(name+'.lef')
    if not power.exists():power=P('s5/channel')/(name+'.lef')
    rails={}
    for rail in ('VDD','VSS'):
        text=power.read_text().split('  PIN '+rail+'\n')[1].split('  END '+rail)[0]
        rails[rail]=[k.DBox(*map(float,q.split())).to_itype(l.dbu) for q in re.findall('RECT ([0-9. ]+);',text)]
        assert len(rails[rail])>0 and set(re.findall(r'LAYER (\w+)',text))=={'M7'}
    # The power grid extends by the end cap. Check containment per net and reject swapped polarity.
    metal=region(l,u,70)
    physical={}
    for rail in ('VDD','VSS'):
        block=f.read_text().split('    - '+rail+' + NET '+rail)[1].split(';')[0]
        x,y=map(int,re.findall(r'\+ (?:FIXED|PLACED) \( (\d+) (\d+) \)',block)[0])
        areas=[k.Box((x+int(a))*4,(y+int(b))*4,(x+int(c))*4,(y+int(d))*4) for a,b,c,d in re.findall(r'LAYER M7 \( (-?\d+) (-?\d+) \) \( (-?\d+) (-?\d+) \)',block)]
        physical[rail]=areas
        actual=k.Region()
        for box in areas:actual.insert(box)
        plan=k.Region()
        for box in rails[rail]:plan.insert(box)
        print('rails',rail,len(areas),len(rails[rail]),(plan-actual).area(),(actual-metal).area(),flush=True)
        assert (plan-actual).is_empty() and (actual-metal).is_empty()
    assert sorted(b for v in physical.values() for b in v)==sorted(r.bbox() for r in u.shapes(l.layer(70,251)).each())
    for label in u.shapes(l.layer(70,2)).each():
        assert any(r.contains(k.Point(label.text.trans.disp.x,label.text.trans.disp.y)) for r in physical[label.text.string])
    for layer in [30,40,50,60]:
        required={p:k.Box(*[v*4 for v in a]) for p,(n,a) in pins.items() if n=='M'+str(layer//10)}
        actual=sorted(x.bbox() for x in u.shapes(l.layer(layer,251)).each())
        assert sorted(required.values())==actual,(layer,len(required),len(actual))
        labels={x.text.string:(x.text.trans.disp.x,x.text.trans.disp.y) for x in u.shapes(l.layer(layer,2)).each()}
        assert set(required)==set(labels),(layer,list(set(required)^set(labels))[:2])
        for p,r in required.items():assert r.contains(k.Point(*labels[p])),(p,r,labels[p])
        missing=k.Region(u.shapes(l.layer(layer,251)))-region(l,u,layer)
        u.shapes(l.layer(layer,0)).insert(missing)
        assert (k.Region(u.shapes(l.layer(layer,251)))-region(l,u,layer)).is_empty()
    for c in l.each_cell():
        if c!=u and not c.name.startswith('VIA_'):c.clear()
    l.read(str(stdlib))
    for ram in sorted((m/'models').glob('ram*.lef')):
        c=l.cell(ram.stem)
        assert c.is_empty()
        txt=ram.read_text().split('  OBS')[0]
        w,hgt=map(float,re.search(r'SIZE ([\d.]+) BY ([\d.]+)',txt).groups())
        outline=k.DBox(0,0,w,hgt).to_itype(l.dbu)
        c.shapes(l.layer(235,5)).insert(outline)
        for pin in txt.split('\n  PIN ')[1:]:
            pp=pin.split()[0]
            assert set(re.findall(r'LAYER (\w+)',pin))=={'M4'}
            rects=re.findall('RECT ([0-9. ]+);',pin)
            assert rects
            for j,a in enumerate(rects):
                r=k.DBox(*map(float,a.split())).to_itype(l.dbu)
                assert r.inside(outline) and r.area()>0
                c.shapes(l.layer(40,0)).insert(r)
                c.shapes(l.layer(40,251)).insert(r)
                if not j:c.shapes(l.layer(40,2)).insert(k.Text(pp,k.Trans(r.center())))
    assert all(not i.cell.is_empty() for i in u.each_inst())
    new=k.Layout();new.dbu=l.dbu
    dest=new.create_cell(name+'_ECO7')
    dest.copy_tree(u)
    target=gds/(tag+'.gds.gz')
    save(new,target)
    reopened=read(target)
    assert reopened.top_cell().name==dest.name
    assert not any(c.is_empty() for c in reopened.each_cell())
    assert not (reopened.top_cell().bbox().empty())
    n_ram=sum(v for k1,v in view['macros'].items() if k1.startswith('ram'))
    row=dict(tag=tag,block=name,arm=folder,stage=stage,signal_pins=len(pins),physical_stripes=sum(map(len,physical.values())),power_shapes={n:len(r) for n,r in rails.items()},std_cells=nstd,sram_instances=n_ram,read_children=macros,components=comp,source_def=h(f),sha256=h(target),width=view['width'],height=view['height'],period_ps=view['period'])
    (gds/(tag+'.json')).write_text(json.dumps(row,indent=2)+'\n')
    print('SAVED',tag,nstd,len(pins),len(macros),target.stat().st_size,flush=True)
if __name__=='__main__':build(*sys.argv[1:])
