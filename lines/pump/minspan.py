#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
minspan — exact min span-rate of admissible alternating words for a set Q of odd primes.

By translation symmetry of the (g,d,r) residue automaton, the minimum is attained with
the missed residue = 0 mod every q, i.e. the walk lives on the units (Z/P)^x where
P = primorial(Q): all positive offsets are coprime to P.  t_0 = 0 is hit once, so the
word is admissible for every q in Q.

min span-rate = exact Karp min-mean-cycle of the unit graph with edge weight = gap.
"""
import sys
from fractions import Fraction
from math import gcd

def primorial(qs):
    p = 1
    for q in qs:
        p *= q
    return p

def karp_min_mean(N, edges):
    INF = Fraction(10**15)
    D = [[INF] * N for _ in range(N + 1)]
    D[0] = [Fraction(0)] * N
    for k in range(1, N + 1):
        Dk = D[k]
        Dk1 = D[k - 1]
        for (u, v, w) in edges:
            cand = Dk1[u] + w
            if cand < Dk[v]:
                Dk[v] = cand
    mu = None
    for v in range(N):
        m = None
        for k in range(N):
            val = (D[N][v] - D[k][v]) / (N - k)
            if m is None or val > m:
                m = val
        if mu is None or m < mu:
            mu = m
    return mu

def min_span(qs, Gmax):
    P = primorial(qs)
    gaps = list(range(2, Gmax + 1, 2))
    units = [r for r in range(P) if gcd(r, P) == 1]
    # nodes (g, d, r) with r a unit; but a unit minus a gap might leave units.
    # Include all (g,d,r) with r unit; edges keep r' = r + gp a unit.
    nodes = [(g, d, r) for g in gaps for d in (+1, -1) for r in units]
    idx = {n: i for i, n in enumerate(nodes)}
    edges = []
    for g, d, r in nodes:
        for gp in gaps:
            if d == +1 and gp <= g:
                continue
            if d == -1 and gp >= g:
                continue
            rp = (r + gp) % P
            if gcd(rp, P) != 1:
                continue
            edges.append((idx[(g, d, r)], idx[(gp, -d, rp)], gp))
    if not edges:
        return None
    return karp_min_mean(len(nodes), edges), P, len(nodes)

if __name__ == "__main__":
    qs = [int(x) for x in sys.argv[1].split(',')]
    Gmax = int(sys.argv[2])
    res = min_span(qs, Gmax)
    if res is None:
        print(f"Q={qs} Gmax={Gmax}: no admissible alternating word")
    else:
        mu, P, V = res
        print(f"Q={qs} Gmax={Gmax}: P={P} units={len([r for r in range(P) if __import__('math').gcd(r,P)==1])} "
              f"min span-rate = {mu} = {float(mu):.6f}")
