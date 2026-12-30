"""Retime archived layouts with the original SS and the consistent FF library."""
from pathlib import Path
import concurrent.futures as cf
import hashlib, json, os, re, sys, subprocess as sp
root=Path('s3')
f=Path('stage/flow').resolve()
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as stream:
        for b in iter(lambda:stream.read(1048576),b''):h.update(b)
    return h.hexdigest()

def libcheck():
    records=[]
    for c,path,v,t in [('SS',f/'lib',0.63,100),('FF',root/'ff',0.77,0)]:
        for p in sorted(path.glob('*.lib')):
            txt=p.read_text()
            def val(key):
                return re.findall(r'^\s*'+key+r'\s*:\s*([^;]+);',txt,re.M)[0].strip()
            assert float(val('nom_voltage'))==v and float(val('nom_temperature'))==t
            op=val('default_operating_conditions')
            block=re.search(r'operating_conditions\s*\(\s*'+re.escape(op)+r'\s*\)\s*\{([^}]+)\}',txt)[1]
            for name,exp in [('voltage',v),('temperature',t)]:
                assert float(re.search(r'\b'+name+r'\s*:\s*([^;]+)',block)[1])==exp
            records.append(dict(corner=c,file=p.name,sha256=sha(p),nominal_v=v,nominal_c=t,default=op))
    assert len(records)==10
    new=next((root/'ff').glob('*SIMPLE*'))
    old=next((f/'ff').glob('*SIMPLE*'))
    def names(p):
        return set(re.findall(r'^\s*cell\s*\(([^)]+)\)',p.read_text(),re.M))
    assert len(names(new))==56 and names(new)==names(old)
    def tables(p):
        return re.findall(r'values\s*\(([^)]+)\)',p.read_text(),re.S)
    a,b=tables(old),tables(new)
    m=dict(libraries=records,matched_cells=len(names(new)),old=sha(old),new=sha(new),old_tables=len(a),new_tables=len(b),
           changed_positions=sum(1 for x,y in zip(a,b) if x!=y),table_bytes_differ=a!=b)
    (root/'library.json').write_text(json.dumps(m,indent=2)+'\n')
    print('LIBRARIES CHECKED',m['matched_cells'],len(a),len(b),m['changed_positions'],flush=True)

def run(case):
    k,c=case
    legacy=k.startswith('route-')
    src=Path('s3/legacy')/k if legacy else Path('stage/runs')/k
    dest=root/'sta'/k/c
    dest.mkdir(exist_ok=True,parents=True)
    if legacy:
        top='hbf_rd_dir'
        period=900
        odb=src/'ss/routed.odb'
        spef=src/'ss/routed.spef'
        flow=src/'fixed.tcl'
    else:
        info=json.loads((src/'completed.json').read_text())
        top,period=info['top'],info['period']
        odb=src/'ss/routed.odb'
        spef=src/c/'routed.spef'
        flow=src/'run.tcl'
    for name,target in [('routed.odb',odb),('routed.spef',spef),('lib',f/'lib' if c=='ss' else root/'ff')]:
        if not (dest/name).is_symlink():(dest/name).symlink_to(target.resolve())
    tcl=flow.read_text()
    prefix=tcl[:tcl.rindex('\nset_propagated_clock')+1].replace('set_thread_count 4','set_thread_count 1')
    if legacy:tcl=(f/'place_route.tcl').read_text()
    t=prefix+'set_propagated_clock [get_clocks core]\nread_spef routed.spef\n'+tcl[tcl.index('report_units'):]
    (dest/'sta.tcl').write_text(t)
    env=dict(os.environ,ASAP7=str(f/'kit'),FLOW=str(f),TOP=top,TRIAL_PERIOD=str(period),SDC=str(f/(top+'.sdc')),RESUME='routed.odb')
    with (dest/'route.log').open('w') as out:
        sp.run([env['OPENROAD'],'-no_init','-exit','sta.tcl'],env=env,cwd=dest,stdout=out,stderr=sp.STDOUT,check=True,timeout=360)
    log=(dest/'route.log').read_text()
    assert 'ROUTED 1' in log and '[ERROR' not in log,k
    def wr(m):return float(re.search(m+r' ([-\d.]+)',log)[1])
    row=dict(build=k if legacy else 'gds-'+k,corner=c.upper(),period_ps=period,top=top,odb=sha(odb),spef=sha(spef),flow=sha(flow),
        setup_ps=wr('worst slack max'),hold_ps=wr('worst slack min'),setup_tns_ps=wr('tns max'),hold_tns_ps=wr('tns min'),
        electrical=(dest/'electrical.rpt').read_text().count('(VIOLATED)'),log=sha(dest/'route.log'))
    (dest/'measurement.json').write_text(json.dumps(row,indent=2)+'\n')
    print(k,c,row['setup_ps'],row['hold_ps'],row['electrical'],flush=True)
    return row

if __name__=='__main__':
    libcheck()
    tag=sys.argv[1]
    keys=sys.argv[2:]
    cases=[(k,c) for k in keys for c in ('ss','ff')]
    with cf.ThreadPoolExecutor(16) as pool:measurements=list(pool.map(run,cases))
    (root/(tag+'.json')).write_text(json.dumps(measurements,indent=2)+'\n')
