#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Search for admissible negative-mean cycles + Pareto frontier + no-return-0 lemma.

Constraint (relaxed "no two distinct chain elements ≡ 0 mod q"): after the start
s_0 = 0, no prefix sum s_i (i >= 1) is ≡ 0 mod q for any prime q <= Q.  This is the
faithful cover fact (only q itself is ≡ 0 mod q among the primes of G(N)).
"""
from fractions import Fraction
from itertools import product
from math import gcd
from automaton import (sgn, THIRD, build_gap_graph, karp_min_mean, karp_max_mean,
                       mean_of_gapword, PRIMES_97, reflected_admissible)

def prefix_sums(word, n):
    """prefix sums s_0..s_{n-1} following the periodic gap word."""
    L = len(word)
    s = 0
    out = [0]
    for i in range(n - 1):
        s += word[i % L]
        out.append(s)
    return out

def first_return_to_zero(word, q):
    """First index i>=1 with s_i ≡ 0 (mod q), or None if never within q*L steps
    (None means drift Δ≡0 mod q and the period is clean, so admissible forever)."""
    L = len(word)
    Delta = sum(word)
    if Delta % q == 0:
        # periodic: check one period (i=1..L), plus s_0 excluded
        s = 0
        for i in range(1, L + 1):
            s += word[(i - 1) % L]
            if s % q == 0:
                return i
        return None  # admissible forever
    else:
        # drift nonzero: walk until we hit 0 (bounded by q*L)
        s = 0
        for i in range(1, q * L + 2):
            s += word[(i - 1) % L]
            if s % q == 0:
                return i
        return None

def max_admissible_len(word, primes):
    """Max n such that the chain s_0..s_{n-1} has no s_i ≡ 0 mod q (i>=1) for all q.
    None = unbounded (admissible forever)."""
    best = None
    for q in primes:
        r = first_return_to_zero(word, q)
        if r is None:
            continue  # this q never obstructs
        if best is None or r < best:
            best = r
    return best  # None = unbounded; else first obstruction index

def scan_negative(Gmax, maxlen, primes, eps=Fraction(1, 20)):
    """Enumerate gap words length <= maxlen over even gaps <= Gmax.
    Collect negative-mean words (mean(w) <= -eps) and their admissibility length."""
    gaps = list(range(2, Gmax + 1, 2))
    results = []
    for L in range(2, maxlen + 1):
        for word in product(gaps, repeat=L):
            mw = mean_of_gapword(word)
            if mw <= -eps:
                nlim = max_admissible_len(word, primes)
                span_rate = Fraction(sum(word), L)
                results.append((word, mw, span_rate, nlim))
    return results

def karp_pareto(Gmax, thetas):
    """Parametric spectral radii λ_min(θ), λ_max(θ).  Returns list of (θ, λ_min, λ_max)."""
    nodes, idx, edges, N, gaps = build_gap_graph(Gmax)
    out = []
    for th in thetas:
        thF = Fraction(th)
        e_min = [(u, v, w + thF * s, s) for (u, v, w, s) in edges]
        e_max = [(u, v, -(w + thF * s), s) for (u, v, w, s) in edges]
        lam_min = karp_min_mean(N, e_min)
        lam_max = -karp_min_mean(N, e_max)
        out.append((th, lam_min, lam_max))
    return out

if __name__ == "__main__":
    import sys

    print("=" * 78)
    print("PART 1 — no-return-0 lemma check on pure alternation (mod 3)")
    print("=" * 78)
    for a, b in [(2, 4), (2, 6), (2, 8), (4, 2), (4, 6), (6, 2), (2, 10), (4, 8)]:
        word = (a, b)
        r3 = first_return_to_zero(word, 3)
        r5 = first_return_to_zero(word, 5)
        print(f"  alternation a={a:2d} b={b:2d}: first 0-mod-3 at s_{r3}, 0-mod-5 at s_{r5}")

    print()
    print("=" * 78)
    print("PART 2 — Pareto frontier (unconditional automaton), λ_min/λ_max vs θ")
    print("=" * 78)
    for Gmax in [10, 16, 20]:
        thetas = [-1, -1//2, -1//4, -1//8, 0, 1//8, 1//4, 1//2, 1]
        print(f"  Gmax={Gmax}:")
        for th, lmin, lmax in karp_pareto(Gmax, thetas):
            print(f"    θ={th:>3}: λ_min={lmin}  λ_max={lmax}")

    print()
    print("=" * 78)
    print("PART 3 — negative-mean gap words vs admissibility (no-return-0)")
    print("=" * 78)
    primes = PRIMES_97[:6]   # q <= 13 for speed; extend below
    res = scan_negative(12, 8, primes, eps=Fraction(1, 20))
    print(f"  gaps<=12, len<=8, primes<={primes[-1]}: {len(res)} negative-mean words (mean<=-0.05)")
    # classify by admissibility length
    bounded = [r for r in res if r[3] is not None]
    unbounded = [r for r in res if r[3] is None]
    print(f"    bounded admissibility (first obstruction finite): {len(bounded)}")
    print(f"    unbounded (admissible forever): {len(unbounded)}")
    if bounded:
        maxn = max(r[3] for r in bounded)
        print(f"    max bounded admissibility length: {maxn}")
        # show the most persistent negative-mean words
        bounded.sort(key=lambda r: -(r[3] if r[3] is not None else -1))
        print("    top-8 by admissibility length:")
        for w, mw, sr, nlim in bounded[:8]:
            print(f"      word={w}  mean(w)={float(mw):+.4f}  span-rate={sr}  nlim={nlim}")
    if unbounded:
        print("    examples of UNBOUNDED (forever-admissible) negative-mean words:")
        for w, mw, sr, nlim in unbounded[:8]:
            print(f"      word={w}  mean(w)={float(mw):+.4f}  span-rate={sr}")
