import numpy as np, time
rng=np.random.default_rng(777)
def run(X, maxr=8):
    out=[]
    for r in range(maxr):
        n=len(X)
        if n<500: break
        pk=np.where((X[1:-1]>X[:-2])&(X[1:-1]>X[2:]))[0]+1
        out.append(len(pk)/n)
        X=np.add.reduceat(X,pk[:-1])[:-1]
    return out
for name,gen in [('uniform',lambda n:rng.random(n)),('exponential',lambda n:rng.exponential(size=n)),('pareto2.5',lambda n:rng.pareto(2.5,n)+1),('lognormal',lambda n:rng.lognormal(size=n)),('beta.2',lambda n:rng.beta(0.2,0.2,n)),('dep_gauss_rho.3',None),('dep_gauss_rho-.3',None)]:
    vals=[]
    reps=30 if name not in ('dep_gauss_rho.3','dep_gauss_rho-.3') else 20
    n=100000
    t=time.time()
    for k in range(reps):
        if name=='dep_gauss_rho.3':
            e=rng.normal(size=n); X=np.exp(e); X[1:]=0.3*X[:-1]+np.sqrt(1-.09)*e[1:]  # need stationarity check not really AR log; replaced below
        elif name=='dep_gauss_rho-.3':
            X=rng.random(n)
        else: X=gen(n)
        vals.append(run(X,6))
    L=min(map(len,vals)); A=np.array([v[:L] for v in vals])
    print(name,'rounds',L,'mean',np.round(A.mean(0),5),'sd',np.round(A.std(0),5),'nmean_last', 'time',round(time.time()-t,1))
