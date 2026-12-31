from pathlib import Path
import json,re,hashlib
root=Path('s5/out/channel')
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return h.hexdigest()
def get(p):return json.loads(p.read_text())
rows=[]
for name,grid,layer,steps,compatible in [('early',0,7,0,0),('power',1,7,0,0),('preview',1,7,1,0),('aligned',1,7,1,1),('m8',1,8,4,1)]:
    d=root/name
    t=(d/'route.log').read_text()
    assert int((d/'rc').read_text())==0 and 'Global routing finished with congestion' in t
    def pick(pat):return re.search(pat,t,re.M)[1]
    rows.append(dict(name=name,pdn=grid,layer=layer,iterations=steps,aligned=compatible,
        guides=int(pick('Routed nets: (\\d+)')),length_um=int(pick('Total wirelength: (\\d+)')),
        overflow=int(pick('^Total .*/\\s*\\d+ / (\\d+)')),setup_ps=float(pick('worst slack max ([-\\d.]+)')),
        hold_ps=float(pick('worst slack min ([-\\d.]+)')),electrical=(d/'electrical.rpt').read_text().count('(VIOLATED)'),
        log_sha256=sha(d/'route.log'),guide_sha256=sha(d/'route.guide'),def_sha256=sha(d/'grt.def')))
p=root/'detailDirect'
layout=get(p/'assembly.json')
read=get(p/'independent.json')
assert read['sha256']==layout['sha256']==sha(p/layout['file'])
assert sha(p/'routed.def')==layout['def_sha256']
nets=get(p/'wires.json')
check=(p/'odb.log').read_text()
drawn=(p/'drawn.txt').read_text().splitlines()
assert set(nets)==set(drawn) and len(nets)==len(drawn)==5980
assert 'ROUTED 0' in check
n,m,w,b=map(int,re.search(r'READBACK nets=(\d+) multi=(\d+) with_wire=(\d+) degree2=(\d+)',check).groups())
assert n==layout['partial']['nets'] and w==b==layout['partial']['readback']==len(nets) and m==rows[3]['guides']
assert sum(r['abstract'] for r in nets.values())==layout['partial']['with_plan']
assert all(len(r['terminals'])==2 for r in nets.values())
summary=dict(trials=rows,signal_records=n,connected_terminals=m,drawn=w,undrawn=m-w,
    open_db=sha(p/'odb.log'),drawn_sha256=sha(p/'drawn.txt'),wire_sha256=sha(p/'wires.json'),
    routed=False,signoff=False)
(root/'routes.json').write_text(json.dumps(summary,indent=2)+'\n')
print(m-w,[(r['name'],r['electrical']) for r in rows])
