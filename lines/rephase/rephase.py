# -*- coding: utf-8 -*-
"""
rephase.py -- close or refute the phase gap in LSR-2 ==> H(eps), at the 2^20 anchor.

Question answered:
  (1) exactly which quantity the S-walls consume (cot-weighted Re L3 + X?);
  (2) does the magnitude bound |L3|=(n-3)|mu|+O(eps n) + reflection symmetries
      pin the cot-weighted REAL part to its model?
  (3) deliver LSR-2 ==> H_Re(eps), or the sharpest phase-freedom counterexample
      and the minimal extra input.

Convention (lsr/level3/positive): G(N) full antipodal set, n=|G|, gaps g=diff(G)
(len n-1), d=diff(g) (len n-2, d_j=g_{j+1}-g_j), D=max|d|, q=2D+1, zeta=e^{2 pi i/q},
window w_j=zeta^{a d_j + b d_{j+1}}, j=0..N_w-1, N_w=n-3, L3(a,b)=sum_j w_j,
Ghat(t)=(1/n) sum_j zeta^{t g_j}, mu(a,b)=Ghat[-a]Ghat[a-b]Ghat[b].
S = 4*SDD + X, SDD=sum_j D_q(d_j)D_q(d_{j+1}), 4*SDD=-(1/q^2)sum_{a,b} cot cot Re L3.
"""
import numpy as np, math, time

def sieve_upto(lim):
    if lim < 2: return np.array([], dtype=np.int64)
    s = np.ones(lim+1, dtype=bool); s[:2]=False
    for i in range(2,int(lim**0.5)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]

def goldbach_full(N, primes):
    isp = np.zeros(N+1, dtype=bool); isp[primes[primes<=N]]=True
    p = primes[(primes>=3)&(primes<=N-3)]
    return p[isp[N-p]]

def stats(g):
    n=len(g)+1
    A=np.zeros(len(g)-1,dtype=np.int64)
    for i in range(1,len(g)):
        d=g[i]-g[i-1]; A[i-1]=1 if d>0 else (-1 if d<0 else 0)
    m=0;mv=0
    for i in range(len(A)-1):
        if A[i]==1 and A[i+1]==-1: m+=1
        if A[i]==-1 and A[i+1]==1: mv+=1
    C=m+mv; B=A[0]-A[-1]
    D0=0;T1=0;T0=0
    for i in range(len(A)-1):
        a,b=A[i],A[i+1]
        if a==0 or b==0: D0+=1
        if (a==1 and b==0) or (a==0 and b==-1): T1+=1
        if a==0 and b==0: T0+=1
    S=int((A[:-1]*A[1:]).sum()); ties=int((A==0).sum())
    return dict(n=n,m=m,mv=mv,C=C,B=B,D0=D0,T1=T1,T0=T0,S=S,ties=ties,A=A)

t0=time.time()
N=2**20
primes=sieve_upto(N); x=goldbach_full(N,primes)
g=(x[1:]-x[:-1]).astype(np.int64); st=stats(g); n=st['n']
d=np.diff(g.astype(np.int64))          # d[j]=g[j+1]-g[j], len n-2, idx 0..n-3
W=3-st['B']+2*st['T1']+st['T0']
D=int(np.max(np.abs(d))); q=2*D+1
S=int((st['A'][:-1]*st['A'][1:]).sum())
Nw=n-3
zeta=np.exp(2j*np.pi/q)
print('='*80)
print('ANCHOR  N=2^20  n=%d  S=%d  D=%d  q=%d  W=%d  (S/n=%.5f)'%(n,S,D,q,W,S/n))
print('U-wall: S >= -3n/5 - W = %.5f n ;  model S = -(n-3)/3 = %.5f n'
      %((3*n/5+W)/n,(n-3)/(3*n)))

# ---- Ghat via 1D FFT of the gap histogram
ghist=np.zeros(q); np.add.at(ghist,(g%q).astype(np.int64),1.0)
Ghat=np.conj(np.fft.fft(ghist))/n       # Ghat[t] for t in 0..q-1
print('Ghat(0)=%.12f+%.2e i'%(Ghat[0].real,Ghat[0].imag))

# ---- L3 via 2D FFT of histogram of (d_j, d_{j+1})
di=(d[:Nw]%q).astype(np.int64); dj=(d[1:Nw+1]%q).astype(np.int64)
H=np.zeros((q,q),dtype=np.float64); np.add.at(H,(di,dj),1.0)
L3=np.conj(np.fft.fft2(H))              # L3[a,b]=sum_j zeta^{a d_j + b d_{j+1}}

def L3_scalar(a,b):
    a%=q; b%=q
    return (zeta**((a*d[:Nw]+b*d[1:Nw+1])%q)).sum()

print('\nSpot-check L3 (FFT vs scalar):')
for (a,b) in [(1,0),(0,1),(1,1),(1,-1),(2,1),(2,-2),(3,1),(100,57)]:
    lf=L3[a%q,b%q]; ls=L3_scalar(a,b)
    print('  L3(%4d,%4d): FFT=(%+.4f%+.4fi) scalar=(%+.4f%+.4fi) err=%.1e'
          %(a,b,lf.real,lf.imag,ls.real,ls.imag,abs(lf-ls)))

# ---- mu(a,b)=Ghat[-a]Ghat[a-b]Ghat[b]  (full grid)
A=np.arange(q)
Gneg=Ghat[(-A)%q]
mu=Gneg[:,None]*Ghat[(A[:,None]-A[None,:])%q]*Ghat[None,:]

# ---- exact symmetries (vectorized fancy indexing)
Bidx=(-A)[None,:].repeat(q,axis=0)   # Bidx[a,b]=(-b)%q
Cidx=(-A)[:,None].repeat(q,axis=1)   # Cidx[a,b]=(-a)%q
L3_negb_nega=L3[Bidx,Cidx]           # L3(-b,-a)
L3_nega_negb=L3[Cidx,Bidx]           # L3(-a,-b)
sym1=np.abs(L3-L3_negb_nega).max()   # L3(a,b)=L3(-b,-a)
sym2=np.abs(np.conj(L3)-L3_nega_negb).max()  # conj L3(a,b)=L3(-a,-b)
sym3=np.abs(np.conj(L3)-L3.T).max()  # conj L3(a,b)=L3(b,a)
mu_negb_nega=mu[Bidx,Cidx]
mu_sym1=np.abs(mu-mu_negb_nega).max()
mu_sym3=np.abs(np.conj(mu)-mu.T).max()
print('\n'+'='*80)
print('EXACT SYMMETRIES (all max-errors over the full q x q grid):')
print('  (S1) L3(a,b)=L3(-b,-a)          : %.3e'%sym1)
print('  (S2) conj L3(a,b)=L3(-a,-b)     : %.3e'%sym2)
print('  (S3) conj L3(a,b)=L3(b,a)       : %.3e'%sym3)
print('       mu(a,b)=mu(-b,-a)          : %.3e'%mu_sym1)
print('       conj mu(a,b)=mu(b,a)       : %.3e'%mu_sym3)

# ---- cot and the exact transport identity
cot=np.zeros(q); cot[1:]=1.0/np.tan(np.pi*np.arange(1,q)/q)
Dq_dj=np.sign(d[:Nw]).astype(float)/2-d[:Nw].astype(float)/q
Dq_djp=np.sign(d[1:Nw+1]).astype(float)/2-d[1:Nw+1].astype(float)/q
SDD_dir=float((Dq_dj*Dq_djp).sum())
cotReL3=np.einsum('a,b,ab->',cot,cot,np.real(L3))
fourSDD_cot=-cotReL3/q**2
X=(2.0/q)*float((d[:Nw]*np.sign(d[1:Nw+1])+d[1:Nw+1]*np.sign(d[:Nw])).sum())-(4.0/q**2)*float((d[:Nw]*d[1:Nw+1]).sum())
print('\n'+'='*80)
print('TRANSPORT IDENTITY  (4*SDD = -(1/q^2) sum cot cot Re L3 ;  S = 4*SDD + X)')
print('  4*SDD (direct D_q)              = %.6f = %.5f n'%(4*SDD_dir,4*SDD_dir/n))
print('  -(1/q^2) sum cot cot Re L3      = %.6f   diff=%.2e'%(fourSDD_cot,4*SDD_dir-fourSDD_cot))
print('  X (mixed sign-magnitude moment)  = %.6f = %.5f n'%(X,X/n))
print('  S = 4*SDD + X = %.6f (actual S=%d, diff %.2e)'%(4*SDD_dir+X,S,4*SDD_dir+X-S))

# ---- model value of 4*SDD and the discrepancy (the object H_Re must control)
cotmu=np.einsum('a,b,ab->',cot,cot,np.real(mu))
fourSDD_model=-(Nw)*cotmu/q**2
disc=fourSDD_cot-fourSDD_model   # = -(1/q^2) sum cot cot (Re L3 - (n-3) Re mu)
print('\n'+'='*80)
print('MODEL COMPARISON (the cot-weighted REAL part vs its i.i.d. model)')
print('  sum_{a,b} cot cot Re mu          = %.6g'%cotmu)
print('  4*SDD_model = -(n-3)/q^2 * that  = %.6f = %.5f n'%(fourSDD_model,fourSDD_model/n))
print('  (Eulerian centering -(n-3)/3     = %.6f = %.5f n)'%(-(n-3)/3,-(n-3)/(3*n)))
print('  actual 4*SDD                     = %.6f = %.5f n'%(4*SDD_dir,4*SDD_dir/n))
print('  DISCREPANCY (4*SDD - model)      = %.6f = %.5f n'%(disc,disc/n))

# ---- phase/magnitude split of the discrepancy
modL3=np.abs(L3); modmu=np.abs(mu); th=np.angle(L3); ps=np.angle(mu)
phase_term=np.einsum('a,b,ab,ab->',cot,cot,(Nw*modmu),(np.cos(th)-np.cos(ps)))
mag_term  =np.einsum('a,b,ab,ab->',cot,cot,(modL3-Nw*modmu),np.cos(th))
phase_4SDD=-phase_term/q**2
mag_4SDD  =-mag_term/q**2
print('\nPHASE/MAGNITUDE SPLIT of -(1/q^2)sum cot cot (Re L3 - (n-3)Re mu):')
print('  phase term (cos theta - cos psi) = %.6f = %.5f n'%(phase_4SDD,phase_4SDD/n))
print('  magnitude term (|L3|-(n-3)|mu|)  = %.6f = %.5f n'%(mag_4SDD,mag_4SDD/n))
print('  sum == disc: %.6f (diff %.2e)'%(phase_4SDD+mag_4SDD,phase_4SDD+mag_4SDD-disc))

# ---- phase gap at cot-weighted frequencies
wgt=cot[:,None]*cot[None,:]
dphase=np.angle(np.exp(1j*(th-ps)))
wsum=np.abs(wgt).sum()
avg_dphase=np.sum(np.abs(wgt)*np.abs(dphase))/wsum
avg_cosgap=np.sum(wgt*(np.cos(th)-np.cos(ps)))/wsum
print('\nCOT-WEIGHTED PHASE GAP  (theta=arg L3, psi=arg mu):')
print('  weighted mean |theta-psi| (circular) = %.4f rad'%avg_dphase)
print('  weighted mean (cos theta - cos psi)  = %.4f'%avg_cosgap)
print('  (pinned phase would give ~0; a large value => phase gap is real)')

# ---- per-frequency detail: magnitude-true vs failing frequencies
print('\nPer-frequency: |L3| vs (n-3)|mu| and  arg L3 vs arg mu:')
for (a,b) in [(1,0),(1,1),(2,2),(1,-1),(2,1),(3,1),(2,-2)]:
    aa=a%q; bb=b%q
    mdiff=(modL3[aa,bb]-Nw*modmu[aa,bb])/n
    aphase=np.angle(np.exp(1j*(th[aa,bb]-ps[aa,bb])))
    print('  (%3d,%3d): |L3|-(n-3)|mu| = %+7.4f n ;  arg(L3)-arg(mu) = %+7.4f rad ; |mu|=%.3f'
          %(a,b,mdiff,aphase,modmu[aa,bb]))

# ---- sharp phase-freedom range
M=np.sum(np.abs(wgt)*modL3)
M4SDD=M/q**2
Lq=sum(abs(1.0/math.tan(math.pi*a/q)) for a in range(1,q))/(2*q)
trivbound=4*Lq**2*(n-3)
print('\n'+'='*80)
print('PHASE-FREEDOM RANGE (sharp counterexample)')
print('  M = sum|cot cot| |L3| = %.6g ;  M/q^2 = %.5f n'%(M,M4SDD/n))
print('  => phase rotations keep sum cot cot Re L3 anywhere in [-M/q^2,+M/q^2]')
print('     i.e. 4*SDD in [%.5f n, %.5f n]'%(-M4SDD/n,M4SDD/n))
print('  trivial bound 4 L_q^2 (n-3)     = %.5f n  (L_q=%.4f)'%(trivbound/n,Lq))

# ---- explicit counterexample #1: global sign flip (phi = pi)
fourSDD_flip=+fourSDD_cot            # Re(-L3) = -Re(L3) => 4*SDD flips sign
S_flip=fourSDD_flip+X
print('\nCOUNTEREXAMPLE #1 (global sign flip w_j -> -w_j, phi=pi):')
print('  preserves |L3|, every A_h (hence LSR-2 verbatim), and both symmetries.')
print('  4*SDD: %+.5f n -> %+.5f n ;  S: %+.5f n -> %+.5f n'%(4*SDD_dir/n,fourSDD_flip/n,S/n,S_flip/n))
print('  both satisfy LSR-2; differ by %.4f n >> eps n.'%abs(S-S_flip)/n*1)

# ---- explicit counterexample #2: align phase with cot sign (sharpest)
sgn=np.sign(wgt)
fourSDD_min=-np.einsum('a,b,ab->',cot,cot,(modL3*sgn))/q**2   # Re L3 = |L3| sgn(cot cot) -> most negative
fourSDD_max=-np.einsum('a,b,ab->',cot,cot,(-modL3*sgn))/q**2  # Re L3 = -|L3| sgn(cot cot) -> most positive
print('\nCOUNTEREXAMPLE #2 (phase aligned with cot sign, sharpest):')
print('  Re L3 ->  |L3| sign(cot_a cot_b) => 4*SDD = %+.5f n  (most negative)'%(fourSDD_min/n))
print('  Re L3 -> -|L3| sign(cot_a cot_b) => 4*SDD = %+.5f n  (most positive)'%(fourSDD_max/n))
print('  U-wall needs 4*SDD + X >= -3n/5 - W = %.5f n'%((3*n/5+W)/n))
print('  most-negative S = 4*SDD + X = %.5f n  =>  violates U-wall by factor %.1f'%
      ((fourSDD_min+X)/n,(3*n/5+W)/(-fourSDD_min-X)))

# ---- minimal-extra-input quantification: cot tail beyond frequency K
print('\n'+'='*80)
print('MINIMAL EXTRA INPUT (cot-tail analysis): cot_kernel u_a=cot(pi a/q) ~ q/(pi a)')
print('  L_q = (1/2q)sum|cot| = %.4f  (~ (1/pi)log q = %.4f)'%(Lq,math.log(q)/math.pi))
print('  cot L1-mass fraction beyond |a|>K:')
for K in [5,10,20,50,100,200,400,q//2]:
    tail=sum(abs(1.0/math.tan(math.pi*a/q)) for a in range(1,q) if a>K and a<q-K)
    print('     K=%-5d: tail fraction = %.4f'%(K,tail/(2*q*Lq)))
print('  => tail ~ log(q/K)/log q, so a FINITE low-frequency set does NOT suffice:')
print('     to make tail < eps=0.015 need K > q*exp(-eps*pi/(8 L_q)) = q*%.5f = %.0f'
      %(math.exp(-0.015*math.pi/(8*Lq)), q*math.exp(-0.015*math.pi/(8*Lq))))
print('     i.e. the phase must be pinned at essentially ALL cot-weighted frequencies.')

print('\n done in %.1fs'%(time.time()-t0))
