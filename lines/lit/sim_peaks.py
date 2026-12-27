import numpy as np
rng=np.random.default_rng(12345)
for dist in ['uniform','exponential','pareto','normalpos']:
    X = {'uniform':lambda n: rng.random(n),
         'exponential':lambda n: rng.exponential(1.0,n),
         'pareto':lambda n: rng.pareto(2.5,n)+1,
         'normalpos':lambda n: np.abs(rng.normal(0,1,n))}[dist](2_000_000)
    print('\n',dist,'start',len(X))
    for r in range(15):
        n=len(X)
        if n<20: break
        pk=np.where((X[1:-1]>X[:-2]) & (X[1:-1]>X[2:]))[0]+1
        # retained points s_i for i peak; new gaps between consecutive retained points s_a..s_b = sum X[a:b] (b excluded? s_b-s_a=sum X[a:b])
        # np.add.reduceat on X from pk[:-1] through pk[1:]-1
        newX=np.add.reduceat(X, pk[:-1])
        # reduceat from each start to before next start includes X[pk[j]:pk[j+1]]; last segment includes through end, but no gap after last retained -> discard last
        newX=newX[:-1]
        print(r, n, 'peaks',len(pk),'ratio',len(pk)/n,'newlen',len(newX),'mean_new',newX.mean() if len(newX) else None)
        X=newX
