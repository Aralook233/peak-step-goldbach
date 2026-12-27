# -*- coding: utf-8 -*-
"""rephase3.py -- diagonal sign-flip counterexample + X_model, exact constants."""
import numpy as np, math, time

def sieve_upto(lim):
    if lim<2: return np.array([],dtype=np.int64)
    s=np.ones(lim+1,dtype=bool); s[:2]=False
    for i in range(2,int(lim**0.5)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]
def goldbach_full(N,pr):
    isp=np.zeros(N+1,dtype=bool); isp[pr[pr<=N]]=True
    p=pr[(pr>=3)&(pr<=N-3)]; return p[isp[N-p]]
def stats(g):
    n=len(g)+1; A=np.zeros(len(g)-1,dtype=np.int64)
    for i in range(1,len(g)):
        dd=g[i]-g[i-1]; A[i-1]=1 if dd>0 else (-1 if dd<0 else 0)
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
pr=sieve_upto(N); x=goldbach_full(N,pr)
g=(x[1:]-x[:-1]).astype(np.int64); st=stats(g); n=st['n']
d=np.diff(g.astype(np.int64))
W=3-st['B']+2*st['T1']+st['T0']
D=int(np.max(np.abs(d))); q=2*D+1; Nw=n-3
ghist=np.zeros(q); np.add.at(ghist,(g%q).astype(np.int64),1.0)
Ghat=np.conj(np.fft.fft(ghist))/n
di=(d[:Nw]%q).astype(np.int64); dj=(d[1:Nw+1]%q).astype(np.int64)
H=np.zeros((q,q)); np.add.at(H,(di,dj),1.0)
L3=np.conj(np.fft.fft2(H))
A=np.arange(q)
mu=Ghat[(-A)%q][:,None]*Ghat[(A[:,None]-A[None,:])%q]*Ghat[None,:]
cot=np.zeros(q); cot[1:]=1.0/np.tan(np.pi*np.arange(1,q)/q)

# diagonal (a,a): L3 real, mu=|Ghat(a)|^2 real
diag = np.array([L3[a,a].real for a in range(1,q)])
diag_mu = np.array([Nw*abs(Ghat[a])**2 for a in range(1,q)])  # (n-3) mu(a,a)
cot2 = cot[1:]**2
diag_contrib = np.sum(cot2*diag)          # sum_a cot_a^2 Re L3(a,a)  (Re = value, real)
diag_model   = np.sum(cot2*diag_mu)
# sign-flip: diag -> -diag changes 4*SDD by -2*(diag_contrib)/q^2  (since 4SDD=-(1/q^2)sum)
delta_4SDD = -2*diag_contrib/q**2
print('DIAGONAL (a,a) sign-flip counterexample:')
print('  sum_a cot_a^2 L3(a,a)      = %.6g'%diag_contrib)
print('  sum_a cot_a^2 (n-3)mu(a,a) = %.6g'%diag_model)
print('  L3(a,a) all real? min|Im| over diagonal = %.3e'%np.abs(L3[np.arange(q),np.arange(q)].imag).max())
print('  flipping all diagonal signs changes 4*SDD by %.5f n (O(n), not O(eps n))'
      %(delta_4SDD/n))

# anti-diagonal (a,-a): L3 real, mu complex
adiag = np.array([L3[a,(-a)%q].real for a in range(1,q)])
adiag_mu = np.array([Nw*mu[a,(-a)%q].real for a in range(1,q)])
print('ANTI-DIAGONAL (a,-a):')
print('  sum_a cot_a cot_{-a} Re L3 = sum -cot_a^2 L3(a,-a) = %.6g'%np.sum(cot[1:]*cot[(-np.arange(1,q))%q]*L3[np.arange(1,q),(-np.arange(1,q))%q].real))
print('  L3(a,-a) real? max|Im| = %.3e'%np.abs(L3[np.arange(1,q),(-np.arange(1,q))%q].imag).max())
print('  mu(a,-a) complex? mean|Im mu|/|mu| = %.4f'%
      np.mean(np.abs(mu[np.arange(1,q),(-np.arange(1,q))%q].imag)/np.maximum(np.abs(mu[np.arange(1,q),(-np.arange(1,q))%q]),1e-12)))

# X_model under i.i.d. gaps:  (2/q) sum E[d_j sgn d_{j+1}+..] - (4/q^2) sum E[d_j d_{j+1}]
# E[d_j d_{j+1}] = -sigma_g^2 ;  E[d_j sgn d_{j+1}] needs gap law. Use actual empirical estimate
# of E[d_j d_{j+1}] and E[d_j sgn d_{j+1}] directly from the chain as "model" proxies.
dd = d[:Nw].astype(float); ddp = d[1:Nw+1].astype(float)
E_dd = (dd*ddp).sum()/Nw
E_dsg = (dd*np.sign(ddp)+ddp*np.sign(dd)).sum()/Nw
X_model_est = (2.0/q)*Nw*E_dsg - (4.0/q**2)*Nw*E_dd
X_actual = (2.0/q)*((d[:Nw]*np.sign(d[1:Nw+1])+d[1:Nw+1]*np.sign(d[:Nw])).sum()) - (4.0/q**2)*((d[:Nw]*d[1:Nw+1]).sum())
print('X model (empirical i.i.d.-gap proxy) = %.6f = %.5f n ; actual X = %.6f = %.5f n'
      %(X_model_est,X_model_est/n,X_actual,X_actual/n))

# exact constants for the completed implication
cotmu=np.einsum('a,b,ab->',cot,cot,np.real(mu))
fourSDD_model=-Nw*cotmu/q**2
cotReL3=np.einsum('a,b,ab->',cot,cot,np.real(L3))
fourSDD=-cotReL3/q**2
Lq=sum(abs(1/math.tan(math.pi*a/q)) for a in range(1,q))/(2*q)
print('CONSTANTS:')
print('  4*SDD_model = %.6f = %.5f n'%(fourSDD_model,fourSDD_model/n))
print('  4*SDD actual= %.6f = %.5f n'%(fourSDD,fourSDD/n))
print('  4 L_q^2     = %.6f  (cot L1 norm squared, transport constant)'%(4*Lq**2))
print('  needed 4*SDD >= -3n/5-W+|X|min = -%.5f n'%((3*n/5+W)/n))
print('  => H_Re(eps): |4*SDD - 4*SDD_model| <= eps n, with eps <= %.5f closes U-wall'
      %((3*n/5+W)/n + fourSDD_model/n))
print('done %.1fs'%(time.time()-t0))
