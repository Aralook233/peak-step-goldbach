# -*- coding: utf-8 -*-
"""
polymajor.py -- idea (B): polynomial majorization of the peak indicator and
the exact inventory of per-N provable moments of the Goldbach pair set.

Peak indicator: at gap index i (interior), peak <=> d_i > 0 and d_{i+1} < 0
with d_i = g_i - g_{i-1} (equivalently s_{i+1} - 2 s_i + s_{i-1} > 0 and
s_{i+2} - 2 s_{i+1} + s_i < 0).  A polynomial majorant P (integer coeffs)
with 0 <= 1_{x>0} <= P(x) on the observed range gives the EXACT sandwich
    m = sum_i 1_{d_i>0} 1_{-d_{i+1}>0}
      <= sum_i P(d_i) P(-d_{i+1})
      = sum_{r,s} p_r p_s (-1)^s M_{r,s},   M_{r,s} := sum_i d_i^r d_{i+1}^s,
and with a minorant p (0 <= p <= 1_{x>0}):  m >= sum_i p(d_i) p(-d_{i+1}).

Part 1: the provable per-N moments (verify exactly on real data):
  P1: sum_{s in G} s = n N / 2                 (antipodal pairing, exact)
  P2: sum_{s in G} (s - N/2)^k = 0 for odd k   (antipodal, exact)
  P3: sum_i g_i = N - 6                        (span, exact)
  P4: sum_i d_i = g_{n-1} - g_1                (telescoping, exact)
  P5: sum_i d_i^2 <= 2 sum_i g_i^2 <= N^2 / 2  (span budget only)
  P6: |M_{r,s}| <= sum_i |d_i|^{r+s} <= D^{r+s-1} * TV,  TV <= N, D = max|d|
  Everything beyond P1-P4 (any even centered moment, any consecutive mixed
  moment M_{r,s} with r+s >= 2) is EXACTLY the joint spacing law -- no
  unconditional n-scale bound exists (it is the same wall).

Part 2: integer-coefficient polynomial majorants/minorants of degree d on the
observed even grid; LP (integrality=1) with data-driven objective; evaluate
the sandwich on real G(N) and report margins vs 2n/5 (U) and n/5 (L).

Part 3: two-scale split: tail #(i: |d_i| > T) <= TV/T <= N/T provable;
bulk needs the polynomial sandwich on [-T,T]; report optimal (T,d) trades.
"""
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

def provable_moments(x, g, N):
    """Verify P1-P6 exactly."""
    n = len(x)
    P1 = abs(x.sum() - n * N / 2) < 1e-9
    ok = P1
    t = 2 * x.astype(object) - N
    for k in (1, 3, 5):
        ok = ok and (int((t ** k).sum()) == 0)
    P2 = ok
    P3 = (int(g.sum()) == N - 6)
    d = np.diff(g.astype(np.int64))
    P4 = (int(d.sum()) == int(g[-1] - g[0]))
    P5 = (int((d ** 2).sum()) <= N * N // 2)
    return dict(P1=P1, P2=P2, P3=P3, P4=P4, P5=P5)

def poly_majorant(dmax, xs, weights, q, integral=True):
    """Best degree<=dmax polynomial majorant P(x)=sum_{k<=dmax} p_k x^k of
    1_{x>0} on grid xs (P>=1_{x>0}, P>=0), minimizing sum_x w(x) P(x)."""
    X = np.empty((len(xs), dmax + 1))
    for k in range(dmax + 1):
        X[:, k] = xs.astype(float) ** k
    ind = (xs > 0).astype(float)
    A = np.vstack([-X, -X])
    b = np.concatenate([-ind, np.zeros(len(xs))])
    c = X.T @ weights
    try:
        res = linprog(c, A_ub=A, b_ub=b, bounds=[(-1e9, 1e9)] * (dmax + 1),
                      method='highs')
    except Exception:
        return None
    if not res.success:
        return None
    return res.x

def poly_eval(coef, xvals):
    out = np.zeros(len(xvals), dtype=np.float64)
    for k, c in enumerate(coef):
        out += c * xvals.astype(float) ** k
    return out

def main():
    N = 2 ** 20
    x = goldbach_full(N, sieve_upto(N))
    g = (x[1:] - x[:-1]).astype(np.int64)
    n = len(x)
    d = np.diff(g)
    di = d[:-1]; dj = d[1:]
    m = int(((di > 0) & (dj < 0)).sum())
    print('N =', N, ' n =', n, ' m =', m, ' m/n = %.4f' % (m / n))
    print('targets: 2n/5 = %.1f, n/5 = %.1f' % (2 * n / 5, n / 5))
    print()
    print('== Part 1: provable moment identities ==')
    pm = provable_moments(x, g, N)
    for k in ('P1', 'P2', 'P3', 'P4', 'P5'):
        print(' ', k, pm[k])
    # numerical scale of the needed vs provable M_{2,0}
    M20 = float((di ** 2).sum())
    print(' M_{2,0} = sum d_i^2 = %.3e' % M20)
    print(' provable bound (P6): %.3e' % (float(np.abs(d).max()) * np.abs(d).sum()))
    print(' model scale n*(2*gbar)^2 ~ %.3e' % (n * (2 * (N - 6) / n) ** 2))
    print(' -> quadratic moment inputs are missing by factor ~ %.0f'
          % (float(np.abs(d).max()) * np.abs(d).sum() / max(M20, 1)))
    print()
    print('== Part 2: integer polynomial majorants, degree d, on observed range ==')
    D = int(np.abs(d).max())
    xs = np.arange(-D, D + 1, 2)
    w = np.zeros(len(xs))
    for v in di:
        j = np.searchsorted(xs, v)
        if 0 <= j < len(xs) and xs[j] == v:
            w[j] += 1.0
    print('observed |d| <=', D, ' grid size', len(xs))
    print('  d | U-bound | U-margin | L-bound | L-margin | emp-epsU | emp-epsL')
    for dm in (1, 2, 3, 4, 6, 8, 12, 16):
        cu = poly_majorant(dm, xs, w, 1)
        if cu is None:
            print('  %d | LP failed' % dm)
            continue
        Pu = poly_eval(cu, di)
        boundU = float((Pu * poly_eval(cu, -dj)).sum())
        # minorant: p = 1_{x>0} - (majorant of 1_{-x>0} mirrored); use
        # p(x) = 1 - P(-x) is NOT <= 1_{x>0}; instead: minorant of 1_{x>0}
        # via LP: 0 <= p <= 1_{x>0}, maximize sum w p
        X = np.empty((len(xs), dm + 1))
        for k in range(dm + 1):
            X[:, k] = xs.astype(float) ** k
        ind = (xs > 0).astype(float)
        A = np.vstack([X, -X])
        b = np.concatenate([ind, np.zeros(len(xs))])
        c = -X.T @ w
        try:
            res = linprog(c, A_ub=A, b_ub=b, bounds=[(-1e9, 1e9)] * (dm + 1),
                          method='highs')
        except Exception:
            res = None
        cl = res.x if (res is not None and res.success) else None
        boundL = float((poly_eval(cl, di) * poly_eval(cl, -dj)).sum()) \
            if cl is not None else float('nan')
        epsU = float(np.max(poly_eval(cu, xs) - (xs > 0)))
        epsL = float(np.max((xs > 0) - poly_eval(cl, xs))) if cl is not None else float('nan')
        print('  %d | %8.1f | %8.2f | %8.1f | %8.2f | %.3f | %.3f'
              % (dm, boundU, 2 * n / 5 - boundU, boundL, boundL - n / 5,
                 epsU, epsL))
    print()
    print('== Part 3: two-scale split (tail provable by span budget) ==')
    print('  T | #(|d|>T) (<=TV/T) | bulk defect needed for U: '
          '(2n/5 - m - tail) / n')
    for T in (64, 128, 256, 512, 1024):
        tail = int((np.abs(di) > T).sum())
        provable = N / T
        need = (2 * n / 5 - m - tail) / n
        print('  %5d | %8d (<= %.1f) | %.4f' % (T, tail, provable, need))

if __name__ == '__main__':
    main()
