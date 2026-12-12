# Verifies the ranking formula rank = sum_i A(i, d_i - 1) for m <= 8.
from math import comb, factorial
def A(j,v): return 0 if v<0 else comb(j+1+v,v)*(j+2-v)//(j+2)
for m in range(1,9):
    S=[]
    def rec(i,prev,cur):
        if i==0: S.append(cur); return
        for v in range(min(prev,i)+1): rec(i-1,v,cur+[v])
    rec(m,m,[])
    S.sort(key=lambda d: sum(x*factorial(m-t) for t,x in enumerate(d)))
    print(m,len(S),all(sum(A(m-t,x-1) for t,x in enumerate(d))==k for k,d in enumerate(S)))
