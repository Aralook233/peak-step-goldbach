# -*- coding: utf-8 -*-
"""Extra checks: (a) energy-parametrized X; (b) M1 sign is free (both signs)."""
import numpy as np

def m1sign(d, q):
    # M1 = sum_p d_p sgn(d_{p+1}), X_dom = (4/q) M1
    dj = d[:-1]; djp = d[1:]
    M1 = int((dj*np.sign(djp)).sum())
    return M1, (4.0/q)*M1

print("=== (b) M1 sign is free on palindromic even sequences (identical |d|=2, no ties) ===")
for n in (30, 100):
    # alternation: d = 2,-2,2,-2,...  (palindromic requires d_i = -d_{n+1-i}: OK, n even)
    # build skew-symmetric d with |d|=2 alternating
    m = n-2
    d_alt = np.array([2 if j%2==0 else -2 for j in range(m)])
    d_alt = d_alt
    # check skew-symmetry d[j] = -d[m-1-j]
    assert np.all(d_alt == -d_alt[::-1])
    # unimodal: d = +2 for first half, -2 for second half
    d_uni = np.array([2 if j < m//2 else -2 for j in range(m)])
    assert np.all(d_uni == -d_uni[::-1])
    q_alt = 2*2+1  # D=2 -> q=5 (both have D=2)
    M1a,_ = m1sign(d_alt, q_alt); M1u,_ = m1sign(d_uni, q_alt)
    print("  n=%d: M1(alternation)=%d  M1(unimodal)=%d   (TV=%d, |d_2|=2, ties=0)" %
          (n, M1a, M1u, int(np.abs(d_alt).sum())))

print()
print("=== (a) energy-parametrized X at 2^20 ===")
N = 2**20
def sieve_upto(lim):
    s=np.ones(lim+1,dtype=bool); s[:2]=False
    for i in range(2,int(lim**0.5)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]
def goldbach_full(N,primes):
    isp=np.zeros(N+1,dtype=bool); isp[primes[primes<=N]]=True
    p=primes[(primes>=3)&(primes<=N-3)]; return p[isp[N-p]]
primes=sieve_upto(N); x=goldbach_full(N,primes)
g=(x[1:]-x[:-1]).astype(np.int64); d=np.diff(g.astype(np.int64))
m=len(d); D=int(np.max(np.abs(d))); q=2*D+1
dj=d[:-1]; djp=d[1:]
P=int((dj*djp).sum()); M1=int((dj*np.sign(djp)).sum()); M2=int((djp*np.sign(dj)).sum())
sumd2=int((d.astype(np.int64)**2).sum()); d0=int(d[0]); sumdd=int(((djp-dj)**2).sum())
X=(2.0/q)*(M1+M2) - (4.0/q**2)*P
X_simp=(4.0/q)*M1 - (4.0/q**2)*P
P_energy = sumd2 - d0*d0 - sumdd//2
X_full = (4.0/q)*M1 - (4.0/q**2)*(sumd2 - d0*d0 - sumdd//2)
print("  n=%d  D=%d  q=%d" % (m+2, D, q))
print("  P = sum d_j d_{j+1} = %d ;  P_energy = sumd^2 - d0^2 - (1/2)sum(d'-d)^2 = %d  (equal: %s)"
      % (P, P_energy, P==P_energy))
print("  M1 = %d  M2 = %d  (M1==M2: %s)" % (M1, M2, M1==M2))
print("  X = (2/q)M - (4/q^2)P = %.6f" % X)
print("  X_simp = (4/q)M1 - (4/q^2)P = %.6f  (equal: %s)" % (X_simp, abs(X-X_simp)<1e-9))
print("  X_full = (4/q)M1 - (4/q^2)[sumd^2 - d0^2 - (1/2)sum(d'-d)^2] = %.6f  (equal: %s)"
      % (X_full, abs(X-X_full)<1e-9))
print("  X/n = %.6f" % (X/(m+2)))
# decompose X into mixed and pair parts
print("  mixed part (4/q)M1 = %.4f = %.6f n" % ((4.0/q)*M1, (4.0/q)*M1/(m+2)))
print("  pair  part (4/q^2)P = %.4f = %.6f n" % ((4.0/q**2)*P, (4.0/q**2)*P/(m+2)))
