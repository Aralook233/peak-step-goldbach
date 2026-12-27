# -*- coding: utf-8 -*-
"""
minspan_cnf.py — min-span of admissible U-bad words via CNF + CDCL (binary search).
This settles whether the span-rate grows with n for a fixed prime set (the key
quantitative question that z3's Optimize timed out on).
"""
from cnf_attack import solve_cnf, encode, decode
from defs import m_of, n_of, span_of, U_bad, offsets
from fractions import Fraction


def min_span_cnf(L, Q, Gmax=30, lo=None, hi=600, plain=True):
    A = list(range(2, Gmax + 1, 2))
    if lo is None:
        lo = 2 * L
    # binary search smallest span with SAT (plain admissibility)
    l, r = lo, hi
    best = None
    while l < r:
        mid = (l + r) // 2
        sat, model, e, s = solve_cnf(L, Q, N=mid, Gmax=Gmax, plain=plain)
        if sat:
            best = mid
            r = mid
        else:
            l = mid + 1
    if best is None:
        sat, model, e, s = solve_cnf(L, Q, N=hi, Gmax=Gmax, plain=plain)
        if not sat:
            return None, None
        best = hi
    # recover the witness at best
    sat, model, e, s = solve_cnf(L, Q, N=best, Gmax=Gmax, plain=plain)
    gv = decode(L, model, encode(L, Q, best, Gmax, plain=plain)[1], A)
    return best, gv


if __name__ == "__main__":
    print("min-span (PLAIN-admissible, N_mirror==0 mod q) via CNF+CDCL:")
    for (Q, Ls) in [([3, 5], [11, 15, 19, 23, 27, 31]),
                    ([3, 5, 7], [11, 15, 19, 23]),
                    ([3, 5, 7, 11], [11, 15, 19])]:
        print(f"  Q={Q}:")
        for L in Ls:
            sp, gv = min_span_cnf(L, Q, Gmax=40, plain=True)
            if gv is None:
                print(f"    L={L}: no word (Gmax bound)")
                continue
            n = n_of(gv)
            # verify plain admissibility + U-bad
            adm = all(len(set(t % q for t in offsets(gv))) < q for q in Q)
            print(f"    L={L} (n={n}): min span={sp}  rate={Fraction(sp, n)}  "
                  f"U_bad={U_bad(gv)} adm={adm}")
            print(f"        word={gv}")
