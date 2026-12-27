# -*- coding: utf-8 -*-
"""
smt_attack.py — z3 SMT attack on the U-wall (5m <= 2n) for L-goldbach-hpe18v-peaks.

GOAL 1: encode "does there exist a reflected-admissible palindromic even-gap chain
         with m > 2n/5, span <= N, length n >= n0" and find the SHARPEST alternating
         word (min span / max m/n) per prime-set size, or UNSAT certificates.
GOAL 2: boundary (贴墙) chains with 5m = 2n exactly.
GOAL 3: machine-verify the cascade lemma constants (m' <= ?).

Encoding (exact, see defs.py):
  gap word g[0..L-1], n = L+1, even positive gaps, palindromic.
  peak_j  = g[j-1] < g[j] > g[j+1]  (strict interior local max).
  m = sum peaks;  U-bad <=> 5m > 2n;  boundary <=> 5m = 2n.
  offsets t_i = prefix sums (n values).  reflected-admissible mod q <=>
  exists a residue r_q with (t_i % q != r_q) and ((t_i - N) % q != r_q) for all i.
"""
from z3 import Int, Bool, If, Sum, Optimize, sat, unsat, Or, And, Solver, Not
from defs import primes_upto, describe, m_of, n_of, span_of, step, offsets, U_bad, is_pal, is_even
from fractions import Fraction


def make_vars(L, N):
    """g[0..L-1] Int vars, even, 2 <= g[i] <= N."""
    g = [Int(f"g{i}") for i in range(L)]
    return g


def prefix_sums(g):
    t = [0]
    s = 0
    for x in g:
        s = s + x
        t.append(s)
    return t


def encode(L, Q, N, want="ubad", span_bound=None, minimize_span=False):
    """
    Build an Optimize object encoding a palindromic even-gap word of length L
    (n = L+1) with:
      want == 'ubad'   : 5m > 2n  (U-bad)
      want == 'boundary': 5m = 2n (boundary chain)
      want == 'lbad'   : 5m < n   (L-bad, for GOAL 3 image checks)
    and reflected-admissibility mod every q in Q against the fixed N,
    and (optionally) span <= span_bound.
    Returns (opt, g, peaks, m).
    """
    opt = Optimize()
    g = make_vars(L, N)
    n = L + 1
    # even positive
    for i in range(L):
        opt.add(g[i] >= 2)
        opt.add(g[i] % 2 == 0)
        opt.add(g[i] <= N)
    # palindrome
    for i in range(L):
        opt.add(g[i] == g[L - 1 - i])
    # peaks
    peaks = [Bool(f"p{j}") for j in range(L)]
    for j in range(1, L - 1):
        opt.add(peaks[j] == And(g[j - 1] < g[j], g[j] > g[j + 1]))
    opt.add(peaks[0] == False)
    opt.add(peaks[L - 1] == False)
    m = Sum([If(peaks[j], 1, 0) for j in range(L)])
    # wall condition
    if want == "ubad":
        opt.add(5 * m > 2 * n)
    elif want == "boundary":
        opt.add(5 * m == 2 * n)
    elif want == "lbad":
        opt.add(5 * m < n)
    else:
        raise ValueError(want)
    # span bound
    if span_bound is not None:
        opt.add(Sum(g) <= span_bound)
    # reflected admissibility (fixed N)
    t = prefix_sums(g)
    for q in Q:
        rq = Int(f"r_{q}")
        opt.add(rq >= 0, rq <= q - 1)
        for ti in t:
            opt.add(ti % q != rq)
            opt.add((ti - N) % q != rq)
    if minimize_span:
        opt.minimize(Sum(g))
    return opt, g, peaks, m


def recover(model, g, peaks, L):
    gv = [model.eval(gi).as_long() for gi in g]
    pv = [bool(model.eval(pj)) for pj in peaks]
    m = sum(pv)
    return gv, pv, m


def min_span_word(L, Q, N, want="ubad", timeout_ms=60000):
    """Minimize span of a (want) admissible palindromic even word of length L."""
    opt, g, peaks, m = encode(L, Q, N, want=want, minimize_span=True)
    opt.set("timeout", timeout_ms)
    r = opt.check()
    if r != sat:
        return None, str(r)
    gv, pv, mv = recover(opt.model(), g, peaks, L)
    return gv, (n_of(gv), mv, span_of(gv), describe(gv, N, Q)), None


def exists_word(L, Q, N, want="ubad", span_bound=None, timeout_ms=60000):
    opt, g, peaks, m = encode(L, Q, N, want=want, span_bound=span_bound)
    opt.set("timeout", timeout_ms)
    r = opt.check()
    if r != sat:
        return None, str(r)
    gv, pv, mv = recover(opt.model(), g, peaks, L)
    return gv, (n_of(gv), mv, span_of(gv)), None


if __name__ == "__main__":
    # smoke test: MISSION violator length L=11, N=64, no admissibility
    print("=== smoke: L=11 (n=12), Q=[], N=64, U-bad exists? ===")
    gv, info, err = exists_word(11, [], 64, want="ubad")
    print("  found:", gv, "info:", info, "err:", err)

    print("\n=== smoke: min-span U-bad word, L=11, Q=[] ===")
    gv, info, err = min_span_word(11, [], 64, want="ubad")
    print("  found:", gv, "info:", info, "err:", err)

    print("\n=== smoke: boundary (5m=2n) word, L=9 (n=10) Q=[] ===")
    # n=10 -> 2n=20 -> 5m=20 -> m=4
    gv, info, err = min_span_word(9, [], 64, want="boundary")
    print("  found:", gv, "info:", info, "err:", err)
