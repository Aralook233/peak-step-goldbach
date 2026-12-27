import numpy as np, time, math, random, sys

def sieve(n):
    a=np.ones(n+1,dtype=bool); a[:2]=False
    for i in range(2,int(n**0.5)+1):
        if a[i]: a[i*i::i]=False
    return a

def analyze(N,isp):
    rr=isp[3:N-2:2]; ll=isp[N-3:2:-2]
    S=3+2*np.nonzero(rr & ll)[0].astype(np.int64)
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

def first_primes_from(isp, lo, count, seed=0, hi=None):
    rng=random.Random(seed); out=[]
    if hi is None: hi=len(isp)-1
    while len(out)<count:
        p=rng.randrange(lo,hi)
        if p%2==0: p+=1
        if p<hi and isp[p]: out.append(p)
    return sorted(set(out))

if __name__=='__main__':
    X=int(sys.argv[1]) if len(sys.argv)>1 else 2**27
    t0=time.time(); isp=sieve(X); print('sieve',X,'time',round(time.time()-t0,1),flush=True)
    # powers of two
    for m in range(20,int(math.log2(X))+1):
        N=2**m
        n0,k,ok,out=analyze(N,isp)
        print('pow2 N',N,'k',k,'|G|',n0,'ok',ok,'ratios',[o[3] for o in out],flush=True)
    # N=2p samples across scales
    for lo,hi,ns in [(10**5,2*10**5,5),(10**6,2*10**6,6),(10**7,2*10**7,6),(3*10**7,X//2,6)]:
        if hi<=lo: continue
        ps=first_primes_from(isp,lo,ns,seed=lo,hi=hi)
        print('2p range',lo,hi,'primes',ps[:10],flush=True)
        for p in ps:
            N=2*p
            n0,k,ok,out=analyze(N,isp)
            print('  2p p',p,'N',N,'|G|',n0,'ok',ok,'ratios',[o[3] for o in out],flush=True)
    # random even N near top
    rng=random.Random(123)
    for _ in range(8):
        N=rng.randrange(2**25,X//2)*2
        n0,k,ok,out=analyze(N,isp)
        print('random N',N,'k',k,'|G|',n0,'ok',ok,'ratios',[o[3] for o in out],flush=True)
    print('total time',round(time.time()-t0,1))
