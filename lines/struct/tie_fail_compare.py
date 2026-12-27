import numpy as np, time
from tie_analysis import sieve, Gset, step_core

X=50000
isp=sieve(X); t0=time.time()
recs=[]
for N in range(32,X+1,2):
    S=Gset(N,isp); k=1+N.bit_length()-1; T=k//5; t=0
    while t<T:
        if len(S)==0:
            break
        n=len(S)
        nxt,info=step_core(S)
        n=info['n']; m=info['m']; E=info['Enoise']; W=info['W']; Ta=info['T_adj']; L=info['L']
        # actual fails
        low = n>5*m
        high = 5*m>2*n
        Elow = n>5*E
        Ehigh = 5*E>2*n
        recs.append((N,t,n,m,E,W,Ta,L,low,high,Elow,Ehigh))
        S=nxt; t+=1
print('time',time.time()-t0,'records',len(recs))
for t in range(3):
    r=[x for x in recs if x[1]==t]
    if not r: continue
    low=sum(x[8] for x in r); high=sum(x[9] for x in r)
    Elow=sum(x[10] for x in r); Ehigh=sum(x[11] for x in r)
    # actual fails repaired (E inside), actual pass but E fails
    rep=sum(1 for x in r if (x[8] or x[9]) and not (x[10] or x[11]))
    new=sum(1 for x in r if not(x[8] or x[9]) and (x[10] or x[11]))
    print('t',t,'cnt',len(r),'actual low',low,'actual high',high,'E low',Elow,'E high',Ehigh,'repaired',rep,'new_E_fail',new)
    print('   actual fails with Tadj=0:',sum(1 for x in r if (x[8] or x[9]) and x[6]==0),
          ' with W=m:',sum(1 for x in r if (x[8] or x[9]) and x[5]==x[3]),
          ' repaired by E:',sum(1 for x in r if (x[8] or x[9]) and not(x[10] or x[11])),
          ' new-E-fails low/high:',sum(1 for x in r if not(x[8] or x[9]) and x[10]),
          sum(1 for x in r if not(x[8] or x[9]) and x[11] and not x[10]))
    print('   actual-fail mean Tadj/L',np.mean([x[6]/max(x[7]-1,1) for x in r if x[8] or x[9]]) if (low+high) else None,
          ' pass mean',np.mean([x[6]/max(x[7]-1,1) for x in r if not(x[8] or x[9])]))
    # ratio ranges actual and E ratio
    a=np.array([x[3]/x[2] for x in r]); ee=np.array([x[4]/x[2] for x in r])
    print('   actual ratio range',a.min(),a.max(),' E ratio range',ee.min(),ee.max(),' mean E-m',np.mean([x[4]-x[3] for x in r]))
# Detail actual failure repair list for t=1,2 and t0
for t in range(3):
    rr=[x for x in recs if x[1]==t and (x[8] or x[9])]
    reps=[x for x in rr if not(x[10] or x[11])]
    print('t',t,'actual failures',len(rr),'repaired count',len(reps))
    if t>=1:
        print('  all actual failures (N,n,m,E,Tadj,low,high,Elow,Ehigh):')
        for x in rr: print('   ',x[0],x[2],x[3],round(x[4],2),x[6],x[8],x[9],x[10],x[11])
# among passes, worst E ratios near bounds
print('Passes with E closest to bounds:')
for t in range(3):
    rr=[x for x in recs if x[1]==t and not(x[8] or x[9])]
    rr.sort(key=lambda x:max((x[4]/x[2])-.2,.4-(x[4]/x[2])))
    print(' t',t,[(x[0],x[2],x[3],round(x[4],1),round(x[4]/x[2],4)) for x in rr[:5]])
