"""Lock the three mapped parents to the ECO6 terminal rectangles."""
from pathlib import Path as P
import re,sys,shutil,hashlib,json,collections,fnmatch
from synth import tops,sha
sys.path.insert(0,'s5/design/lay/chan')
import outline as o
root=P('s8/macro')
models=root/'common'
models.mkdir(exist_ok=True)
flow=P('../../flow')
for name in ['pdn.tcl','pdn_post.tcl','strap_ends.tcl','hbf_dat.sdc','ucie_adapter_wrap.sdc','hbf_wr_cores.sdc','hbf_rd_core.sdc','hbf_rd_core_place.txt','hbf_dat_place.txt']:
    (models/name).write_text((flow/name).read_text().replace('/proj/flow/','$common/'))
shutil.copyfile('s5/channel/tracks.tcl',models/'tracks.tcl')
def metadata(module):
    return {k:(v['direction'].upper(),len(v['bits'])) for k,v in module['ports'].items()}
def unpack(v):
    return {f'{k}[{i}]' if n>1 else k:t for k,(t,n) in v.items() for i in range(n)}
def child(b,pp,d):
    layout=json.load(open('s8/children/'+b+'.json'))
    w,h=layout['size']
    assert set(unpack(pp))==set(layout['pins']),(b,sorted(set(unpack(pp))^set(layout['pins']))[:10])
    o.places=lambda *args:layout['pins']
    o.TREE[b]={'hbf_rd_port':170,'hbf_rd_dir':145,'hbf_ecc_dec':170}[b]
    lef=o.lef(b,w,h,pp).split('  PIN VDD')[0]
    for net in ['VDD','VSS']:
        lef+='  PIN '+net+'\n    DIRECTION INOUT ;\n    USE '+('POWER' if net=='VDD' else 'GROUND')+' ;\n    PORT\n      LAYER M5 ;\n'
        for metal,box in layout['power'][net]:
            assert metal=='M5'
            lef+='        RECT '+' '.join(map(str,box))+' ;\n'
        lef+='    END\n  END '+net+'\n'
    lef+='  OBS\n'
    for i in range(1,6):
        lef+=f'    LAYER M{i} ;\n      RECT 0.54 0.54 {w-.54:.3f} {h-.54:.3f} ;\n'
    (d/(b+'.lef')).write_text(lef+'  END\nEND '+b+'\n\nEND LIBRARY\n')
    for corner in ['SS','FF']:(d/(b+'_'+corner+'.lib')).write_text(o.lib(b,w,h,pp,corner))
def build(tag):
    p=root/tag
    d=p/'models'
    d.mkdir(exist_ok=True)
    m=json.loads((p/'mapped.json').read_bytes())['modules']
    top=tops[tag]
    mm=m[top]
    target=unpack(metadata(mm))
    lef=P('s6/out/facing/scripts/channel')/(top+'.lef')
    if not lef.exists():lef=P('s5/channel')/(top+'.lef')
    raw=lef.read_text()
    w,h=map(float,re.search('SIZE ([0-9.]+) BY ([0-9.]+)',raw).groups())
    rects={}
    actual={}
    for block in raw.split('\n  PIN ')[1:]:
        name=block.split()[0]
        if name in ('VDD','VSS'):continue
        actual[name]=re.search(r'DIRECTION (\w+)',block)[1]
        layer,box=re.search('LAYER (M[1-9]) ;\\s+RECT ([0-9. ]+) ;',block).groups()
        rects[name]=[layer,[round(float(v)*1000) for v in box.split()]]
    assert actual==target,(top,len(target),len(actual),sorted(set(target.items())^set(actual.items()))[:8])
    assert len({(m,*v) for m,v in rects.values()})==len(rects)
    (p/'ports.json').write_text(json.dumps(rects,separators=(',',':'))+'\n')
    (p/'pins.tcl').write_text(''.join('attach {'+k+'} '+l+' '+' '.join(map(str,r))+'\n' for k,(l,r) in rects.items()))
    macros={key:c['type'] for key,c in mm['cells'].items() if '_ASAP7' not in c['type']}
    assert len(macros)=={'adapter':16,'read':56,'data':11}[tag]
    ramdir=P('../../lay')/{'adapter':'host/rams_adapter','data':'write/rams','read':'read/rams'}[tag]
    for b in set(macros.values()):
        if b.startswith('ram2p_'):
            for suffix in ['.lef','_SS.lib','_FF.lib']:shutil.copyfile(ramdir/(b+suffix),d/(b+suffix))
        else:child(b,metadata(m[b]),d)
    loc={}
    if tag=='adapter':
        for n in macros:
            i=int(re.search(r'col\[(\d+)\]',n)[1])
            loc[n]=[round(17.712+54.432*(i//2),3),46.224 if i%2 else 8.64,'R0']
    else:
        for line in (flow/(top+'_place.txt')).read_text().splitlines():
            bits=line.partition('#')[0].split()
            if not bits:continue
            pat,x,y,ori=bits
            match=[n for n in macros if fnmatch.fnmatchcase(n,pat)]
            assert len(match)==1,(pat,match)
            assert match[0] not in loc
            loc[match[0]]=[float(x),float(y),ori]
    assert set(loc)==set(macros)
    (p/'placement.tcl').write_text(''.join('lock_macro {'+k+f'}} {x} {y} {ori}\n' for k,(x,y,ori) in sorted(loc.items())))
    ps,io={'adapter':(950,375),'data':(1000,600),'read':(1000,600)}[tag]
    (p/'vars.tcl').write_text(f'set top {top}\nset width {w}\nset height {h}\nset clk_period {ps}\nset io_latency {io}\n')
    record=dict(name=top,tag=tag,period=ps,io_latency=io,width=w,height=h,pins=len(target),pin_map=sha(lef),netlist=sha(p/'mapped.v'),logic=len(mm['cells'])-len(macros),macros=dict(sorted(collections.Counter(macros.values()).items())),locations=loc)
    (p/'interface.json').write_text(json.dumps(record,sort_keys=True,indent=2)+'\n')
    print(top,len(target),record['logic'],len(macros),sha(lef)[:12],flush=True)
for name in tops:build(name)
