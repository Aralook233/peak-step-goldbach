# -*- coding: utf-8 -*-
"""
knapsack.py -- local-admissibility x span-budget attack on the two walls
(L-goldbach-hpe18v-peaks).  No submission.

Plan:
  P1 exact definitions (peaks, E, b, c) and admissibility engine wrapper
  P2 unimodal family k = 7^t (L-wall) - exact engine verification
  P3 pure alternation family (U-wall) - exact min-span table, q-regime search
  P4 exhaustive sweep over all palindromic even templates n <= 13 (gaps <= 16)
  P5 flat-run knapsack (multi-block congruence death) - exact DP + certificate
  P6 V-chain knapsack (shift divisibility) - exact DP + certificate
  P7 b_max(N) / E_max(N) tables vs the needed thresholds (real G(N) at 2^k)
"""
import sys, itertools, math, time
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import (primes_upto, local_analysis, stats_from_gaps,
                  offsets_from_gaps, wall_verdicts, is_prime_mr, sieve_upto,
                  goldbach_full)

# ------------------------------------------------------------------ P1 basics

def primorial(x):
    p = 1
    for q in primes_upto(x):
        p *= q
    return p

def peaks(g):
    """1-based positions p (2..n-2) of strict peaks: g[p-2] < g[p-1] > g[p]."""
    L = len(g)
    return [p for p in range(2, L) if g[p - 2] < g[p - 1] > g[p]]

def peak_set(g):
    return set(peaks(g))

def E_nonpeak(g):
    """prove_b E = sum (ell-3)_+ over maximal runs of consecutive non-peak positions."""
    ps = peak_set(g)
    L = len(g)
    E, cur, runs = 0, 0, []
    for p in range(2, L):
        if p not in ps:
            cur += 1
        else:
            if cur >= 4:
                E += cur - 3
                runs.append(cur)
            cur = 0
    if cur >= 4:
        E += cur - 3
        runs.append(cur)
    return E, runs

def windows_b(g):
    ps = peak_set(g)
    return sum(1 for p in ps if (p + 2) in ps)

def components_c(g):
    ps = sorted(peak_set(g))
    parent = {p: p for p in ps}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    for p in ps:
        if p + 2 in parent:
            union(p, p + 2)
    return len({find(p) for p in ps})

def admissible(g, Q=None):
    """Local admissibility, complete (Q = n suffices: for q > n, F_q has >= q-n >= 1
    free classes, so no prime beyond n can obstruct)."""
    offs = offsets_from_gaps(g)
    n = len(offs)
    if Q is None:
        Q = max(n, 2)
    return local_analysis(offs, Q)

def selfcheck_defs():
    # peaks == stats m on random + real data
    import random
    random.seed(7)
    bad = 0
    for _ in range(2000):
        L = random.randint(2, 40)
        g = [random.choice([2, 4, 6, 8]) for _ in range(L)]
        st = stats_from_gaps(g)
        assert st['m'] == len(peaks(g)), (g, st['m'], peaks(g))
    print('P1 defs selfcheck OK (m == #peaks on 2000 random seqs)')

# ------------------------------------------------------------------ P2 unimodal

def unimodal_gaps(k):
    return list(range(2, 2 * k + 1, 2)) + list(range(2 * k - 2, 1, -2))

def verify_unimodal(ks, Qcap=None):
    print('\nP2 unimodal family (gaps 2,4,...,2k,2k-2,...,2):')
    rows = []
    for k in ks:
        g = unimodal_gaps(k)
        n = len(g) + 1
        st = stats_from_gaps(g)
        E, runs = E_nonpeak(g)
        Q = n if Qcap is None else min(n, Qcap)
        an = admissible(g, Q)
        wv = wall_verdicts(st)
        lo_m5 = 5 * st['S'] - (n - 5 * st['W'])   # >0 => L-wall violated
        rows.append(dict(k=k, n=n, span=st['span'], S=st['S'], W=st['W'], m=st['m'],
                         E=E, runs=runs, verdict=an['verdict'],
                         nfree=an['nfree'], lo_m5=lo_m5,
                         E_deficit=E - (n / 5 - 6)))
        print(f"  k={k:>8} n={n:>7} span={st['span']:>9} S={st['S']:>5} W={st['W']:>2} "
              f"m={st['m']:>4} E={E:>6} E/n={E/n:.4f} verdict={an['verdict']:<11} "
              f"nfree={an['nfree']}  E-(n/5-6)={rows[-1]['E_deficit']}")
    return rows

# ------------------------------------------------------------------ P3 alternation

def alternation_gaps(a, b, k):
    """n = 2k+2 elements, gaps a,b,a,b,...,b,a (k+1 a's, k b's)."""
    g = []
    for i in range(2 * k + 1):
        g.append(a if i % 2 == 0 else b)
    return g

def qregime_ok(a, b, k, q):
    """Exact per-prime q-regime condition (template REPORT, 0-violations theorem)."""
    d = a + b
    if q <= k + 1:
        return (a % q == 0) or (d % q == 0)
    if q <= 2 * k + 2:
        if (a % q == 0) or (d % q == 0):
            return True
        for m in range(1, q - k - 2 + 1):
            if a % q == (m * d) % q or a % q == ((-m * d) % q):
                return True
        return False
    return True

def minspan_alternation_fast(k, span_cap):
    """Minimize (k+1)a + k*b = k*d + a over admissible (a,b) with span <= span_cap.
    d-driven: q<=k+1 forces M := prod_{3<=q<=k+1} q | a*d, d=a+b even, a even.
    Iterate d = even multiples of M upward; for each, a = j * M/gcd(M,d) (parity-fixed,
    a <= d-2); check the full q-regime (k+2 <= q <= 2k+2) and the exact engine.
    First admissible (d,a) with minimal k*d+a wins (prune when k*d+2 > best)."""
    M = 1
    for q in primes_upto(k + 1):
        if q >= 3:
            M *= q
    ps = primes_upto(2 * k + 2)
    best = None
    d = M if M % 2 == 0 else 2 * M
    while True:
        if best is not None and k * d + 2 >= best[0]:
            break
        g = M // math.gcd(M, d)
        a = g if g % 2 == 0 else 2 * g
        while a <= d - 2:
            span = k * d + a
            if best is not None and span >= best[0]:
                break
            ok = all(qregime_ok(a, d - a, k, q) for q in ps)
            if ok:
                gfull = alternation_gaps(a, d - a, k)
                an = admissible(gfull, max(len(gfull) + 1, 47))
                if an['verdict'] == 'ADMISSIBLE':
                    if best is None or span < best[0]:
                        best = (span, a, d - a)
                    break
            a += g if g % 2 == 0 else 2 * g
        d += 2 * M
        if d > 2 * span_cap + 10:
            break
    return best

def verify_alternations(ks, span_cap=10**7):
    print('\nP3 pure alternation min-span table (exact q-regime search + engine):')
    rows = []
    for k in ks:
        res = minspan_alternation_fast(k, span_cap)
        if not res:
            print(f'  k={k}: none found (span <= {span_cap})')
            continue
        span, a, b = res
        g = alternation_gaps(a, b, k)
        n = 2 * k + 2
        st = stats_from_gaps(g)
        an = admissible(g, max(n, 47))
        wv = wall_verdicts(st)
        up_m5 = -(5 * st['S'] + 3 * n + 5 * st['W'])  # >0 => U-wall violated
        bw = windows_b(g)
        cc = components_c(g)
        rows.append(dict(k=k, n=n, a=a, b_gap=b, d=a+b, span=span, S=st['S'], W=st['W'],
                         m=st['m'], b=bw, c=cc, verdict=an['verdict'], nfree=an['nfree'],
                         up_m5=up_m5, threshold=2 * n // 5 - cc))
        print(f"  k={k:>2} n={n:>3} (a,b)=({a},{b}) d={a+b:>5} span={span:>6} S={st['S']:>4} "
              f"b={bw} c={cc} 5m-2n={5*st['m']-2*n:>3} verdict={an['verdict']}")
    return rows

# ------------------------------------------------------------------ P4 sweep

def pal_templates(n, maxgap):
    L = n - 1
    hl = (L + 1) // 2
    for half in itertools.product(range(2, maxgap + 1, 2), repeat=hl):
        yield list(half) + list(half[:L - hl])[::-1]

def sweep(nmax=13, maxgap=16):
    print(f'\nP4 exhaustive sweep: all palindromic even templates, n<= {nmax}, gaps<= {maxgap}')
    bestL = None   # max L-margin among ADMISSIBLE
    bestU = None   # max up_m5 among ADMISSIBLE (worst U-wall violation)
    bestE = None
    bestB = None
    minspan_Uviol = None
    maxE_by_span = {}
    maxB_by_span = {}
    maxE_tpl_by_span = {}
    cnt = 0
    for n in range(4, nmax + 1):
        for g in pal_templates(n, maxgap):
            cnt += 1
            st = stats_from_gaps(g)
            an = admissible(g, n)
            if an['verdict'] != 'ADMISSIBLE':
                continue
            lo_m5 = 5 * st['S'] - (n - 5 * st['W'])
            up_m5 = -(5 * st['S'] + 3 * n + 5 * st['W'])
            E, _ = E_nonpeak(g)
            b = windows_b(g)
            if bestL is None or lo_m5 > bestL[0]:
                bestL = (lo_m5, n, g, st, an)
            if bestU is None or up_m5 > bestU[0]:
                bestU = (up_m5, n, g, st, an)
            if bestE is None or E > bestE[0]:
                bestE = (E, n, g, st, an)
            if bestB is None or b > bestB[0]:
                bestB = (b, n, g, st, an)
            if up_m5 > 0 and (minspan_Uviol is None or st['span'] < minspan_Uviol[0]):
                minspan_Uviol = (st['span'], n, g, st, an)
            sp = st['span']
            if sp not in maxE_by_span or E > maxE_by_span[sp]:
                maxE_by_span[sp] = E
                maxE_tpl_by_span[sp] = (g, st, an)
            if sp not in maxB_by_span or b > maxB_by_span[sp]:
                maxB_by_span[sp] = b
    print(f'  templates enumerated: {cnt}')
    for name, rec in [('bestL(admissible, L-wall margin5)', bestL),
                      ('bestU(admissible, worst up_m5 violation)', bestU),
                      ('bestE(admissible)', bestE), ('bestB(admissible)', bestB),
                      ('minspan_Uviol(admissible)', minspan_Uviol)]:
        if rec is None:
            print(f'  {name}: NONE')
            continue
        m5, n, g, st, an = rec
        E, runs = E_nonpeak(g)
        print(f"  {name}: {m5} at n={n} span={st['span']} S={st['S']} W={st['W']} "
              f"m={st['m']} E={E} b={windows_b(g)} gaps={g}")
    return dict(bestL=bestL, bestU=bestU, bestE=bestE, bestB=bestB,
                minspan_Uviol=minspan_Uviol,
                maxE_by_span=maxE_by_span, maxB_by_span=maxB_by_span,
                maxE_tpl_by_span=maxE_tpl_by_span)

# ------------------------------------------------------------------ P5 flat knapsack

def flat_chain(nblocks, ell, h):
    """nblocks flat runs of ell elements (gap h), peak separators h+2 between.
    Palindrome: run at each mirror position. Returns gap list (palindromic)."""
    run = [h] * (ell - 1)
    left = []
    for i in range(nblocks):
        if i:
            left.append(h + 2)     # peak gap
        left += run
    return left + left[::-1]       # n = 2*len(left); central junction tie ok

def flat_chain_check():
    print('\nP5 flat-run multi-block congruence death (mod-3 certificate):')
    for nb in (1, 2, 3, 4):
        for ell in (5, 6, 7):
            h = primorial(ell - 1)
            g = flat_chain(nb, ell, h)
            n = len(g) + 1
            st = stats_from_gaps(g)
            an = admissible(g, max(n, 2))
            E, runs = E_nonpeak(g)
            print(f"  blocks={nb} ell={ell} h={h} n={n} span={st['span']} "
                  f"E={E} verdict={an['verdict']} witness={an['cert'] and an['cert'][0]}")

def E_flat_max(N):
    """Max prove_b-E over palindromic FLAT-run templates with span <= N.
    Multi-block congruence death (proved): block classes mod q for q|h are {0}+t*2,
    so >= 3 blocks cover Z/3Z -> impossible.  Hence admissible flat templates have
    <= 2 distinct flat runs (mirror pair; a 'central' run is one run).  Enumerate:
    single run (ell, h=P(ell-1)), mirrored pair same h, mirrored pair different h.
    Engine-verify the winner."""
    best = (0, None)
    def try_cand(E, desc, g, n):
        nonlocal best
        if E > best[0]:
            best = (E, (desc, g, n))
    # single run: ell elements, h = P(ell-1)  (flat lemma: q|h for all q <= ell-1)
    for ell in range(5, 80):
        h = primorial(ell - 1)
        s = (ell - 1) * h
        if s > N:
            break
        g = [h] * (ell - 1)
        try_cand(max(0, ell - 5), ('single', ell, h), g, ell)
    # mirrored pair, same h
    for ell in range(5, 80):
        h = primorial(ell - 1)
        s = 2 * (ell - 1) * h + h + 2
        if s > N:
            break
        run = [h] * (ell - 1)
        g = run + [h + 2] + run
        try_cand(2 * max(0, ell - 5), ('pair_same', ell, h), g, 2 * ell + 1)
    # mirrored pair, different h
    for e1 in range(5, 40):
        h1 = primorial(e1 - 1)
        for e2 in range(5, 40):
            h2 = primorial(e2 - 1)
            s = (e1 - 1) * h1 + max(h1, h2) + 2 + (e2 - 1) * h2
            if s > N:
                break
            g = [h1] * (e1 - 1) + [max(h1, h2) + 2] + [h2] * (e2 - 1)
            try_cand(max(0, e1 - 5) + max(0, e2 - 5), ('pair_diff', e1, h1, e2, h2), g, e1 + e2 + 1)
    # engine-verify winner (must be ADMISSIBLE or PINNED; IMPOSSIBLE -> drop and retry)
    cands = []  # collect (E, desc, g) sorted desc
    seen = set()
    # rebuild candidates properly: simpler - loop again collecting all, verify top
    allc = []
    for ell in range(5, 80):
        h = primorial(ell - 1)
        s = (ell - 1) * h
        if s > N:
            break
        allc.append((max(0, ell - 5), ('single', ell, h), [h] * (ell - 1)))
    for ell in range(5, 80):
        h = primorial(ell - 1)
        s = 2 * (ell - 1) * h + h + 2
        if s > N:
            break
        run = [h] * (ell - 1)
        allc.append((2 * max(0, ell - 5), ('pair_same', ell, h), run + [h + 2] + run))
    for e1 in range(5, 40):
        h1 = primorial(e1 - 1)
        for e2 in range(5, 40):
            h2 = primorial(e2 - 1)
            s = (e1 - 1) * h1 + max(h1, h2) + 2 + (e2 - 1) * h2
            if s > N:
                break
            allc.append((max(0, e1 - 5) + max(0, e2 - 5),
                         ('pair_diff', e1, h1, e2, h2),
                         [h1] * (e1 - 1) + [max(h1, h2) + 2] + [h2] * (e2 - 1)))
    allc.sort(key=lambda t: -t[0])
    for E, desc, g in allc[:40]:
        n = len(g) + 1
        an = admissible(g, max(n, 2))
        if an['verdict'] in ('ADMISSIBLE', 'PINNED'):
            return E, desc, n, len(g) + 1, an['verdict']
    return 0, None, 0, 0, 'all impossible'

# ------------------------------------------------------------------ P6 V-chain knapsack

def v_block_gaps(m):
    """V(m,m): 2m,2m-2,...,2,4,...,2m  (2m-1 gaps, 2m elements)."""
    return [2 * (m - t) for t in range(m)] + [2 * (t + 1) for t in range(1, m)]

def v_chain(m, r):
    """r V-blocks per side + peak separators 2m+2; palindrome."""
    V = v_block_gaps(m)
    left = []
    for i in range(r):
        if i:
            left.append(2 * m + 2)
        left += V
    return left + left[::-1]

def v_chain_check():
    print('\nP6 V-chain multi-block congruence (shift divisibility):')
    for m in (5, 6, 7, 8, 9, 10):
        r = 3
        g = v_chain(m, r)
        n = len(g) + 1
        st = stats_from_gaps(g)
        an = admissible(g, max(n, 2))
        E, runs = E_nonpeak(g)
        shift = 2 * m * (m + 2)
        print(f"  m={m} r={r} n={n} span={st['span']} E={E} E/n={E/n:.3f} "
              f"shift={shift} ({[q for q in primes_upto(11) if shift % q != 0]}) "
              f"verdict={an['verdict']} witness={an['cert'] and an['cert'][0]}")

def v_chain_E(N, mmax=2000):
    """Max E over the single-V (unimodal) family: E = 2k-10, span = 2k^2.
    Multi-block chains are congruence-killed (see v_chain_check / REPORT): the
    admissible E-carrying shapes are single runs.  Here: engine-verified k = 7^t
    (t = 1..4) with span = 2k^2 <= N; also scan all k <= kmax for engine-admissible
    unimodal templates to get the exact best within the budget."""
    best = (0, None, 'unimodal')
    kmax = int(math.isqrt(N // 2)) + 1
    ks = [k for k in range(2, min(kmax, 4000) + 1)]
    # engine-check every k (fast for n = 2k <= 8000): keep admissible ones
    for k in ks:
        g = unimodal_gaps(k)
        n = 2 * k
        span = 2 * k * k
        if span > N:
            continue
        an = admissible(g, max(n, 2))
        if an['verdict'] == 'ADMISSIBLE':
            E = max(0, n - 10)
            if E > best[0]:
                best = (E, (k, span), 'unimodal')
    # tie-valley V (m=0): left = [2u,...,2,2,4,...,2v], full = left+left[::-1]
    # span = 2(u(u+1)+v(v+1)-2), n = 2(u+v+1), E = 2(u+v)-3 = n-5
    umax = int(math.isqrt(N // 2)) + 1
    for u in range(1, min(umax, 3000) + 1):
        for v in (u,):
            span = 2 * (u * (u + 1) + v * (v + 1) - 2)
            if span > N:
                break
            left = list(range(2 * u, 0, -2)) + list(range(2, 2 * v + 2, 2))
            g = left + left[::-1]
            n = len(g) + 1
            an = admissible(g, max(n, 2))
            if an['verdict'] == 'ADMISSIBLE':
                E = n - 5
                if E > best[0]:
                    best = (E, (u, v, span), 'tieV')
    return best


def v_chain_verify(arg, N):
    """Engine-verify an E-family optimum."""
    if len(arg) == 2:
        kind = 'unimodal'
        k, span = arg
        g = unimodal_gaps(k)
    else:
        kind = 'tieV'
        u, v, span = arg
        left = list(range(2 * u, 0, -2)) + list(range(2, 2 * v + 2, 2))
        g = left + left[::-1]
    n = len(g) + 1
    an = admissible(g, max(n, 2))
    note = 'Q=n exact'
    st = stats_from_gaps(g)
    E, runs = E_nonpeak(g)
    return dict(kind=kind, n=n, span=st['span'], E=E, En=E / n, verdict=an['verdict'],
                nfree=an['nfree'], note=note, S=st['S'], W=st['W'], m_cnt=st['m'],
                lo_m5=5 * st['S'] - (n - 5 * st['W']))

# ------------------------------------------------------------------ P7 tables

def real_G_tables():
    print('\nP7 real G(N) reference (full-set convention):')
    for N in (2**16, 2**18, 2**20):
        G = goldbach_full(N)
        g = [G[i + 1] - G[i] for i in range(len(G) - 1)]
        n = len(G)
        st = stats_from_gaps(g)
        E, runs = E_nonpeak(g)
        b = windows_b(g)
        c = components_c(g)
        print(f"  N={N} n={n} span={st['span']} m={st['m']} S={st['S']} W={st['W']} "
              f"E={E} E/n={E/n:.4f} b={b} c={c} needed_E=n/5-6={n/5-6:.1f} "
              f"needed_b=(2n/5-c)={2*n/5-c:.1f}")

def attack_tables():
    print('\nP7 knapsack attacks at N = 2^k (span budget N-6):')
    for N in (2**14, 2**16, 2**18, 2**20, 2**22):
        # E: unimodal DP (engine-verified)
        Ev, arg, kind = v_chain_E(N)
        vv = v_chain_verify(arg, N) if arg else None
        # E: flat max
        Ef, argf, nf, nf_full, vf = E_flat_max(N)
        # b: pure alternation k_max
        kbest = 0
        for kk in range(2, 120):
            res = minspan_alternation_fast(kk, N)
            if res is None:
                continue
            if res[0] <= N - 6:
                kbest = kk
            else:
                break
        bmax = kbest - 1 if kbest >= 2 else 0
        nmax_alt = 2 * kbest + 2
        print(f"  N=2^{int(math.log2(N))}: span_budget={N-6}")
        print(f"    E_max(V/tieV) = {Ev} arg={arg} "
              f"engine: {vv['verdict'] if vv else '-'} kind={vv['kind'] if vv else '-'} "
              f"n={vv['n'] if vv else '-'} E/n={vv['En']:.3f} S={vv['S'] if vv else '-'} "
              f"lo_m5={vv['lo_m5'] if vv else '-'} {vv['note'] if vv else ''}")
        print(f"    E_max(flat)    = {Ef} {argf} n={nf_full} verdict={vf}")
        print(f"    b_max(violator) = {bmax} (pure alternation k={kbest}, n={nmax_alt}, "
              f"5m-2n={kbest-4}, b={bmax}, c=1)")
        print(f"    needed thresholds (real n~N/123.7 at 2^20): E <= n/5-6 ~= N/618; "
              f"b <= 2n/5-c, b <= n/15 ~= N/1855")


# ------------------------------------------------------------------ P8 certificates

def focused_certs():
    print('\nP8 focused certificates:')
    # (a) n=12 mixed alternation U-violator, span 56
    g12 = [2, 10, 2, 10, 2, 4, 2, 10, 2, 10, 2]
    st = stats_from_gaps(g12)
    an = admissible(g12, max(len(g12) + 1, 2))
    up_m5 = -(5 * st['S'] + 3 * 12 + 5 * st['W'])
    print(f"  (a) n=12 mixed alternation {g12}: span={st['span']} S={st['S']} W={st['W']} "
          f"m={st['m']} b={windows_b(g12)} c={components_c(g12)} "
          f"5m-2n={5*st['m']-24} up_m5={up_m5} verdict={an['verdict']} nfree={an['nfree']}")
    # (b) exact minimal span among n=12 U-violators (S = -9 forced: strict sign alternation)
    #     gaps: g_j = 2 + prefix sums of d, d alternating, palindrome; enumerate c_i <= 30
    best = None
    for c in itertools.product(range(1, 31), repeat=5):
        # d = +2c0,-2c1,+2c2,-2c3,+2c4,-2c4,+2c3,-2c2,+2c1,-2c0 (skew-symmetric, 10 d's)
        d = [2 * c[0], -2 * c[1], 2 * c[2], -2 * c[3], 2 * c[4],
             -2 * c[4], 2 * c[3], -2 * c[2], 2 * c[1], -2 * c[0]]
        g = [2]
        for x in d:
            g.append(g[-1] + x)
        if any(x <= 0 for x in g):
            continue
        span = sum(g)
        if best and span >= best[0]:
            continue
        st12 = stats_from_gaps(g)
        if st12['S'] != -9:
            continue
        an12 = admissible(g, 12)
        if an12['verdict'] == 'ADMISSIBLE':
            best = (span, g, st12, an12)
    if best:
        span, g, st12, an12 = best
        print(f"  (b) EXACT min span admissible n=12 U-violator: {span} gaps={g} "
              f"verdict={an12['verdict']} 5m-2n={5*st12['m']-24}")
    # (c) Lambda n=5 pinned realization G(22)
    g5 = [2, 6, 6, 2]
    st5 = stats_from_gaps(g5)
    an5 = admissible(g5, max(5, 2))
    print(f"  (c) Lambda n=5 (2,6,6,2): m={st5['m']} S={st5['S']} W={st5['W']} "
          f"5m-n={5*st5['m']-5} verdict={an5['verdict']} pins={[(p['q'], p['r']) for p in an5['pins']]}")
    # (d) k=15 pure alternation violator at 2^20
    res = minspan_alternation_fast(15, 2**20)
    if res:
        span, a, b = res
        g = alternation_gaps(a, b, 15)
        st15 = stats_from_gaps(g)
        an15 = admissible(g, max(len(g) + 1, 2))
        print(f"  (d) k=15 pure alternation (a,b)=({a},{b}) span={span} n=32 "
              f"b={windows_b(g)} c={components_c(g)} 5m-2n={5*st15['m']-64} "
              f"verdict={an15['verdict']}")
    # (e) unimodal k=7 vs L-wall
    g7 = unimodal_gaps(7)
    st7 = stats_from_gaps(g7)
    an7 = admissible(g7, max(14, 2))
    lo_m5 = 5 * st7['S'] - (14 - 5 * st7['W'])
    print(f"  (e) unimodal k=7: n=14 span={st7['span']} S={st7['S']} W={st7['W']} "
          f"m={st7['m']} E={E_nonpeak(g7)[0]} 5m-n={5*st7['m']-14} lo_m5={lo_m5} "
          f"verdict={an7['verdict']}")
    # (f) sweep span-56 E=6 template L-wall check
    g56 = [2, 10, 2, 12, 10, 10, 2, 10, 10, 12, 2]
    for cand in ([2, 10, 2, 12, 10, 10, 2, 10, 10, 12, 2],):
        stc = stats_from_gaps(cand)
        anc = admissible(cand, max(len(cand) + 1, 2))
        if anc['verdict'] == 'ADMISSIBLE':
            print(f"  (f) n=12 candidate {cand}: span={stc['span']} S={stc['S']} W={stc['W']} "
                  f"m={stc['m']} E={E_nonpeak(cand)[0]} "
                  f"lo_m5={5*stc['S']-(12-5*stc['W'])} verdict={anc['verdict']}")

if __name__ == '__main__':
    t0 = time.time()
    selfcheck_defs()
    # P2
    verify_unimodal([7, 49, 343, 2401])
    # P3
    alt_rows = verify_alternations([2, 3, 4, 5, 6, 7, 8, 9])
    # P4
    sw = sweep(nmax=13, maxgap=16)
    print('\n  sweep frontiers (admissible only):')
    for sp in sorted(sw['maxE_by_span']):
        if sp <= 60 and sw['maxE_by_span'][sp] >= 2:
            g, st, an = sw['maxE_tpl_by_span'][sp]
            print(f"    span={sp:>3}  maxE={sw['maxE_by_span'][sp]:>2}  maxB={sw['maxB_by_span'][sp]} "
                  f"E-tpl={g} S={st['S']} W={st['W']} lo_m5={5*st['S']-(st['n']-5*st['W'])}")
    # P5
    flat_chain_check()
    print('  E_flat_max(2^20) =', E_flat_max(2**20))
    # P6
    v_chain_check()
    print('  v_chain_E(2^20) =', v_chain_E(2**20, mmax=400))
    # P7
    real_G_tables()
    attack_tables()
    # P8
    focused_certs()
    print('\ntotal time %.1f s' % (time.time() - t0))
