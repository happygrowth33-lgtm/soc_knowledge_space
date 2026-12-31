"""Verify unchanged connectivity, pin deltas, wire lists, and the two layout readers."""
import csv,hashlib,json,re
from pathlib import Path

def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def get(p):
    return json.loads(p.read_text())

s=Path('s6')
o=s/'out'
old=Path('s5')
cts=old/'out/channel/aligned/cts.def'
base=cts.read_text()
assert sha(cts)=='dd77cf89c9ed3310b26e67e80bb6c1ff6a77287be53963bb39e59e0659ba61c4'
initial=get(old/'channel/interfaces.json')
runs=[]
plans=[]
summary=dict(source=sha(cts),runs=runs,plans=plans)
original=get(old/'out/channel/detailDirect/wires.json')
def pin_boxes(path):
    rows={}
    for p in path.read_text().split('\n  PIN ')[1:]:
        name=p.split()[0]
        if name in ('VDD','VSS'):continue
        box=re.findall(r'\bRECT ([0-9. -]+) *;',p)
        assert len(box)==1
        rows[name]=tuple(round(float(z)*1000) for z in box[0].split())
    return rows
for arm,layer in [('control',7),('north',7),('facing',7),('wide',8)]:
    p=o/arm
    plan=get(p/'plan.json')
    views=get(p/'scripts/channel/interfaces.json')
    for sub,steps in [('aligned',1),('six',6)]:
        d=p/'channel'/sub
        if sub!='aligned' and arm not in ('facing','wide'):continue
        t=(d/'route.log').read_text()
        assert int((d/'rc').read_text())==0 and 'Global routing finished with congestion' in t
        def pick(pat):return re.search(pat,t,re.M)[1]
        per={k:int(v) for k,v in re.findall(r'^(M\d) +\d+ +\d+ +[\d.]+% +\d+ / +\d+ / +(\d+)',t,re.M)}
        overflow=int(pick(r'^Total .*/\s*\d+ / (\d+)'))
        assert sum(per.values())==overflow
        runs.append(dict(name=arm+'-'+str(steps),plan=arm,sub=sub,layer=layer,iterations=steps,
            guides=int(pick(r'Routed nets: (\d+)')),length_um=int(pick(r'Total wirelength: (\d+)')),
            overflow=overflow,by_layer=per,setup_ps=float(pick(r'worst slack max ([-\d.]+)')),
            hold_ps=float(pick(r'worst slack min ([-\d.]+)')),electrical=(d/'electrical.rpt').read_text().count('(VIOLATED)'),
            log_sha256=sha(d/'route.log'),guide_sha256=sha(d/'route.guide'),def_sha256=sha(d/'grt.def')))
    if arm=='wide':
        assert views==get(o/'facing/scripts/channel/interfaces.json')
        continue
    changes=[]
    updated={}
    for cur,prev in zip(views,initial,strict=True):
        if cur==prev:continue
        assert cur['source']=='pin plan' and dict(cur,lef=prev['lef'])==prev
        before=old/'channel'/(cur['name']+'.lef')
        after=p/'scripts/channel'/before.name
        assert (sha(before),sha(after))==(prev['lef'],cur['lef'])
        updated[before.name]=cur['lef']
        a,b=pin_boxes(before),pin_boxes(after)
        assert a.keys()==b.keys()
        for key in sorted(a):
            if a[key]==b[key]:continue
            assert a[key][1::2]==b[key][1::2] and a[key][2]-a[key][0]==b[key][2]-b[key][0]==24
            changes.append([cur['name'],key,a[key][0]+12,b[key][0]+12,a[key][1]+42])
    assert len(changes)==plan['moved']
    if arm=='facing':
        with (s/'mapping.csv').open('w',newline='') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(['macro','pin','old_local_x_nm','new_local_x_nm','local_y_nm'])
            w.writerows(changes)
    d=p/'channel/detailDirect'
    route=(d/'routed.def').read_text()
    clean,n=re.subn(r' \+ ROUTED M[45] \( \d+ \d+ \) \( \d+ \d+ \) ;',' ;',route)
    assert clean==base
    report=get(d/'status.json')
    wires=get(d/'wires.json')
    drawn=(d/'drawn.txt').read_text().splitlines()
    log=(d/'odb.log').read_text()
    assert 'ROUTED 0' in log
    total,multi,count,degree=map(int,re.search(r'READBACK nets=(\d+) multi=(\d+) with_wire=(\d+) degree2=(\d+)',log).groups())
    assert total==report['nets']==54035 and multi==54008
    assert set(drawn)==set(wires) and n==degree==count==len(drawn)==report['drawn']==len(wires)
    assert sum(r['abstract'] for r in wires.values())==report['with_plan']
    assert report['wire_xor_dbu2']==0
    assert {k:v for k,v in original.items() if not v['abstract']}=={k:v for k,v in wires.items() if not v['abstract']}
    if arm=='control':assert wires==original
    plans.append(dict(name=arm,moved=plan['moved'],groups=plan['groups'],summary=report,
        direct=sha(d/'routed.def'),wire_sha256=sha(d/'wires.json'),drawn_sha256=sha(d/'drawn.txt'),
        open_db=sha(d/'odb.log'),plan=sha(p/'plan.json'),views=sha(p/'scripts/channel/interfaces.json'),
        changes=updated,added=len(wires.keys()-original.keys()),retired=len(original.keys()-wires.keys()),
        signal_nets=multi,undrawn=multi-count,routed=False,signoff=False))
d=o/'facing/channel/detailDirect'
a=get(d/'assembly.json')
r=get(d/'independent.json')
assert sha(d/a['file'])==a['sha256']==r['sha256']
assert a['partial']['readback']==plans[-1]['summary']['drawn'] and a['def_sha256']==plans[-1]['direct']
assert r['status']=='pass' and not r['unresolved']
assert all(not x['uncovered_area_dbu2'] and not x['separate'] for x in a['seams'].values())
summary.update(assembly=a,independent=r,assembly_record=sha(d/'assembly.json'),
               independent_record=sha(d/'independent.json'),mapping=sha(s/'mapping.csv'))
summary['ss']=[]
for mode in ['facing','wide']:
    c=o/mode/'channel/estimate'
    text=(c/'sta.log').read_text()
    assert int((c/'rc').read_text())==0
    edge,inner,io=map(float,re.search(r'RDI_AT_GUIDES edge=([\d.]+) inner=([\d.]+) io=([\d.]+)',text).groups())
    assert inner==566 and abs(edge+inner-io)<.001
    record=dict(trial=mode+'-6',edge=edge,inner=inner,io=io,sta=sha(c/'sta.log'),odb=sha(c.parent/'six/grt.odb'))
    for group,name in [('max','setup'),('min','hold')]:
        p=c/(name+'.rpt')
        slack=float(re.search('worst slack '+group+r' ([-\d.]+)',text)[1])
        worst,report=min((float(re.search(r'([-\d.]+) +slack ',r)[1]),r) for r in p.read_text().split('Startpoint: ')[1:])
        assert slack==worst
        record[name]=dict(slack_ps=slack,start=report.split()[0],end=report.splitlines()[1].split()[1],sha256=sha(p))
    summary['ss'].append(record)

(s/'overview.json').write_text(json.dumps(summary,indent=2)+'\n')
for item in plans:print(item['name'],item['summary']['drawn'],item['added'],item['retired'],item['undrawn'])
for r in runs:print(r['name'],r['overflow'],r['setup_ps'],r['hold_ps'],r['electrical'])
