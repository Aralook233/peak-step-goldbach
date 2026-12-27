# -*- coding: utf-8 -*-
"""final.py -- report-convention argmax + near/far, N=2^20."""
import numpy as np

def sieve(lim):
    s = np.ones(lim+1,bool); s[:2]=False
    for i in range(2,int(lim**0.5)+1):
        if s[i]: s[i*i::i]=False
    return s

N=2**20; isp=sieve(N)
idx=np.arange(3,N//2+1,2,dtype=np.int64); ok=isp[idx]&isp[N-idx]
G=np.concatenate([idx[ok], N-idx[ok][::-1]])
g=np.diff(G).astype(np.int64); d=np.diff(g); n=len(G)
D=int(np.abs(d).max()); q=2*D+1; Nw=n-3; zeta=np.exp(2j*np.pi/q)
ghat=np.zeros(q,complex); np.add.at(ghat,(g%q).astype(np.int64),1.0)
ghat=np.fft.fft(ghat)/n

# report-convention L3(a,b) = sum_j zeta^{+a d_j + b d_{j+1}}  (POSITIVE sign)
# argmax of |L3 - M|, M = n Ghat[a] Ghat[b-a] Ghat[-b]
di=(d[:Nw]%q).astype(np.int64); dj=(d[1:Nw+1]%q).astype(np.int64)
H=np.bincount(di*q+dj,minlength=q*q).astype(complex).reshape(q,q)
# fft2 uses negative sign: F[a,b] = sum zeta^{-(a di + b dj)}. So positive-sign L3(a,b)=conj(F[a,b]) = F[-a,-b].
F=np.fft.fft2(H)
kk=np.arange(q); idxm=(kk[None,:]-kk[:,None])%q; Gneg=ghat[(-kk)%q]
M=n*(ghat[:,None]*ghat[idxm]*Gneg[None,:])   # this M is report's M[k,l] in NEGATIVE convention
# convert to positive convention: report L3(a,b)=conj(F[a,b]); report M(a,b)= n Ghat[a]Ghat[b-a]Ghat[-b]
# code M[k,l] with k,l index = n Ghat[k]Ghat[l-k]Ghat[-l];  under (k,l)->(-a,-b): n Ghat[-a]Ghat[-b+a]Ghat[b] = n conj(Ghat[a]Ghat[b-a]Ghat[-b]) = conj(Mreport(a,b))
# so report-convention delta(a,b)=|conj(F[a,b]) - Mreport(a,b)| = |F[a,b] - conj(Mreport(a,b))| = |F[a,b] - M[-a,-b]|  (code M at (-a,-b))
# => argmax over (a,b) of |conj(F[a,b]) - Mreport(a,b)| equals argmax of |F[a,b] - M[-a,-b]|
# simpler: directly compute report-convention emax by brute force on a grid of low freqs + find sup
def L3pos(a,b):
    return (zeta**((a*d[:Nw]+b*d[1:Nw+1])%q)).sum()
def Mpos(a,b):
    return n*ghat[a%q]*ghat[(b-a)%q]*ghat[(-b)%q]

# scan a,b in [-8,8] and a few mid/high to find sup in report convention
best=None
for a in range(-8,9):
    for b in range(-8,9):
        if a==0 and b==0: continue
        e=abs(L3pos(a,b)-Mpos(a,b))/n
        if best is None or e>best[0]: best=(e,a,b)
print('report-convention argmax over [-8,8]^2: emax=%.4f at (a,b)=(%d,%d)' % (best[0],best[1],best[2]))

# near/far of report discrepancy R = L3 - (n-3)*mu  and  L3 - Mpos
for (a,b) in [(best[1],best[2]),(1,-1),(2,-2),(2,1),(3,1),(1,3),(1,0),(1,1),(2,2)]:
    a%=q; b%=q
    w=zeta**((a*d[:Nw]+b*d[1:Nw+1])%q)
    mu=ghat[(-a)%q]*ghat[(a-b)%q]*ghat[b]
    Mpos_=n*ghat[a]*ghat[(b-a)%q]*ghat[(-b)%q]
    Rn=w.sum()-(Nw)*mu; Rr=w.sum()-Mpos_
    wmu=w-mu; total=abs(wmu.sum())**2; near=np.sum(np.abs(wmu)**2); far=total-near
    Apos_=np.correlate(w,w,mode='full')[Nw-1:]
    Ah=np.concatenate([np.conj(Apos_[:0:-1]),Apos_]); hh=np.arange(-(Nw-1),Nw); Nh=Nw-np.abs(hh)
    Dfar=abs((Ah[Nw:]-Nh[Nw:]*abs(mu)**2).sum())  # |h|>=1
    print('(a,b)=(%3d,%3d) |Rn|/n=%.3f |Rr|/n=%.3f  near=%.0f far=%.0f far-share=%.3f  Dfar=%.0f |mu|=%.3f'
          % (a if a<=D else a-q, b if b<=D else b-q, abs(Rn)/n, abs(Rr)/n, near, far,
             far/(near+far) if abs(near+far)>1 else float('nan'), Dfar, abs(mu)))
