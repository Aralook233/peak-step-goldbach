#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
L-goldbach-hpe18v-peaks  —  finite-state / max-plus automaton for the RELAXED class.

Goal: decide whether E_N = o(n) for the relaxed class (palindromic even-gap chains
satisfying small-prime reflected admissibility + span budget + real density), by
building the weighted transition graph over (recent two gaps), computing exact
min/max mean-cycle weight (Karp), the max-plus spectral form λ(ρ) as a function of
the span-rate ρ, and searching for admissible negative-mean cycles.

Objective (exact):  for a gap word  g_1..g_m  (all even > 0),
    A_i = sgn(g_i − g_{i−1})  (i = 2..m),   P_i = A_i·A_{i+1}  (i = 2..m−1),
    w_i = P_i + 1/3,   S = Σ P_i,   E = Σ w_i = S + (m−2)/3.
For the full palindromic chain (n = 2k elements), E_N = 2·S_half − 1_{d_k≠0} + (n−3)/3,
so  E_N = o(n)  ⟺  mean(w) → 0  over the half-walk.

Convention: a transition (a,b) --c--> (b,c) reads the new gap c and emits
    w = sgn(b−a)·sgn(c−b) + 1/3   (the window (g_{i−1}, g_i, g_{i+1}) = (a,b,c))
with span cost = c.  A cycle of L edges = a periodic gap word of period L,
mean(w) = Σw/L,  mean-span (span-rate) = Σg/L = average gap.

All arithmetic exact (fractions.Fraction).  No submission.
"""
from fractions import Fraction
from itertools import product
from math import gcd, log

THIRD = Fraction(1, 3)

def sgn(x):
    return (x > 0) - (x < 0)

# ---------------------------------------------------------------- core graph

def build_gap_graph(Gmax):
    """Nodes = ordered pairs (a,b) of even gaps in {2,...,Gmax}.
    Edge (a,b)->(b,c) for every even c <= Gmax, weight w(c as next gap), span c.
    Returns (nodes, idx, edges, gaps) with edges = [(u, v, w, span), ...]."""
    gaps = list(range(2, Gmax + 1, 2))
    nodes = [(a, b) for a in gaps for b in gaps]
    idx = {n: i for i, n in enumerate(nodes)}
    N = len(nodes)
    edges = []
    for i, (a, b) in enumerate(nodes):
        sb = sgn(b - a)
        for c in gaps:
            P = sb * sgn(c - b)
            w = Fraction(3 * P + 1, 3)          # P + 1/3
            v = idx[(b, c)]
            edges.append((i, v, w, c))
    return nodes, idx, edges, N, gaps


# ---------------------------------------------------------------- Karp (exact)

def karp_min_mean(N, edges):
    """Exact minimum mean-cycle weight via Karp (1978).
    edges = [(u, v, w), ...] with w a Fraction.  Returns Fraction."""
    BIG = Fraction(10**18, 1)
    D = [[BIG] * N for _ in range(N + 1)]
    D[0] = [Fraction(0)] * N                      # all nodes are cycle starts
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


def karp_max_mean(N, edges):
    """Exact maximum mean-cycle weight (negate, Karp, negate)."""
    neg = [(u, v, -w, s) for (u, v, w, s) in edges]
    return -karp_min_mean(N, neg)


def mean_of_gapword(word):
    """mean(w) of a periodic gap word (cyclic wrap).  word = tuple of even ints."""
    L = len(word)
    tot = Fraction(0)
    for i in range(L):
        a = word[(i - 1) % L]
        b = word[i]
        c = word[(i + 1) % L]
        P = sgn(b - a) * sgn(c - b)
        tot += Fraction(3 * P + 1, 3)
    return tot / L


# ---------------------------------------------------------------- Pareto (max-plus spectral form)

def spectral_form(Gmax, theta_list):
    """Parametric max-plus spectral radii:
       λ_min(θ) = min cycle mean of (w + θ·span),  λ_max(θ) = max cycle mean.
    Returns dict θ -> (λ_min, λ_max)."""
    nodes, idx, edges, N, gaps = build_gap_graph(Gmax)
    out = {}
    for th in theta_list:
        thF = Fraction(th)
        e_min = [(u, v, w + thF * s, s) for (u, v, w, s) in edges]
        e_max = [(u, v, -(w + thF * s), s) for (u, v, w, s) in edges]
        lam_min = karp_min_mean(N, e_min)
        lam_max = -karp_min_mean(N, e_max)
        out[th] = (lam_min, lam_max)
    return out, N, edges


# ---------------------------------------------------------------- reflected admissibility

def reflected_admissible(offsets, Nval, primes):
    """offsets = sorted list of chain elements (s_0..s_{n-1}), Nval = span (even).
    Reflected-admissible iff for every q in primes the reflected set
    {s_i} ∪ {Nval − s_i} does not cover all of Z/q.  Returns (ok, witness_q)."""
    for q in primes:
        res = set()
        for s in offsets:
            res.add(s % q)
            res.add((Nval - s) % q)
        if len(res) >= q:
            return False, q
    return True, None


def offsets_of_chain(gaps):
    s = 0
    offs = [0]
    for g in gaps:
        s += g
        offs.append(s)
    return offs


def periodic_offsets(word, n):
    """First n offsets (s_0..s_{n-1}) of the chain following the periodic gap word."""
    L = len(word)
    offs = [0]
    s = 0
    for i in range(n - 1):
        s += word[i % L]
        offs.append(s)
    return offs


PRIMES_97 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
             53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def primorial(k):
    p = 1
    for q in PRIMES_97:
        if q > k:
            break
        p *= q
    return p


# ---------------------------------------------------------------- main

if __name__ == "__main__":
    import sys
    for Gmax in [6, 10, 16, 20, 30]:
        nodes, idx, edges, N, gaps = build_gap_graph(Gmax)
        mu_min = karp_min_mean(N, edges)
        mu_max = karp_max_mean(N, edges)
        print(f"Gmax={Gmax:3d}  states={N:5d}  edges={len(edges):8d}  "
              f"min-mean={mu_min}  max-mean={mu_max}  "
              f"(min as float {float(mu_min):.6f}, max {float(mu_max):.6f})")
