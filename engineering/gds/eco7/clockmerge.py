"""Collect only completed STA logs, including failed screens. No interpolation."""
import json,re
from pathlib import Path as P
d=P('s8/out/s3/sweep')
extra=json.loads((d/'margin.json').read_text())
rows=[]
for key in sorted({r['key'] for r in extra}):
    for p in (900,1250,1350,1400,1500,1750,2000,2250,2500,2750,3000):
        for c in ('ss','ff'):
            out=d/key/str(p)/c
            log=(out/'route.log').read_text()
            assert 'ROUTED 1' in log and '[ERROR' not in log
            assert f'set clk_period {p}\n' in (out/'sta.tcl').read_text()
            item=next(r for r in extra if r['key']==key and r['corner']==c.upper())
            def get(t):return float(re.search(r'worst slack '+t+' ([-.0-9]+)',log)[1])
            row=dict(item,period_ps=p,setup_ps=get('max'),hold_ps=get('min'),electrical=(out/'electrical.rpt').read_text().count('(VIOLATED)'))
            if p>=1750:assert row in extra
            rows.append(row)
assert len(rows)==132
(d/'summary.json').write_text(json.dumps(rows,indent=2)+'\n')
