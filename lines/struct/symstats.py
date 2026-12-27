import sys, time
import numpy as np

def sieve(n):
    a = np.ones(n+1, dtype=bool); a[:2]=False
    for i in range(2,int(n**0.5)+1):
        if a[i]: a[i*i::i]=False
    return a

def step_arr(S):
    n=len(S)
    if n<4: return np.array([],dtype=np.int64)
    g=S[1:]-S[:-1]
    idx=np.nonzero((g[1:-1]>g[:-2]) & (g[1:-1]>g[2:]))[0]+1
    return S[idx]

def gset(N, isp):
    rr=isp[3:N-2:2]; ll=isp[N-3:2:-2]
    return (3+2*np.nonzero(rr&ll)[0]).astype(np.int64)

def is_sym(S,N):
    return len(S)>0 and np.array_equal(S, N-S[::-1])

X=int(sys.argv[1]) if len(sys.argv)>1 else 50000
isp=sieve(X)
# statistics
parity_viol=0; parity_checked=0; sym_after=0; nonempty_after=0
ratios=[[] for _ in range(8)]
minsize_fail={}
tstats={}
bad=[]
for N in range(32,X+1,2):
    S=gset(N,isp)
    for t in range(0,8):
        kbits=1+N.bit_length()-1
        # compute step regardless, to collect stats
        Sc=step_arr(S)
        if t>=1:
            nonempty_after+=1
            if is_sym(S,N): sym_after+=1
        if len(S)==0: break
        if t==0:
            # initial symmetric; parity rule when N/2 prime
            if N%2==0 and isp[N//2]:
                parity_checked+=1
                if len(Sc)%2!=0: parity_viol+=1
        r=len(Sc)/len(S)
        if len(ratios[t])<0: pass
        ratios[t].append(r)
        if t < kbits//5:
            if len(Sc)==0 or len(S)>5*len(Sc) or 5*len(Sc)>2*len(S):
                bad.append((N,t,len(S),len(Sc)))
        S=Sc
        if len(S)==0: break

print('X',X,'parity_checked',parity_checked,'parity_viol',parity_viol)
print('after-step sets',nonempty_after,'symmetric after step',sym_after)
for t in range(6):
    if ratios[t]:
        a=np.array(ratios[t]); print('t',t,'cnt',len(a),'min',a.min(),'max',a.max(),'mean',a.mean())
print('bad total',len(bad),'max N', max([b[0] for b in bad],default=None))
print('last 20 bad',bad[-20:])
# sizes of failing inputs
print('fail input sizes range', min([b[2] for b in bad],default=None), max([b[2] for b in bad],default=None))
