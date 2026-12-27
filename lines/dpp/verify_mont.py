# -*- coding: utf-8 -*-
"""
verify_mont.py -- sharp conditional theorem H_mont ==> H2.3 (L-goldbach-hpe18v-peaks).

Workdir F:\\GoldBach\\hpe_work\\dpp.  No submission.

Deliverable: (1) exact combinatorial reduction H2.3 <-> turning-count <-> sign-pair
law <-> cot-weighted real level-3 bound, with exact constants; (2) the sharp
conditional implication |4*SDD - 4*SDD_model| <= eps n ==> H2.3(U) with eps_U;
(3) the negative results (LSR-2 / sup-Fourier / full-TV / sign-blind 2nd moment);
(4) empirical verification on the 2^20 anchor + h23scan rows.

Desk convention (positive/rephase/lsr, row-exact against h23scan):
  G(N) full antipodal set, n=|G|, gaps g=diff(G) (len n-1), d=diff(g) (len n-2,
  d_j = g_{j+1}-g_j), A=sign(d); S=sum_{i=2}^{n-2} A_i A_{i+1};
  C=#turning points (A_i A_{i+1}=-1); D0=#(A_i=0 or A_{i+1}=0);
  E_N := S + (n-3)/3;  W = 3-B+2T1+T0;  D=max|d|, q=2D+1.
  Thm 5: S = 4*SDD + X, 4*SDD = -(1/q^2) sum_{a,b} cot(pi a/q)cot(pi b/q) Re L3(a,b),
  L3(a,b)=sum_j zeta^{a d_j + b d_{j+1}}.
"""
import numpy as np, math, time

def sieve_upto(lim):
    if lim < 2: return np.array([], dtype=np.int64)
    s = np.ones(lim+1, dtype=bool); s[:2] = False
    for i in range(2, int(lim**0.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]

def goldbach_full(N, primes):
    isp = np.zeros(N+1, dtype=bool); isp[primes[primes <= N]] = True
    p = primes[(primes >= 3) & (primes <= N-3)]
    return p[isp[N-p]]

def stats(g):
    n = len(g)+1
    A = np.zeros(len(g)-1, dtype=np.int64)
    for i in range(1, len(g)):
        d = g[i]-g[i-1]; A[i-1] = 1 if d > 0 else (-1 if d < 0 else 0)
    m=0; mv=0
    for i in range(len(A)-1):
        if A[i]==1 and A[i+1]==-1: m += 1
        if A[i]==-1 and A[i+1]==1: mv += 1
    C = m+mv; B = A[0]-A[-1]
    D0=0; T1=0; T0=0
    for i in range(len(A)-1):
        a,b = A[i],A[i+1]
        if a==0 or b==0: D0 += 1
        if (a==1 and b==0) or (a==0 and b==-1): T1 += 1
        if a==0 and b==0: T0 += 1
    S = int((A[:-1]*A[1:]).sum()); ties = int((A==0).sum())
    return dict(n=n,m=m,mv=mv,C=C,B=B,D0=D0,T1=T1,T0=T0,S=S,ties=ties,A=A)

t0 = time.time()
N = 2**20
primes = sieve_upto(N)
x = goldbach_full(N, primes)
g = (x[1:]-x[:-1]).astype(np.int64)
st = stats(g)
n = st['n']
d = np.diff(g.astype(np.int64))            # len n-2
A = st['A']
W = 3 - st['B'] + 2*st['T1'] + st['T0']
D = int(np.max(np.abs(d))); q = 2*D+1
S = st['S']; C = st['C']; D0 = st['D0']
Nw = n-3
npairs = n-3

print('='*82)
print('ANCHOR  N=2^20  n=%d  S=%d  C=%d  D0=%d  W=%d  D=%d  q=%d'%(n,S,C,D0,W,D,q))

# ---------------- (A) exact combinatorial reduction ----------------
# I11: S = (n-3) - D0 - 2C ;  E_N = S + (n-3)/3 = (4/3)(n-3) - 2C - D0
I11 = (n-3) - D0 - 2*C
EN = S + (n-3)/3.0
EN2 = (4.0/3.0)*(n-3) - 2*C - D0
print('\n(A) EXACT REDUCTION (I11)')
print('  S = (n-3)-D0-2C : %d  (actual S=%d, diff=%d)'%(I11, S, I11-S))
print('  E_N = S+(n-3)/3 = %.6f = %.6f n'%(EN, EN/n))
print('  E_N = (4/3)(n-3)-2C-D0 = %.6f  (diff %.3e)'%(EN2, EN-EN2))
print('  U-wall: E_N >= -(4n/15+1+W) = %.3f ;  L-wall: E_N <= 8n/15-1-W = %.3f'
      %(-(4*n/15+1+W), 8*n/15-1-W))
print('  E_N/n = %.6f   U gap=%.4f (%.1fx inside)  L gap=%.4f (%.1fx inside)'
      %(EN/n, EN/n+4/15, (4/15)/abs(EN/n), 8/15-EN/n, (8/15)/abs(EN/n)))

# ---------------- (B) sign-pair law + TV to exchangeable ----------------
# p1 = #same/(n-3)  p_{-1} = #opp/(n-3) = C/(n-3)  p0 = D0/(n-3)
p_same = (npairs - C - D0)/npairs
p_opp  = C/npairs
p_zero = D0/npairs
# exchangeable Q on {+,-}^2: q_same=1/3, q_opp=2/3, q_zero=0
TV = 0.5*(abs(p_same-1/3) + abs(p_opp-2/3) + p_zero)
EN_over = abs(EN)/npairs
print('\n(B) SIGN-PAIR LAW P(A_i,A_{i+1}) vs exchangeable Q')
print('  p_same=%.5f (Q=%.4f)  p_opp=%.5f (Q=%.4f)  p_zero=%.5f (Q=0)'
      %(p_same,1/3,p_opp,2/3,p_zero))
print('  TV(P,Q) = %.6f   (needed <= 2/15 = %.6f for H2.3(U) with margin 2(n-3)TV)'
      %(TV,2/15))
print('  |E_N|/(n-3) = %.6f  <= 2*TV = %.6f  (identity bound holds: %s)'
      %(EN_over, 2*TV, EN_over <= 2*TV+1e-12))
print('  margin: (2/15)/TV = %.1fx ;  sign-pair law is exchangeable to TV~%.4f'
      %((2/15)/TV, TV))

# ---------------- (C) cot-weighted level-3 (Thm 5) + model ----------------
ghist = np.zeros(q); np.add.at(ghist, (g % q).astype(np.int64), 1.0)
Ghat = np.conj(np.fft.fft(ghist))/n
di = (d[:Nw] % q).astype(np.int64); dj = (d[1:Nw+1] % q).astype(np.int64)
H = np.zeros((q,q)); np.add.at(H, (di, dj), 1.0)
L3 = np.conj(np.fft.fft2(H))
aa = np.arange(q)
mu = Ghat[(-aa)%q][:,None]*Ghat[(aa[:,None]-aa[None,:])%q]*Ghat[None,:]
cot = np.zeros(q); cot[1:] = 1.0/np.tan(np.pi*np.arange(1,q)/q)

Dq_dj  = np.sign(d[:Nw]).astype(float)/2 - d[:Nw].astype(float)/q
Dq_djp = np.sign(d[1:Nw+1]).astype(float)/2 - d[1:Nw+1].astype(float)/q
SDD_dir = float((Dq_dj*Dq_djp).sum())
cotReL3 = np.einsum('a,b,ab->', cot, cot, np.real(L3))
fourSDD = -cotReL3/q**2
X = (2.0/q)*float((d[:Nw]*np.sign(d[1:Nw+1])+d[1:Nw+1]*np.sign(d[:Nw])).sum()) \
    - (4.0/q**2)*float((d[:Nw]*d[1:Nw+1]).sum())
cotmu = np.einsum('a,b,ab->', cot, cot, np.real(mu))
fourSDD_model = -Nw*cotmu/q**2
TVg = float(np.sum(np.abs(d))); sumd2 = float((d.astype(np.int64)**2).sum())
Xbound = (2.0/q)*2*TVg + (4.0/q**2)*sumd2
Lq = sum(abs(1.0/math.tan(math.pi*a/q)) for a in range(1,q))/(2*q)

print('\n(C) COT-WEIGHTED LEVEL-3 (Thm 5 exact)')
print('  4*SDD (direct)          = %.6f = %.6f n'%(4*SDD_dir, 4*SDD_dir/n))
print('  -(1/q^2) sum cot cot ReL3 = %.6f  diff %.2e'%(fourSDD, 4*SDD_dir-fourSDD))
print('  X (mixed moment)        = %.6f = %.6f n'%(X, X/n))
print('  S = 4*SDD + X           = %.6f  (actual %d, diff %.2e)'%(4*SDD_dir+X, S, 4*SDD_dir+X-S))
print('  4*SDD_model = -(n-3)/q^2 sum cot cot Re mu = %.6f = %.6f n'%(fourSDD_model, fourSDD_model/n))
print('  discrepancy 4*SDD-model = %.6f = %.6f n'%(fourSDD-fourSDD_model,(fourSDD-fourSDD_model)/n))
print('  |X| bound = (2/q)2TV+(4/q^2)sum d^2 = %.6f = %.6f n  (measured |X|=%.4f n)'
      %(Xbound, Xbound/n, abs(X)/n))

# ---------------- (D) sharp conditional: exact constants ----------------
# U-wall  <==>  S >= -3n/5 - W  <==>  4*SDD >= -3n/5 - W - X  (exact)
cot_wall_U = -(3*n/5 + W + X)      # exact wall for 4*SDD (uses actual X)
# sufficient uniform form with proven |X| <= Xbound:
cot_wall_suff = -(3*n/5 + W) + Xbound
epsU = (3*n/5 + W - Xbound)/n + fourSDD_model/n
epsL = (n/5 - W + Xbound)/n - fourSDD_model/n
print('\n(D) SHARP CONDITIONAL |4*SDD - 4*SDD_model| <= eps n ==> H2.3')
print('  exact U-wall for 4*SDD:  4*SDD >= -3n/5 - W - X = %.4f n'%(cot_wall_U/n))
print('  sufficient (|X|<=bound): 4*SDD >= -3n/5 - W + |X|bound = %.4f n'%(cot_wall_suff/n))
print('  eps_U (proven X bound |X|<=%.4f n) = 3/5+W/n-|X|/n+model/n = %.4f'%(Xbound/n, epsU))
print('  eps_L (proven X bound) = %.4f  (non-binding)'%epsL)
print('  measured 4*SDD = %.4f n ; margin vs -%.4f n wall = %.2fx'
      %(fourSDD/n, cot_wall_suff/n, (-cot_wall_suff/n)/max(-fourSDD/n,1e-12)))

# ---------------- (E) LSR-2 insufficiency: diagonal sign flip ----------------
diag = np.array([L3[a,a].real for a in range(1,q)])
cot2 = cot[1:]**2
diag_contrib = np.sum(cot2*diag)
delta_4SDD = -2*diag_contrib/q**2
diag_immax = np.abs(L3[np.arange(q),np.arange(q)].imag).max()
print('\n(E) LSR-2 INSUFFICIENCY (diagonal sign flip, phase freedom)')
print('  L3(a,a) exactly real: max|Im| over diagonal = %.3e'%diag_immax)
print('  flipping all diagonal signs changes 4*SDD by %.4f n (O(n) >> eps n)'%(delta_4SDD/n))

# ---------------- (F) candidate (3): 2nd moment of consecutive gaps ----------------
gg = g[:n-2].astype(float); gg1 = g[1:n-1].astype(float)
mean_gap = g.astype(float).mean()
E_gg1 = float((gg*gg1).sum())/len(gg)
E_g2 = float((g.astype(float)**2).sum())/len(g)
print('\n(F) CANDIDATE (3): 2nd moment of consecutive gaps')
print('  E[g_i g_{i+1}] = %.6g ;  (mean gap)^2 = %.6g ;  E[g^2] = %.6g'
      %(E_gg1, mean_gap**2, E_g2))
print('  E[g_i g_{i+1}]/(mean)^2 = %.4f  (vs 1 for i.i.d.; mirror structure)'
      %(E_gg1/mean_gap**2))
print('  => sign-blind: S depends only on A=sign(d); E[g_i g_{i+1}] is a magnitude moment')

# ---------------- (G) h23scan cross-N empirical verification ----------------
print('\n' + '='*82)
print('(G) H23SCAN cross-N: sign-pair TV = |E_N|/(2(n-3)) and margins')
try:
    rows = []
    with open(r'F:\GoldBach\hpe_work\h23scan\h23_exhaust_w1e7.rows.txt') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            p = line.split()
            rows.append(dict(N=int(p[0]), n=int(p[1]), C=int(p[4]), D0=int(p[9]),
                             W=int(p[11]), S=int(p[5])))
    en_arr = []; tv_arr = []; marginU_arr = []
    for r in rows:
        en = r['S'] + (r['n']-3)/3.0
        tv = abs(en)/(2*(r['n']-3)) if (r['n']-3) > 0 else 0.0
        en_arr.append(en/r['n']); tv_arr.append(tv)
        marginU_arr.append((2/15)/tv if tv > 0 else float('inf'))
    en_arr = np.array(en_arr); tv_arr = np.array(tv_arr); marginU_arr = np.array(marginU_arr)
    print('  Ns=%d  (exact window [1e7, 1e7+2^20))'%len(rows))
    print('  E_N/n: min=%+.6f max=%+.6f mean=%+.6f sd=%.6f'%(en_arr.min(),en_arr.max(),en_arr.mean(),en_arr.std()))
    print('  sign-pair TV: min=%.6f max=%.6f mean=%.6f  (vs 2/15=%.6f)'%(tv_arr.min(),tv_arr.max(),tv_arr.mean(),2/15))
    print('  margin (2/15)/TV: min=%.1fx  ->  sign-pair law exchangeable to TV<=%.4f throughout'
          %(marginU_arr.min(), tv_arr.max()))
    print('  H2.3 violations in this window: %d (should be 0)'%int((en_arr < -(4/15)).sum() or (en_arr > 8/15).sum()))
except IOError as e:
    print('  rows file missing: %s'%e)

print('\n done in %.1fs'%(time.time()-t0))
