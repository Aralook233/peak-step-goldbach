import numpy as np
from tie_analysis import sieve,Gset,step_core
isp=sieve(50000)
N=31624
S=Gset(N,isp)
for t in range(3):
    if t==2:
        g=(S[1:]-S[:-1]).astype(int)
        print('t2 S',S.tolist())
        print('gaps',g.tolist())
        L=len(g)
        for j in range(1,L-1):
            a,b,c=int(g[j-1]),int(g[j]),int(g[j+1])
            if b>=a and b>=c:
                print('weak peak at gap index (1-based)',j+1,'triple',a,b,c,'strict',b>a and b>c)
        print('adj ties at gap indices j,j+1 (1-based):',[(j+1,j+2,int(g[j])) for j in range(L-1) if g[j]==g[j+1]])
        nxt,info=step_core(S); print(info)
    S=step_core(S)[0]
