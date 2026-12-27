import numpy as np,time
rng=np.random.default_rng(20261220)
def run(X,maxr=12,minn=200):
 out=[]
 for r in range(maxr):
  n=len(X)
  if n<minn: break
  pk=np.where((X[1:-1]>X[:-2])&(X[1:-1]>X[2:]))[0]+1
  out.append((n,len(pk),len(pk)/n))
  X=np.add.reduceat(X,pk[:-1])[:-1]
 return out
for name,gen in [('uniform',lambda n:rng.random(n)),('exponential',lambda n:rng.exponential(size=n)),('pareto2.5',lambda n:rng.pareto(2.5,n)+1)]:
 vals=[]; reps=12; n=2_000_000; t=time.time()
 for k in range(reps): vals.append(run(gen(n),12))
 L=min(map(len,vals)); A=np.array([[v[r][2] for r in range(L)] for v in vals])
 print(name,'reps',reps,'n',n,'L',L,'sec',round(time.time()-t,1))
 for r in range(L): print(r, f'{A[:,r].mean():.6f}', f'sd{A[:,r].std():.6f}', 'lastn',vals[0][r][0])
