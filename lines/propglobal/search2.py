# -*- coding: utf-8 -*-
"""
propglobal/search2.py -- characterize the S-upper' side under small D.

Two questions:
 (Q1) minimal D for round-1 S-LOWER' failure (flat merged list).  Expect D0=2.
 (Q2) does an ADMISSIBLE round-1 S-UPPER' (5m'>2n') failure with SMALL D exist?
      (F46-j21 fails Sup' but has D1 = 2h = 2*primorial(n) huge.)
"""
import sys, os, json, itertools, random
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from attack import step_analysis
from core import offsets_from_gaps, local_analysis


def D_of(g):
    if len(g) < 2:
        return 0
    return max(abs(g[i] - g[i - 1]) for i in range(1, len(g)))


def S_bounds(st):
    return (5 * st['m'] <= 2 * st['n'], st['n'] <= 5 * st['m'])


def admissible(g):
    return local_analysis(offsets_from_gaps(list(g))).get('verdict')


def pal_iter(alphabet, L):
    half = (L + 1) // 2
    for c in itertools.product(alphabet, repeat=half):
        yield tuple(c) + tuple(reversed(c[:L - half]))


def search_sup1(alphabet, n_max, D0_cap, pal=True):
    """Find ADMISSIBLE round-0-S-valid lists failing round-1 S-UPPER', small D0."""
    found = []
    for n in range(5, n_max + 1):
        L = n - 1
        it = pal_iter(alphabet, L) if pal else itertools.product(alphabet, repeat=L)
        for g in it:
            d0 = D_of(g)
            if d0 > D0_cap:
                continue
            st = step_analysis(list(g))
            sup0, slo0 = S_bounds(st)
            if not (sup0 and slo0):
                continue
            st1 = step_analysis(st['new_gaps'])
            sup1 = 5 * st1['m'] <= 2 * st1['n']
            if sup1:
                continue
            if admissible(g) != 'ADMISSIBLE':
                continue
            found.append(dict(g=list(g), n=st['n'], m=st['m'], D0=d0,
                              D1=D_of(st['new_gaps']), n1=st1['n'], m1=st1['m'],
                              merged=st['new_gaps']))
    return found


def random_search(n_trials, max_n, D0_cap, seed=1):
    rng = random.Random(seed)
    found_sup1 = []
    found_slo1 = []
    for _ in range(n_trials):
        n = rng.randint(5, max_n)
        L = n - 1
        # build a random gap list with controlled D0: start at a random even base,
        # each step +/- within D0_cap, all positive even
        g = []
        cur = 2 * rng.randint(1, 4)
        for _ in range(L):
            g.append(cur)
            step = 2 * rng.randint(-(D0_cap // 2), D0_cap // 2)
            cur = max(2, cur + step)
        d0 = D_of(g)
        if d0 > D0_cap:
            continue
        st = step_analysis(g)
        sup0, slo0 = S_bounds(st)
        if not (sup0 and slo0):
            continue
        st1 = step_analysis(st['new_gaps'])
        sup1 = 5 * st1['m'] <= 2 * st1['n']
        slo1 = st1['n'] <= 5 * st1['m']
        if sup1 and slo1:
            continue
        ver = admissible(g)
        if ver != 'ADMISSIBLE':
            continue
        rec = dict(g=g, n=st['n'], m=st['m'], D0=d0, D1=D_of(st['new_gaps']),
                   n1=st1['n'], m1=st1['m'], merged=st['new_gaps'])
        if not sup1:
            found_sup1.append(rec)
        if not slo1:
            found_slo1.append(rec)
    return found_sup1, found_slo1


if __name__ == '__main__':
    print('Q2a: exhaustive palindromic search for ADMISSIBLE small-D S-UPPER failures')
    for (alpha, nmax, cap) in ((('{2,4}', 21, 2), ('{2,4,6}', 21, 4),
                                ('{2,4,6,8}', 17, 6), ('{2,4,6,8,10}', 15, 8))):
        alph = [int(x) for x in alpha.strip('{}').split(',')]
        res = search_sup1(alph, nmax, cap)
        print(f"  {alpha} n<={nmax} D0<={cap}: {len(res)} S-upper failures")
        for r in res[:5]:
            print(f"     n={r['n']} m={r['m']} D0={r['D0']} D1={r['D1']} "
                  f"n1={r['n1']} m1={r['m1']} g={r['g']}")

    print()
    print('Q2b: random search (even gaps, controlled D0)')
    for cap in (2, 4, 6):
        sup1, slo1 = random_search(400000, 60, cap, seed=cap)
        sup1.sort(key=lambda r: (r['D1'], r['n']))
        print(f"  D0<={cap}: ADMISSIBLE Sup1-failures={len(sup1)}, Slo1-failures={len(slo1)}")
        for r in sup1[:4]:
            print(f"     n={r['n']} m={r['m']} D0={r['D0']} D1={r['D1']} "
                  f"n1={r['n1']} m1={r['m1']} merged={r['merged'][:8]}")
