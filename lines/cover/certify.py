# -*- coding: utf-8 -*-
"""
certify.py -- attack L-goldbach-hpe18v-peaks from small-moduli COVERING only.

Question: can the S-walls (S >= -3n/5 - W,  S <= n/5 - W) be certified using ONLY
  (i)   palindrome + even positive gaps + span <= N-6;
  (ii)  local admissibility: for every prime q, no two distinct elements of G(N)
        are both == 0 mod q (except the pin pair {q, N-q});
  (iii) the alternation q-regime / flat-h / Lambda-V lemmas.

Covering oracle = template/core.local_analysis (exact): a template T is IMPOSSIBLE
iff for some prime q <= Q the set T mod q covers ALL residue classes.  Used here
with Q = 47 (same as template).  Pins are handled exactly by the engine.
"""
import sys, json, itertools
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import (stats_from_gaps, offsets_from_gaps, wall_verdicts,
                  local_analysis, primes_upto, goldbach_full, is_prime_mr)
from math import gcd, isqrt, log

Q = 47
PS = primes_upto(Q)

def primorial(n):
    p = 1
    for q in PS:
        if q > n:
            break
        p *= q
    return p

def fast_killed(offsets, Qmax=Q):
    """First prime q<=Qmax with offsets covering Z/q (None if none). O(n*pi(Qmax))."""
    for q in primes_upto(Qmax):
        if q >= len(set(s % q for s in offsets)):
            if len(set(s % q for s in offsets)) == q:
                return q
    return None

def engine_ok(offsets):
    return local_analysis(offsets, Q)['verdict'] != 'IMPOSSIBLE'

# ------------------------------------------------------------------ 1. sanity

def real_stats(N):
    G = goldbach_full(N)
    if len(G) < 3:
        return None
    g = [G[i+1]-G[i] for i in range(len(G)-1)]
    st = stats_from_gaps(g)
    st['N'] = N
    st['wv'] = wall_verdicts(st)
    return st

def sanity():
    out, ok = [], True
    for N in (2**16, 2**18, 2**20):
        st = real_stats(N)
        wv = st['wv']
        out.append((N, st['n'], st['C'], st['S'], st['W'], st['D0'],
                    round(st['S']/st['n'], 4), round(st['C']/st['n'], 4),
                    wv['up_ok'], wv['lo_ok']))
        ok &= wv['up_ok'] and wv['lo_ok']
    fails_up, fails_lo = [], []
    for N in range(4, 2000, 2):
        st = real_stats(N)
        if st is None:
            continue
        if not st['wv']['up_ok']:
            fails_up.append(N)
        if not st['wv']['lo_ok']:
            fails_lo.append(N)
    return dict(ok=ok, table=out, fails_up=fails_up, fails_lo=fails_lo)

# ----------------------------------------------------- 2. alternation span costs

def alt_full_offsets(k, a, b):
    g = [a, b]*k + [a]
    return offsets_from_gaps(g)

def alt_run_offsets(k, a, b):
    g = [a, b]*(k+1)
    return offsets_from_gaps(g)

def min_span_table(kmax=11, amax=6000, kind='full'):
    rows = []
    for k in range(1, kmax+1):
        best = None
        for d in range(4, 2*amax, 2):
            if kind == 'full':
                span_lo = k*d + 2            # (k+1)a + k(d-a) = kd + a >= kd+2
            else:
                span_lo = (k+1)*d
            if best is not None and span_lo >= best[0]:
                break
            for a in range(2, d - 1, 2):
                b = d - a
                if b < 2:
                    continue
                offs = (alt_full_offsets if kind == 'full' else alt_run_offsets)(k, a, b)
                if fast_killed(offs) is None:
                    s = span_lo if kind == 'run' else k*d + a
                    if best is None or s < best[0]:
                        best = (s, a, b, d)
        rows.append((k, best))
    return rows

# ------------------------------------------------------------ 3. flat-run cost

def flat_min_h(nmax=24, hmax=60000):
    rows = []
    for n in range(3, nmax+1):
        best = None
        for h in range(2, hmax, 2):
            if fast_killed(offsets_from_gaps([h]*(n-1))) is None:
                best = h
                break
        rows.append((n, best))
    return rows

# ------------------------------------------------- 2b. pinned-run span costs

def run_possible(offsets, q):
    """Rigorous: a run inside a real G(N) can avoid the two classes {0, N mod q}
    with pin tolerance (1 element per class; N-q == q composite unless N == 2q, so
    at most one element of G(N) is ever == 0 mod q).  Possible iff either two
    distinct classes have multiplicity <= 1 (N not == 0 mod q), or one class has
    multiplicity <= 1 (choose N == 0 mod q so both avoided classes coincide).
    Hence provably impossible iff NO class has multiplicity <= 1."""
    m = {c: 0 for c in range(q)}
    for s in offsets:
        m[s % q] += 1
    return any(v <= 1 for v in m.values())

def run_possible_all(offsets, Qmax=Q):
    for q in primes_upto(Qmax):
        if not run_possible(offsets, q):
            return False
    return True

def min_span_run_pinned(kmax=20, amax=12000):
    """E_run_pinned(k): minimal span of an internal alternation run of 2k+2 gaps
    that is not provably impossible in any G(N) (pin-refined).  The span depends
    only on d; admissibility is a-independent, so a=2 (or 4) suffices."""
    rows = []
    for k in range(1, kmax+1):
        best = None
        for d in range(6, 2*amax, 2):
            if best is not None and (k+1)*d >= best[0]:
                break
            for a in (2, 4):
                b = d - a
                if b < 2 or b == a:
                    continue
                offs = alt_run_offsets(k, a, b)
                if run_possible_all(offs):
                    s = (k+1)*d
                    if best is None or s < best[0]:
                        best = (s, a, b, d)
                    break
        rows.append((k, best))
    return rows

# --------------------------------------------------- 4. adversary families

def u_family(k, a, b, c, dsep, mid, m):
    run = [a, b]*(k+1)
    cyc = run + [c, dsep]
    left = cyc * m
    g = left + [mid] + left[::-1]
    return g

def l_family(L, t, mid, m):
    hump = list(range(2, 2*L+2, 2)) + list(range(2*L-2, 0, -2))
    left = (hump + [t]) * m
    g = left + [mid] + left[::-1]
    return g

def scan_u(kmax=11, mmax=8):
    """U-violators: alternation cycles with tie-free 2-gap separators.
    mod-3 alignment (c == 0, mid == a, ds == 0 or a mod 3) prunes the search."""
    best = []
    for k, d in ((9, 2310), (10, 2310)):
        amax = min(d - 2, 60)
        for a in range(2, amax + 1, 2):
            b = d - a
            r3 = a % 3
            mids = tuple(m for m in (2, 4, 6, 8) if m % 3 == r3)
            win, mmaxr = 240, mmax
            cstart = b + 2 + ((6 - (b + 2) % 6) % 6)
            for mid in mids:
                for c in range(cstart, b + 2 + win, 6):
                    for m in range(1, mmaxr + 1):
                        for dsep in range(c + 2, c + 2 + win, 2):
                            if m >= 2 and dsep % 3 != 0:
                                continue
                            if m == 1 and dsep % 3 not in (0, r3):
                                continue
                            g = u_family(k, a, b, c, dsep, mid, m)
                            offs = offsets_from_gaps(g)
                            if fast_killed(offs) is not None or not engine_ok(offs):
                                continue
                            st = stats_from_gaps(g)
                            wv = wall_verdicts(st)
                            rec = dict(k=k, a=a, b=b, c=c, dsep=dsep, mid=mid, m=m,
                                       n=st['n'], C=st['C'], S=st['S'], W=st['W'],
                                       D0=st['D0'], span=st['span'],
                                       up_m=wv['up_margin'], lo_m=wv['lo_margin'])
                            if wv['up_margin'] > 0:
                                best.append(rec)
    # targeted unpinned candidates (large separators not in the window above)
    for (k, a, b, c, dsep, mid, m) in ((9, 8, 2302, 2310, 2316, 2, 1),
                                       (9, 8, 2302, 2310, 4620, 2, 1),
                                       (10, 880, 1430, 1474, 1680, 2, 1)):
        g = u_family(k, a, b, c, dsep, mid, m)
        offs = offsets_from_gaps(g)
        if fast_killed(offs) is None and engine_ok(offs):
            st = stats_from_gaps(g)
            wv = wall_verdicts(st)
            rec = dict(k=k, a=a, b=b, c=c, dsep=dsep, mid=mid, m=m,
                       n=st['n'], C=st['C'], S=st['S'], W=st['W'],
                       D0=st['D0'], span=st['span'],
                       up_m=wv['up_margin'], lo_m=wv['lo_margin'])
            if wv['up_margin'] > 0:
                best.append(rec)
    return best

def scan_l(Lmax=10, tmax=3000, mmax=6):
    best = []
    for L in range(2, Lmax+1):
        for t in range(4, tmax, 2):
            for mid in (2, 4, 6, 8):
                for m in range(1, mmax+1):
                    g = l_family(L, t, mid, m)
                    offs = offsets_from_gaps(g)
                    if fast_killed(offs) is not None or not engine_ok(offs):
                        continue
                    st = stats_from_gaps(g)
                    wv = wall_verdicts(st)
                    rec = dict(L=L, t=t, mid=mid, m=m, n=st['n'], C=st['C'],
                               S=st['S'], W=st['W'], D0=st['D0'], span=st['span'],
                               up_m=wv['up_margin'], lo_m=wv['lo_margin'])
                    if wv['lo_margin'] > 0:
                        best.append(rec)
    return best

# ------------------------------------------------------- 5. certificates + residuals

def kstar(N, E):
    k = 0
    for kk in range(1, len(E)):
        if E[kk] is not None and E[kk] <= N - 6:
            k = kk
    return k

def covU(n, N, E, D0=0):
    k = kstar(N, E)
    if k == 0:
        return n - 2
    return (n-2-D0)*(2*k)//(2*k+1) + 1

def covL(n, N):
    if N - 5 - n <= 0:
        return 0
    return (n-1)*(n-1)//(N-5-n) - 1

def residuals_table(Evec):
    rows = []
    for N in (2**16, 2**18, 2**20, 2**22):
        st = real_stats(N)
        n, C, S, W, D0 = st['n'], st['C'], st['S'], st['W'], st['D0']
        u = covU(n, N, Evec, D0)
        l = covL(n, N)
        wallU_C = (8*n - 15 + 5*W - 5*D0)//10   # C <= 4n/5 - 3/2 + W/2 - D0/2
        wallL_C = (2*n - 15 + 5*W + 9)//10      # C >= 2n/5 - 3/2 + W/2
        rows.append(dict(N=N, n=n, C=C, S=S, W=W, ratio=round(C/n, 4),
                         covU=u, wallU=wallU_C, RU=u-wallU_C,
                         covL=l, wallL=wallL_C, RL=wallL_C-l))
    return rows

# ------------------------------------------------------------------ main

def main():
    print('='*72)
    print('PART 1 -- sanity (walls on real G(N), census <= 2000)')
    s = sanity()
    print('ok =', s['ok'])
    for row in s['table']:
        print('  N=%7d n=%5d C=%5d S=%6d W=%2d D0=%3d S/n=%+.4f C/n=%.4f up=%s lo=%s' % row)
    print('  census upper failures <=2000:', s['fails_up'])
    print('  census lower failures <=2000: %d values' % len(s['fails_lo']), s['fails_lo'][:20])

    print('='*72)
    print('PART 2 -- exact minimal spans of admissible alternations (engine Q=47)')
    Ef = min_span_table(kmax=11, kind='full')
    Er = min_span_table(kmax=11, kind='run')
    print('  k  n=2k+2  E_full(span,a,b,d)         E_run(span,a,b,d)          (k+1)*prim(k+1)')
    for k in range(1, 12):
        f = Ef[k-1][1]
        r = Er[k-1][1]
        fs = ('%-5d (%d,%d) d=%d' % (f[0], f[1], f[2], f[3])) if f else 'NONE'
        rs = ('%-5d (%d,%d) d=%d' % (r[0], r[1], r[2], r[3])) if r else 'NONE'
        print('  %-3d %-7d  %-26s %-26s %d' % (k, 2*k+2, fs, rs, (k+1)*primorial(k+1)))
    print('  pin-refined internal-run costs (search <= amax) vs formula (k+1)*primorial(k+1):')
    Ep = min_span_run_pinned(kmax=12)
    Evecp = [None]*25
    for k in range(1, 25):
        Evecp[k] = (k+1)*primorial(k+1)          # exact: q | d for all q <= k+1; q=k+2 is pin-rescuable
    print('  search:', [(k, best[0] if best else None) for k, best in Ep])
    print('  formula:', [(k, (k+1)*primorial(k+1)) for k in range(1, 25)])
    print('  search==formula for k<=12:', all((best and best[0] == (k+1)*primorial(k+1))
          for k, best in Ep))

    print('='*72)
    print('PART 3 -- flat-run minimal admissible h (n elements, gap h)')
    for n, h in flat_min_h(18):
        print('  n=%2d  h_min=%s' % (n, h))

    print('='*72)
    print('PART 4a -- U-violators (alternation cycles, tie-free separators)')
    ub = scan_u(kmax=11, mmax=8)
    ub.sort(key=lambda r: -r['up_m'])
    for r in ub[:10]:
        print('  k=%2d m=%2d n=%3d C=%3d S=%5d span=%7d up_m=%7.2f lo_m=%7.2f'
              ' (a,b,c,ds,mid)=(%d,%d,%d,%d,%d) W=%d D0=%d'
              % (r['k'], r['m'], r['n'], r['C'], r['S'], r['span'],
                 r['up_m'], r['lo_m'], r['a'], r['b'], r['c'], r['dsep'], r['mid'],
                 r['W'], r['D0']))
    print('PART 4b -- L-violators (Lambda humps)')
    lb = scan_l(Lmax=10, tmax=3000, mmax=6)
    lb.sort(key=lambda r: -r['lo_m'])
    for r in lb[:10]:
        print('  L=%2d t=%4d m=%2d n=%3d C=%3d S=%5d span=%7d up_m=%7.2f lo_m=%7.2f W=%2d D0=%2d'
              % (r['L'], r['t'], r['m'], r['n'], r['C'], r['S'], r['span'],
                 r['up_m'], r['lo_m'], r['W'], r['D0']))

    print('='*72)
    print('PART 5 -- certificates + exact residuals on real G(N)')
    rows = residuals_table(Evecp)
    for r in rows:
        print('  N=%7d n=%5d C=%5d C/n=%.4f  covU=%5d wallU=%5d RU=%+5d | covL=%5d wallL=%5d RL=%+5d'
              % (r['N'], r['n'], r['C'], r['ratio'], r['covU'], r['wallU'], r['RU'],
                 r['covL'], r['wallL'], r['RL']))
    print('  needed arithmetic input: C within [2n/3-4n/15+O(W), 2n/3+2n/15-O(W)] = [0.4n, 0.8n] centered 2n/3')
    print('='*72)
    print('PART 6 -- density accounting for the identical-cycle violators:')
    from math import exp, sqrt
    print('  m>=2 aligned cycles need cyc == 0 mod primorial(2m*(2k+4)), i.e. span >= m*e^{2n},')
    print('  so n <= (ln N)/2 for every identical-cycle family: they cannot reach the real density.')
    for (k, cyc) in ((9, 30030), (10, 420420)):
        for c in (1.32, 1.55):
            nd = exp(sqrt(c*cyc/(2*k+4)))
            print('  unpinned k=%d cyc=%d n/span=%.3e  N_dens(c=%.2f) = %.3e  (m=1-only; m>=2 excluded by alignment)'
                  % (k, cyc, (2*k+4)/cyc, c, nd))

if __name__ == '__main__':
    main()
