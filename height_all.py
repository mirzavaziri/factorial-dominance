# Checks L(lambda) = h(tau(N), lambda) for all positions with m <= 9,
# and counts positions whose dominance interval leaves the staircase.
import sys
sys.argv=['x','9']
exec(open('distances.py').read().split("nonuniq=")[0])
exec(open('height_top.py').read().split("for m in range(3,12)")[0])
def parts(N,k,maxp):
    if k==0:
        if N==0: yield ()
        return
    for v in range(min(N,maxp),-1,-1):
        for r in parts(N-v,k-1,v): yield (v,)+r
cache={}; bad=0; out=0
for d in allnums:
    lam=d[::-1]; m=len(lam); N=sum(lam); t=tau(m,N)
    if height(t,lam)!=dmax(d): bad+=1
    if (m,N) not in cache: cache[(m,N)]=list(parts(N,m,N))
    if any(dom(t,p) and dom(p,lam) and any(p[j]>m-j for j in range(m)) for p in cache[(m,N)]): out+=1
print("positions",len(allnums),"counterexamples",bad,"intervals leaving staircase",out)
