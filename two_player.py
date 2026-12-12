import sys
from functools import lru_cache
sys.argv=['x','10']
exec(open('distances.py').read().split("allnums=[]")[0])
def parts(N,k,maxp):
    if k==0: 
        if N==0: yield ()
        return
    for v in range(min(N,maxp),-1,-1):
        for r in parts(N-v,k-1,v): yield (v,)+r
def dom(a,b): # a <= b in dominance
    sa=sb=0
    for x,y in zip(a,b):
        sa+=x; sb+=y
        if sa>sb: return False
    return True
bad=0; tot=0; reach_bad=0
for m in range(1,10):
    T=m*(m+1)//2
    for N in range(1,T+1):
        allp=list(parts(N,m,N))
        S=[p for p in allp if all(p[j]<=m-j for j in range(m))]
        mx=[p for p in S if all(dom(q,p) for q in S)]
        mn=[p for p in S if all(dom(p,q) for q in S)]
        tot+=1
        if len(mx)!=1 or len(mn)!=1: bad+=1; continue
        I=[p for p in allp if dom(mn[0],p) and dom(p,mx[0])]
        if len(I)!=len(S): bad+=1
print("classes",tot,"non-interval",bad)
# Grundy on cap game; digits as partition rows (row1 = top position)
def mvP(p,m):
    out=[]
    for i in range(m):
        for j in range(i+1,m):
            q=list(p); q[i]-=1; q[j]+=1
            if q[j]>m-j: continue
            if all(q[t]>=q[t+1] for t in range(m-1)) and q[-1]>=0: out.append(tuple(q))
    return out
@lru_cache(None)
def gr(p,m):
    s={gr(q,m) for q in mvP(p,m)}
    g=0
    while g in s: g+=1
    return g
for m in range(2,10):
    T=m*(m+1)//2
    row=[]
    for N in range(1,T+1):
        S=[p for p in parts(N,m,N) if all(p[j]<=m-j for j in range(m))]
        top=[p for p in S if all(dom(q,p) for q in S)][0]
        row.append(gr(top,m))
    print(m,''.join('W' if g else 'L' for g in row), max(gr(p,m) for N in range(1,T+1) for p in parts(N,m,N) if all(p[j]<=m-j for j in range(m))))
