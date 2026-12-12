import sys, math
from functools import lru_cache
from collections import defaultdict, Counter
M=int(sys.argv[1])
# digits tuple d[1..m] stored as tuple (d_1,...,d_m), nondecreasing in index, d_i<=i
def gen(m):
    res=[]
    def rec(i,prev,cur):
        if i>m: res.append(tuple(cur)); return
        for v in range(prev,i+1): rec(i+1,v,cur+[v])
    rec(1,0,[]); return res
def val(d): return sum(v*math.factorial(i+1) for i,v in enumerate(d))
def moves(d):
    m=len(d); out=[]
    for p in range(m):
        if d[p]==0: continue
        for q in range(p):
            e=list(d); e[p]-=1; e[q]+=1
            if e[q]>q+1: continue
            if all(e[i]<=e[i+1] for i in range(m-1)): out.append(tuple(e))
    return out
allnums=[]
for m in range(1,M+1):
    for d in gen(m):
        if d[-1]==0: continue  # leading digit nonzero -> exactly m digits
        allnums.append(d)
# distances: min / max steps to terminal; and terminal per (length? no) per sum
@lru_cache(None)
def dmin(d):
    mv=moves(d)
    return 0 if not mv else 1+min(dmin(e) for e in mv)
@lru_cache(None)
def dmax(d):
    mv=moves(d)
    return 0 if not mv else 1+max(dmax(e) for e in mv)
@lru_cache(None)
def terms(d):
    mv=moves(d)
    if not mv: return frozenset([d])
    s=set()
    for e in mv: s|=terms(e)
    return frozenset(s)
nonuniq=sum(1 for d in allnums if len(terms(d))>1)
graded=sum(1 for d in allnums if dmin(d)!=dmax(d))
print("count",len(allnums),"nonunique terminal",nonuniq,"min!=max",graded)
tab=defaultdict(Counter)
for d in allnums: tab[len(d)][dmin(d)]+=1
for m in sorted(tab): print(m, dict(sorted(tab[m].items())))
for k in range(4):
    L=sorted(val(d) for d in allnums if dmin(d)==k)
    print("dist",k,len(L),L[:40])
