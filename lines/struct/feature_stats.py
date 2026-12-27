import numpy as np, time, sys
from collections import defaultdict

def sieve(n):
    a=np.ones(n+1,dtype=bool); a[:2]=False
    for i in range(2,int(n**0.5)+1):
        if a[i]: a[i*i::i]=False
    return a

def Gset(N,isp):
    rr=isp[3:N-2:2]; ll=isp[N-3:2:-2]
    return (3+2*np.nonzero(rr & ll)[0]).astype(np.int64)

def step(S):
    n=len(S)
    if n<4: return S[:0]
    g=S[1:]-S[:-1]
    idx=np.nonzero((g[1:-1]>g[:-2])&(g[1:-1]>g[2:]))[0]+1
    return S[idx]

X=int(sys.argv[1]) if len(sys.argv)>1 else 100000
isp=sieve(X); t0=time.time()
rows=[]
for N in range(32,X+1,2):
    S=Gset(N,isp); k=1+N.bit_length()-1; km=k//5
    cur=S; ratios=[]; sizes=[len(S)]
    ok=True
    for t in range(km):
        nxt=step(cur); n=len(cur); m=len(nxt)
        if n==0 or m==0 or n>5*m or 5*m>2*n: ok=False
        ratios.append(m/n if n else 0)
        sizes.append(m); cur=nxt
    rows.append((N,len(S),ratios,ok,sizes))

print('scanned',X,'time',time.time()-t0)
# categories
def is2p(N): return (N//2<=X) and N%2==0 and isp[N//2]
cat=lambda N: ('2p' if is2p(N) else 'other')
# mean ratio per t by category, restricted where t allowed and n>=? 
for t in range(0,6):
    for c in ['2p','other']:
        vals=[r[2][t] for r in rows if len(r[2])>t and c==cat(r[0]) and r[1]>=200]
        if vals:
            a=np.array(vals); print('t',t,'cat',c,'count',len(a),'mean',a.mean(),'std',a.std(),'min',a.min(),'max',a.max())
# failures by category
print('failure N by category:')
bad=[r for r in rows if not r[3]]
for c in ['2p','other']:
    b=[r for r in bad if cat(r[0])==c]
    print(' ',c,'bad N',len(b),'first',b[:5],'last',b[-5:])
# Among N>31624, print closest to boundaries and compare 2p vs not for t=0,1,2
print('closest margins after 31624:')
for t in range(0,4):
    vals=[(abs(r[2][t]-.3),r[0],r[2][t],r[1],cat(r[0])) for r in rows if r[0]>31624 and len(r[2])>t]
    vals.sort(reverse=True)
    print(' t',t,'extreme',vals[:8])
# record low |G| among N<=X
byk=sorted(rows,key=lambda r:r[1])[:20]
print('smallest |G|:',[(r[0],r[1],cat(r[0])) for r in byk])
# for N>31624 correlation |G| vs ratio distance
for t in range(0,3):
    v=[(r[1],r[2][t]) for r in rows if r[0]>31624 and len(r[2])>t]
    a=np.array(v); print('corr |G|,ratio t',t,np.corrcoef(a[:,0],a[:,1])[0,1])
