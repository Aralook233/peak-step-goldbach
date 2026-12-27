# -*- coding: utf-8 -*-
"""
rephase2.py -- resolve the phase gap: correct model vs conjugate model, and the
phase-freedom counterexample.  Full-grid sup analysis at the 2^20 anchor.
"""
import numpy as np, math, time

def sieve_upto(lim):
    if lim < 2: return np.array([], dtype=np.int64)
    s=np.ones(lim+1,dtype=bool); s[:2]=False
    for i in range(2,int(lim**0.5)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]

def goldbach_full(N, primes):
    isp=np.zeros(N+1,dtype=bool); isp[primes[primes<=N]]=True
    p=primes[(primes>=3)&(primes<=N-3)]; return p[isp[N-p]]

def stats(g):
    n=len(g)+1; A=np.zeros(len(g)-1,dtype=np.int64)
    for i in range(1,len(g)):
        d=g[i]-g[i-1]; A[i-1]=1 if d>0 else (-1 if d<0 else 0)
    m=0;mv=0
    for i in range(len(A)-1):
        if A[i]==1 and A[i+1]==-1: m+=1
        if A[i]==-1 and A[i+1]==1: mv+=1
    C=m+mv; B=A[0]-A[-1]; D0=0;T1=0;T0=0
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
d=np.diff(g.astype(np.int64))
W=3-st['B']+2*st['T1']+st['T0']
D=int(np.max(np.abs(d))); q=2*D+1
Nw=n-3; zeta=np.exp(2j*np.pi/q)

ghist=np.zeros(q); np.add.at(ghist,(g%q).astype(np.int64),1.0)
Ghat=np.conj(np.fft.fft(ghist))/n
di=(d[:Nw]%q).astype(np.int64); dj=(d[1:Nw+1]%q).astype(np.int64)
H=np.zeros((q,q)); np.add.at(H,(di,dj),1.0)
L3=np.conj(np.fft.fft2(H))
A=np.arange(q)
mu=Ghat[(-A)%q][:,None]*Ghat[(A[:,None]-A[None,:])%q]*Ghat[None,:]

print('='*80)
print('FULL-GRID SUP ANALYSIS  (n=%d, q=%d, N_w=n-3=%d)'%(n,q,Nw))
print('='*80)
R_correct = L3 - Nw*mu                        # L3 - (n-3) mu   (CORRECT i.i.d. model)
R_conj    = L3 - Nw*np.conj(mu)               # L3 - (n-3) conj mu  (report convention M=n conj mu)
R_mag     = np.abs(L3) - Nw*np.abs(mu)        # modulus-only defect (what LSR-2 controls)

def supinfo(R, name):
    idx=np.unravel_index(np.argmax(np.abs(R)), R.shape)
    print('  sup|%s|/n = %.6f   at (a,b)=(%d,%d)'%(name, np.abs(R).max()/n, idx[0], idx[1]))
    # also report in signed-convention (a,b) -> (a, b) with a,b in [-q/2,q/2]
    a,b=idx
    sa = a if a<=q//2 else a-q
    sb = b if b<=q//2 else b-q
    print('         signed (a,b) = (%d,%d)'%(sa,sb))

supinfo(R_correct, 'L3-(n-3)mu    [CORRECT complex model]')
supinfo(R_conj,    'L3-(n-3)conj mu [conjugate model M=n conj mu]')
supinfo(R_mag,     '|L3|-(n-3)|mu| [magnitude-only]')

print()
print('Comparison of the three discrepancy norms (full grid, /n):')
print('  correct complex  sup|L3-(n-3)mu|     = %.6f'%(np.abs(R_correct).max()/n))
print('  conjugate model  sup|L3-(n-3)conj mu|= %.6f'%(np.abs(R_conj).max()/n))
print('  magnitude-only   sup||L3|-(n-3)|mu|| = %.6f'%(np.abs(R_mag).max()/n))
print('  => using the CONJUGATE model inflates the error by %.1fx relative to the'
      % (np.abs(R_conj).max()/np.abs(R_correct).max()))
print('     correct model.  The "0.198@(2,-2)" anchor is the conjugate-model error.')

# fraction of frequencies where each is small
for R, name in [(R_correct,'correct'),(R_conj,'conjugate'),(R_mag,'magnitude')]:
    rel=np.abs(R)/n
    for t in [0.01,0.02,0.05,0.1]:
        pass
    print('  %-9s: frac |R|/n<0.01 = %.4f ; <0.05 = %.4f ; <0.1 = %.4f'
          %(name, (rel<0.01).mean(), (rel<0.05).mean(), (rel<0.1).mean()))

# phase alignment: distribution of circular arg(L3)-arg(mu), unweighted and cot-weighted
dph=np.angle(np.exp(1j*(np.angle(L3)-np.angle(mu))))
print()
print('Phase alignment arg(L3)-arg(mu) over full grid (rad):')
print('  unweighted: mean|d| = %.4f ; P(|d|<0.1) = %.4f ; P(|d|<0.05)=%.4f'
      %(np.abs(dph).mean(), (np.abs(dph)<0.1).mean(), (np.abs(dph)<0.05).mean()))
cot=np.zeros(q); cot[1:]=1.0/np.tan(np.pi*np.arange(1,q)/q)
wgt=np.abs(cot[:,None]*cot[None,:])
print('  cot-weighted: mean|d| = %.4f'%(np.sum(wgt*np.abs(dph))/wgt.sum()))

print()
print('='*80)
print('TRANSPORT / MODEL OBJECTS')
cotReL3=np.einsum('a,b,ab->',cot,cot,np.real(L3))
fourSDD=-cotReL3/q**2
cotmu=np.einsum('a,b,ab->',cot,cot,np.real(mu))
fourSDD_model=-Nw*cotmu/q**2
print('  4*SDD actual  = %.6f = %.5f n'%(fourSDD,fourSDD/n))
print('  4*SDD model   = %.6f = %.5f n'%(fourSDD_model,fourSDD_model/n))
print('  discrepancy    = %.6f = %.5f n'%(fourSDD-fourSDD_model,(fourSDD-fourSDD_model)/n))

# phase-freedom counterexample range
modL3=np.abs(L3)
M=np.sum(np.abs(cot[:,None]*cot[None,:])*modL3)
print('  phase-freedom range for 4*SDD: [%.5f n, %.5f n] (trivial 4L_q^2 = %.5f n)'
      %(-M/q**2/n, M/q**2/n, 4*(sum(abs(1/math.tan(math.pi*a/q)) for a in range(1,q))/(2*q))**2*(n-3)/n))

print()
print('done %.1fs'%(time.time()-t0))
