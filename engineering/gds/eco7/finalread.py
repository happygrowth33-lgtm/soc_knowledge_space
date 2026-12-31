"""Join the final two global routes to the release by the frozen CTS checkpoint."""
from pathlib import Path as P
import json,hashlib
helpers=P('s8/results.py').read_text().split("a=get(d/'assembly.json')")[0]
exec(compile(helpers,'s8/results.py','exec'))
original=mark
def mark(k,path):
    if k=='search':return sha(o/path)
    return original(k,path)
source=o/'search/lineage.sha256'
for line in source.read_text().splitlines():
    h,path=line.split()
    assert h==mark('read',path)
g=guide('search','search/seat/read/distribute.log')
alternative=guide('search','search/diam/read/quick.log')
corners=[]
for c in ('SS','FF'):
    t=timing(c,'search/final-'+c+'/read','search',1000,'units',False)
    corners.append(t)
    print(c,t['setup']['slack_ps'],t['hold']['slack_ps'],t['electrical'])
print(g['overflow'],alternative['overflow'])
v=dict(lineage=sha(source),guide=g,alternate=alternative,corners=corners)
(o/'search/final.json').write_text(json.dumps(v,indent=2)+'\n')
