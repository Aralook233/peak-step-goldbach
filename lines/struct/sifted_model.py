import numpy as np, math

def primes_upto(y):
    s=[True]*(y+1); s[0]=s[1]=False
    for i in range(2,int(y**0.5)+1):
        if s[i]:
            for j in range(i*i,y+1,i): s[j]=False
    return [i for i in range(2,y+1) if s[i]]

def gap_ratio(A, q=40):
    # A sorted residues in [0,P); periodic extension; evaluate step on set {a + kP : k=0..q-1} within [0,qP)
    P=max(A)+1 if False else None
    return None

def analyze(P, q=30):
    # allowed residues mod P
    unit=np.ones(P,bool); unit[0]=False
    # units mod P: gcd=1
    for p in prime_factors(P): unit[p::p]=False
    A0=np.nonzero(unit)[0]
    res=[]
    for c in range(0,P,2):
        allowed=unit & np.roll(unit, c)  # a allowed iff a unit and (c-a) unit -> shift
        idx=np.nonzero(allowed)[0]
        if len(idx)==0: continue
        # build q periods, symmetric set with N = qP + c? take N = qP + c, S residues idx in [1,N)
        # Instead simpler: periodic set over q full periods, symmetric about center requires N multiple? use N=qP and c=0 only for symmetry.
        # Compute on [0,qP): using idx + kP, k=0..q-1 (cyclic boundary ignored)
        S=(idx[None,:]+P*np.arange(q)[:,None]).ravel()
        S=S[(S>=3)]
        # step
        n=len(S)
        g=np.diff(S)
        m=int(np.sum((g[1:-1]>g[:-2])&(g[1:-1]>g[2:])))
        res.append((m/n if n else 0.0,c,len(idx),n,m))
    res.sort()
    return res

def prime_factors(P):
    out=[]; d=2; x=P
    while d*d<=x:
        if x%d==0:
            out.append(d)
            while x%d==0: x//=d
        d+=1
    if x>1: out.append(x)
    return out

for P in [30,210,2310]:
    r=analyze(P)
    ratios=np.array([x[0] for x in r])
    print('P',P,'num classes even',len(r),'min',ratios.min(),'max',ratios.max(),'mean',ratios.mean())
    print('  worst low', r[:3])
    print('  worst high', r[-3:])
