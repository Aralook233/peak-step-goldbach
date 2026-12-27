import numpy as np
from collections import Counter

def sieve(n):
    a=np.ones(n+1,bool); a[:2]=False
    for i in range(2,int(n**0.5)+1):
        if a[i]: a[i*i::i]=False
    return a

def gset(N,isp):
    rr=isp[3:N-2:2]; ll=isp[N-3:2:-2]
    return (3+2*np.nonzero(rr&ll)[0]).astype(np.int64)

def step(S):
    n=len(S)
    if n<4: return np.array([],dtype=np.int64)
    g=S[1:]-S[:-1]
    idx=np.nonzero((g[1:-1]>g[:-2])&(g[1:-1]>g[2:]))[0]+1
    return S[idx]

isp=sieve(50000)
rec=[]
by_t=Counter()
sizes={}
for N in range(32,50001,2):
    S=gset(N,isp)
    k=1+N.bit_length()-1
    t=0
    while t<k//5:
        n=len(S); Sc=step(S); m=len(Sc)
        if n==0 or m==0 or n>5*m or 5*m>2*n:
            rec.append((N,t,n,m))
            by_t[t]+=1
            break
        S=Sc; t+=1
print('failing rounds',len(rec),'by t',by_t)
print('distinct N',len(set(r[0] for r in rec)))
for t in sorted(by_t):
    sub=[r for r in rec if r[1]==t]
    print(' t',t,'count',len(sub),'first',sub[:5],'last',sub[-5:])
# size of G_N at last failure and at 50000
for N in [31624,50000,65536,100000,131072,200000]:
    isp2=sieve(max(N,50000)) if N<=50000 else None
    if isp2 is None: continue
    S=gset(N,isp2); print('N',N,'|G|',len(S))
# inspect specific failing examples with gaps
for N in [44,50,2398,4834,31624]:
    S=gset(N,isp)
    print('N',N,'G=',S.tolist())
    print(' gaps=',np.diff(S).tolist())
    for t in range(3):
        Sc=step(S); print('  t',t,'->',len(Sc),'ratio', (len(Sc)/len(S) if len(S) else None))
        if len(S)==0: break
        S=Sc
