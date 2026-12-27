# -*- coding: utf-8 -*-
"""
route1_verify.py — Route ① (L-goldbach-hpe18v-peaks): weakest single-statistic
sufficient conditions for the two walls, for palindromic even gap sequences.

Definitions (desk convention, identical to newtool/dfpeak.py):
  N even; G(N) = {p in [3,N-3] : p, N-p prime} (full antipodal set), n = |G|,
  gaps g_1..g_{n-1}, d_i = g_i - g_{i-1} (i=2..n-1), A_i = sign(d_i),
  S = sum_{i=2}^{n-2} A_i A_{i+1}, C = #turnings (A_i A_{i+1} = -1),
  D0 = #(A_i=0 or A_{i+1}=0), B = A_2 - A_{n-1}, T1, T0 as in dfpeak.py,
  W = 3 - B + 2*T1 + T0.
  Walls (Thm 4 of newtool, exact): 5m <= 2n  <=>  S >= -3n/5 - W   (U)
                                   5m >= n   <=>  S <=  n/5 - W   (L)
  H2.3 (hpe_items): E_N := S + (n-3)/3 in [-4n/15 - 1 - W, 8n/15 - 1 - W].

Sections:
  A. palindromic structure: n even, g palindrome, d skew-symmetric,
     S = 2*S_half + P_k, P_k = -1_{d_k != 0}  (Lemma 1) — verified on all even
     N <= 120000 and at 2^20.
  B. wall equivalences (Thm 4) re-verified per N.
  C. exact counterexample families (alternation, unimodal) + their S, W, walls.
  D. DP over all palindromic even gap sequences, gaps in [2,M], small n:
     S-range certificates and gap-magnitude thresholds (with and without ties).
  E. re-signing impossibility certificates on real data (2^20): alternating and
     unimodal re-signings with the SAME |d|-sequence as G(2^20).
  F. candidate statistics on real data (2^16, 2^18, 2^20, 2^22): S, E_N, walls,
     margins, sum d^2, sum |d|, max|d|, maxgap, range, M_{1,1}, M_{1,3}, M_{2,0},
     M_{2,2}, C, D0, T, m.
  G. failure census (compute/failures_1e6.json): recompute each N exactly,
     confirm each failure violates exactly one wall via Thm 4.
"""
import json
import math
import sys
import numpy as np
from itertools import product

# ------------------------------------------------------------------ primes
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

def goldbach_full(N, primes):
    isp = np.zeros(N + 1, dtype=bool)
    isp[primes[primes <= N]] = True
    p = primes[(primes >= 3) & (primes <= N - 3)]
    return p[isp[N - p]]

# ------------------------------------------------------------------ stats
def gap_stats(g):
    """g: np.array of positive gaps. Full desk stats, matching dfpeak.py."""
    n = len(g) + 1
    A = np.zeros(len(g) - 1, dtype=np.int64)
    d = np.zeros(len(g) - 1, dtype=np.int64)
    for i in range(1, len(g)):
        dd = g[i] - g[i - 1]
        d[i - 1] = dd
        A[i - 1] = 1 if dd > 0 else (-1 if dd < 0 else 0)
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
    return dict(n=n, g=g, d=d, A=A, m=m, mv=mv, C=C, B=int(B), D0=D0,
                T1=T1, T0=T0, S=S, ties=ties,
                W=3 - int(B) + 2 * T1 + T0)

def walls(st):
    n, S, W = st['n'], st['S'], st['W']
    return dict(U=S >= -3 * n / 5 - W, L=S <= n / 5 - W,
                wallU=-3 * n / 5 - W, wallL=n / 5 - W,
                E=S + (n - 3) / 3,
                E_lo=-4 * n / 15 - 1 - W, E_hi=8 * n / 15 - 1 - W)

# ------------------------------------------------------------ Section A+B
def check_palindromic(N, primes):
    s = goldbach_full(N, primes)
    n = len(s)
    if n == 0:
        return None
    g = np.diff(s).astype(np.int64)
    st = gap_stats(g)
    ok_pal = bool(np.all(g == g[::-1]))
    ok_even = bool(np.all(g % 2 == 0))
    d = st['d']
    # skew-symmetry of d about the middle: d_i = -d_{n+1-i} (d has len n-2)
    ok_skew = bool(np.all(d == -d[::-1]))
    # Lemma 1: S = 2*S_half + P_k, k = n//2, S_half = sum_{i=2}^{k-1} A_i A_{i+1}
    k = n // 2
    A = st['A']
    # A has length n-2; index shift: A[j] corresponds to d_{j+2}
    # S_half = sum_{i=2}^{k-1} A_i A_{i+1}  ->  A[i-2]*A[i-1] for i=2..k-1
    Sh = 0
    for i in range(2, k):          # i up to k-1
        Sh += int(A[i - 2] * A[i - 1])
    dk = int(g[k] - g[k - 1]) if k >= 1 else 0
    Pk = -1 if dk != 0 else 0
    lemma1 = (st['S'] == 2 * Sh + Pk)
    # Thm 4 equivalences
    w = walls(st)
    eqU = ((5 * st['m'] <= 2 * n) == w['U'])
    eqL = ((5 * st['m'] >= n) == w['L'])
    # H2.3 exact equivalence: (U and L) <=> E in [E_lo, E_hi]
    h23 = (w['E'] >= w['E_lo'] - 1e-12) and (w['E'] <= w['E_hi'] + 1e-12)
    eqH23 = (h23 == (w['U'] and w['L']))
    return dict(ok_pal=ok_pal, ok_even=ok_even, ok_skew=ok_skew, lemma1=lemma1,
                eqU=eqU, eqL=eqL, eqH23=eqH23, n=n)

# ------------------------------------------------------------ Section C
def alternation_seq(k):
    """g = (2,4,2,4,...,2) palindromic, length 2k-1. d alternates +-2."""
    return np.array([2 + 2 * (i % 2) for i in range(2 * k - 1)], dtype=np.int64)

def unimodal_seq(k):
    """g = (2,4,...,2k-2, 2k, 2k-2,...,2), palindromic, length 2k-1."""
    g = list(range(2, 2 * k + 1, 2)) + list(range(2 * k - 2, 1, -2))
    return np.array(g, dtype=np.int64)

# ------------------------------------------------------------ Section D: DP
def dp_palindromic(M, k):
    """Enumerate all palindromic even gap sequences with gaps in [2,M], n=2k.
    Returns (minS, maxS, argmin_idx, argmax_idx, count_wallU_fail, count_wallL_fail).
    """
    vals = list(range(2, M + 1, 2))
    best_min = (10 ** 9, None)
    best_max = (-10 ** 9, None)
    tot = 0
    failU = failL = 0
    for half in product(vals, repeat=k):
        g = np.array(list(half) + list(half[-2::-1]), dtype=np.int64)
        st = gap_stats(g)
        tot += 1
        if st['S'] < best_min[0]:
            best_min = (st['S'], g.copy())
        if st['S'] > best_max[0]:
            best_max = (st['S'], g.copy())
        w = walls(st)
        if not w['U']:
            failU += 1
        if not w['L']:
            failL += 1
    return best_min, best_max, tot, failU, failL

# ------------------------------------------------------------ Section E
def resignings(g_data):
    """From a palindromic gap array g (length n-1), build the two re-signings
    with the same |d|-sequence. Returns (g_alt, g_uni) as gap arrays."""
    n = len(g_data) + 1
    k = n // 2
    d = np.zeros(n - 2, dtype=np.int64)
    for i in range(1, n - 1):
        d[i - 1] = g_data[i] - g_data[i - 1]       # d[i-1] = d_{i+1}
    c = np.abs(d).astype(np.int64)                  # c[i-1] = |d_{i+1}|
    # alternating signs, skew-symmetric: d'_j = c_j * (-1)^(j+1) for j=2..n-1
    dalt = np.zeros(n - 2, dtype=np.int64)
    duni = np.zeros(n - 2, dtype=np.int64)
    for j in range(2, n):                            # j-th d (j=2..n-1)
        idx = j - 2
        dalt[idx] = c[idx] * (1 if (j % 2 == 0) else -1)
        duni[idx] = c[idx] if j <= k else -c[idx]
    # integrate to palindromic positive gaps, minimal shift
    def integrate(dd):
        cum = np.concatenate(([0], np.cumsum(dd)))
        shift = 2 - int(cum.min())
        shift += shift % 2
        return cum + shift
    g_alt = integrate(dalt)
    g_uni = integrate(duni)
    return g_alt.astype(np.int64), g_uni.astype(np.int64), c

# ------------------------------------------------------------ Section F
def data_stats(N, primes):
    s = goldbach_full(N, primes)
    if len(s) == 0:
        return None
    g = np.diff(s).astype(np.int64)
    st = gap_stats(g)
    d = st['d']
    n = st['n']
    out = dict(N=N, n=n, m=st['m'], C=st['C'], D0=st['D0'], T=st['ties'],
               S=st['S'], W=st['W'])
    out['E'] = st['S'] + (n - 3) / 3
    out['wallU'] = -3 * n / 5 - st['W']
    out['wallL'] = n / 5 - st['W']
    out['sumd2'] = int((d ** 2).sum())
    out['sumabsd'] = int(np.abs(d).sum())
    out['maxabsd'] = int(np.abs(d).max())
    out['maxgap'] = int(g.max())
    out['range'] = int(g.max() - g.min())
    out['M11'] = int((d[:-1] * d[1:]).sum())
    out['M13'] = int((d[:-1] * d[1:] ** 3).sum())
    out['M31'] = int((d[:-1] ** 3 * d[1:]).sum())
    out['V11'] = int((np.abs(d[:-1]) * np.abs(d[1:])).sum())
    out['V13'] = int((np.abs(d[:-1]) * np.abs(d[1:]) ** 3).sum())
    out['V31'] = int((np.abs(d[:-1]) ** 3 * np.abs(d[1:])).sum())
    return out

# ================================================================== main
def main():
    LIM = 1 << 20
    primes = ensure_primes(LIM)
    print(f"primes up to {LIM}: {len(primes)}")

    # ---- A+B: structure + equivalences on all even N <= 120000
    viol = dict(pal=0, even=0, skew=0, lemma1=0, eqU=0, eqL=0, eqH23=0)
    cnt = 0
    Nmax = 120000
    for N in range(64, Nmax + 1, 2):
        r = check_palindromic(N, primes)
        if r is None:
            continue
        cnt += 1
        if not r['ok_pal']: viol['pal'] += 1
        if not r['ok_even']: viol['even'] += 1
        if not r['ok_skew']: viol['skew'] += 1
        if not r['lemma1']: viol['lemma1'] += 1
        if not r['eqU']: viol['eqU'] += 1
        if not r['eqL']: viol['eqL'] += 1
        if not r['eqH23']: viol['eqH23'] += 1
    print(f"[A+B] even N in [64,{Nmax}]: {cnt} with n>=1; violations {viol}")
    r20 = check_palindromic(1 << 20, primes)
    print(f"[A+B] 2^20: n={r20['n']}, pal={r20['ok_pal']}, even={r20['ok_even']}, "
          f"skew={r20['ok_skew']}, lemma1={r20['lemma1']}, eqU={r20['eqU']}, "
          f"eqL={r20['eqL']}, eqH23={r20['eqH23']}")

    # ---- C: counterexample families
    print("\n[C] counterexamples (exact):")
    for k in [6, 10, 20, 50]:
        for name, f in [("alternation", alternation_seq), ("unimodal", unimodal_seq)]:
            g = f(k)
            st = gap_stats(g)
            w = walls(st)
            print(f"  {name:11s} n={st['n']:3d} S={st['S']:5d} W={st['W']} "
                  f"C={st['C']:3d} D0={st['D0']}  U(S>={w['wallU']:.1f})={w['U']} "
                  f" L(S<={w['wallL']:.1f})={w['L']}")

    # ---- D: DP over palindromic even sequences
    print("\n[D] DP over ALL palindromic even gap sequences (gaps in [2,M]):")
    for M in [2, 4, 6, 8, 10]:
        for k in [4, 6, 8]:
            (mn, mng), (mx, mxg), tot, fU, fL = dp_palindromic(M, k)
            n = 2 * k
            print(f"  M={M:2d} n={n:2d} #seq={tot:7d} minS={mn:4d} maxS={mx:4d} "
                  f"U-fails={fU:7d} L-fails={fL:7d}")
            if M == 10 and k == 8:
                print(f"      argmin gaps: {list(mng)}")
                print(f"      argmax gaps: {list(mxg)}")

    # ---- E: re-signings on real data at 2^20
    print("\n[E] re-signings of real G(2^20) |d|-sequence:")
    N = 1 << 20
    s = goldbach_full(N, primes)
    g = np.diff(s).astype(np.int64)
    st = gap_stats(g)
    g_alt, g_uni, c = resignings(g)
    st_alt = gap_stats(g_alt)
    st_uni = gap_stats(g_uni)
    same_alt = bool(np.all(np.abs(st_alt['d']) == c))
    same_uni = bool(np.all(np.abs(st_uni['d']) == c))
    pal_alt = bool(np.all(g_alt == g_alt[::-1]))
    pal_uni = bool(np.all(g_uni == g_uni[::-1]))
    ev_alt = bool(np.all(g_alt % 2 == 0)) and bool((g_alt >= 2).all())
    ev_uni = bool(np.all(g_uni % 2 == 0)) and bool((g_uni >= 2).all())
    w0, wa, wu = walls(st), walls(st_alt), walls(st_uni)
    print(f"  data:     n={st['n']} S={st['S']}  D0={st['D0']}  "
          f"U(S>={w0['wallU']:.2f})={w0['U']}  L(S<={w0['wallL']:.2f})={w0['L']}")
    print(f"  alt-resig: n={st_alt['n']} S={st_alt['S']}  D0={st_alt['D0']}  "
          f"U={wa['U']}  L={wa['L']}  (pred S = -(n-3)+D0 = {-(st['n']-3)+st['D0']}) "
          f" same|d|={same_alt} pal={pal_alt} even+pos={ev_alt}")
    print(f"  uni-resig: n={st_uni['n']} S={st_uni['S']}  D0={st_uni['D0']}  "
          f"U={wu['U']}  L={wu['L']}  same|d|={same_uni} pal={pal_uni} even+pos={ev_uni}")
    # magnitude-condition stress: alternation with amplitude a satisfying
    #  sumd2 >= data-sumd2
    data_sumd2 = int((st['d'] ** 2).sum())
    a = max(2, int(math.ceil(math.sqrt(data_sumd2 / (st['n'] - 2)))))
    if a % 2: a += 1
    gA = np.array([2 + (a if i % 2 else 0) for i in range(st['n'] - 1)], dtype=np.int64)
    stA = gap_stats(gA)
    print(f"  amplitude-a alternation: a={a} sumd2={int((stA['d']**2).sum())} "
          f"(data {data_sumd2}) maxgap={int(gA.max())} (data {int(g.max())}) "
          f"S={stA['S']} U={walls(stA)['U']}")
    # same for unimodal with steps a (L-violator with sumd2 >= data sumd2)
    halfk = st['n'] // 2
    gU = np.array(list(range(a, a * (halfk + 1) + 1, a)) + list(range(a * (halfk - 1), a - 1, -a)),
                  dtype=np.int64)
    stU = gap_stats(gU)
    print(f"  amplitude-a unimodal : a={a} sumd2={int((stU['d']**2).sum())} "
          f"maxgap={gU.max()} S={stU['S']} L={walls(stU)['L']}")

    # ---- F: data tables
    print("\n[F] candidate statistics on real data:")
    hdr = (f"{'N':>7} {'n':>6} {'S/n':>8} {'E/n':>8} {'C/n':>7} {'D0/n':>7} "
           f"{'sumd2/n':>9} {'sum|d|/n':>9} {'max|d|':>7} {'maxgap':>7} "
           f"{'M11/n':>9} {'M11/V11':>9}")
    print(hdr)
    for NN in [1 << 16, 1 << 18, 1 << 20, 1 << 22]:
        ds = data_stats(NN, primes)
        if ds is None:
            continue
        print(f"{NN:>7} {ds['n']:>6} {ds['S']/ds['n']:>8.4f} {ds['E']/ds['n']:>8.4f} "
              f"{ds['C']/ds['n']:>7.4f} {ds['D0']/ds['n']:>7.4f} "
              f"{ds['sumd2']/ds['n']:>9.1f} {ds['sumabsd']/ds['n']:>9.1f} "
              f"{ds['maxabsd']:>7d} {ds['maxgap']:>7d} "
              f"{ds['M11']/ds['n']:>9.1f} {ds['M11']/ds['V11']:>9.4f}")
    ds = data_stats(1 << 20, primes)
    n = ds['n']
    w = dict(U_wall=ds['wallU'], L_wall=ds['wallL'], S=ds['S'], E=ds['E'],
             E_lo=-4 * n / 15 - 1 - ds['W'], E_hi=8 * n / 15 - 1 - ds['W'])
    print(f"\n  [F] 2^20 walls: S={w['S']} vs [U-wall {w['U_wall']:.2f}, "
          f"L-wall {w['L_wall']:.2f}];  marginU = (S - wallU)/n = "
          f"{(w['S']-w['U_wall'])/n:.4f};  marginL = (wallL - S)/n = "
          f"{(w['L_wall']-w['S'])/n:.4f}")
    print(f"  [F] 2^20 H2.3: E/n = {w['E']/n:.4f} vs window "
          f"[{w['E_lo']/n:.4f}, {w['E_hi']/n:.4f}];  "
          f"ratio_U = {(w['E']-w['E_lo'])/n:.4f} vs 0.2667 => "
          f"{0.2667/((w['E']-w['E_lo'])/n):.2f}x ;  "
          f"ratio_L = {(w['E_hi']-w['E'])/n:.4f} vs 0.5333 => "
          f"{0.5333/((w['E_hi']-w['E'])/n):.2f}x")

    # ---- G: failure census
    print("\n[G] failure census (compute/failures_1e6.json):")
    with open(r"F:\GoldBach\hpe_work\compute\failures_1e6.json") as fh:
        census = json.load(fh)
    print(f"  {len(census)} rows")
    bad = 0
    up = lo = 0
    wall_sits = []
    for row in census:
        Nv = row['N']
        sN = goldbach_full(Nv, primes)
        if len(sN) == 0:
            continue
        gN = np.diff(sN).astype(np.int64)
        stN = gap_stats(gN)
        wN = walls(stN)
        failU = (5 * stN['m'] > 2 * stN['n'])
        failL = (5 * stN['m'] < stN['n'])
        if (failU, failL) != (not wN['U'], not wN['L']):
            bad += 1
        if failU: up += 1
        if failL: lo += 1
        if (failU or failL) and stN['n'] >= 100:
            wall_sits.append((Nv, stN['n'], stN['m'], stN['S'], stN['W'],
                              wN['wallU'], wN['wallL'], failU, failL))
    print(f"  upper-fails(5m>2n): {up}, lower-fails(5m<n): {lo}, "
          f"Thm4-mismatch: {bad}")
    for row in wall_sits:
        print(f"    N={row[0]} n={row[1]} m={row[2]} S={row[3]} W={row[4]} "
              f"wallU={row[5]:.1f} wallL={row[6]:.1f} failU={row[7]} failL={row[8]}")

    # ---- G2: all even N <= 60000: verify wall statuses match desk failures
    # (sanity: any N with 5m>2n must have S < wallU, etc. -- already covered by eqU/eqL)

if __name__ == '__main__':
    main()
