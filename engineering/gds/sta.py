"""Read a frozen ODB and the original extracted SPEF. Keep the alternate periods separate."""
from pathlib import Path
import concurrent.futures as cf
import json,os,re,subprocess
from hashlib import sha256
def run(arg):
    key,period,corner=arg
    s=Path('stage/runs')/key
    top=json.loads((s/'completed.json').read_text())['top']
    d=Path('sweep')/key/str(period)/corner
    if (d/'route.log').exists():
        return next(r for r in json.loads(Path('sweep/summary.json').read_text()) if r['key']==key and r['period_ps']==period and r['corner']==corner.upper())
    d.mkdir(parents=True,exist_ok=True)
    f=Path('stage/flow').resolve()
    odb=s/'ss/routed.odb'
    spef=s/corner/'routed.spef'
    env=dict(os.environ,ASAP7=str(f/'kit'),FLOW=str(f),TOP=top,SDC=str(f/(top+'.sdc')),RESUME='routed.odb')
    for name,target in [('routed.odb',odb),('routed.spef',spef),('lib',f/('lib' if corner=='ss' else 'ff'))]:
        (d/name).symlink_to(target.resolve())
    t=(s/'run.tcl').read_text()
    t=t[:t.index('write_def routed.def')]+'read_spef routed.spef\n'+t[t.index('report_units'):]
    (d/'sta.tcl').write_text(t.replace('set clk_period 900','set clk_period '+str(period)))
    with (d/'route.log').open('w') as log:
        subprocess.run([env['OPENROAD'],'-no_init','-exit','sta.tcl'],env=env,cwd=d,stdout=log,stderr=subprocess.STDOUT,check=True)
    log=(d/'route.log').read_text()
    assert 'ROUTED 1' in log and '[ERROR' not in log
    def slack(k):return float(re.search('worst slack '+k+' ([-0-9.]+)',log)[1])
    row=dict(key=key,period_ps=period,corner=corner.upper(),setup_ps=slack('max'),hold_ps=slack('min'),
        electrical=(d/'electrical.rpt').read_text().count('(VIOLATED)'),spef=sha256(spef.read_bytes()).hexdigest(),odb=sha256(odb.read_bytes()).hexdigest())
    print(*arg,row['setup_ps'],row['hold_ps'],row['electrical'],flush=True)
    return row
cases=[(k,p,c) for k,periods in [('reset',[900,1150]),('probe-eco',[900,1100]),('read_q-eco',[900,2100,2500])] for p in periods for c in ('ss','ff')]
with cf.ThreadPoolExecutor(6) as pool:rows=list(pool.map(run,cases))
Path('sweep/summary.json').write_text(json.dumps(rows,indent=2)+'\n')
