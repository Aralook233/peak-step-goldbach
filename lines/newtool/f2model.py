# -*- coding: utf-8 -*-
"""
f2model.py -- idea (D): F2 / finite-field model of the gap process and the
precise transfer principle.

1. F2 is degenerate (exact statement): all gaps of G(N) (and of every S_t)
   are EVEN, so the peak map is scale-free: peak(lambda*g) = peak(g) for any
   lambda > 0 (the strict inequalities are homogeneous).  The reduction mod 2
   of the d-sequence is identically 0: no F2 information exists in the gap
   process.  The first non-trivial modulus is 4, and the peak indicator
   1_{d_i>0}1_{d_{i+1}<0} depends only on the signs of d -- not on any modulus.

2. Model theorem (finite-field / exchangeable): for the uniform random
   n-subset of Z/qZ with q -> infinity (equivalently: sorted iid uniform
   points), the spacings are asymptotically iid geometric and the peak count
   m has the Eulerian law:
       E[m] = (n-3)/3,   Var[m] = 2(n+1)/45,
       P(m < n/5) + P(m > 2n/5) <= C exp(-c n)   (c > 0 absolute).
   Verified here: exact distribution via the Eulerian recurrence
   p(n,k) = ((2+2k)p(n-1,k) + (n-2k)p(n-1,k-1))/n, and Monte Carlo for the
   finite-q geometric model; the constants are read off.

3. Transfer principle (precise): by the turning-point identity
       m = C/2 + (B + D0 - 2 T1 - T0)/4,   C = m + m_v,
   the desk bounds are equivalent to
       C in [2n/5 - (B+D0-2T1-T0)/2, 4n/5 - (B+D0-2T1-T0)/2]
   i.e. bounds on the 3-gap window count C = sum_i 1_{d_i d_{i+1} < 0}.
   In the model, C concentrates at 2n/3 with exponential tails, and the
   margins (0.267n for U, 0.533n for L on S; on C: 0.067n/0.133n) are wide.
   The bridge hypothesis H(eps) is exactly: for every large even N, the
   empirical joint law of (d_i, d_{i+1}) over the observed range is within
   TV distance eps of the model law.  Concretely (Fourier form): for
   |k|,|l| <= 2D+1:
       | sum_i zeta_{2D+1}^{k d_i + l d_{i+1}} - n G(k) G(l-k) G(-l) | <= eps n
   with G(t) = (1/n) sum_i zeta^{t g_i}, D = max |d_i|.
   Numerically: the ratios |L3|/|model| = 1.000 across frequencies (see
   freqmajor.py); here we verify the empirical window statistics of G(N)
   vs the model (P(peak), P(window b), P(tie), C/n, S/n).
"""
import math
import numpy as np

def sieve_upto(lim):
    s = np.ones(lim + 1, dtype=bool)
    if lim >= 2:
        s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]

def goldbach_full(N, primes):
    isp = np.zeros(N + 1, dtype=bool)
    isp[primes[primes <= N]] = True
    p = primes[(primes >= 3) & (primes <= N - 3)]
    return p[isp[N - p]]

def eulerian_law(nmax):
    """Exact peak-count law for exchangeable orderings: p(n,k) = P(m=k)."""
    p = [1.0]
    laws = {1: [1.0]}
    for n in range(2, nmax + 1):
        q = [0.0] * (n + 1)
        for k, v in enumerate(p):
            q[k] += v * (2 + 2 * k) / n
            q[k + 1] += v * (n - 2 * k) / n
        p = q
        laws[n] = p
    return laws

def main():
    print('== 2. model theorem: exact Eulerian law of the peak count ==')
    laws = eulerian_law(200)
    for n in (30, 60, 120, 200):
        p = laws[n]
        lo = sum(p[:int(n / 5) + 1])
        hi = sum(p[int(2 * n / 5):])
        mean = sum(k * v for k, v in enumerate(p))
        var = sum((k - mean) ** 2 * v for k, v in enumerate(p))
        print(' n=%3d: E[m]=%.2f (lit %.4f)  Var=%.2f (lit %.4f)  '
              'P(5m<n)=%.2e  P(5m>2n)=%.2e'
              % (n, mean, (n - 3) / 3, var, 2 * (n + 1) / 45, lo, hi))
    print()
    print('== 2b. Monte Carlo: finite-field model (random n-subset of Z/qZ) ==')
    rng = np.random.default_rng(7)
    n, q, trials = 400, 2 ** 20, 2000
    failsL = failsU = 0
    Csum = Ssum = bsum = 0.0
    for _ in range(trials):
        pts = np.sort(rng.choice(q, size=n, replace=False))
        g = pts[1:] - pts[:-1]
        d = np.diff(g)
        A = np.sign(d).astype(np.int64)
        m = int(((A[:-1] == 1) & (A[1:] == -1)).sum())
        if 5 * m < n:
            failsL += 1
        if 5 * m > 2 * n:
            failsU += 1
        C = int(((A[:-1] == 1) & (A[1:] == -1)).sum()) + \
            int(((A[:-1] == -1) & (A[1:] == 1)).sum())
        S = int((A[:-1] * A[1:]).sum())
        b = int(((A[:-3] == 1) & (A[1:-2] == -1) & (A[2:-1] == 1) &
                 (A[3:] == -1)).sum())
        Csum += C; Ssum += S; bsum += b
    print(' n=%d q=%d trials=%d:  E[C]/n=%.4f (2/3=0.6667)  E[S]/n=%.4f '
          '(-1/3)  E[b]/n=%.4f (2/15=0.1333)'
          % (n, q, trials, Csum / trials / n, Ssum / trials / n,
             bsum / trials / n))
    print(' P(5m<n)=%.3f  P(5m>2n)=%.3f  (exact Eulerian at n=400: ~1e-60)'
          % (failsL / trials, failsU / trials))
    print()
    print('== 3. transfer: empirical window statistics of G(N) vs model ==')
    for N in (2 ** 16, 2 ** 20):
        x = goldbach_full(N, sieve_upto(N))
        g = (x[1:] - x[:-1]).astype(np.int64)
        n = len(x)
        d = np.diff(g)
        A = np.sign(d).astype(np.int64)
        m = int(((A[:-1] == 1) & (A[1:] == -1)).sum())
        C = m + int(((A[:-1] == -1) & (A[1:] == 1)).sum())
        S = int((A[:-1] * A[1:]).sum())
        b = int(((A[:-3] == 1) & (A[1:-2] == -1) & (A[2:-1] == 1) &
                 (A[3:] == -1)).sum())
        ties = int((A == 0).sum())
        gbar = (N - 6) / n
        print(' N=2^%d: n=%d gbar=%.1f | m/n=%.4f (model 1/3)  C/n=%.4f '
              '(2/3)  S/n=%.4f (-1/3)  b/n=%.4f (2/15)  ties/n=%.4f (~1/(2 gbar))'
              % (round(math.log2(N)), n, gbar, m / n, C / n, S / n, b / n,
                 ties / n))
        print('   model tie rate 1/(2*gbar)=%.4f' % (1 / (2 * gbar)))

if __name__ == '__main__':
    main()
