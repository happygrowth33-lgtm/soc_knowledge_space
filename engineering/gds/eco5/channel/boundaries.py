"""Check signal identity and alternating supply polarity using the inherited die pin map."""
from pathlib import Path
import re,json,hashlib
out=Path('s5/out/channel')
rules=Path('s5/channel/boundary.tcl')
expected={pin:(round(float(pos)*1000),2488278 if side=='top' else 42)
          for pin,side,pos in re.findall(r'^pw_put \{([^\}]+)\} (\w+) M5 ([\d.]+)$',rules.read_text(),re.M)}
assert len(expected)==9418
def measure(stage):
    path=out/stage/('routed.def' if stage=='detailDirect' else 'grt.def')
    p=path.read_text().split('\nPINS ')[1].split('END PINS')[0]
    sig={}
    supply={}
    for desc in p.split('\n    - ')[1:]:
        name=desc.split()[0]
        x,y=map(int,re.search(r'FIXED \( (-?\d+) (-?\d+) \) N',desc).groups())
        if name in ('VDD','VSS'):
            stripes=re.findall(r'LAYER M8 \( -321300 (-?\d+) \) \( 321300 (-?\d+) \)',desc)
            assert len(stripes)==576
            for lo,hi in stripes:
                assert int(hi)-int(lo)==480 and x==321840
                supply[y+(int(hi)+int(lo))//2]=name
        else:
            assert '+ LAYER M5 ( -12 -42 ) ( 12 42 )' in desc
            sig[name]=(x,y)
    assert sig.keys()==expected.keys() and len(supply)==1152
    diff=sum(sig[n]!=expected[n] for n in expected)
    missing=len(set(expected.values())-set(sig.values()))
    power=sum(supply.get(1080+2160*i)!=('VDD','VSS')[i%2] for i in range(1152))
    r=dict(stage=stage,signals=len(sig),moved_or_swapped=diff,missing_pin_sites=missing,power=1152,
           missing_or_wrong_rail=power,def_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    print(stage,diff,missing,power)
    if stage!='preview':assert not (diff or missing or power)
    return r
items=[measure(stage) for stage in ['preview','aligned','detailDirect'] if (out/stage).exists()]
(out/'boundaries.json').write_text(json.dumps(items,indent=2)+'\n')
