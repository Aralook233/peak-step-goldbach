#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Admissibility-aware automaton: fold the cover-fact constraint ("no second element
≡ 0 mod q") into the state as (recent two gaps, prefix-sum mod M).  Delete
transitions that create a second zero-residue.  Compute the exact min/max mean
cycle weight (Karp) and the telescoping potential Φ (LP) for small Q.

Constraint used: the relative walk s_0=0, s_i ≡ 0 (mod q) is allowed at most once
(i.e. s_i ≢ 0 mod q for i>=1, for every odd prime q <= Q).  This is the faithful
cover fact (only q itself is ≡ 0 mod q in G(N)).
"""
from fractions import Fraction
from itertools import product
from automaton import sgn, PRIMES_97

def build_admissible_graph(Gmax, Q):
    gaps = list(range(2, Gmax + 1, 2))
    primes = [q for q in PRIMES_97 if q <= Q and q != 2]
    M = 1
    for q in primes:
        M *= q
    # state = (a, b, s mod M)
    states = [(a, b, s) for a in gaps for b in gaps for s in range(M)]
    idx = {st: i for i, st in enumerate(states)}
    N = len(states)
    edges = []
    for (a, b, s) in states:
        sb = sgn(b - a)
        for c in gaps:
            s2 = (s + c) % M
            ok = True
            for q in primes:
                if s2 % q == 0:
                    ok = False
                    break
            if not ok:
                continue
            P = sb * sgn(c - b)
            w = Fraction(3 * P + 1, 3)
            edges.append((idx[(a, b, s)], idx[(b, c, s2)], w, c))
    return states, idx, edges, N, gaps, primes, M


def karp_min_mean(N, edges):
    BIG = Fraction(10**18, 1)
    D = [[BIG] * N for _ in range(N + 1)]
    D[0] = [Fraction(0)] * N
    for k in range(1, N + 1):
        Dk = D[k]
        Dk1 = D[k - 1]
        for (u, v, w, _s) in edges:
            cand = Dk1[u] + w
            if cand < Dk[v]:
                Dk[v] = cand
    DN = D[N]
    mu = None
    for v in range(N):
        m = None
        for k in range(N):
            val = (DN[v] - D[k][v]) / (N - k)
            if m is None or val > m:
                m = val
        if mu is None or m < mu:
            mu = m
    return mu


def potential_lp(states, edges, N, eps):
    """Find a potential Φ and bound so that mean-cycle weight >= -eps is certified
    iff the system  Φ(v) - Φ(u) <= w - (-eps)  has no negative cycle, i.e. the
    graph with weights w + eps has no negative cycle.  We return feasibility of
    the shifted graph having min mean >= -eps (== no negative cycle).
    This is the LP/mean-payoff certification: min-mean >= -eps."""
    shift = [(u, v, w + Fraction(eps), s) for (u, v, w, s) in edges]
    mu = karp_min_mean(N, shift)
    return mu >= 0, mu


if __name__ == "__main__":
    import sys
    print("Admissibility-aware automaton (cover fact folded into state):")
    print("  min mean-cycle weight as Q and Gmax grow (unconditional = -2/3).\n")
    print(f"{'Gmax':>5} {'Q':>3} {'states':>7} {'edges':>8} {'min-mean':>10} {'max-mean':>10}")
    for Gmax in [8, 12, 16, 20]:
        for Q in [3, 5]:
            states, idx, edges, N, gaps, primes, M = build_admissible_graph(Gmax, Q)
            if N > 8000:
                print(f"{Gmax:5d} {Q:3d} {N:7d}  (skip: too large)")
                continue
            mn = karp_min_mean(N, edges)
            mx = -karp_min_mean(N, [(u, v, -w, s) for (u, v, w, s) in edges])
            print(f"{Gmax:5d} {Q:3d} {N:7d} {len(edges):8d} {str(mn):>10} {str(mx):>10}")

    # potential certification: for the q=3 automaton at Gmax=20, smallest eps s.t. min-mean >= -eps
    print("\nPotential (LP) certification, Gmax=20, Q=3:")
    states, idx, edges, N, gaps, primes, M = build_admissible_graph(20, 3)
    mn = karp_min_mean(N, edges)
    print(f"  min-mean (Q=3) = {mn} = {float(mn):.6f}")
    print(f"  -> certified E_N >= {mn}·n + O(boundary) ;  |E_N| = o(n) needs |min-mean| -> 0")
