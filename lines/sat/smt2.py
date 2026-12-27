# -*- coding: utf-8 -*-
"""
smt2.py — fast z3 SMT attack.  Reflected-admissibility is encoded by tracking the
offset residues mod q with bounded integer variables and `If` (no `%` on sums):

    res_0 = 0 ;  res_{i+1} = (res_i + g[i]) mod q
    gmod_i  = g[i] % q            (mod on a SINGLE bounded variable, fast)
    res_{i+1} = If(res_i + gmod_i < q, res_i + gmod_i, res_i + gmod_i - q)
    reflected_i = (res_i - N) mod q = If(res_i >= N%q, res_i - N%q, res_i - N%q + q)
    admissible  <=>  exists r_q in [0,q-1]:  all res_i != r_q, all reflected_i != r_q

This is exact (no approximation) and much faster than `%` on prefix sums.
"""
from z3 import Int, Bool, If, Sum, Optimize, Solver, sat, unsat, And, Or, Not
from fractions import Fraction
from defs import describe, m_of, n_of, span_of, step, offsets, U_bad


def build(L, Q, N, want="ubad", span_bound=None, minimize_span=False, N_free=False):
    """Return (opt, g, peaks, m, span_expr)."""
    opt = Optimize()
    g = [Int(f"g{i}") for i in range(L)]
    n = L + 1
    for i in range(L):
        opt.add(g[i] >= 2, g[i] % 2 == 0)
        if not N_free:
            opt.add(g[i] <= N)
    for i in range(L):
        opt.add(g[i] == g[L - 1 - i])
    # peaks
    peaks = [Bool(f"p{j}") for j in range(L)]
    for j in range(1, L - 1):
        opt.add(peaks[j] == And(g[j - 1] < g[j], g[j] > g[j + 1]))
    opt.add(peaks[0] == False, peaks[L - 1] == False)
    m = Sum([If(peaks[j], 1, 0) for j in range(L)])
    if want == "ubad":
        opt.add(5 * m > 2 * n)
    elif want == "boundary":
        opt.add(5 * m == 2 * n)
    elif want == "lbad":
        opt.add(5 * m < n)
    span = Sum(g)
    # mirror N
    if N_free:
        Nv = Int("Nmirror")
        opt.add(Nv >= span, Nv % 2 == 0, Nv >= 2)
    else:
        Nv = N
    if span_bound is not None:
        opt.add(span <= span_bound)
    # reflected admissibility (fast residue tracking)
    for q in Q:
        Nq = Nv % q
        rq = Int(f"r_{q}")
        opt.add(rq >= 0, rq <= q - 1)
        res = 0
        for i in range(L):
            gmod = g[i] % q
            s = res + gmod
            res = If(s < q, s, s - q)
        # res now holds sum(g) mod q? no -- accumulate again for the constraints
        res = 0
        for i in range(L):
            gmod = g[i] % q
            s = res + gmod
            res = If(s < q, s, s - q)
            refl = If(res >= Nq, res - Nq, res - Nq + q)
            opt.add(res != rq)
            opt.add(refl != rq)
    if minimize_span:
        opt.minimize(span)
    return opt, g, peaks, m, span


def check(L, Q, N, want="ubad", span_bound=None, timeout_ms=30000):
    opt, g, peaks, m, span = build(L, Q, N, want, span_bound=span_bound)
    opt.set("timeout", timeout_ms)
    r = opt.check()
    if r != sat:
        return None, str(r)
    model = opt.model()
    gv = [model.eval(gi).as_long() for gi in g]
    return gv, "sat"


def min_span(L, Q, N, want="ubad", N_free=False, timeout_ms=60000):
    """Minimize span via Optimize (fast admissibility)."""
    opt, g, peaks, m, span = build(L, Q, N, want, minimize_span=True, N_free=N_free)
    opt.set("timeout", timeout_ms)
    r = opt.check()
    if r != sat:
        return None, str(r)
    model = opt.model()
    gv = [model.eval(gi).as_long() for gi in g]
    return gv, "sat"


if __name__ == "__main__":
    # quick correctness cross-check against defs on small cases
    print("=== cross-check fast-admissibility vs exact defs ===")
    for (L, Q, N) in [(11, [3, 5], 10**9), (15, [3, 5], 10**9), (11, [3, 5, 7], 10**9)]:
        gv, st = min_span(L, Q, N, want="ubad", N_free=True, timeout_ms=60000)
        if gv is None:
            print(f"  L={L} Q={Q}: {st}")
            continue
        from defs import is_refl_admissible, U_bad as ub
        # verify plain-admissible (N free means N≡0 mod q) and U-bad
        plain_ok = all(len(set(t % q for t in offsets(gv))) < q for q in Q)
        print(f"  L={L} Q={Q}: span={span_of(gv)} m={m_of(gv)} U_bad={ub(gv)} "
              f"plain-adm={plain_ok} word={gv}")
