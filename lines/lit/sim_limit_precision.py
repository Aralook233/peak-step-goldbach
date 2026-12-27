import numpy as np,time
rng=np.random.default_rng(31415926)
def ratios(X,maxr=10):
 out=[]
 for r in range(maxr):
  n=len(X)
  if n<1000: break
  pk=np.where((X[1:-1]>X[:-2])&(X[1:-1]>X[2:]))[0]+1
  out.append(len(pk)/n)
  X=np.add.reduceat(X,pk[:-1])[:-1]
 return out
laws=[('uniform',lambda n:rng.random(n)),
      ('exponential',lambda n:rng.exponential(size=n)),
      ('pareto2.5',lambda n:rng.pareto(2.5,n)+1),
      ('gamma0.5',lambda n:rng.gamma(0.5,size=n)),
      ('gamma2',lambda n:rng.gamma(2.0,size=n)),
      ('lognormal',lambda n:rng.lognormal(size=n)),
      ('beta0.2',lambda n:rng.beta(.2,.2,n))]
for name,gen in laws:
 reps=60; n=1_000_000; vals=[]; t=time.time()
 for k in range(reps): vals.append(ratios(gen(n),8))
 L=min(map(len,vals)); A=np.array([v[:L] for v in vals])
 means=A.mean(0); sems=A.std(0,ddof=1)/np.sqrt(reps)
 print(name,'reps',reps,'L',L,'sec',round(time.time()-t,1))
 print(' mean:',' '.join(f'{x:.5f}' for x in means))
 print(' sem :',' '.join(f'{x:.5f}' for x in sems))
