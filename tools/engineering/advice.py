"""Retrieve engineering evidence for an LLM. No network or automatic approvals."""
import json
import re

def rows(db,sql,*args):
    c=db.execute(sql,args)
    keys=[d[0] for d in c.description]
    return [dict(zip(keys,r)) for r in c]

def compare(db,left,right):
    versions=[]
    for name in (left,right):
        v=rows(db,'SELECT * FROM rtl_version WHERE ? IN (id,label,base_commit) ORDER BY label',name)
        exact=[x for x in v if name in (x['id'],x['label']) or x['origin']=='commit']
        if len(exact)!=1:
            raise ValueError('Select one RTL ID, label or committed snapshot')
        versions.append(exact[0])
    a,b=versions
    before,after=[dict(db.execute('SELECT path,sha256 FROM rtl_file WHERE version=?',(v['id'],))) for v in versions]
    keys=sorted(before.keys() | after.keys())
    changes=[]
    for k in keys:
        if before.get(k)==after.get(k):continue
        state='modified' if k in before and k in after else ('only on left' if k in before else 'only on right')
        scope=rows(db,'SELECT DISTINCT requirement FROM ma_rtl WHERE path=? ORDER BY requirement',k)
        changes.append(dict(path=k,classification=state,left=before.get(k),right=after.get(k),
                            anchored_requirements=[r['requirement'] for r in scope]))
    return dict(left=a,right=b,comparable=bool(before and after and before.keys()==after.keys()),changes=changes,
                warning='Scope differences are not file deletions. Check parameters, constraints and libraries before reuse.')

def cards(db):
    q=lambda sql:rows(db,sql)
    changes=q('SELECT * FROM eng_route_delta ORDER BY corner')
    current=q("SELECT * FROM eng_review ORDER BY eco")
    coverage=q('SELECT * FROM eng_coverage ORDER BY metric')
    return [
        dict(id='P-01',title='Close setup without reopening hold',terms='timing setup hold layout area P&R pnr 배선 타이밍 셀',
             evidence=changes,
             recommendation='Inspect the SS and FF input paths and the I/O contract at 900 ps. Compare a localized fanout change against the same parent. Keep clean hold and electrical checks as constraints.',
             guard='Reject a timing comparison if the clock, I/O budget or corner set changed. Treat a relaxed period as a separate experiment.',
             link='runs/2026-12-30-cloud/README.md#physical-design'),
        dict(id='F-01',title='Keep a read tied to one page version',terms='retry host status nand firmware functional eco 재시도 펌웨어',
             evidence=q("SELECT * FROM eng_change_checks WHERE eco='F-01'")+[x for x in current if x['eco']=='F-01'],
             recommendation='Reproduce the rewrite with tag eviction and a second writer. Compare every replacement beat and both loss counters. Check the firmware restart at level zero.',
             guard='A pass with the failed tag still present does not settle eviction behavior.',
             link='runs/2026-12-29-retry/README.md#retry'),
        dict(id='coverage-both',title='Exercise the missed control paths',terms='assertion coverage branch test 분기 검증 커버리지',
             evidence=coverage,
             recommendation='Inspect each unhit branch in the directory and plane. Add targeted host retry, contention and terminal-error stimuli for reachable paths and record exclusions with a rationale.',
             guard='An activated assertion is not a proof. Replay counts do not increase the independent stimulus count.',
             link='engineering/inputs/coverage.json'),
        dict(id='bch_dec',title='Check whether the HOLD benefit survives routing',terms='power energy hold power estimate 전력 에너지 ecc',
             evidence=q('SELECT * FROM eng_power_comparison ORDER BY bit_error_rate'),
             recommendation='Replay both traffic rates at the same extracted corner. Record VCD or SAIF coverage, clocks, wires, transaction counts and the actual netlist digest. Define the approved budget before comparison.',
             guard='The source report is a synthesis estimate for one decoder. It cannot establish power savings for the directory, the board or the SoC.',
             link='wiki/Engineering.md#power-boundaries')
    ]

def retrieve(db,query):
    tokens=set(re.findall(r'[\w./-]+',query.casefold()))
    hits=[]
    for c in cards(db):
        text=' '.join(str(c[k]) for k in ('id','title','terms','recommendation')).casefold()
        score=sum(len(t) for t in tokens if len(t)>1 and t in text)
        if c['id'].casefold() in tokens:score+=100
        if score:hits.append((score,c))
    ids=rows(db,"SELECT DISTINCT requirement FROM eng_lookup WHERE key=? ORDER BY requirement",query)
    if not ids:
        ids=rows(db,"SELECT id AS requirement FROM requirement WHERE ? IN (id,ard,ip,verification,subsystem) ORDER BY id",query)
    facts=[]
    for item in ids:
        key=item['requirement']
        trace=rows(db,'SELECT * FROM eng_release_trace WHERE id=?',key)[0]
        trace['lessons']=rows(db,'SELECT lesson,guard_test,eco FROM eng_lesson_trace WHERE requirement=?',key)
        trace['evidence_path']='wiki/trace/'+trace['verification']+'.md'
        facts.append(trace)
    related={l['eco'] for r in facts for l in r['lessons']}
    if 'need/ecc' in [i['requirement'] for i in ids]: related.add('bch_dec')
    for c in cards(db):
        if c['id'] in related and not any(v['id']==c['id'] for _,v in hits):hits.append((1,c))
    return dict(query=query,trace=facts,advice=[v for _,v in sorted(hits,key=lambda x:-x[0])],
        instruction='Use only attached evidence. Cite IDs and paths. Distinguish baseline, variant tests and remaining gates. Treat missing performance, power or approvals as unknown. Propose a falsifiable next test.')

def main():
    import argparse,sqlite3
    from contextlib import closing
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('query')
    p.add_argument('--compare',help='Second RTL label or version ID')
    a=p.parse_args()
    uri=(Path(__file__).resolve().parents[2]/'db/soc.sqlite').as_uri()+'?mode=ro'
    with closing(sqlite3.connect(uri,uri=True)) as db:
        out=compare(db,a.query,a.compare) if a.compare else retrieve(db,a.query)
        print(json.dumps(out,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
