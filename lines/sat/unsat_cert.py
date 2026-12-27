# -*- coding: utf-8 -*-
"""unsat_cert.py — closed-form UNSAT certificate + z3 unsat core for the U-wall."""
from z3 import Int, Bool, If, Sum, Solver, And, sat, unsat
from fractions import Fraction
from defs import m_of, n_of, span_of, offsets, U_bad


def closed_form_min_span(n):
    """Min span of a U-bad palindromic even-gap word of length n (theorem)."""
    m = (2 * n) // 5 + 1          # min #peaks for 5m > 2n
    L = n - 1
    return 2 * L + 2 * m          # = 2n + 2*floor(2n/5)


def z3_unsat_core(L, Q, N, span_bound):
    s = Solver()
    s.set(unsat_core=True)
    g = [Int(f"g{i}") for i in range(L)]
    n = L + 1
    a1 = [s.assert_and_track(g[i] >= 2, f"ge2_{i}") for i in range(L)]
    a2 = [s.assert_and_track(g[i] % 2 == 0, f"even_{i}") for i in range(L)]
    a3 = [s.assert_and_track(g[i] == g[L - 1 - i], f"pal_{i}") for i in range(L)]
    peaks = [Bool(f"p{j}") for j in range(L)]
    for j in range(1, L - 1):
        s.assert_and_track(peaks[j] == And(g[j - 1] < g[j], g[j] > g[j + 1]), f"peak_{j}")
    m = Sum([If(peaks[j], 1, 0) for j in range(L)])
    s.assert_and_track(5 * m > 2 * n, "ubad")
    s.assert_and_track(Sum(g) <= span_bound, "span_bound")
    for q in Q:
        rq = Int(f"r_{q}")
        s.assert_and_track(rq >= 0, f"rq_ge_{q}")
        s.assert_and_track(rq <= q - 1, f"rq_le_{q}")
        t = [0]
        ss = 0
        for x in g:
            ss = ss + x
            t.append(ss)
        for i, ti in enumerate(t):
            s.assert_and_track(ti % q != rq, f"adm_{q}_{i}_a")
            s.assert_and_track((ti - N) % q != rq, f"adm_{q}_{i}_b")
    r = s.check()
    core = s.unsat_core() if r == unsat else None
    return r, core


if __name__ == "__main__":
    print("=" * 70)
    print("Closed-form min-span bound (theorem):  span >= 2n + 2*floor(2n/5)")
    print("=" * 70)
    for n in (12, 14, 16, 18, 20, 22, 30, 50):
        print(f"  n={n}: min span = {closed_form_min_span(n)}  (rate {Fraction(closed_form_min_span(n), n)})")

    print()
    print("=" * 70)
    print("z3 UNSAT core: L=11 (n=12), Q=[3,5,7], N=10**9, span<=55")
    print("  (MISSION violator has span 56; 55 forces UNSAT)")
    print("=" * 70)
    r, core = z3_unsat_core(11, [3, 5, 7], 10**9, 55)
    print("  result:", r)
    if core:
        print("  unsat core assertions:")
        for c in core:
            print("    -", c)

    print()
    r2, core2 = z3_unsat_core(11, [], 10**9, 31)
    print("z3 UNSAT core: L=11, Q=[], span<=31 (min span=32):", r2)
    if core2:
        print("  core:", [str(c) for c in core2])
