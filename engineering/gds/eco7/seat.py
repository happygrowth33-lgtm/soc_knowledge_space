"""Legalize an array of cut rows. Preserve local x order and project sites with isotonic regression."""
from collections import defaultdict
from pathlib import Path
import sys
p=Path(sys.argv[1])
rows=defaultdict(list)
cells=[]
for line in (p/'rows.txt').open():
    kind,*a=line.split()
    if kind=='R':
        l,r,y=map(int,a[:3])
        assert l%54==r%54==y%270==0
        rows[y//270].append([l//54,r//54,(r-l)//54,[],a[3]])
    elif kind=='C':
        w,h,x,y=map(int,a)
        assert h==270 and w%54==0
        cells.append((round(x/54),round(y/270),w//54,len(cells)))
result=[None]*len(cells)
for x,y,w,i in sorted(cells,key=lambda c:-c[2]):
    best=None
    score=10**9
    for distance in range(9000):
        if distance*5>score:break
        for j in ((y,) if not distance else (y+distance,y-distance)):
            for row in rows.get(j,()):
                l,r,free,users,orient=row
                if free<w:continue
                cost=distance*5+max(0,l-x,x+w-r)+int(18*(1-free/(r-l))**3)
                if cost<score:score=cost;best=row
    assert best is not None
    best[2]-=w
    best[3].append((x,w,i))
dist=[]
for j,rowlist in rows.items():
    for l,r,free,users,orient in rowlist:
        start=l
        stack=[]
        for x,w,i in sorted(users):
            stack.append((x-start,1,[(start,i)]))
            start+=w
            while len(stack)>1 and stack[-2][0]*stack[-1][1]>stack[-1][0]*stack[-2][1]:
                s,c,b=stack.pop()
                t,d,a=stack.pop()
                a.extend(b)
                stack.append((t+s,c+d,a))
        assert r-start==free
        for s,c,group in stack:
            for orig,i in group:
                x=orig+min(free,max(round(s/c),0))
                result[i]=f'{x*54} {j*270} {orient}\n'
                dist.append((abs(cells[i][0]-x)*54+abs(cells[i][1]-j)*270)/1000)
(p/'legal.txt').write_text(''.join(result))
print('SEATED',len(cells),'mean',sum(dist)/len(dist),'max',max(dist))
