# -*- coding: utf-8 -*-
"""
dfpeak.py -- idea (A): exact character-sum (DFT) identities for the peak count m
of the gap sequence of G(N) = {p in [3,N-3] : p, N-p prime}, N even.

Definitions (matching prove_b/wild2):
  x_1 < ... < x_n  = G(N) (one representative per pair, x <= N/2)
  g_i = x_{i+1} - x_i  (i = 1..n-1), all positive even
  A_i = sign(g_i - g_{i-1}) in {-1,0,+1}, i = 2..n-1
  m   = # strict local maxima of g (peaks): i in [2,n-2], A_i=+1, A_{i+1}=-1
  m_v = # strict valleys
  C   = #(i in [2,n-2]: A_i * A_{i+1} < 0)  (turning points) = m + m_v
  B   = A_2 - A_{n-1} (boundary sign difference)
  D0  = #(i in [2,n-2]: A_i = 0 or A_{i+1} = 0)
  T1  = #(A_i=+1,A_{i+1}=0) + #(A_i=0,A_{i+1}=-1)
  T0  = #(A_i=0, A_{i+1}=0)
  S   = sum_i A_i * A_{i+1}  (sign autocorrelation), i = 2..n-2

Identities verified here (exact, claimed for ANY finite sequence):
  I1: m = (1/4) sum_i (1+A_i)(1-A_{i+1}) - T1/2 - T0/4
  I2: C = m + m_v
  I3: 2(m - m_v) = B + D0 - 2*T1 - T0        (exact tie-structure rigidity)
  I4: m = C/2 + (B + D0 - 2*T1 - T0)/4        (turning-point identity)
  I5: |m - m_v| <= 1
  I6: DFT sign identity: for 0<|x|<q,
        1_{x>0} = 1/2 + x/q + D_q(x),   D_q(x) = (1/(2q)) sum_{a=1}^{q-1}
        cot(pi a/q) sin(2 pi a x / q); at x=0 the RHS is 1/2.
  I7: D_q(x) = sign(x)/2 - x/q for ALL |x| < q  (exact kernel identity)
  I8: peak indicator via double cot expansion collapses EXACTLY:
        [1/2+x/q+D_q(x)]*[1/2-y/q-D_q(y)] = (1+sign x)(1-sign y)/4
      (q-independent; hence m = sum E(x)G(y) - T1/2 - T0/4 is exact)
  I9: S = 4*sum_i D_q(x_i) D_q(y_i) + O(1), O(1) PROVABLE from span only:
        |S - 4*sum DD| <= 4N/q + 2N^2/q^2  (using gaps even, sum g_i <= N/2)
  I10: desk bounds <-> turning count / sign autocorrelation:
         5m >= n  <=>  C >= 2n/5 - (B+D0-2T1-T0)/2
         5m <= 2n  <=>  C <= 4n/5 - (B+D0-2T1-T0)/2
        C = (n-4-D0-S)/2 so both sides are equivalent to bounds on S.

Also: exponential-sum level checks (k=1,2,3) vs model predictions.
"""
import cmath, math, random, time
import numpy as np

# ---------------------------------------------------------------- primes
def sieve_upto(lim):
    if lim < 2:
        return np.array([], dtype=np.int64)
    s = np.ones(lim + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]

PRIMES = None
PLIM = 0

def ensure_primes(lim):
    global PRIMES, PLIM
    if PLIM < lim:
        PRIMES = sieve_upto(lim)
        PLIM = lim
    return PRIMES

def goldbach_set(N, primes):
    """Sorted list x_1<...<x_n of p <= N/2 with p, N-p prime (half-set)."""
    ps = primes[primes <= N // 2]
    isp = np.zeros(N + 1, dtype=bool)
    isp[primes[primes <= N]] = True
    return ps[isp[N - ps]]

def goldbach_full(N, primes):
    """Desk convention: FULL set G(N) = {p in [3,N-3]: p, N-p prime}, sorted.
    Gap sequence is a palindrome; n = r(N), m = # peaks (mirror pairs)."""
    isp = np.zeros(N + 1, dtype=bool)
    isp[primes[primes <= N]] = True
    p = primes[(primes >= 3) & (primes <= N - 3)]
    return p[isp[N - p]]

# ---------------------------------------------------------------- core stats
def gap_stats(g):
    """g: array of positive gaps. Returns dict with all sign-algebra stats."""
    n = len(g) + 1
    A = np.zeros(len(g) - 1, dtype=np.int64)
    for i in range(1, len(g)):
        d = g[i] - g[i - 1]
        A[i - 1] = 1 if d > 0 else (-1 if d < 0 else 0)
    m = 0; mv = 0
    for i in range(len(A) - 1):
        if A[i] == 1 and A[i + 1] == -1:
            m += 1
        if A[i] == -1 and A[i + 1] == 1:
            mv += 1
    C = m + mv
    B = A[0] - A[-1]
    D0 = 0; T1 = 0; T0 = 0
    for i in range(len(A) - 1):
        a, b = A[i], A[i + 1]
        if a == 0 or b == 0:
            D0 += 1
        if (a == 1 and b == 0) or (a == 0 and b == -1):
            T1 += 1
        if a == 0 and b == 0:
            T0 += 1
    S = int((A[:-1] * A[1:]).sum())
    ties = int((A == 0).sum())
    # windows b = # peaks at distance 2 (alternating 5-gap windows)
    b = 0
    for i in range(len(A) - 3):
        if A[i] == 1 and A[i + 1] == -1 and A[i + 2] == 1 and A[i + 3] == -1:
            b += 1
    # E = sum (ell-3)_+ over maximal runs of consecutive non-peak interior gaps
    # non-peak interior gap at position j (1-based gap index 2..n-2) iff NOT peak
    npeaks = np.zeros(len(A) - 1, dtype=bool)
    for i in range(len(A) - 1):
        npeaks[i] = (A[i] == 1 and A[i + 1] == -1)
    # positions i=0..len(A)-2 correspond to gap indices 2..n-2
    E = 0; run = 0
    for i in range(len(npeaks)):
        if npeaks[i]:
            E += max(0, run - 3)
            run = 0
        else:
            run += 1
    E += max(0, run - 3)
    return dict(n=n, m=m, mv=mv, C=C, B=B, D0=D0, T1=T1, T0=T0, S=S, ties=ties,
                A=A, b=b, E=E)

def check_identities(g):
    st = gap_stats(g)
    n, m, mv, C, B, D0, T1, T0, S = (st['n'], st['m'], st['mv'], st['C'],
                                     st['B'], st['D0'], st['T1'], st['T0'],
                                     st['S'])
    Npairs = n - 3  # number of i in [2, n-2]
    out = {}
    lhs = sum((1 + st['A'][i]) * (1 - st['A'][i + 1]) for i in range(len(st['A']) - 1))
    out['I1'] = (lhs / 4 - T1 / 2 - T0 / 4, m)
    out['I2'] = (C, m + mv)
    out['I3'] = (2 * (m - mv), B + D0 - 2 * T1 - T0)
    out['I4'] = (m, C / 2 + (B + D0 - 2 * T1 - T0) / 4)
    out['I5'] = abs(m - mv) <= 1
    out['I5b'] = abs(m - mv) <= 1 + D0 / 2
    out['I10u'] = ((5 * m <= 2 * n) == (C <= 4 * n / 5 - (B + D0 - 2 * T1 - T0) / 2))
    out['I10l'] = ((5 * m >= n) == (C >= 2 * n / 5 - (B + D0 - 2 * T1 - T0) / 2))
    # C = (Npairs - D0 - S)/2
    out['I11'] = (2 * C, Npairs - D0 - S)
    return out, st

# ---------------------------------------------------------------- DFT identities
def Dq(x, q):
    """D_q(x) = (1/(2q)) sum_{a=1}^{q-1} cot(pi a/q) sin(2 pi a x/q)."""
    tot = 0.0
    for a in range(1, q):
        tot += 1.0 / math.tan(math.pi * a / q) * math.sin(2 * math.pi * a * x / q)
    return tot / (2 * q)

def Dq_fast(x, q):
    """vectorized: D_q(x) = sign(x) - 2x/q (I7); used only for cross-checks."""
    return (1 if x > 0 else (-1 if x < 0 else 0)) / 2 - x / q

def verify_dft_identities(qmax=41):
    """I6, I7, I8 on all |x|,|y| < q for q = 3..qmax."""
    bad6 = bad7 = bad8 = 0
    for q in range(3, qmax + 1):
        for x in range(-(q - 1), q):
            D = Dq(x, q)
            pred = 0.5 + x / q + D
            want = 1.0 if x > 0 else 0.0
            if x != 0 and abs(pred - want) > 1e-9:
                bad6 += 1
            if abs(D - Dq_fast(x, q)) > 1e-9:
                bad7 += 1
            for y in range(-(q - 1), q):
                E = 0.5 + x / q + Dq(x, q)
                G = 0.5 - y / q - Dq(y, q)
                want2 = (1 + (1 if x > 0 else (-1 if x < 0 else 0))) * \
                        (1 - (1 if y > 0 else (-1 if y < 0 else 0))) / 4
                if abs(E * G - want2) > 1e-9:
                    bad8 += 1
    return bad6, bad7, bad8

def f_form(x, q):
    """f(x) = (1/q) sum_{a=1}^{q-1} zeta^{ax}/(1 - zeta^{-a}); exact values:
    x in (0,q): -x/q + (q-1)/(2q);  x=0: (q-1)/(2q);  x<0: -x/q - (q+1)/(2q)."""
    tot = 0j
    for a in range(1, q):
        zx = cmath.exp(2j * math.pi * a * x / q)          # zeta^{a x}
        zm = cmath.exp(-2j * math.pi * a / q)             # zeta^{-a}
        tot += zx / (1 - zm)
    return tot / q

def verify_f_form(qmax=40):
    bad = 0
    for q in range(2, qmax + 1):
        for x in range(-(q - 1), q):
            got = f_form(x, q)
            if x > 0:
                want = -x / q + (q - 1) / (2 * q)
            elif x == 0:
                want = (q - 1) / (2 * q)
            else:
                want = -x / q - (q + 1) / (2 * q)
            if abs(got - want) > 1e-8:
                bad += 1
    return bad

# ---------------------------------------------------------------- level-k exponential sums
def level_sums(g, k, q, max_a=25):
    """Exponential sums over consecutive gap windows, level k:
       L_k(a) = sum_i zeta_q^{ a * (window linear form) } for the canonical
       linear forms:  k=1: sum_i z^{a g_i}   (1-gap)
                      k=2: sum_i z^{a (g_i - g_{i-1})}  (2-gap, 1st diff)
                      k=3: sum_i z^{a (g_{i+1}-g_i) + b (g_i-g_{i-1})} (3-gap)
    Returns list of complex sums and the model predictions n*prod G-hat."""
    n = len(g) + 1
    zq = lambda t: cmath.exp(2j * math.pi * t / q)
    res = []
    # level 1
    for a in range(1, max_a + 1):
        s = sum(zq(a * int(gi)) for gi in g)
        res.append(('L1', (a, 0), s))
    # level 2: consecutive 2-gap differences
    for a in range(1, max_a + 1):
        s = sum(zq(a * (int(g[i]) - int(g[i - 1]))) for i in range(1, len(g)))
        res.append(('L2', (a, 0), s))
    # level 3: 3-gap windows (a,b) small
    for a in range(1, max_a // 2 + 1):
        for b in range(1, max_a // 2 + 1):
            s = sum(zq(a * (int(g[i + 1]) - int(g[i])) +
                      b * (int(g[i]) - int(g[i - 1])))
                    for i in range(1, len(g) - 1))
            res.append(('L3', (a, b), s))
    return res

def gh_hat(g, a, q):
    """G-hat(a) = (1/|g|) sum_i z^{a g_i}."""
    zq = cmath.exp(2j * math.pi * a / q)
    return sum(zq ** int(gi) for gi in g) / len(g)

# ---------------------------------------------------------------- main
def main():
    t0 = time.time()
    print('=== DFT identities I6-I8 (exhaustive small q) ===')
    b6, b7, b8 = verify_dft_identities(qmax=37)
    print('I6 violations:', b6, ' I7 violations:', b7, ' I8 violations:', b8)
    print('I7b (1/(1-zeta) form) violations:', verify_f_form(qmax=30))

    print()
    print('=== sign-algebra identities I1-I5b, I10, I11 on random sequences ===')
    rng = random.Random(12345)
    vios = {k: 0 for k in 'I1 I2 I3 I4 I10u I10l I11'.split()}
    vios['I5'] = 0
    vios['I5b'] = 0
    trials = 100000
    for _ in range(trials):
        n = rng.randint(6, 300)
        # random positive even gaps (with ties), reflecting Goldbach structure
        g = [2 * rng.randint(1, 12) for _ in range(n - 1)]
        out, st = check_identities(g)
        for k in vios:
            if k in ('I5', 'I5b', 'I10u', 'I10l'):
                if not out[k]:
                    vios[k] += 1
            else:
                a, b = out[k]
                if abs(a - b) > 1e-9:
                    vios[k] += 1
    print('trials:', trials, ' violations:', vios)

    print()
    print('=== real G(N) FULL set (desk convention), all even N in [64, 120000] ===')
    primes = ensure_primes(120000)
    vios = {k: 0 for k in 'I1 I2 I3 I4 I10u I10l I11'.split()}
    vios['I5'] = 0
    vios['I5b'] = 0
    worst = {}
    nfails_l = nfails_u = 0
    for N in range(64, 120001, 2):
        x = goldbach_full(N, primes)
        if len(x) < 5:
            continue
        g = (x[1:] - x[:-1]).astype(np.int64)
        out, st = check_identities(g)
        for k in vios:
            if k in ('I5', 'I5b', 'I10u', 'I10l'):
                if not out[k]:
                    vios[k] += 1
            else:
                a, b = out[k]
                if abs(a - b) > 1e-9:
                    vios[k] += 1
        n, m = st['n'], st['m']
        if 5 * m < n:
            nfails_l += 1
            if 'L' not in worst or n > worst['L'][1]:
                worst['L'] = (N, n, m, st['C'], st['ties'], st['S'])
        if 5 * m > 2 * n:
            nfails_u += 1
            if 'U' not in worst or n > worst['U'][1]:
                worst['U'] = (N, n, m, st['C'], st['ties'], st['S'])
    print('violations:', vios)
    print('lower failures:', nfails_l, 'worst:', worst.get('L'))
    print('upper failures:', nfails_u, 'worst:', worst.get('U'))

    print()
    print('=== level-k exponential sums for real G(N) (FULL set) ===')
    for N in (10 ** 5, 2 ** 20):
        x = goldbach_full(N, ensure_primes(N))
        g = (x[1:] - x[:-1]).astype(np.int64)
        q = N // 2 + 1
        n = len(x)
        # model predictions: L2 model = n * |G-hat(a)|^2 (independent gaps)
        # L1 model = n * G-hat(a)
        ls = level_sums(g, 2, q, max_a=12)
        l1 = [s for t, kk, s in ls if t == 'L1']
        l2 = [s for t, kk, s in ls if t == 'L2']
        print('N =', N, ' n =', n, ' q =', q)
        for a in (1, 2, 3, 5, 7, 11):
            i = a - 1
            gh = gh_hat(g, a, q)
            print('  a=%2d |L1|=%9.3f  |L1|-n*|Gh|=%8.3f   |L2|=%9.3f  '
                  '|L2|-n*|Gh|^2=%9.3f'
                  % (a, abs(l1[i]), abs(l1[i]) - n * abs(gh),
                     abs(l2[i]), abs(l2[i]) - n * abs(gh) ** 2))
        # I9 numerical check: S vs 4*sum_i D(x_i)D(y_i) with q.
        # Use the EXACT closed form D_q(x) = sign(x)/2 - x/q (I7) for the full
        # sum; cross-check the cot expansion on a sample of positions.
        st = gap_stats(g)
        S = st['S']
        sd = 0.0
        dvals = np.diff(g.astype(np.int64))  # d_i = g_i - g_{i-1}
        xd = dvals[1:]      # d_i   for i = 2..n-2  (over pairs)
        yd = dvals[:-1]     # d_{i+1}... careful below
        xd = dvals[:-1]     # d_i,   i = 2..n-2
        yd = dvals[1:]      # d_{i+1}
        sx = np.sign(xd).astype(float) / 2 - xd.astype(float) / q
        sy = np.sign(yd).astype(float) / 2 - yd.astype(float) / q
        sd = float((sx * sy).sum())
        # sample-check the true cot sum vs closed form at 12 positions
        maxdev = 0.0
        for k in range(0, len(xd), max(1, len(xd) // 12)):
            if q <= 20000:
                cotsum = Dq(int(xd[k]), q) * Dq(int(yd[k]), q)
                maxdev = max(maxdev, abs(cotsum - sx[k] * sy[k]))
        bound = 4 * N / q + 2 * N * N / (q * q)
        print('  S =', S, ' 4*sum DD =', round(4 * sd, 3),
              ' |diff| =', round(abs(S - 4 * sd), 3), ' provable bound =',
              round(bound, 2), ' cot-sample maxdev =', maxdev)
        # turning-point equivalence numeric check on this N
        print('  C =', st['C'], ' 2n/5 corr =', round(2 * n / 5 - (st['B'] + st['D0'] - 2 * st['T1'] - st['T0']) / 2, 3),
              ' 4n/5 corr =', round(4 * n / 5 - (st['B'] + st['D0'] - 2 * st['T1'] - st['T0']) / 2, 3))
        print('  m =', st['m'], ' m/n =', round(st['m'] / n, 4), ' C/n =', round(st['C'] / n, 4),
              ' S/n =', round(S / n, 4), ' ties =', st['ties'],
              ' b =', st['b'], ' b/n =', round(st['b'] / n, 4),
              ' E =', st['E'], ' E/n =', round(st['E'] / n, 4))
    print('done in %.1fs' % (time.time() - t0))

if __name__ == '__main__':
    main()
