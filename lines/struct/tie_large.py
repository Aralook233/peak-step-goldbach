import numpy as np, time, sys, random
from tie_analysis import sieve, Gset, step_core

X=int(sys.argv[1]) if len(sys.argv)>1 else 134217728
isp=sieve(X); t0=time.time()
print('sieve',X,'time',time.time()-t0)

def dump(N):
    S=Gset(N,isp); k=1+N.bit_length()-1; T=k//5; t=0
    print('N',N,'k',k,'T',T,'|G|',len(S))
    while t<T and len(S)>0:
        nxt,info=step_core(S)
        n=info['n']; m=info['m']; L=info['L']
        print('  t',t,'n',n,'m',m,'ratio',round(m/n,5),'Tadj',info['T_adj'],'Tadj/L',round(info['T_adj']/max(L-1,1),6),
              'W-m',info['W']-m,'E',round(info['Enoise'],2),'E/n',round(info['Enoise']/n,5))
        S=nxt; t+=1

for N in [10**6,10**7,10**8,2**27]:
    dump(N)
# random sample near top: t0 only stats plus all rounds
rng=random.Random(42)
obs=[]
for _ in range(10):
    N=rng.randrange(2**25,X//2)*2
    S=Gset(N,isp); k=1+N.bit_length()-1; T=k//5
    nxt,info=step_core(S)
    obs.append((N,info['n'],info['m'],info['T_adj']/max(info['L']-1,1),info['Enoise']-info['m'],info['Enoise']/info['n']))
print('random top t0: N,n,m,Tadj/L,E-m,E/n')
for o in obs: print('  ',o)
print('means Tadj/L',np.mean([o[3] for o in obs]),'E-m',np.mean([o[4] for o in obs]))
