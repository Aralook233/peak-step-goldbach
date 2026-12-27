# -*- coding: utf-8 -*-
"""argmax.py -- find sup-form argmax of H(eps) at 2^20 and its near/far split."""
import numpy as np, time

def sieve(lim):
    s = np.ones(lim+1, bool); s[:2]=False
    for i in range(2,int(lim**0.5)+1):
        if s[i]: s[i*i::i]=False
    return s

def g_full(N, isp):
    idx = np.arange(3, N//2+1, 2, dtype=np.int64)
    ok = isp[idx] & isp[N-idx]
    half = idx[ok]
    return np.concatenate([half, N-half[::-1]])

N = 2**20
isp = sieve(N); G = g_full(N, isp); g = np.diff(G).astype(np.int64)
d = np.diff(g); n = len(G); D = int(np.abs(d).max()); q = 2*D+1
Nw = n-3
ghat = np.zeros(q, complex); np.add.at(ghat, (g % q).astype(np.int64), 1.0)
ghat = np.fft.fft(ghat)/n
di = (d[:Nw]%q).astype(np.int64); dj = (d[1:Nw+1]%q).astype(np.int64)
H = np.bincount(di*q+dj, minlength=q*q).astype(complex).reshape(q,q)
L3 = np.fft.fft2(H)
kk = np.arange(q); idx = (kk[None,:]-kk[:,None])%q
Gneg = ghat[(-kk)%q]
M = n*(ghat[:,None]*ghat[idx]*Gneg[None,:])   # report model M[k,l]=n G[k]G[l-k]G[-l]
delta = np.abs(L3-M)
emax = delta.max()/n
ij = np.unravel_index(delta.argmax(), (q,q)); kstar, lstar = int(ij[0]), int(ij[1])
if kstar>D: kstar-=q
if lstar>D: lstar-=q
print('n=%d D=%d q=%d emax=%.4f argmax(k,l)=(%d,%d)' % (n,D,q,emax,kstar,lstar))

def nearfar(a,b):
    a%=q; b%=q
    zeta = np.exp(2j*np.pi/q)
    w = zeta**((a*d[:Nw]+b*d[1:Nw+1])%q)
    mu = ghat[(-a)%q]*ghat[(a-b)%q]*ghat[b]
    Mrep = n*ghat[a]*ghat[(b-a)%q]*ghat[(-b)%q]
    Rn = w.sum()-(Nw)*mu; Rr = w.sum()-Mrep
    wmu = w-mu
    total = abs(wmu.sum())**2
    near = np.sum(np.abs(wmu)**2)
    far = total-near
    # far defect convention-free
    Apos = np.correlate(w,w,mode='full')[Nw-1:]
    Ah = np.concatenate([np.conj(Apos[:0:-1]), Apos])
    hh = np.arange(-(Nw-1),Nw); Nh = Nw-np.abs(hh)
    Dfar = abs((Ah[Nw:] - Nh[Nw:]*abs(mu)**2).sum())   # |h|>=1
    return abs(Rn)/n, abs(Rr)/n, near, far, Dfar, abs(mu)

for (a,b) in [(kstar,lstar),(kstar,0),(0,lstar),(1,-1),(1,0)]:
    rn, rr, near, far, Dfar, am = nearfar(a,b)
    print('(a,b)=(%4d,%4d) |Rn|/n=%.3f |Rr|/n=%.3f  near=%.0f far=%.0f (far/|R|^2=%.3f) Dfar=%.0f |mu|=%.3f'
          % (a,b,rn,rr,near,far,far/(near+far) if near+far>1 else 0, Dfar, am))
