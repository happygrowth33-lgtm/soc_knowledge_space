"""Bind six GDS metal interfaces and three planned interfaces to the mapped ports."""
from pathlib import Path
import sys,json,hashlib,shutil,re
s=Path('s5');d=s/'channel'
m=json.loads(Path('stage/new/channel/mapped.json').read_text())['modules']
top=m['hbf_base_die_ch']
modules={cell['type']:name for name,cell in top['cells'].items() if cell['type'] in m}
assert len(modules)==9
ports={b:{n:[p['direction'].upper(),len(p['bits'])] for n,p in m[b]['ports'].items()} for b in modules}
(s/'design/lay/chan/b1/ports.json').write_text(json.dumps({'top':{modules[k].split('.')[-1]:v for k,v in ports.items()}}))
sys.path.insert(0,str(s/'design/lay/chan'))
import outline as o
summary=[]
for b,pp in ports.items():
    x,y,w,h=o.plan.B[b][:4]
    measured=s/'out/views'/(b+'.json')
    r=json.loads(measured.read_text()) if measured.exists() else None
    if r:
        pins=r['pins']
        assert list(map(float,re.findall(r'[\d.]+',r['outline'])))[2:]==[w,h],(b,r['outline'])
    else:pins=o.places(b,w,h)
    want={p if n==1 else f'{p}[{i}]' for p,(_,n) in pp.items() for i in range(n)}
    print(b,len(pins),len(want),sorted(set(pins)-want)[:4],sorted(want-set(pins))[:4])
    assert set(pins)==want
    original=o.places
    o.places=lambda *a:pins
    lef=o.lef(b,w,h,pp)
    o.places=original
    (d/(b+'.lef')).write_text(lef)
    for corner in ['SS','FF']:
        (d/(b+'_'+corner+'.lib')).write_text(o.lib(b,w,h,pp,corner))
    summary.append(dict(name=b,inst=modules[b],x=x,y=y,w=w,h=h,source='GDS' if r else 'pin plan',layout=r['sha256'] if r else None,pins=len(pins),lef=hashlib.sha256(lef.encode()).hexdigest()))
(d/'interfaces.json').write_text(json.dumps(summary,indent=2)+'\n')
(d/'macros.tcl').write_text('\n'.join('place_macro -macro_name {'+r['inst']+'} -location {'+str(r['x'])+' '+str(r['y'])+'} -orientation R0 -exact' for r in summary)+'\n')
print(len(top['cells'])-len(modules),sum(len(v['bits']) for v in top['ports'].values()),sum(r['pins'] for r in summary))
