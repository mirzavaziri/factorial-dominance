import sys
sys.setrecursionlimit(10000)
def parts_in_stair(N,m):
    out=[]
    def rec(j,rem,prev,cur):
        if j==m:
            if rem==0: out.append(tuple(cur))
            return
        cap=min(prev,m-j,rem)
        # remaining capacity check
        for v in range(cap,-1,-1):
            # max we can still place in rows j+1..m-1 with v as bound
            mx=sum(min(v,m-t) for t in range(j+1,m))
            if v+mx<rem: break
            rec(j+1,rem-v,v,cur+[v])
    rec(0,N,N,[]); return out
def L(m,q):
    N=q*m-q*(q-1)//2
    P=parts_in_stair(N,m)
    P.sort()  # lex order = numeric order
    dp={}
    for lam in P:
        best=0
        for i in range(m):
            if lam[i]==0: continue
            if i+1<m and lam[i]-1<lam[i+1]: continue
            for j in range(i+1,m):
                if lam[j]+1>m-j: continue
                if j>0 and j-1!=i and lam[j]+1>lam[j-1]: continue
                if j-1==i and lam[i]-1<lam[j]+1: continue
                if j+1<m and False: pass
                mu=list(lam); mu[i]-=1; mu[j]+=1
                best=max(best,1+dp[tuple(mu)])
        dp[lam]=best
    return dp[tuple([m-j for j in range(q)]+[0]*(m-q))]
Q=int(sys.argv[1]); M=int(sys.argv[2])
print(Q,[L(m,Q) for m in range(Q+1,M+1)])
