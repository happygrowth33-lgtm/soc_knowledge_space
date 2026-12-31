"""Bind channel snapshots to original OpenROAD runs, actual SDC units and endpoints."""
from pathlib import Path as P
import re,json,hashlib
s=P('s8')
o=s/'out'
d=s/'delivery'
def get(f):return json.loads(f.read_text())
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def mark(k,key):
    rec=get(P('published')/('eco7-'+k+'.json'))
    return {n:h for n,u,h in rec['members']}[key]
def log_file(k,f):
    path=o/f
    assert sha(path)==mark(k,f),f
    return path.read_text()
def timing(corner,folder,arc,period,stem,extracted):
    root=folder+'/'
    log=log_file(arc,root+stem+'.log')
    assert ' time 1ps\n' in log and ' capacitance 1fF\n' in log and '[ERROR' not in log
    assert log_file(arc,root+stem+'.rc').strip()=='0'
    sdc=log_file(arc,root+'applied.sdc')
    assert f'create_clock -name clk -period {period}.0000 ' in sdc
    electrical=log_file(arc,root+'electrical.rpt').count('(VIOLATED)')
    entry=dict(corner=corner,archive='gds-eco7-'+arc,log=root+stem+'.log',sdc=root+'applied.sdc',
               log_sha256=mark(arc,root+stem+'.log'),sdc_sha256=mark(arc,root+'applied.sdc'),
               electrical=electrical,electrical_sha256=mark(arc,root+'electrical.rpt'),power_mw=None)
    if extracted:
        assert all(p in log for p in ('ROUTED 1','GRID VDD OK','GRID VSS OK'))
        entry['spef']=mark(arc,root+'routed.spef')
        power=log_file(arc,root+'power.rpt')
        entry['power_mw']=round(float(re.search(r'^Total\s+(.+)',power,re.M)[1].split()[3])*1000,5)
    for mode,edge in [('setup','max'),('hold','min')]:
        report=log_file(arc,root+mode+'.rpt')
        paths=re.findall(r'^Startpoint: (\S+).*?^Endpoint: (\S+).*?^Path Group: (\S+).*?^\s*([-\d.]+)\s+slack \(',report,re.M|re.S)
        a,b,g,v=min(paths,key=lambda t:float(t[3]))
        assert float(v)==float(re.search('worst slack '+edge+' ([-.0-9]+)',log)[1])
        entry[mode]=dict(slack_ps=float(v),start=a,end=b,group=g,report=root+mode+'.rpt',sha256=mark(arc,root+mode+'.rpt'))
    return entry
def guide(arc,f):
    text=log_file(arc,f)
    overflow=int(re.search(r'^Total\s+\d+\s+\d+\s+[\d.]+%.*?/\s*\d+\s*/\s*(\d+)',text,re.M)[1])
    assert 'CHECKPOINT guides' in text
    return dict(archive='gds-eco7-'+arc,log=f,log_sha256=mark(arc,f),overflow=overflow,
            nets=int(re.search('Routed nets: ([0-9]+)',text)[1]),wire_um=int(re.search('Total wirelength: ([0-9]+)',text)[1]))
a=get(d/'assembly.json')
r=get(d/'independent.json')
assert a['sha256']==r['sha256']==sha(d/a['file'])
counts=get(d/'contacts.json')
assert counts['nets']==13113
parents=[]
for v in a['parents']:
    k=v['tag']
    arm=v['arm']
    block=v['block']
    arc='read' if k=='read' else 'repair' if k=='data' else 'final'
    geo='read' if k=='read' else 'final'
    signal=arm+'/'+k+'/'+v['stage']+'.def'
    assert v['sha256']==mark(geo,'layers/'+k+'.gds.gz') and v['source_def']==mark(arc,signal)
    info=get(s/'macro'/k/'interface.json')
    row=dict(parent=block,archive='gds-eco7-'+arc,layout_archive='gds-eco7-'+geo,source=signal,
             netlist=info['linked_netlist'],mapped=info['logic'],interface=mark('models','macro/'+k+'/interface.json'),
             layout='layers/'+k+'.gds.gz',drc=None,deck=None,stage='detailed route' if k=='adapter' else 'global route',
             timing='extracted' if k=='adapter' else 'estimated',corners=[])
    if k=='adapter':
        assert not log_file('final','repair/adapter/drc.rpt')
        assert log_file('final','newdeck/layout.sha256').split()[0]==v['sha256']
        row.update(drc=0,deck=get(o/'newdeck/deck.json'),guide=guide('final','repair/adapter/fast.log'))
        assert row['deck']['rules_checked']==266
    elif k=='data':row['guide']=guide('repair','repair/data/fast.log')
    else:row['guide']=guide('read','initial/read/trial.log')
    for c in ('SS','FF'):
        main=k=='adapter' and c=='SS'
        base='repair/adapter' if main else ('checked-' if k=='read' else 'repair-')+c+'/'+k
        point=timing(c,base,'validation' if k=='read' else 'final',v['period_ps'],'fast' if main else 'units',k=='adapter')
        row['corners'].append(point)
        print(k,c,point['setup']['slack_ps'],point['hold']['slack_ps'],point['electrical'],point['power_mw'],flush=True)
    parents.append(row)
extra=[guide('repair','repair/read/fast.log'),guide('data','diam/data/quick.log'),guide('data','tree/data/light.log'),guide('adapter','room/adapter/locality.log')]
stopped={}
for name in ('cap0-fit','pick0-fit'):
    t=log_file('trials','trials/stage/runs/'+name+'/ss/route.log')
    stopped[name]=int(re.findall('Number of violations = ([0-9]+)',t)[-1])
assert not a['fully_routed'] and not a['signoff']
(d/'results.json').write_text(json.dumps(dict(parents=parents,other_guides=extra,stopped=stopped),indent=2)+'\n')
