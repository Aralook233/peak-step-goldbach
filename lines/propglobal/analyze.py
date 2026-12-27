# -*- coding: utf-8 -*-
"""
propglobal/analyze.py -- step-propagation under a GLOBAL second-difference bound.

Question (parent): does
    (round-0 S-bounds hold: 5m <= 2n  AND  n <= 5m)
  AND
    D(S_t) <= C (log N)^2  for every round t     [global input, D = max |g_i - g_{i-1}|]
imply
    round-1 S-bounds (5m' <= 2n'  AND  n' <= 5m')   ?

We (a) compute D per round for the F4/F46 admissible families, (b) run an
exhaustive small-alphabet search with a D cap + local admissibility, (c) report
the sharpest counterexample and the exact minimal D for failure.
"""
import sys, os, json, itertools
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from attack import step_analysis, conds, admissible_offsets
from core import primes_upto, offsets_from_gaps, local_analysis


def D_of(g):
    """D = max |g[i] - g[i-1]| (max second difference of the chain)."""
    if len(g) < 2:
        return 0
    return max(abs(g[i] - g[i - 1]) for i in range(1, len(g)))


def round_stats(g):
    st = step_analysis(g)
    st1 = step_analysis(st['new_gaps'])
    return st, st1


def S_bounds(st):
    return (5 * st['m'] <= 2 * st['n'], st['n'] <= 5 * st['m'])  # (Sup, Slo)


def primorial(n):
    p = 1
    for q in primes_upto(n):
        p *= q
    return p


def blocks_gaps(h, seq):
    g = []
    for s in seq:
        if s == 4:
            g += [h + 2, h, h - 2, h]
        else:
            g += [h + 2, h, h, h, h - 2, h]
    return g


def F4(h, k):
    half = blocks_gaps(h, [4] * k)
    return half + [h + 2] + list(reversed(half))


def F46(h, j, k):
    half = blocks_gaps(h, [4, 6] * j + [4] * (k - j))
    return half + [h + 2] + list(reversed(half))


def families():
    rows = []
    # F4
    for k in (2, 3, 4, 5, 15):
        n = 8 * k + 2
        h = primorial(n)
        g = F4(h, k)
        st, st1 = round_stats(g)
        d0, d1 = D_of(g), D_of(st['new_gaps'])
        sb0 = S_bounds(st)
        sb1 = S_bounds(st1)
        rows.append(dict(fam='F4', k=k, n=st['n'], m=st['m'], b=st['b'], E=st['E'],
                         D0=d0, D1=d1, Sup0=sb0[0], Slo0=sb0[1],
                         n1=st1['n'], m1=st1['m'], Sup1=sb1[0], Slo1=sb1[1],
                         merged=st['new_gaps'][:4]))
    # F46
    for (j, k) in ((4, 12), (20, 28), (21, 29)):
        n = 8 * k + 12 * j + 2
        h = primorial(n)
        g = F46(h, j, k)
        st, st1 = round_stats(g)
        d0, d1 = D_of(g), D_of(st['new_gaps'])
        sb0 = S_bounds(st)
        sb1 = S_bounds(st1)
        rows.append(dict(fam='F46', j=j, k=k, n=st['n'], m=st['m'], b=st['b'], E=st['E'],
                         D0=d0, D1=d1, h=h, Sup0=sb0[0], Slo0=sb0[1],
                         n1=st1['n'], m1=st1['m'], Sup1=sb1[0], Slo1=sb1[1],
                         merged=st['new_gaps'][:6]))
    return rows


def small_n_check():
    """Minimal-n S-bound counterexamples (even positive gaps, no pal/even restriction
    beyond even).  Confirm [2,4,2] at n=4 and the smallest m>=2 case."""
    ex = []
    for g in ([2, 4, 2], [2, 4, 2, 4, 2], [4, 2, 4, 2, 4],
              [2, 4, 2, 6, 2, 4, 2], [6, 4, 2, 4, 6, 4, 2, 4, 6]):
        st, st1 = round_stats(list(g))
        an = admissible_offsets(offsets_from_gaps(list(g)))
        ex.append(dict(g=g, n=st['n'], m=st['m'], D0=D_of(g), D1=D_of(st['new_gaps']),
                       Sup0=S_bounds(st)[0], Slo0=S_bounds(st)[1],
                       n1=st1['n'], m1=st1['m'],
                       Sup1=S_bounds(st1)[0], Slo1=S_bounds(st1)[1],
                       merged=st['new_gaps'], ver=an['verdict']))
    return ex


def exhaustive(alphabet, n_min, n_max, D_cap=None, require_pal=False, admissibility=True):
    """
    Enumerate gap lists (palindromic or full, even) over `alphabet`, of length
    L = n-1, filter: round-0 S-bounds hold, D <= D_cap (if given), locally
    admissible; classify round-1 S-bound failure.  Returns a summary + minimal
    counterexamples.
    """
    results = []
    for n in range(n_min, n_max + 1):
        L = n - 1
        if require_pal:
            half = (L + 1) // 2
            it = (tuple(c) + tuple(reversed(c[:L - half]))
                  for c in itertools.product(alphabet, repeat=half))
        else:
            it = itertools.product(alphabet, repeat=L)
        for g in it:
            if D_cap is not None and D_of(g) > D_cap:
                continue
            st, st1 = round_stats(list(g))
            sup0, slo0 = S_bounds(st)
            if not (sup0 and slo0):
                continue
            sup1, slo1 = S_bounds(st1)
            if sup1 and slo1:
                continue  # propagates
            # round-1 S-bound failure
            if admissibility:
                an = admissible_offsets(offsets_from_gaps(list(g)))
                if an['verdict'] != 'ADMISSIBLE':
                    continue
            results.append(dict(g=list(g), n=st['n'], m=st['m'], b=st['b'], E=st['E'],
                                D0=D_of(g), D1=D_of(st['new_gaps']),
                                n1=st1['n'], m1=st1['m'], Sup1=sup1, Slo1=slo1,
                                merged=st['new_gaps']))
    # summary
    if not results:
        return dict(total=0, min_D=0, examples=[])
    min_D = min(r['D0'] for r in results)
    by_fail = dict(Sup1=sum(1 for r in results if not r['Sup1']),
                   Slo1=sum(1 for r in results if not r['Slo1']))
    # minimal-n examples, and minimal-D examples
    examples = sorted(results, key=lambda r: (r['D0'], r['n']))[:12]
    return dict(total=len(results), min_D=min_D, by_fail=by_fail, examples=examples)


if __name__ == '__main__':
    print('=' * 78)
    print('FAMILIES: D per round and S-bounds')
    print('=' * 78)
    for r in families():
        print(f"{r['fam']:>4} n={r['n']:>5} m={r['m']:>5} b={r['b']:>3} E={r['E']:>3} "
              f"D0={r['D0']} D1={r['D1']} | Sup0={int(r['Sup0'])} Slo0={int(r['Slo0'])} "
              f"-> n1={r['n1']} m1={r['m1']} Sup1={int(r['Sup1'])} Slo1={int(r['Slo1'])} "
              f"merged[:]={r['merged']}")
        if 'h' in r and r['D1'] > 0:
            print(f"      h=primorial(n)={r['h']}  (D1 = {r['D1']} = 2h, huge)")

    print()
    print('=' * 78)
    print('MINIMAL-N S-BOUND COUNTEREXAMPLES')
    print('=' * 78)
    for e in small_n_check():
        print(f"g={e['g']} n={e['n']} m={e['m']} D0={e['D0']} D1={e['D1']} "
              f"Sup0={int(e['Sup0'])} Slo0={int(e['Slo0'])} -> n1={e['n1']} m1={e['m1']} "
              f"Sup1={int(e['Sup1'])} Slo1={int(e['Slo1'])} merged={e['merged']} {e['ver']}")

    print()
    print('=' * 78)
    print('EXHAUSTIVE SMALL-ALPHABET SEARCH (S-bounds filter, admissible)')
    print('=' * 78)
    for (alpha, nmax, pal) in (('2,4', 17, True), ('2,4', 11, False),
                               ('2,4,6', 15, True), ('2,4,6', 9, False)):
        alph = [2, 4] if alpha == '2,4' else [2, 4, 6]
        res = exhaustive(alph, 4, nmax, require_pal=pal)
        print(f"alphabet={alpha} pal={pal} n<= {nmax}: total round-0-S-valid & "
              f"round-1-S-failing = {res['total']}, min D0 = {res['min_D']}, "
              f"fail split = {res['by_fail']}")
        for e in res['examples'][:6]:
            print(f"    g={e['g']} n={e['n']} m={e['m']} D0={e['D0']} D1={e['D1']} "
                  f"-> m1={e['m1']} Sup1={int(e['Sup1'])} Slo1={int(e['Slo1'])}")
