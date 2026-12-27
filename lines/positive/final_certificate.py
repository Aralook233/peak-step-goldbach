# -*- coding: utf-8 -*-
"""
Final Fejer certificate decomposition for the S-bound (U-wall), N=2^20.
Produces the exact identity and every residual term with exact constants.
"""
import numpy as np, time, math

def sieve_upto(lim):
    s = np.ones(lim+1, dtype=bool); s[:2]=False
    for i in range(2,int(lim**0.5)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]

def goldbach_full(N, primes):
    isp=np.zeros(N+1,dtype=bool); isp[primes[primes<=N]]=True
    p=primes[(primes>=3)&(primes<=N-3)]; return p[isp[N-p]]

def stats(g):
    n=len(g)+1
    A=np.zeros(len(g)-1,dtype=np.int64)
    for i in range(1,len(g)):
        d=g[i]-g[i-1]; A[i-1]=1 if d>0 else (-1 if d<0 else 0)
    m=0;mv=0
    for i in range(len(A)-1):
        if A[i]==1 and A[i+1]==-1: m+=1
        if A[i]==-1 and A[i+1]==1: mv+=1
    C=m+mv;B=A[0]-A[-1];D0=0;T1=0;T0=0
    for i in range(len(A)-1):
        a,b=A[i],A[i+1]
        if a==0 or b==0: D0+=1
        if (a==1 and b==0) or (a==0 and b==-1): T1+=1
        if a==0 and b==0: T0+=1
    S=int((A[:-1]*A[1:]).sum()); ties=int((A==0).sum())
    return dict(n=n,m=m,mv=mv,C=C,B=B,D0=D0,T1=T1,T0=T0,S=S,ties=ties,A=A)

N=2**20
primes=sieve_upto(N); x=goldbach_full(N,primes)
g=(x[1:]-x[:-1]).astype(np.int64); st=stats(g); n=st['n']
d=np.diff(g.astype(np.int64))            # d[j]=g[j+1]-g[j]
A=st['A']
W=3-st['B']+2*st['T1']+st['T0']
D=int(np.max(np.abs(d))); q=2*D+1
dj=d[:-1]; djp=d[1:]                       # j=0..n-4 products
S=int((A[:-1]*A[1:]).sum())
ties=st['ties']

# ---- exact Thm 5 decomposition
Dq_dj  = np.sign(dj).astype(float)/2 - dj.astype(float)/q
Dq_djp = np.sign(djp).astype(float)/2 - djp.astype(float)/q
SDD = float((Dq_dj*Dq_djp).sum())
X   = (2.0/q)*float((dj*np.sign(djp)+djp*np.sign(dj)).sum()) - (4.0/q**2)*float((dj*djp).sum())
sumDq2 = float((Dq_dj**2).sum())           # diagonal sum of squares (j=0..n-4)

Lq = sum(abs(1.0/math.tan(math.pi*a/q)) for a in range(1,q))/(2*q)
TV = float(np.sum(np.abs(d)))
sumd2 = float((d.astype(np.int64)**2).sum())
Xbound = (2.0/q)*2*TV + (4.0/q**2)*sumd2
cotbound = 4.0*Lq**2*(n-4)

print('='*72)
print('FEJER-TYPE POSITIVITY CERTIFICATE for S-bound (U-wall) at N=2^20')
print('='*72)
print('n=%d  S=%d  C=%d  D0=%d  B=%d  W=%d  D=%d  q=2D+1=%d'%(n,S,st['C'],st['D0'],st['B'],W,D,q))
print()
print('TARGET (U-wall):  S >= -3n/5 - W  <=>  S + 3n/5 + W >= 0')
print('  S + 3n/5 + W = %.3f = %.4f n   (Defect; E_N + 4n/15 + 1 + W >= 0)'%
      (S+3*n/5+W, (S+3*n/5+W)/n))
print('  (equiv H2.3: E_N = S+(n-3)/3 = %.3f >= -4n/15-1-W = %.3f)'%
      (S+(n-3)/3, -4*n/15-1-W))
print()
print('-'*72)
print('CERTIFICATE IDENTITY (exact, |S-(4SDD+X)|=%.1e):'%abs(S-4*SDD-X))
print('  S  =  4*SDD  +  X')
print('      =  4*sum_j D_q(d_j)D_q(d_{j+1})  +  (2/q)sum_j[d_j sgn(d_{j+1})+d_{j+1} sgn(d_j)]')
print('                                          - (4/q^2) sum_j d_j d_{j+1}')
print('  4*SDD = %.4f   X = %.4f'%(4*SDD, X))
print()
print('SUM-OF-SQUARES DIAGONAL (genuine squares of character sums):')
print('  sum_j D_q(d_j)^2 = (1/4q^2) sum_j |sum_a cot(pi a/q) zeta^{a d_j}|^2 >= 0')
print('  4 * sum_j D_q(d_j)^2 = %.4f = %.4f n'%(4*sumDq2, 4*sumDq2/n))
print('  => S + 3n/5 + W = 4*sum D_q^2 + R,   R = 4(SDD - sum D_q^2) + X + 3n/5 + W')
R = 4*(SDD - sumDq2) + X + 3*n/5 + W
print('  R = %.4f = %.4f n   (Defect = 4*sumDq2 + R = %.4f)'%(R, R/n, 4*sumDq2+R))
print()
print('-'*72)
print('TRANSPORT OF 4*SDD ONTO LEVEL-3 SUMS (exact):')
print('  4*SDD = -(1/q^2) sum_{a,b=1}^{q-1} cot(pi a/q) cot(pi b/q) Re L3(a,b)')
print('  L3(a,b) = sum_j zeta^{a d_j + b d_{j+1}}   (consecutive 3-gap = 4-element window)')
print('  cot-kernel = rank-1 u u^T (u_a=cot(pi a/q)): PSD, but enters with MINUS sign')
print('  => the SIGN information lives entirely in this signed (non-PSD) coupling.')
print('  frequency split DEGENERATE: D_q^+ = D_q^- = D_q/2 (cot is odd-symmetric;')
print('  the Hilbert/cot kernel cannot be split into a PSD part carrying the sign)')
print()
print('-'*72)
print('LEVEL-1 / LOCAL BOUNDS ON THE RESIDUAL:')
print('  L_q = (1/2q) sum|cot| = %.4f  (~(1/pi)log q = %.4f)'%(Lq, math.log(q)/math.pi))
print('  |X| <= (2/q)*2*TV + (4/q^2)*sum d^2 = %.4f = %.4f n   [span budget]'%(Xbound, Xbound/n))
print('    (measured X = %.4f = %.4f n)'%(X, X/n))
print('  |4*SDD| <= 4 L_q^2 n = %.4f = %.4f n   [trivial; L3 sums are O(n)]'%(cotbound, cotbound/n))
print('    (measured 4*SDD = %.4f = %.4f n)'%(4*SDD, 4*SDD/n))
print('  => level-1 lower bound:  4*SDD + X >= -(%.4f n) - (%.4f n) = -%.4f n'
      %(cotbound/n, Xbound/n, (cotbound+Xbound)/n))
print('  needed: 4*SDD + X >= -3n/5 - W = -%.4f n'%((3*n/5+W)/n))
print('  DEFICIT = %.4f n   (level-3 content unbound at n-scale by level-1 facts)'%
      ((cotbound+Xbound)/n - (3*n/5+W)/n))
print()
print('-'*72)
print('SIGN-BLIND SUM-OF-SQUARES MAJORIZATION (hint 2, vacuity):')
print('  sgn(a)sgn(b) >= 1 - (1/2)(a-b)^2  =>  S >= (n-3) - (1/2) sum_j (d_{j+1}-d_j)^2')
sumdd2=float(((djp-dj).astype(np.int64)**2).sum())
print('  sum (d_{j+1}-d_j)^2 = %.6g ;  lower bound S >= %.6g vs need -%.6g'%
      (sumdd2, (n-3)-0.5*sumdd2, 3*n/5+W))
print('  OFF by factor %.3g  (magnitude / sign-blind => vacuous)'%(sumdd2/(2*((n-3)+3*n/5+W))))
print()
print('-'*72)
print('VERDICT')
print('  The certificate EXISTS in exact form (S = 4*SDD + X, Thm 5), with a genuine')
print('  sum-of-squares diagonal 4*sum D_q(d_j)^2 and transport of the sign content onto')
print('  the level-3 sums L3(a,b) at modulus q=2D+1 through the signed cot kernel.')
print('  But it is TOO WEAK: the residual 4*SDD (the signed part) is a level-3')
print('  consecutive-4-window exponential sum, bounded by level-1 facts only to')
print('  ~%.1f n, leaving a deficit of ~%.1f n against the required wall.'%
      (4*Lq**2, (4*Lq**2 - 0.6)))
print('  Any Fejer/PSD completion loses the sign (Hilbert kernel not PSD) and collapses')
print('  to sign-blind magnitude statistics, vacuous by ~6.7e4x (route1 Thm B).')
need_sdd = (3*n/5 + W) - Xbound     # sufficient: 4*SDD >= -3n/5 - W + Xbound
print('  Certificate closes the wall CONDITIONAL on level-3 input of strength')
print('  4*SDD >= -3n/5 - W + |X|_min = -%.4f n   (measured -%.4f n, margin %.2fx)'%
      (need_sdd/n, -4*SDD/n, need_sdd/(-4*SDD)))
print('  i.e. sum_{a,b} cot cot Re L3(a,b) <= q^2 (3n/5 + W - |X|_min): a LOW-frequency')
print('  weighted level-3 upper bound = exactly H2.3 / S-FLUC / H(eps)@low-frequency.')
