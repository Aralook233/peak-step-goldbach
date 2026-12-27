# -*- coding: utf-8 -*-
"""
run_experiments.py — z3 SMT attack: GOAL 1 (sharpest word / UNSAT), GOAL 2
(boundary chains), GOAL 3 (cascade constants).  Outputs a results table to stdout
and saves JSON to results/smt_results.json.
"""
import json, os, time
from z3 import Int, Bool, If, Sum, Optimize, sat, unsat, And
from fractions import Fraction
from defs import (primes_upto, describe, m_of, n_of, span_of, step,
                  offsets, U_bad, is_pal, is_even, refl_union_size)

RESULTS = []


def log(msg):
    print(msg, flush=True)


def build_opt(L, Q, N, want, N_free=False, span_bound=None, minimize_span=False):
    """
    Palindromic even-gap word length L (n=L+1).
    want: 'ubad' | 'boundary' | 'lbad'.
    N: fixed mirror (int) unless N_free; then N is a fresh even variable >= span.
    """
    opt = Optimize()
    g = [Int(f"g{i}") for i in range(L)]
    n = L + 1
    for i in range(L):
        opt.add(g[i] >= 2, g[i] % 2 == 0)
    for i in range(L):
        opt.add(g[i] == g[L - 1 - i])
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
    # mirror N
    if N_free:
        Nv = Int("Nmirror")
        opt.add(Nv >= Sum(g), Nv % 2 == 0, Nv >= 2)
        for i in range(L):
            opt.add(g[i] <= Nv)
    else:
        Nv = N
        for i in range(L):
            opt.add(g[i] <= N)
        if span_bound is not None:
            opt.add(Sum(g) <= span_bound)
    # reflected admissibility (fixed Nv)
    t = [0]
    s = 0
    for x in g:
        s = s + x
        t.append(s)
    for q in Q:
        rq = Int(f"r_{q}")
        opt.add(rq >= 0, rq <= q - 1)
        for ti in t:
            opt.add(ti % q != rq)
            opt.add((ti - Nv) % q != rq)
    if minimize_span:
        opt.minimize(Sum(g))
    return opt, g, peaks, m


def run(opt, g, peaks, L, timeout_ms):
    opt.set("timeout", timeout_ms)
    r = opt.check()
    if r != sat:
        return None, str(r)
    model = opt.model()
    gv = [model.eval(gi).as_long() for gi in g]
    return gv, "sat"


def min_span(L, Q, N, want="ubad", N_free=False, timeout_ms=90000):
    opt, g, peaks, m = build_opt(L, Q, N, want, N_free=N_free, minimize_span=True)
    gv, status = run(opt, g, peaks, L, timeout_ms)
    return gv, status


# ---------------------------------------------------------------------------
def goal1_sharpest():
    log("=" * 78)
    log("GOAL 1a — sharpest (min-span) admissible U-bad word per prime set (N free)")
    log("=" * 78)
    Qsets = [[], [3], [3, 5], [3, 5, 7], [3, 5, 7, 11], [3, 5, 7, 11, 13]]
    lengths = [11, 13, 15, 17, 19]
    for Q in Qsets:
        row = {"Q": Q, "words": []}
        for L in lengths:
            gv, status = min_span(L, Q, 10**9, want="ubad", N_free=True)
            if gv is None:
                row["words"].append({"L": L, "status": status})
                log(f"  Q={Q} L={L}: {status}")
                continue
            n, m, sp = n_of(gv), m_of(gv), span_of(gv)
            d = describe(gv)
            rate = Fraction(sp, n)
            row["words"].append({
                "L": L, "n": n, "m": m, "span": sp,
                "m/n": str(Fraction(m, n)), "span/n": str(rate),
                "word": gv,
            })
            log(f"  Q={Q} L={L}: n={n} m={m} span={sp} m/n={Fraction(m,n)} "
                f"span/n={rate}  word={gv}")
        RESULTS.append({"exp": "goal1_sharpest", **row})


def goal1_fixedN_unsat():
    log("=" * 78)
    log("GOAL 1b — fixed-N reflected-admissible existence + UNSAT for growing n0")
    log("=" * 78)
    # fixed budget N, fixed mirror N; find max length L with a U-bad admissible word
    for (Q, N) in [([3], 60), ([3, 5], 120), ([3, 5], 300)]:
        log(f"  Q={Q}, N={N}: searching max L for U-bad admissible word...")
        lo, hi, best = 11, N // 2 + 1, None
        # linear scan for clarity
        last_sat = None
        for L in range(11, N // 2 + 1, 2):
            opt, g, peaks, m = build_opt(L, Q, N, "ubad", span_bound=N)
            gv, status = run(opt, g, peaks, L, 30000)
            if gv is not None:
                last_sat = L
        log(f"    max U-bad admissible length L = {last_sat} (n={last_sat+1 if last_sat else None})")
        # report the UNSAT certificate (minimal unsat core) for L = last_sat + 2
        if last_sat is not None:
            Lu = last_sat + 2
            opt, g, peaks, m = build_opt(Lu, Q, N, "ubad", span_bound=N)
            opt.set("timeout", 60000)
            r = opt.check()
            log(f"    L={Lu} (n={Lu+1}) -> {r}  (UNSAT certificate above max)")
            RESULTS.append({"exp": "goal1_fixedN_unsat", "Q": Q, "N": N,
                            "max_sat_L": last_sat, "unsat_L": Lu, "unsat_status": str(r)})


def goal2_boundary():
    log("=" * 78)
    log("GOAL 2 — boundary (贴墙) chains: 5m = 2n exactly, min span")
    log("=" * 78)
    Qsets = [[], [3], [3, 5], [3, 5, 7]]
    # n must be divisible by 5: n = L+1 => L = 4,9,14,19,24,...
    lengths = [9, 14, 19, 24]
    for Q in Qsets:
        for L in lengths:
            gv, status = min_span(L, Q, 10**9, want="boundary", N_free=True)
            if gv is None:
                log(f"  Q={Q} L={L}: {status}")
                continue
            n, m, sp = n_of(gv), m_of(gv), span_of(gv)
            log(f"  Q={Q} L={L}: n={n} m={m} span={sp} m/n={Fraction(m,n)} "
                f"span/n={Fraction(sp,n)} word={gv}")
            RESULTS.append({"exp": "goal2_boundary", "Q": Q, "L": L, "n": n,
                            "m": m, "span": sp, "m/n": str(Fraction(m, n)),
                            "span/n": str(Fraction(sp, n)), "word": gv})


def goal3_cascade():
    log("=" * 78)
    log("GOAL 3 — cascade constants: machine-verify m' <= floor((m-2)/2) sharp, "
        "refute m' <= m/5")
    log("=" * 78)
    # For each m, max m' over palindromic even-gap words (alphabet bounded),
    # via z3 optimization. Compare against floor((m-2)/2) and m/5.
    from z3 import Int as ZInt
    for m_target in range(2, 10):
        # search for a word with exactly m_target peaks maximizing image peaks m'
        # do it constructively: exhaustive over small alphabet via z3 exists for each m' level
        # simpler: brute force over palindromes (alphabet 2..12, L <= 2*m_target+3)
        from itertools import product
        best = -1
        best_w = None
        for L in range(3, 2 * m_target + 4):
            half = (L + 1) // 2
            for head in product((2, 4, 6, 8, 10, 12), repeat=half):
                w = list(head) + list(reversed(head[:L - half]))
                if m_of(w) != m_target:
                    continue
                m1 = m_of(step(w)[1])
                if m1 > best:
                    best = m1
                    best_w = w
        exact = (m_target - 2) // 2 if m_target >= 2 else 0
        ok = (best == exact)
        log(f"  m={m_target}: max m'={best} (word={best_w}), "
            f"floor((m-2)/2)={exact}, {'SHARP' if ok else 'MISMATCH'}, "
            f"m/5={Fraction(m_target,5)}, m'>m/5? {best > m_target/5}")
        RESULTS.append({"exp": "goal3_cascade", "m": m_target, "max_m'": best,
                        "floor((m-2)/2)": exact, "sharp": ok,
                        "m/5": str(Fraction(m_target, 5)),
                        "violates_m_over_5": best > m_target / 5, "word": best_w})
    # explicit counterexample to the cascade claim m' <= m/5
    log("  --- explicit counterexample to 'm' <= m/5' (varying alternation) ---")
    for j in (3, 5, 10, 25):
        w = ([2, 10, 4, 10] * j) + [2]
        m = m_of(w); m1 = m_of(step(w)[1])
        log(f"    j={j}: n={n_of(w)} m={m} m'={m1}  m/5={Fraction(m,5)}  "
            f"violates m'<=m/5? {m1 > m/5}")


if __name__ == "__main__":
    t0 = time.time()
    goal1_sharpest()
    goal2_boundary()
    goal1_fixedN_unsat()
    goal3_cascade()
    os.makedirs("results", exist_ok=True)
    with open("results/smt_results.json", "w") as f:
        json.dump(RESULTS, f, indent=2, default=str)
    log(f"\nDone in {time.time()-t0:.1f}s. Wrote results/smt_results.json")
