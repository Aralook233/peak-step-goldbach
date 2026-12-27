# -*- coding: utf-8 -*-
"""
hook_search.py -- grappling hook: complete LINEAR invariant lattice of
palindromic even-gap words (L-goldbach-hpe18v-peaks).

Enumerate ALL palindromic even-gap words (desk convention: n = #set-elements even,
L = n-1 gaps, g_j = g_{L+1-j}; gaps in {2,4,...,12}), compute the candidate
statistics (linear + quadratic), and solve the EXACT rational linear system:
which linear combinations are identically constant / affine in span and n?

Definitions follow newtool/dfpeak.py exactly (A = sign of 2nd differences).
"""
import itertools, json, time, sys
from collections import defaultdict

GAPS = [2, 4, 6, 8, 10, 12]

# ---- column ordering (kept stable across the run) ----
ORDER_STATS = ['S','C','m','mv','b','E','S_half','ctie','S2','M1','M1p','dd']
VALUE_STATS = ['span','TV','d2','g2','ndist','maxgap','absdd','gg',
               'D0','T1','T0','ties','B','W','sumA','sumabsA']
CONST_STATS = ['n','one']
ALL_COLS = ORDER_STATS + VALUE_STATS + CONST_STATS


def palindromic_words(k):
    """n = 2k (even), L = 2k-1 gaps. full = g1..gk, g_{k-1}..g1."""
    for half in itertools.product(GAPS, repeat=k):
        yield tuple(half) + tuple(reversed(half[:-1]))


def compute_stats(g):
    L = len(g)
    n = L + 1
    k = n // 2
    d = [g[i] - g[i - 1] for i in range(1, L)]
    A = [1 if x > 0 else (-1 if x < 0 else 0) for x in d]
    na = len(A)  # n-2
    m = mv = 0
    for i in range(na - 1):
        if A[i] == 1 and A[i + 1] == -1:
            m += 1
        elif A[i] == -1 and A[i + 1] == 1:
            mv += 1
    C = m + mv
    B = A[0] - A[-1]
    D0 = T1 = T0 = 0
    for i in range(na - 1):
        a, b = A[i], A[i + 1]
        if a == 0 or b == 0:
            D0 += 1
        if (a == 1 and b == 0) or (a == 0 and b == -1):
            T1 += 1
        if a == 0 and b == 0:
            T0 += 1
    S = sum(A[i] * A[i + 1] for i in range(na - 1))
    ties = sum(1 for a in A if a == 0)
    W = 3 - B + 2 * T1 + T0
    span = sum(g)
    TV = sum(abs(x) for x in d)
    d2 = sum(x * x for x in d)
    g2 = sum(x * x for x in g)
    ndist = len(set(g))
    maxgap = max(g)
    M1 = sum(d[i] * A[i + 1] for i in range(na - 1))       # sum |d_i| A_i A_{i+1}
    M1p = sum(A[i] * d[i + 1] for i in range(na - 1))      # sum A_i d_{i+1}
    dd = sum(d[i] * d[i + 1] for i in range(len(d) - 1))   # sum d_i d_{i+1}
    absdd = sum(abs(d[i]) * abs(d[i + 1]) for i in range(len(d) - 1))
    gg = sum(g[i] * g[i + 1] for i in range(L - 1))
    S2 = sum(A[i] * A[i + 2] for i in range(na - 2)) if na >= 2 else 0
    sumA = sum(A)
    sumabsA = sum(abs(a) for a in A)
    Shalf = sum(A[j] * A[j + 1] for j in range(k - 2)) if k >= 2 else 0
    ctie = (1 if d[k - 2] != 0 else 0) if k >= 2 else 0
    b = sum(1 for i in range(na - 3)
            if A[i] == 1 and A[i + 1] == -1 and A[i + 2] == 1 and A[i + 3] == -1)
    npeaks = [A[i] == 1 and A[i + 1] == -1 for i in range(na - 1)]
    E = 0
    run = 0
    for p in npeaks:
        if p:
            E += max(0, run - 3)
            run = 0
        else:
            run += 1
    E += max(0, run - 3)
    return dict(S=S, C=C, m=m, mv=mv, b=b, E=E, S_half=Shalf, ctie=ctie, S2=S2,
                M1=M1, M1p=M1p, dd=dd,
                span=span, TV=TV, d2=d2, g2=g2, ndist=ndist, maxgap=maxgap,
                absdd=absdd, gg=gg, D0=D0, T1=T1, T0=T0, ties=ties, B=B, W=W,
                sumA=sumA, sumabsA=sumabsA, n=n, one=1)


def verify_known(st):
    n, S, C, D0 = st['n'], st['S'], st['C'], st['D0']
    m, mv, B, T1, T0 = st['m'], st['mv'], st['B'], st['T1'], st['T0']
    checks = {
        'I2  C=m+mv': C == m + mv,
        'I3  2(m-mv)=B+D0-2T1-T0': 2 * (m - mv) == B + D0 - 2 * T1 - T0,
        'I11 2C=n-3-D0-S': 2 * C == (n - 3) - D0 - S,
        'W def': st['W'] == 3 - B + 2 * T1 + T0,
        'Lemma1 S=2Shalf-ctie': S == 2 * st['S_half'] - st['ctie'],
        'sumA=0 (pal)': st['sumA'] == 0,
    }
    return checks


def main():
    t0 = time.time()
    results = {}
    for k in range(2, 8):  # n = 4,6,...,14
        n = 2 * k
        rows = []          # (word, stats)
        sig_count = defaultdict(int)  # value-signature -> count
        print('enumerating n=%d (k=%d) ...' % (n, k), flush=True)
        for w in palindromic_words(k):
            st = compute_stats(w)
            rows.append((w, st))
        # sanity: known identities hold
        bad = defaultdict(int)
        for w, st in rows:
            for name, ok in verify_known(st).items():
                if not ok:
                    bad[name] += 1
        print('  words=%d  known-identity violations=%s' % (len(rows), dict(bad)))
        results[n] = {'words': len(rows)}
        # ---- witness pair search (value-level irreducibility of S) ----
        # full value signature
        val_full = defaultdict(list)
        for w, st in rows:
            sig = tuple(st[c] for c in VALUE_STATS)
            val_full[sig].append((w, st['S'], st))
        wit_full = []
        for sig, lst in val_full.items():
            if len(lst) >= 2:
                smin = min(lst, key=lambda t: t[1])
                smax = max(lst, key=lambda t: t[1])
                if smax[1] != smin[1]:
                    wit_full.append((smax[1] - smin[1], smin, smax))
        # core value signature (span,TV,d2,D0,W)
        core = ['span', 'TV', 'd2', 'D0', 'W']
        val_core = defaultdict(list)
        for w, st in rows:
            sig = tuple(st[c] for c in core)
            val_core[sig].append((w, st['S'], st))
        wit_core = []
        for sig, lst in val_core.items():
            if len(lst) >= 2:
                smin = min(lst, key=lambda t: t[1])
                smax = max(lst, key=lambda t: t[1])
                if smax[1] != smin[1]:
                    wit_core.append((smax[1] - smin[1], smin, smax))
        wit_full.sort(reverse=True)
        wit_core.sort(reverse=True)
        print('  witness pairs (full value-set match): %d, best dS=%s'
              % (len(wit_full), wit_full[0][0] if wit_full else None))
        print('  witness pairs (core span,TV,d2,D0,W): %d, best dS=%s'
              % (len(wit_core), wit_core[0][0] if wit_core else None))
        if wit_full:
            dS, (w1, s1, st1), (w2, s2, st2) = wit_full[0]
            print('  BEST full-match witness: dS=%d' % dS)
            print('    w1=%s  S=%d  span=%d TV=%d d2=%d D0=%d W=%d' %
                  (w1, s1, st1['span'], st1['TV'], st1['d2'], st1['D0'], st1['W']))
            print('    w2=%s  S=%d  span=%d TV=%d d2=%d D0=%d W=%d' %
                  (w2, s2, st2['span'], st2['TV'], st2['d2'], st2['D0'], st2['W']))
        results[n]['witness_full'] = wit_full[:5]
        results[n]['witness_core'] = wit_core[:5]
        results[n]['best_full'] = wit_full[0] if wit_full else None
        results[n]['best_core'] = wit_core[0] if wit_core else None

    with open('hook_results_witness.json', 'w') as f:
        # serialize words as lists
        out = {}
        for n, r in results.items():
            out[str(n)] = r
        json.dump(out, f, indent=1, default=list)
    print('done in %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
