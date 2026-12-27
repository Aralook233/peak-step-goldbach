import numpy as np, time, sys, math

def sieve(n):
    a=np.ones(n+1,dtype=bool); a[:2]=False
    for i in range(2,int(n**0.5)+1):
        if a[i]: a[i*i::i]=False
    return a

def Gset(N,isp):
    rr=isp[3:N-2:2]; ll=isp[N-3:2:-2]
    mask=rr & ll
    return (3+2*np.nonzero(mask)[0].astype(np.int64))

def step(S):
    n=len(S)
    if n<4: return S[:0]
    g=S[1:]-S[:-1]
    idx=np.nonzero((g[1:-1]>g[:-2])&(g[1:-1]>g[2:]))[0]+1
    return S[idx]

def analyze(N,isp,verbose=True):
    S=Gset(N,isp); k=1+N.bit_length()-1; km=k//5
    rows=[(0,len(S),None)]
    cur=S; t=0
    info=[]
    while t<km:
        nxt=step(cur); m=len(nxt); n=len(cur)
        info.append((t,n,m,m/n if n else None))
        cur=nxt; t+=1
    if verbose: print('N',N,'k',k,'|G|',len(S),'rounds',info)
    return len(S),info

if __name__=='__main__':
    X=int(sys.argv[1]) if len(sys.argv)>1 else 2**25
    t0=time.time(); isp=sieve(X); print('sieve',X,'time',time.time()-t0,flush=True)
    # powers of two
    for m in range(18, int(math.log2(X))+1):
        N=2**m
        analyze(N,isp)
        print(' elapsed',round(time.time()-t0,1),flush=True)
