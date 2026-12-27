# -*- coding: utf-8 -*-
"""
freqcot.py -- deterministic bounded-frequency-support majorant/minorant for
the peak indicator, using the EXACT cot-kernel identity (no LP, no memory):

  D_q(x) = (1/(2q)) sum_{a=1}^{q-1} cot(pi a/q) sin(2 pi a x/q) = sign(x)/2 - x/q
  1_{x>0} = 1/2 + x/q + D_q(x)   for x != 0.

Truncated version (K frequencies):  P_K(x) = 1/2 + x/q + (1/(2q)) sum_{a=1}^K
cot(pi a/q) sin(2 pi a x/q).  Valid majorant:  P^+_K(x) = P_K(x) + eps_K,
eps_K = max_{x on grid}(1_{x>0} - P_K(x))  (>= indicator, >= 0).
Valid minorant:  p^-_K(x) = max(0, P_K(x) - eta_K),  eta_K = max_x(P_K - 1_{x>0})
(0 <= p^- <= indicator).

Sandwich on real G(N):  m = sum_i 1_{d_i>0}1_{d_{i+1}<0} satisfies
  sum_i p_K(d_i) p_K(-d_{i+1})  <=  m  <=  sum_i P_K(d_i) P_K(-d_{i+1}).
Report bounds vs 2n/5 (U) and n/5 (L) as function of K; find the K where
each side closes (empirically), and state the frequency scale K ~ q_obs/d_typ.

Note: the resulting error terms are exactly the level-3 consecutive sums
sum_i zeta_{q_obs}^{k d_i + l d_{i+1}}, |k|,|l| <= K -- the unproven wall.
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

def PK(xvals, K, q):
    """P_K(x) = 1/2 + x/q + (1/(2q)) sum_{a=1}^K cot(pi a/q) sin(2 pi a x/q)."""
    out = 0.5 + xvals.astype(np.float64) / q
    # sin(2 pi a x/q) via complex exp (vectorized over x, loop over a <= K)
    for a in range(1, K + 1):
        out += (1.0 / math.tan(math.pi * a / q)) * \
               np.sin(2 * math.pi * a * xvals.astype(np.float64) / q) / (2 * q)
    return out

def main():
    N = 2 ** 20
    x = goldbach_full(N, sieve_upto(N))
    g = (x[1:] - x[:-1]).astype(np.int64)
    n = len(x)
    d = np.diff(g)
    di = d[:-1]; dj = d[1:]
    m = int(((di > 0) & (dj < 0)).sum())
    D = int(np.abs(d).max())
    q = 2 * D + 1
    grid = np.arange(-D, D + 1, 2, dtype=np.int64)
    ind = (grid > 0).astype(np.float64)
    print('N =', N, ' n =', n, ' m =', m, ' |d|<=', D, ' q_obs =', q)
    print('targets: 2n/5 = %.1f  n/5 = %.1f' % (2 * n / 5, n / 5))
    print('  K | U-bound | U-margin | L-bound | L-margin | epsK | etaK')
    for K in (1, 2, 4, 8, 16, 32, 64, 96, 128, 192, 256):
        Pg = PK(grid, K, q)
        eps = float(np.max(ind - Pg))          # deficit below indicator
        eta = float(np.max(Pg - ind))          # excess above indicator
        # majorant P+ = P + eps  (>= indicator, >= 0 by construction)
        Pu = PK(di, K, q) + eps
        Pu_m = PK(-dj, K, q) + eps
        boundU = float((Pu * Pu_m).sum())
        # minorant p- = max(0, P - eta)
        Pl = np.maximum(0.0, PK(di, K, q) - eta)
        Pl_m = np.maximum(0.0, PK(-dj, K, q) - eta)
        boundL = float((Pl * Pl_m).sum())
        print('  %3d | %8.1f | %8.2f | %8.1f | %8.2f | %.3f | %.3f'
              % (K, boundU, 2 * n / 5 - boundU, boundL, boundL - n / 5,
                 eps, eta))

if __name__ == '__main__':
    main()
