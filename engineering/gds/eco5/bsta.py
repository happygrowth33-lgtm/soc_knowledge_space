"""Read a frozen ODB and the original extracted SPEF. Keep the alternate periods separate."""
from pathlib import Path
import concurrent.futures as cf
import json,os,re,subprocess,time
from hashlib import sha256
def run(arg):
    key,period,corner=arg
    s=Path('stage/runs')/key
    for i in range(230):
        if (s/'completed.json').exists(): break
        time.sleep(4)
    info=json.loads((s/'completed.json').read_text())
    top=info['top']
    d=Path('s3/sweep')/key/str(period)/corner
    if (d/'route.log').exists() and (d/'route.log').stat().st_size:
        return next(r for r in json.loads(Path('s3/sweep/summary.json').read_text()) if r['key']==key and r['period_ps']==period and r['corner']==corner.upper())
    d.mkdir(parents=True,exist_ok=True)
    f=Path('stage/flow').resolve()
    odb=s/'ss/routed.odb'
    spef=s/corner/'routed.spef'
    env=dict(os.environ,ASAP7=str(f/'kit'),FLOW=str(f),TOP=top,SDC=str(f/(top+'.sdc')),RESUME='routed.odb')
    for name,target in [('routed.odb',odb),('routed.spef',spef),('lib',f/'lib' if corner=='ss' else Path('s3/ff'))]:
        if (d/name).is_symlink():assert (d/name).resolve()==target.resolve()
        else:(d/name).symlink_to(target.resolve())
    t=(s/'run.tcl').read_text()
    t=t[:t.index('write_def routed.def')]+'read_spef routed.spef\n'+t[t.index('report_units'):]
    (d/'sta.tcl').write_text(t.replace('set clk_period '+str(info['period']),'set clk_period '+str(period)))
    with (d/'route.log').open('w') as log:
        subprocess.run([env['OPENROAD'],'-no_init','-exit','sta.tcl'],env=env,cwd=d,stdout=log,stderr=subprocess.STDOUT,check=True)
    log=(d/'route.log').read_text()
    assert 'ROUTED 1' in log and '[ERROR' not in log
    def slack(k):return float(re.search('worst slack '+k+' ([-0-9.]+)',log)[1])
    row=dict(key=key,period_ps=period,corner=corner.upper(),setup_ps=slack('max'),hold_ps=slack('min'),
        electrical=(d/'electrical.rpt').read_text().count('(VIOLATED)'),spef=sha256(spef.read_bytes()).hexdigest(),odb=sha256(odb.read_bytes()).hexdigest())
    print(*arg,row['setup_ps'],row['hold_ps'],row['electrical'],flush=True)
    return row
cases=[(d.name,p,c) for d in sorted(Path('stage/runs').iterdir())
       for p in ([1000,1025,1050,1100,1150] if d.name.startswith('evt') else [900,1250,1350,1400,1500]) for c in ('ss','ff')]
assert len(cases)==260
with cf.ThreadPoolExecutor(8) as pool:rows=list(pool.map(run,cases))
Path('s3/sweep/summary.json').write_text(json.dumps(rows,indent=2)+'\n')
