"""Collect both long runs, retaining the actual iteration history and clock rule changes."""
from pathlib import Path
import hashlib,json,re

def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

s=Path('s6')
o=s/'out'
result=[]
for name,layer,sub,limit in [('facing',7,'ten',10),('wide',8,'final',20)]:
    d=o/name/'channel'/sub
    assert int((d/'rc').read_text())==0
    lines=(d/'route.log').read_text()
    def pick(expr):return re.search(expr,lines,re.M)[1]
    rounds=re.findall(r'Start extra iteration (\d+)/'+str(limit),lines)
    passes=[]
    for k in map(int,rounds):
        if k==1:passes.append(0)
        assert k==passes[-1]+1
        passes[-1]=k
    ndr=re.findall(r'Disabled NDR .* for net: (\S+)',lines)
    by_layer={k:int(v) for k,v in re.findall(r'^(M\d) +\d+ +\d+ +[\d.]+% +\d+ / +\d+ / +(\d+)',lines,re.M)}
    overflow=int(pick(r'^Total .*/\s*\d+ / (\d+)'))
    assert sum(by_layer.values())==overflow and passes
    def_hash=sha(d/'grt.def')
    assert def_hash==sha(d.parent/'six/grt.def')
    record=dict(name=name+'-'+str(limit),plan=name,sub=sub,layer=layer,iterations=limit,passes=passes,
                relaxed_ndr=ndr,guides=int(pick(r'Routed nets: (\d+)')),length_um=int(pick(r'Total wirelength: (\d+)')),
                overflow=overflow,by_layer=by_layer,setup_ps=float(pick(r'worst slack max ([-\d.]+)')),
                hold_ps=float(pick(r'worst slack min ([-\d.]+)')),electrical=(d/'electrical.rpt').read_text().count('(VIOLATED)'),
                log_sha256=sha(d/'route.log'),guide_sha256=sha(d/'route.guide'),def_sha256=def_hash)
    assert record['guides']==54008
    print(name,passes,len(ndr),overflow,record['setup_ps'],record['hold_ps'],record['electrical'])
    result.append(record)
(s/'final.json').write_text(json.dumps(result,indent=2)+'\n')

interrupted=o/'facing/channel/final'
assert int((interrupted/'rc').read_text())==143 and not (interrupted/'grt.def').exists()
log=(interrupted/'route.log').read_text()
disabled=re.findall(r'Disabled NDR .* for net: (\S+)',log)
steps=[int(x) for x in re.findall(r'Start extra iteration (\d+)/20',log)]
assert len(steps)==88 and len(set(disabled))==12
(s/'stopped.json').write_text(json.dumps(dict(name='facing-20',started=len(steps),passes=steps.count(1),
    ndr=disabled,exit_code=143,log=sha(interrupted/'route.log'),state='stopped',
    reason='Repeated restarts with additional nondefault clock rules disabled. No final global report.'),
    indent=2)+'\n')
