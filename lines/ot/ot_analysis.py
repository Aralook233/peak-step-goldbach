"""
hpe-ot -- optimal-transport distance between the real Goldbach gap-order law
(G(N) sign word) and the exchangeable (Eulerian) model, plus adversarial benchmarks.

Conventions (verbatim from census3/ref.py and paper/main_en.tex):
  G(N) = full symmetric set of odd primes p<N with (N-p) prime, sorted s_1<...<s_n.
  gaps g_i = s_{i+1}-s_i (i=1..n-1);  d_i = g_i - g_{i-1} (i=2..n-1);
  A_i = sgn(d_i) in {-1,0,+1};  peak = i with A_i=+1,A_{i+1}=-1;
  m = #peaks;  S = sum_i A_i A_{i+1};  E_N = S + (n-3)/3.

OT setup (the "right" one):
  empirical measure = length-k subwords of the SIGN WORD A over {+,-,0};
  model = Eulerian (exchangeable) descent-word distribution of a uniform permutation,
          exact, flip-reverse symmetric (matches the palindrome antisymmetry);
  cost = earth-mover with ADJACENT-PATTERN cost = Hamming / path metric on the
         ordered alphabet {- < 0 < +} (adjacent symbols distance 1).
  Primary alphabet {+,-}: ties (d_i=0) are DROPPED -- they are a discreteness
  artifact (even-integer gaps, ~2%, absorbed exactly by the M=m+W tie identity),
  NOT part of the order structure the exchangeability statement is about.
"""
import numpy as np
import math
from itertools import permutations
from scipy.optimize import linprog

# ----------------------------------------------------------------------------
# 1. primes
# ----------------------------------------------------------------------------
def sieve(nmax):
    isp = np.ones(nmax + 1, dtype=bool)
    isp[:2] = False
    for i in range(2, int(nmax ** 0.5) + 1):
        if isp[i]:
            isp[i * i::i] = False
    return isp

# ----------------------------------------------------------------------------
# 2. sign word of G(N)
# ----------------------------------------------------------------------------
def sign_word(N, primes, isprime):
    half = N // 2
    p = primes[primes < half]
    L = p[isprime[N - p]]            # lower-half primes with N-p prime
    S = np.concatenate([L, N - L[::-1]])   # full symmetric set, sorted
    n = len(S)
    g = np.diff(S)                   # gaps (n-1)
    d = np.diff(g)                   # 2nd differences (n-2)
    A = np.sign(d).astype(np.int8)   # sign word {-1,0,+1}, length n-2
    return n, g, d, A

def m_S(A, n):
    m = int(np.sum((A[:-1] == 1) & (A[1:] == -1)))
    S = int(np.sum(A[:-1].astype(np.int64) * A[1:].astype(np.int64)))
    return m, S

# ----------------------------------------------------------------------------
# 3. pattern histograms
# ----------------------------------------------------------------------------
def pattern_hist(A, k, alpha):
    """alpha in {2,3}: 2 = {+,-} (ties dropped), 3 = {+,-,0}."""
    if alpha == 2:
        B = A[A != 0]
        code = (B == 1).astype(np.int64)          # + -> 1, - -> 0
        if len(code) < k:
            return None, 0
        w = np.lib.stride_tricks.sliding_window_view(code, k)
        powers = (1 << np.arange(k - 1, -1, -1)).astype(np.int64)
        ids = w @ powers
        hist = np.bincount(ids, minlength=1 << k).astype(np.float64)
        return hist / hist.sum(), len(code)
    else:
        code = (A + 1).astype(np.int64)           # - -> 0, 0 -> 1, + -> 2
        if len(code) < k:
            return None, 0
        w = np.lib.stride_tricks.sliding_window_view(code, k)
        powers = (3 ** np.arange(k - 1, -1, -1)).astype(np.int64)
        ids = w @ powers
        hist = np.bincount(ids, minlength=3 ** k).astype(np.float64)
        return hist / hist.sum(), len(code)

# ----------------------------------------------------------------------------
# 4. Eulerian (exchangeable) descent-word distribution, exact
# ----------------------------------------------------------------------------
def eulerian_dist(k, alpha):
    if alpha == 2:
        npat = 1 << k
        hist = np.zeros(npat)
        nperm = k + 1
        for perm in permutations(range(nperm)):
            code = 0
            for i in range(nperm - 1):
                code = (code << 1) | (1 if perm[i + 1] > perm[i] else 0)
            hist[code] += 1.0
        return hist / math.factorial(nperm)
    else:
        # {+,-,0}: model has NO ties (continuous gaps) -> mass only on {+,-} subcube
        hist2 = eulerian_dist(k, 2)
        hist = np.zeros(3 ** k)
        # map base-2 code to base-3 with digits in {0,2} (+ -> 2, - -> 0)
        for c2 in range(1 << k):
            c3 = 0
            for i in range(k):
                bit = (c2 >> (k - 1 - i)) & 1
                c3 = c3 * 3 + (2 if bit else 0)
            hist[c3] = hist2[c2]
        return hist

# ----------------------------------------------------------------------------
# 5. OT (earth mover) with adjacent-pattern cost, exact LP
# ----------------------------------------------------------------------------
def _cost_matrix(alpha, k):
    npat = alpha ** k
    cost = np.zeros((npat, npat))
    for i in range(npat):
        di = _digits(i, alpha, k)
        for j in range(i + 1, npat):
            dj = _digits(j, alpha, k)
            c = sum(abs(di[t] - dj[t]) for t in range(k))
            cost[i, j] = cost[j, i] = c
    return cost

def _digits(x, base, k):
    ds = [0] * k
    for t in range(k - 1, -1, -1):
        ds[t] = x % base
        x //= base
    return ds

_CACHE = {}
def w1(mu, nu, alpha, k):
    key = (alpha, k)
    if key not in _CACHE:
        _CACHE[key] = _cost_matrix(alpha, k)
    cost = _CACHE[key]
    npat = len(mu)
    n = npat * npat
    Aeq = np.zeros((2 * npat, n))
    beq = np.zeros(2 * npat)
    for i in range(npat):
        Aeq[i, i * npat:(i + 1) * npat] = 1.0
        beq[i] = mu[i]
    for j in range(npat):
        Aeq[npat + j, j::npat] = 1.0
        beq[npat + j] = nu[j]
    Aeq = Aeq[:-1]; beq = beq[:-1]            # drop one redundant equality
    res = linprog(cost.ravel(), A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs')
    return res.fun

# ----------------------------------------------------------------------------
# 6. templates (adversarial words)
# ----------------------------------------------------------------------------
def template_dist(name, k, alpha):
    """Deterministic sign-word template -> its length-k pattern distribution."""
    if alpha == 2:
        npat = 1 << k
        hist = np.zeros(npat)
        if name == 'alternation':
            # + - + - ... : two patterns
            c1 = 0; c2 = 0
            for i in range(k):
                bit1 = (i % 2 == 0)
                bit2 = (i % 2 == 1)
                c1 = (c1 << 1) | bit1
                c2 = (c2 << 1) | bit2
            hist[c1] = 0.5; hist[c2] = 0.5
        elif name == 'ramp':
            c = 0
            for i in range(k):
                c = (c << 1) | 1
            hist[c] = 1.0
        return hist
    else:
        npat = 3 ** k
        hist = np.zeros(npat)
        if name == 'alternation':
            c1 = 0; c2 = 0
            for i in range(k):
                d1 = 2 if (i % 2 == 0) else 0     # + -> 2, - -> 0
                d2 = 0 if (i % 2 == 0) else 2
                c1 = c1 * 3 + d1
                c2 = c2 * 3 + d2
            hist[c1] = 0.5; hist[c2] = 0.5
        elif name == 'flat':
            hist[0] = 1.0                          # all 0 (ties)
        elif name == 'ramp':
            c = 0
            for i in range(k):
                c = c * 3 + 2
            hist[c] = 1.0
        return hist

# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------
def main():
    Nmax = 1 << 27
    print(f"sieving up to {Nmax} ...", flush=True)
    isprime = sieve(Nmax)
    primes = np.nonzero(isprime[3::2])[0] * 2 + 3     # odd primes >= 3
    print(f"done: {len(primes)} primes", flush=True)

    Ns = [1 << j for j in range(16, 28)]

    # Eulerian model distributions
    P_E = {k: eulerian_dist(k, 2) for k in (2, 3, 4, 5, 6)}

    print("\n=== per-N statistics (alphabet {+,-}, ties dropped) ===")
    rows = []
    for N in Ns:
        n, g, d, A = sign_word(N, primes, isprime)
        m, S = m_S(A, n)
        E = S + (n - 3) / 3.0
        ties = int(np.sum(A == 0))
        w = {}
        for k in (2, 3, 4, 5, 6):
            mu, L = pattern_hist(A, k, 2)
            w[k] = w1(mu, P_E[k], 2, k)
        rows.append(dict(N=N, n=n, m=m, S=S, E=E, ties=ties,
                         mn=m / n, En=E / n, w=w))
        print(f"N=2^{int(math.log2(N)):2d}  n={n:7d}  m/n={m/n:.5f}  "
              f"E_N/n={E/n:+.5f}  ties%={100*ties/(n-2):.2f}  "
              f"W1(k2)={w[2]:.5f}  W1(k3)={w[3]:.5f}  W1(k4)={w[4]:.5f}  "
              f"W1(k5)={w[5]:.5f}  W1(k6)={w[6]:.5f}", flush=True)

    # --- scaling fits ---
    print("\n=== scaling fit: log W1 = log C - alpha * log n ===")
    lnn = np.array([math.log(r['n']) for r in rows])
    fit = {}
    for k in (2, 3, 4, 5, 6):
        y = np.array([math.log(r['w'][k]) for r in rows])
        a, b = np.polyfit(lnn, y, 1)     # y = a*x + b -> a = -alpha
        alpha = -a
        resid = y - (a * lnn + b)
        r2 = 1 - np.sum(resid ** 2) / np.sum((y - y.mean()) ** 2)
        fit[k] = (alpha, b, r2)
        print(f"  k={k}: alpha={alpha:.3f}  (log C={b:.3f})  R^2={r2:.4f}")

    # W1 * sqrt(n) table (should be ~const if alpha=1/2)
    print("\n=== W1 * sqrt(n)  (const <-> alpha=1/2) ===")
    for k in (2, 3, 4, 5):
        vals = [r['w'][k] * math.sqrt(r['n']) for r in rows]
        print(f"  k={k}: " + " ".join(f"{v:.3f}" for v in vals))

    # --- adversarial benchmark ---
    print("\n=== adversarial benchmark: W1(real, template) vs W1(real, Eulerian) ===")
    bench_Ns = [1 << 16, 1 << 20, 1 << 24, 1 << 27]
    for alpha in (2, 3):
        for N in bench_Ns:
            n, g, d, A = sign_word(N, primes, isprime)
            line = f"  alpha={alpha} N=2^{int(math.log2(N)):2d}: "
            for k in (3, 5):
                mu, L = pattern_hist(A, k, alpha)
                if mu is None:
                    line += f"k{k}=NA "
                    continue
                PE = eulerian_dist(k, alpha)
                w_exch = w1(mu, PE, alpha, k)
                parts = [f"exch={w_exch:.4f}"]
                for tmpl in ('alternation', 'flat', 'ramp'):
                    if alpha == 2 and tmpl == 'flat':
                        continue
                    tm = template_dist(tmpl, k, alpha)
                    parts.append(f"{tmpl}={w1(mu, tm, alpha, k):.4f}")
                line += f"k{k}[" + " ".join(parts) + "]  "
            print(line, flush=True)

    # reference: W1(Eulerian, template) = theta(1)
    print("\n=== reference W1(Eulerian, template) ===")
    for alpha in (2, 3):
        for k in (3, 5):
            PE = eulerian_dist(k, alpha)
            parts = []
            for tmpl in ('alternation', 'flat', 'ramp'):
                if alpha == 2 and tmpl == 'flat':
                    continue
                tm = template_dist(tmpl, k, alpha)
                parts.append(f"{tmpl}={w1(PE, tm, alpha, k):.4f}")
            print(f"  alpha={alpha} k={k}: " + " ".join(parts))

    # save rows
    import json
    out = []
    for r in rows:
        out.append(dict(N=r['N'], n=r['n'], m=r['m'], S=r['S'], E_N=r['E'],
                        ties=r['ties'], mn=r['mn'], En=r['En'],
                        W1={str(k): r['w'][k] for k in r['w']}))
    with open(r'F:\GoldBach\hpe_work\ot\ot_rows.json', 'w') as f:
        json.dump(dict(rows=out, fit={str(k): list(fit[k]) for k in fit}), f, indent=1)
    print("\nsaved ot_rows.json")

if __name__ == '__main__':
    main()
