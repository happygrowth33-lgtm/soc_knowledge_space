"""OpenSTA accepts gate instances without parameter decorations. Check each before stripping."""
from pathlib import Path
import json,re,collections,hashlib
root=Path('s8/macro')
expected={'hbf_rd_dir':dict(BLK_LG=10,CNT_W=8,LAT_Q=0,NP_Q=0,PL_LG=7),'hbf_rd_port':dict(LST_LG=6,PL_LG=7,XD=3),'hbf_ecc_dec':dict(TAG_W=7)}
for unit in ('adapter','data','read'):
 d=root/unit
 s=(d/'mapped.v').read_text()
 if unit=='read':
    counts=collections.Counter()
    def fixed(m):
        name=m[1]
        args={k:int(bits,2) for k,bits in re.findall(r"\.(\w+)\(\d+'b([01]+)\)",m[2])}
        assert args==expected[name] and m[2].count('.')==len(args),(name,args)
        counts[name]+=1
        return name
    s=re.sub(r'(hbf_rd_dir|hbf_rd_port|hbf_ecc_dec) #\(\n([^#]+?)\n  \)',fixed,s)
    assert counts=={name:4 for name in expected}
 assert '#(' not in s
 (d/'locked.v').write_text(s)
 data=json.load(open(d/'interface.json'))
 data['linked_netlist']=hashlib.sha256(s.encode()).hexdigest()
 (d/'interface.json').write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
