import numpy as np, time
P=30030
u=np.ones(P,bool)
for p in [2,3,5,7,11,13]: u[0::p]=False
q=3
ar=np.arange(q)[:,None]*P
mn=(9,None,None); mx=(-1,None,None)
t0=time.time()
cnt=0
for c in range(0,P,2):
    al=u & np.roll(u,c)
    idx=np.nonzero(al)[0]
    if len(idx)==0: continue
    S=(idx[None,:]+ar).ravel()
    g=np.diff(S)
    m=int(np.sum((g[1:-1]>g[:-2])&(g[1:-1]>g[2:])))
    r=m/len(S)
    if r<mn[0]: mn=(r,c,len(idx))
    if r>mx[0]: mx=(r,c,len(idx))
    cnt+=1
print('classes',cnt,'time',time.time()-t0)
print('min',mn,'max',mx)
