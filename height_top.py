import sys
from functools import lru_cache
def tau(m,N):
    if N==m*(m+1)//2: return tuple(range(m,0,-1))
    for s in range(m):
        B=m*s-s*(s-1)//2
        if B<=N<B+m-s:
            r=N-B
            return tuple([s+1]*r+[s]*(m-s-r)+list(range(s,0,-1)))
def dom(a,b): # a<=b
    sa=sb=0
    for i in range(max(len(a),len(b))):
        sa+=a[i] if i<len(a) else 0; sb+=b[i] if i<len(b) else 0
        if sa>sb: return False
    return True
def height(lo,hi,capm=None):
    # longest sequence of transfers from hi down to lo, rows <= len(lo)
    k=len(lo)
    @lru_cache(None)
    def h(p):
        if p==lo: return 0
        best=-10**9
        for i in range(k):
            for j in range(i+1,k):
                q=list(p); q[i]-=1; q[j]+=1
                if any(q[t]<q[t+1] for t in range(k-1)) or q[-1]<0: continue
                if capm and q[j]>capm-j: continue
                q=tuple(q)
                if dom(lo,q): best=max(best,1+h(q))
        return best
    return h(hi)
for m in range(3,12):
    row=[]
    for q in range(1,m):
        N=q*m-q*(q-1)//2
        hi=tuple([m-j for j in range(q)]+[0]*(m-q)); lo=tau(m,N)
        row.append((height(lo,hi),height(lo,hi,m)))
    print(m,row)
