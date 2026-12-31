"""Run against the production read reference. Isolate the level check from data and status."""
from pathlib import Path
import sys
from types import SimpleNamespace as Item
from collections import deque
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ref

def run(level, *, whole=False, alternate=0, host=1, bad=True, requested=2, page=3, blocked=False, raced=False, mutate=False):
    check=ref.Check.__new__(ref.Check)
    check.pl_lg,check.blk_lg,check.dead,check.cfg=5,10,{},dict(cfg_retry_host=host,cfg_max_lvl=2)
    check.given_up=check.from_write=lambda c:False
    check.hook=lambda p:(False,False,False,p,False)
    check.fits=lambda c,s:True
    check.evicted=lambda *args:None
    # Check expands block invalidations to the used rows before plane matching.
    check.inv=[(51 if raced else 30,page)]
    if whole:check.inv.append((30,35))
    commands=[]
    senses=[]
    def ask(t,row,stage,actual,failed=False,ret=None):
        commands.append(Item(t=t,page=row,stage=stage,beats=[(ret or t+12,0)]))
        senses.append(Item(t=t+4,page=row,lvl=actual,bad=failed))
    if whole:ask(1,35,0,0)
    ask(10,3,1,1,bad)
    if alternate:ask(34,67,0,0)
    if alternate==2:ask(50,99,0,0)
    ask(70 if alternate else 50,3,requested,level)
    if mutate:senses[-1].page=35
    return check.plane(3,commands,deque(senses),set(),[])['host_restarts']

def verify():
    expected=[
        (0,{},1),(2,{},None),(1,{},None),(2,dict(page=35),0),(0,dict(page=35),None),
        (1,dict(requested=1),0),(0,dict(requested=1),None),(2,dict(bad=False),0),(0,dict(bad=False),None),
        (0,dict(whole=True,alternate=1),1),(2,dict(whole=True,alternate=1),None),
        (0,dict(whole=True,alternate=2),None),(2,dict(whole=True,alternate=2),0),
        (0,dict(raced=True),1),(2,dict(raced=True),0),(1,dict(raced=True),None),
        (0,dict(mutate=True),None)
    ]
    for level,options,expected_count in expected:
        try:result=run(level,**options)
        except AssertionError as e:
            if 'sensed page' not in str(e):raise
            result=None
        assert result==expected_count,(level,options,result,expected_count)
    print('PASS',len(expected),'cases, including',sum(t[-1] is None for t in expected),'expected rejections')
if __name__=='__main__':verify()
