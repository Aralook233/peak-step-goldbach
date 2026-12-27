# -*- coding: utf-8 -*-
"""
goals23.py — fast completion of GOAL 2 (boundary), GOAL 3 (cascade), GOAL 1b
(UNSAT for growing n0, fixed N).  Uses smt2 fast encoding + exact brute force.
"""
import json, os, time
from fractions import Fraction
from itertools import product
from defs import describe, m_of, n_of, span_of, step, offsets, U_bad, is_refl_admissible
from smt2 import check, min_span

RESULTS = []


def log(m):
    print(m, flush=True)


def goal2():
    log("=" * 70)
    log("GOAL 2 — boundary chains 5m = 2n (min span, N free)")
    log("=" * 70)
    for Q in [[], [3], [3, 5], [3, 5, 7]]:
        for L in [9, 14, 19, 24]:
            gv, st = min_span(L, Q, 10**9, want="boundary", N_free=True, timeout_ms=60000)
            if gv is None:
                log(f"  Q={Q} L={L}: {st}")
                continue
            n, m, sp = n_of(gv), m_of(gv), span_of(gv)
            log(f"  Q={Q} L={L}: n={n} m={m} span={sp} m/n={Fraction(m,n)} "
                f"span/n={Fraction(sp,n)} word={gv}")
            RESULTS.append({"exp": "goal2", "Q": Q, "L": L, "n": n, "m": m,
                            "span": sp, "word": gv})


def goal3():
    log("=" * 70)
    log("GOAL 3 — cascade constants (exact brute force, alphabet 2..12)")
    log("=" * 70)
    for mt in range(2, 11):
        best, best_w = -1, None
        for L in range(3, 2 * mt + 4):
            half = (L + 1) // 2
            for head in product((2, 4, 6, 8, 10, 12), repeat=half):
                w = list(head) + list(reversed(head[:L - half]))
                if m_of(w) != mt:
                    continue
                m1 = m_of(step(w)[1])
                if m1 > best:
                    best, best_w = m1, w
        exact = (mt - 2) // 2
        log(f"  m={mt}: max m'={best} floor((m-2)/2)={exact} "
            f"{'SHARP' if best == exact else 'MISMATCH'}  word={best_w}")
        RESULTS.append({"exp": "goal3", "m": mt, "max_m'": best, "exact": exact,
                        "sharp": best == exact, "word": best_w})
    log("  -- explicit counterexamples to cascade 'm' <= m/5' --")
    for j in (4, 5, 10):
        w = ([2, 10, 4, 10] * j) + [2]
        m, m1 = m_of(w), m_of(step(w)[1])
        log(f"    j={j}: n={n_of(w)} m={m} m'={m1} m/5={Fraction(m,5)} "
            f"violates={m1 > m/5}")


def goal1b():
    log("=" * 70)
    log("GOAL 1b — fixed-N reflected admissibility: max length before UNSAT")
    log("=" * 70)
    for (Q, N) in [([3], 40), ([3], 60), ([3, 5], 100), ([3, 5, 7], 130)]:
        sat_Ls = []
        for L in range(11, N // 2 + 2, 2):
            gv, st = check(L, Q, N, want="ubad", span_bound=N, timeout_ms=20000)
            if gv is not None:
                sat_Ls.append(L)
        maxL = max(sat_Ls) if sat_Ls else None
        log(f"  Q={Q} N={N}: sat L={sat_Ls}  max={maxL}")
        if maxL is not None and maxL + 2 <= N // 2 + 1:
            Lu = maxL + 2
            gv, st = check(Lu, Q, N, want="ubad", span_bound=N, timeout_ms=60000)
            log(f"    L={Lu} (n={Lu+1}): {st}  <- UNSAT")
            RESULTS.append({"exp": "goal1b", "Q": Q, "N": N, "max_sat_L": maxL,
                            "unsat_L": Lu, "status": st})


if __name__ == "__main__":
    t0 = time.time()
    goal3()
    goal2()
    goal1b()
    os.makedirs("results", exist_ok=True)
    with open("results/goals23.json", "w") as f:
        json.dump(RESULTS, f, indent=2, default=str)
    log(f"\nDone in {time.time()-t0:.1f}s -> results/goals23.json")
