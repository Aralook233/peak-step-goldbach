# -*- coding: utf-8 -*-
"""
run_all.py — comprehensive SMT attack (fast residue-tracking encoding).
GOAL 1: sharpest (min-span) reflected-admissible U-bad word per prime-set size;
        fixed-N UNSAT for growing n0.
GOAL 2: boundary chains (5m = 2n).
GOAL 3: cascade constants.
"""
import json, os, time
from fractions import Fraction
from defs import (primes_upto, describe, m_of, n_of, span_of, step, offsets,
                  U_bad, is_refl_admissible)
from smt2 import check, min_span, build

RESULTS = []


def log(m):
    print(m, flush=True)


def row_short(gv):
    n, m, sp = n_of(gv), m_of(gv), span_of(gv)
    return {"n": n, "m": m, "span": sp, "m/n": str(Fraction(m, n)),
            "span/n": str(Fraction(sp, n)), "word": gv}


def goal1_sharpest():
    log("=" * 80)
    log("GOAL 1 — sharpest (min-span) admissible U-bad word vs prime set & length")
    log("=" * 80)
    Qsets = [[], [3], [3, 5], [3, 5, 7], [3, 5, 7, 11], [3, 5, 7, 11, 13],
             [3, 5, 7, 11, 13, 17]]
    lengths = [11, 13, 15, 17, 19, 21, 25]
    table = {}
    for Q in Qsets:
        key = tuple(Q)
        table[key] = []
        for L in lengths:
            gv, st = min_span(L, Q, 10**9, want="ubad", N_free=True, timeout_ms=90000)
            if gv is None:
                log(f"  Q={Q} L={L}: {st}")
                table[key].append({"L": L, "status": st})
                continue
            r = row_short(gv)
            r["L"] = L
            table[key].append(r)
            log(f"  Q={Q} L={L}: n={r['n']} m={r['m']} span={r['span']} "
                f"m/n={r['m/n']} span/n={r['span/n']}")
            log(f"        word={gv}")
        RESULTS.append({"exp": "goal1_sharpest", "Q": Q, "rows": table[key]})
    return table


def goal2_boundary():
    log("=" * 80)
    log("GOAL 2 — boundary chains 5m = 2n (min span)")
    log("=" * 80)
    Qsets = [[], [3], [3, 5], [3, 5, 7], [3, 5, 7, 11]]
    lengths = [9, 14, 19, 24, 29]   # n = L+1 divisible by 5
    for Q in Qsets:
        for L in lengths:
            gv, st = min_span(L, Q, 10**9, want="boundary", N_free=True, timeout_ms=90000)
            if gv is None:
                log(f"  Q={Q} L={L}: {st}")
                continue
            r = row_short(gv)
            log(f"  Q={Q} L={L}: n={r['n']} m={r['m']} span={r['span']} "
                f"span/n={r['span/n']} word={gv}")
            RESULTS.append({"exp": "goal2_boundary", "Q": Q, "L": L, **r})


def goal1_unsat():
    log("=" * 80)
    log("GOAL 1b — fixed-N existence + UNSAT for growing n0 (reflected admissibility)")
    log("=" * 80)
    for (Q, N) in [([3], 40), ([3], 60), ([3, 5], 100), ([3, 5, 7], 120)]:
        sat_Ls = []
        for L in range(11, N // 2 + 2, 2):
            gv, st = check(L, Q, N, want="ubad", span_bound=N, timeout_ms=30000)
            if gv is not None:
                sat_Ls.append(L)
        maxL = max(sat_Ls) if sat_Ls else None
        log(f"  Q={Q} N={N}: sat L values = {sat_Ls[:40]}  max={maxL}")
        if maxL is not None:
            Lu = maxL + 2
            gv, st = check(Lu, Q, N, want="ubad", span_bound=N, timeout_ms=60000)
            log(f"    -> L={Lu} (n={Lu+1}): {st}  [UNSAT certificate beyond max]")
            RESULTS.append({"exp": "goal1_unsat", "Q": Q, "N": N, "sat_Ls": sat_Ls,
                            "max_sat_L": maxL, "unsat_L": Lu, "unsat_status": st})


def goal3_cascade():
    log("=" * 80)
    log("GOAL 3 — cascade constants (m' <= ? for the step operator)")
    log("=" * 80)
    from itertools import product
    for m_target in range(2, 11):
        best, best_w = -1, None
        for L in range(3, 2 * m_target + 4):
            half = (L + 1) // 2
            for head in product((2, 4, 6, 8, 10, 12), repeat=half):
                w = list(head) + list(reversed(head[:L - half]))
                if m_of(w) != m_target:
                    continue
                m1 = m_of(step(w)[1])
                if m1 > best:
                    best, best_w = m1, w
        exact = (m_target - 2) // 2
        ok = best == exact
        log(f"  m={m_target}: max m'={best}  floor((m-2)/2)={exact}  "
            f"{'SHARP' if ok else 'MISMATCH'}   m/5={Fraction(m_target,5)} "
            f"(m'>m/5 for m>={4 if best>m_target/5 else '?'})  word={best_w}")
        RESULTS.append({"exp": "goal3_cascade", "m": m_target, "max_m'": best,
                        "sharp": ok, "word": best_w})
    # explicit counterexample family
    log("  --- explicit 'm' <= m/5' counterexamples (varying alternation) ---")
    for j in (4, 5, 10, 25):
        w = ([2, 10, 4, 10] * j) + [2]
        m, m1 = m_of(w), m_of(step(w)[1])
        log(f"    j={j}: n={n_of(w)} m={m} m'={m1}  m/5={Fraction(m,5)}  "
            f"violates m'<=m/5? {m1 > m/5}")


if __name__ == "__main__":
    t0 = time.time()
    goal1_sharpest()
    goal2_boundary()
    goal1_unsat()
    goal3_cascade()
    os.makedirs("results", exist_ok=True)
    with open("results/smt_results.json", "w") as f:
        json.dump(RESULTS, f, indent=2, default=str)
    log(f"\nDone in {time.time()-t0:.1f}s -> results/smt_results.json")
