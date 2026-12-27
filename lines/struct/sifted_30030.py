import numpy as np, random, math

def units_mod(P):
    # primes dividing P
    fac=[]; x=P; d=2
    while d*d<=x:
        if x%d==0:
            fac.append(d)
            while x%d==0: x//=d
        d+=1
    if x>1: fac.append(x)
    u=np.ones(P,bool)
    for p in fac: u[0::p]=False
    return u

for P,y,q,nsamp in [(30030,13,3,400),(30030,13,4,400),(510510,17,2,120)]:
    u=units_mod(P)
    ph=u.sum()
    rng=random.Random(1)
    ratios=[]
    dens=[]
    for _ in range(nsamp):
        c=rng.randrange(0,P,2)
        # allowed a: u[a] and u[(c-a)%P]
        al=u & np.roll(u,c)
        idx=np.nonzero(al)[0]
        if len(idx)==0: continue
        S=(idx[None,:]+P*np.arange(q)[:,None]).ravel()
        # evaluate gaps/peaks, ignoring edge effects: use middle periods only maybe
        n=len(S); g=np.diff(S)
        m=int(np.sum((g[1:-1]>g[:-2])&(g[1:-1]>g[2:])))
        ratios.append(m/n); dens.append(len(idx)/P)
    ratios=np.array(ratios); dens=np.array(dens)
    print('P',P,'y',y,'q',q,'nsamp',len(ratios),'phi',ph,'avg density',ph/P, 'sample avg allowed density', dens.mean())
    print('  ratio min',ratios.min(),'max',ratios.max(),'mean',ratios.mean(),'std',ratios.std())
    print('  #<0.2',int((ratios<0.2).sum()),'#>0.4',int((ratios>0.4).sum()))
