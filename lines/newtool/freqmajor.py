# -*- coding: utf-8 -*-
"""
freqmajor.py -- quantitative follow-up to lead's seed.

Seed: d_i = s_{i+1} - 2 s_i + s_{i-1} = g_i - g_{i-1}; peak at i <=> d_i > 0 > d_{i+1}
(downward sign change).  m = # downward crossings of d.

Tasks here:
 (1) QUANTIFY the per-N error term: the sign/cot expansion of the peak count
     needs sums over consecutive gap windows (level-2/3 in gaps, 3-4 elements
     of G).  Compare them against the level-1 twisted binary-Goldbach sum
     F_G(t) = sum_{s in G} zeta_q^{t s} (the circle-method object for r(N)):
       * F_G(t) for ALL t via FFT; show |F_G(t)| structure and that the
         decoupled (unthinned) triple sum F_G(t)F_G(-2t)F_G(t) exceeds the
         consecutive level-2 sum L2(t) by a factor ~ n^2 -- i.e. dropping
         consecutiveness is vacuous and the level-1 circle method cannot see
         the error term.
       * verify the exact cot-weighted reconstruction identity:
         (1/(2q)) sum_t cot(pi t/q) Im L2(t) = sum_i D_q(d_i)
         = sum_i (sign(d_i)/2 - d_i/q).
 (2) BOUNDED-FREQUENCY-SUPPORT majorant/minorant: 1D LP on the even grid
     [-q,q] for trig polynomials with frequencies 0..K that sandwich 1_{x>0};
     then m <= sum_i P(d_i) P(-d_{i+1}) (exact inequality if P>=0, P>=1_{x>0})
     and m >= sum_i p(d_i) p(-d_{i+1}).  Report the margin
     2n/5 - bound  (U side)  and  bound - n/5  (L side)  for K = 1..16 on
     REAL G(N); find the smallest K that closes either side (empirically),
     and extrapolate the needed K ~ c*q/eps.
"""
import math, time
import numpy as np
from scipy.optimize import linprog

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

def gap_stats(g):
    n = len(g) + 1
    d = np.diff(g.astype(np.int64))          # d_i = g_i - g_{i-1}
    A = np.sign(d).astype(np.int64)
    m = int(((A[:-1] == 1) & (A[1:] == -1)).sum())
    mv = int(((A[:-1] == -1) & (A[1:] == 1)).sum())
    return dict(n=n, m=m, mv=mv, C=m + mv, A=A, d=d)

def F_G_fft(x, q):
    """F_G(t) = sum_{s in G} e^{2 pi i t s / q} for t = 0..q-1 (via FFT)."""
    ind = np.zeros(q, dtype=np.float64)
    ind[(x % q).astype(np.int64)] = 1.0
    return np.fft.fft(ind)

def L2_fft(g, q):
    """L2(t) = sum_i zeta_q^{t (g_i - g_{i-1})} for all t = 0..q-1 via
    histogram of gap differences mod q + FFT."""
    d = np.diff(g.astype(np.int64))
    H = np.zeros(q, dtype=np.float64)
    for v in (d % q).astype(np.int64):
        H[int(v)] += 1.0
    return np.fft.fft(H)

def cot(a, q):
    return 1.0 / math.tan(math.pi * a / q)

def mass_analysis(N):
    primes = sieve_upto(N)
    x = goldbach_full(N, primes)
    g = (x[1:] - x[:-1]).astype(np.int64)
    q = N // 2 + 1
    n = len(x)
    st = gap_stats(g)
    print('== N =', N, ' q =', q, ' n =', n, ' m =', st['m'], ' C =', st['C'])
    t0 = time.time()
    FG = F_G_fft(x, q)
    L2 = L2_fft(g, q)
    print('  FFT done in %.1fs' % (time.time() - t0))
    mx = max(abs(FG[1:]))
    print('  max|F_G(t)| (t=1..q-1) = %.1f   (= n-1 at t=1: %.1f)' % (mx, abs(FG[1])))
    # exact cot-weighted reconstruction check (L2 side):
    # (1/(2q)) sum_{t=1}^{q-1} cot(pi t/q) Im(L2(t))  ==  sum_i D_q(d_i)
    tot = 0.0
    for t in range(1, q):
        tot += cot(t, q) * L2[t].imag
    lhs = tot / (2 * q)
    d = st['d']
    rhs = float((np.sign(d) / 2 - d.astype(np.float64) / q).sum())
    print('  cot-reconstruction: lhs = %.4f  rhs = %.4f  diff = %.3e'
          % (lhs, rhs, abs(lhs - rhs)))
    # mass decomposition of |L2| over frequency ranges
    for (lo, hi) in ((1, 20), (20, 100), (100, 1000), (1000, q // 2)):
        w = sum(cot(t, q) * abs(L2[t]) for t in range(lo, hi))
        print('  sum cot*|L2(t)|, t in [%d,%d): %.2f' % (lo, hi, w))
    # decoupled vs consecutive: L2(1) vs F_G products
    print('  L2(1) = %.2f   |F_G(1)|^3-ish decoupled: F_G(1)F_G(-2)F_G(1) = %.3e'
          % (abs(L2[1]), abs(FG[1] * FG[-2 % q] * FG[1])))
    print('  -> decoupling/consecutiveness ratio at t=1: %.1f'
          % (abs(FG[1] * FG[q - 2] * FG[1]) / abs(L2[1])))
    # level-3 sample: L3(k,l) vs independent-gap model prediction
    d2 = st['d']
    def L3(k, l):
        return complex(sum(
            (np.exp(2j * math.pi * (k * d2[i + 1] + l * d2[i]) / q)
             for i in range(len(d2) - 1)), 0j))
    def Gh(t):
        return complex(sum((np.exp(2j * math.pi * t * int(gi) / q)
                            for gi in g), 0j)) / (n - 1)
    print('  L3 vs model n*Gh(k)Gh(l-k)Gh(-l):')
    for (k, l) in ((1, 1), (5, 3), (50, 30), (500, 300), (5000, 3000)):
        L = L3(k, l)
        model = (n - 2) * Gh(k) * Gh(l - k) * Gh(-l)
        print('   (k,l)=(%d,%d): |L3|=%.2f  |model|=%.2f  ratio=%.3f'
              % (k, l, abs(L), abs(model), abs(L) / max(abs(model), 1e-12)))
    return x, g, q, n, st

# ---------------------------------------------------------------- bounded-support majorants
def lp_majorant(q, K, side='upper', even_only=True, weights=None, xs=None):
    """1D trig majorant/minorant of 1_{x>0} on grid xs (default: even grid
    [-q,q]).  P(x) = c0 + sum_{k=1..K} c_k cos(2 pi k x/q) + s_k sin(2 pi k x/q).
    upper: P >= 1_{x>0}, P >= 0;  minimize sum_x w(x) P(x)  (weights = data)
    lower: 0 <= p <= 1_{x>0}; maximize sum_x w(x) p(x).
    Returns (coeffs, objective, eps_max)."""
    if xs is None:
        xs = np.arange(-(q - 1), q, 2) if even_only else np.arange(-(q - 1), q)
    if weights is None:
        weights = np.ones(len(xs))
    T = np.empty((len(xs), 2 * K + 1))
    T[:, 0] = 1.0
    for k in range(1, K + 1):
        T[:, k] = np.cos(2 * math.pi * k * xs / q)
        T[:, K + k] = np.sin(2 * math.pi * k * xs / q)
    ind = (xs > 0).astype(float)
    if side == 'upper':
        A = np.vstack([-T, -T])               # P>=1_{x>0} and P>=0
        b = np.concatenate([-ind, np.zeros(len(xs))])
        c = T.T @ weights                     # minimize sum_x w(x) P(x)
        res = linprog(c, A_ub=A, b_ub=b, bounds=[(-100, 100)] * (2 * K + 1),
                      method='highs')
        if not res.success:
            return None, None, None
        P = T @ res.x
        eps = float(np.max(P - ind))
        return res.x, float(res.fun), eps
    else:
        A = np.vstack([T, -T])
        b = np.concatenate([ind, np.zeros(len(xs))])   # p<=1_{x>0}, -p<=0
        c = -T.T @ weights
        res = linprog(c, A_ub=A, b_ub=b, bounds=[(-100, 100)] * (2 * K + 1),
                      method='highs')
        if not res.success:
            return None, None, None
        p = T @ res.x
        return res.x, float(-res.fun), float(np.max(ind - p))

def eval_P(coeffs, q, xvals):
    c0 = coeffs[0]
    K = (len(coeffs) - 1) // 2
    out = np.full(len(xvals), c0, dtype=np.float64)
    for k in range(1, K + 1):
        out += coeffs[k] * np.cos(2 * math.pi * k * xvals / q)
        out += coeffs[K + k] * np.sin(2 * math.pi * k * xvals / q)
    return out

def sandwich_bounds(x, g, q, Klist, n):
    d = np.diff(g.astype(np.int64))
    di = d[:-1]; dj = d[1:]                    # (d_i, d_{i+1}) pairs over i
    m = int(((di > 0) & (dj < 0)).sum())
    D = int(np.abs(d).max())                   # observed d-range
    qobs = 2 * D + 1                           # modulus matched to observed range
    xs = np.arange(-D, D + 1, 2)               # even grid over observed range
    w = np.zeros(len(xs))
    for v in di:
        j = np.searchsorted(xs, v)
        if 0 <= j < len(xs) and xs[j] == v:
            w[j] += 1.0
    print('  m =', m, ' targets: 2n/5 = %.1f, n/5 = %.1f, observed |d|<=%d,'
          ' q_obs = %d, full q = %d' % (2 * n / 5, n / 5, D, qobs, q))
    print('  (trig poly modulo q_obs; K = frequency support)')
    print('  K | U-bound | U-margin (2n/5-bound) | L-bound | L-margin (bound-n/5)')
    for K in Klist:
        cu, _, _ = lp_majorant(qobs, K, 'upper', weights=w, xs=xs)
        cl, _, _ = lp_majorant(qobs, K, 'lower', weights=w, xs=xs)
        if cu is None or cl is None:
            print('  %2d | LP failed' % K)
            continue
        Pu = eval_P(cu, qobs, di)
        Pl = eval_P(cl, qobs, di)
        boundU = float((Pu * eval_P(cu, qobs, -dj)).sum())
        boundL = float((Pl * eval_P(cl, qobs, -dj)).sum())
        print('  %2d | %8.1f | %9.2f | %8.1f | %9.2f'
              % (K, boundU, 2 * n / 5 - boundU, boundL, boundL - n / 5))
    # 1D defect curve
    print('  K | eps_upper(emp) | eps_lower(emp)')
    for K in Klist:
        cu, fu, eu = lp_majorant(qobs, K, 'upper', weights=w, xs=xs)
        cl, fl, el = lp_majorant(qobs, K, 'lower', weights=w, xs=xs)
        if cu is None:
            continue
        print('  %2d | %.4f | %.4f' % (K, eu, el))

    # the L3-type sums the sandwich error term needs, at modulus q_obs:
    print('  error terms = sum_i zeta_{qobs}^{k d_i + l d_{i+1}} for |k|,|l|<=K:')
    for K in (1, 4, 16):
        ww = 0.0
        cnt = 0
        for k in range(-K, K + 1):
            for l in range(-K, K + 1):
                s = np.exp(2j * math.pi * (k * di + l * dj) / qobs).sum()
                ww += abs(s)
                cnt += 1
        print('   K=%2d: mean |L3(k,l)| over %d freqs = %.1f  (n = %d)'
              % (K, cnt, ww / cnt, n))

def main():
    N = 2 ** 20
    x, g, q, n, st = mass_analysis(N)
    print()
    print('=== bounded-frequency-support sandwich on real G(N), N = %d ===' % N)
    sandwich_bounds(x, g, q, [1, 2, 4, 8, 16, 32, 64], n)

if __name__ == '__main__':
    main()
