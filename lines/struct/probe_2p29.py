import numpy as np, time, random, sys

def sieve(n):
    a=np.ones(n+1,dtype=bool); a[:2]=False
    for i in range(2,int(n**0.5)+1):
        if a[i]: a[i*i::i]=False
    return a

def analyze(N,isp):
    rr=isp[3:N-2:2]; ll=isp[N-3:2:-2]
    mask=rr & ll
    S=3+2*np.nonzero(mask)[0].astype(np.int64)
    del mask, rr, ll
    n0=len(S); k=1+N.bit_length()-1; km=k//5
    cur=S; out=[]; ok=True
    for t in range(km):
        n=len(cur)
        if n<4: nxt=cur[:0]
        else:
            g=cur[1:]-cur[:-1]
            idx=np.nonzero((g[1:-1]>g[:-2])&(g[1:-1]>g[2:]))[0]+1
            nxt=cur[idx]
        m=len(nxt)
        if n==0 or m==0 or n>5*m or 5*m>2*n: ok=False
        out.append((t,n,m,round(m/n,5) if n else None))
        cur=nxt
    return n0,k,ok,out

if __name__=='__main__':
    X=int(sys.argv[1]) if len(sys.argv)>1 else 600000000
    t0=time.time(); isp=sieve(X); print('sieve',X,'time',round(time.time()-t0,1),flush=True)
    tests=[2**29]
    rng=random.Random(7)
    for _ in range(3): tests.append(rng.randrange(2**28,X//2)*2)
    for N in tests:
        n0,k,ok,out=analyze(N,isp)
        print('N',N,'k',k,'|G|',n0,'ok',ok,'rounds',out,flush=True)
        print(' elapsed',round(time.time()-t0,1),flush=True)
