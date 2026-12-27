import numpy as np, sys, time

def sieve(n):
    a=np.ones(n+1,dtype=bool); a[:2]=False
    for i in range(2,int(n**0.5)+1):
        if a[i]: a[i*i::i]=False
    return a

def Gset(N,isp):
    rr=isp[3:N-2:2]; ll=isp[N-3:2:-2]
    return (3+2*np.nonzero(rr & ll)[0]).astype(np.int64)

def step_core(S):
    """return nextS and info dict about the gaps of S"""
    S=np.asarray(S,dtype=np.int64); n=len(S)
    if n<4:
        return S[:0], dict(n=n,L=max(0,n-1),m=0,W=0,T_adj=0,Tcand=0,Enoise=0.0)
    g=S[1:]-S[:-1]; L=len(g)
    left=g[:-2]; b=g[1:-1]; right=g[2:]
    strict=(b>left)&(b>right)
    weak=(b>=left)&(b>=right)
    tied=weak & ~strict
    # expected perturbed peak count: strict 1, nonstrict weak gets 1/k where k=# triple entries tied for max
    k=1+(left==b).astype(np.int64)+(right==b).astype(np.int64)
    E=float(strict.sum())+float(np.where(tied,1.0/k,0.0).sum())
    m=int(strict.sum())
    W=int(weak.sum())
    T_adj=int(np.sum(g[1:]==g[:-1]))
    # adjacency ties where at least one gap is a candidate index 1..L-2
    cand=np.zeros(L,bool)
    if L>=3: cand[1:L-1]=True
    eqadj=(g[1:]==g[:-1])
    Tcand=int(np.sum(eqadj & (cand[:-1]|cand[1:])))
    idx=np.nonzero(strict)[0]+1
    nxt=S[idx]
    return nxt, dict(n=n,L=L,m=m,W=W,T_adj=T_adj,Tcand=Tcand,Enoise=E)

def simulate_noise_count(S, rng=None):
    g=(S[1:]-S[:-1]).astype(np.float64)
    if rng is None: rng=np.random.default_rng(0)
    gn=g+rng.uniform(-0.25,0.25,size=len(g))
    return int(np.sum((gn[1:-1]>gn[:-2])&(gn[1:-1]>gn[2:])))

if __name__=='__main__':
    X=int(sys.argv[1]) if len(sys.argv)>1 else 50000
    isp=sieve(X)
    t0=time.time()
    # aggregate by t over N<=X, only rounds t<T
    agg={}
    badN=[]
    # store t0 failing vs not stats
    failset=set()
    rows_t0=[]
    for N in range(32,X+1,2):
        S=Gset(N,isp)
        k=1+N.bit_length()-1; T=k//5
        t=0
        while t<T:
            nxt,info=step_core(S)
            n=info['n']; m=info['m']
            fail = (n==0 or m==0 or n>5*m or 5*m>2*n)
            if fail: failset.add(N)
            if t==0: rows_t0.append((N,n,m,info['T_adj'],info['Tcand'],info['W'],info['Enoise'],fail))
            a=agg.setdefault(t,dict(cnt=0,Tsum=0.,Lsum=0,Tcsum=0.,Wm=0.,Eex=0.,fail=0))
            a['cnt']+=1; a['Tsum']+=info['T_adj']; a['Lsum']+=max(info['L'],1); a['Tcsum']+=info['Tcand']
            a['Wm']+=info['W']-m; a['Eex']+=info['Enoise']-m
            if fail: a['fail']+=1
            if n==0: break
            S=nxt; t+=1
    print('X',X,'time',time.time()-t0,'num failing N',len(failset))
    print('By round t (all valid rounds): cnt, mean T_adj/L, mean Tcand/L, mean (W-m), mean(Enoise-m), fails')
    for t in sorted(agg):
        a=agg[t]
        print(t,a['cnt'],round(a['Tsum']/a['Lsum'],6),round(a['Tcsum']/a['Lsum'],6),round(a['Wm']/a['cnt'],3),round(a['Eex']/a['cnt'],3),a['fail'])
    # t0 failing vs passing comparison
    import statistics
    for flag in [True,False]:
        sub=[r for r in rows_t0 if r[7]==flag]
        if not sub: continue
        nn=np.array([r[1] for r in sub]); tt=np.array([r[3] for r in sub]); mm=np.array([r[2] for r in sub]); ww=np.array([r[5] for r in sub]); ee=np.array([r[6] for r in sub])
        print('t0 fail' if flag else 't0 pass', 'count',len(sub),'mean n',nn.mean(),'mean Tadj',tt.mean(),'mean Tadj/L',(tt/(nn-1)).mean(),'mean W-m',(ww-mm).mean(),'mean Enoise-m',(ee-mm).mean())
    # print selected failing N t0 details
    print('selected fail N t0 (N,n,m,Tadj,W,E-m):')
    for N in [44,50,488,2398,4834,5188,8656,16436,30446,31624]:
        r=[x for x in rows_t0 if x[0]==N]
        if r: print(r[0][:1],r[0][1:])
    # explicit all rounds for selected N with tie stats
    print('selected detailed:')
    for N in [44,488,2398,4834,5188,8656,16436,30446,31624,50000]:
        S=Gset(N,isp); k=1+N.bit_length()-1; T=k//5; t=0
        print(' N',N,'T',T)
        while t<T:
            nxt,info=step_core(S)
            # palindrome of gaps?
            g=S[1:]-S[:-1]
            pal=bool(len(g)>0 and np.array_equal(g,g[::-1]))
            sim=simulate_noise_count(S,np.random.default_rng(123+T)) if len(S)>=4 else 0
            print('   t',t,'n',info['n'],'m',info['m'],'W',info['W'],'Tadj',info['T_adj'],'E',round(info['Enoise'],2),'sim',sim,'ratio',round(info['m']/info['n'],5) if info['n'] else None,'pal',pal)
            S=nxt; t+=1
            if len(S)==0: break
