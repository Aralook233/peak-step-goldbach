#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
find_witness — exact min span-rate + witness for admissible alternating words.

Uses the (g, d, r) automaton (r mod P = primorial(Q)), alternating direction,
deletes forbidden residues (one per q), Karp min-mean-cycle (exact Fraction).

This is a correct/exact rewrite of altlemma/minrate.py (which used float SPFA).
"""
import sys
from fractions import Fraction
from itertools import product

def primorial(qs):
    p = 1
    for q in qs:
        p *= q
    return p

def build(qs, Gmax):
    gaps = list(range(2, Gmax + 1, 2))
    P = primorial(qs)
    nodes = [(g, d, r) for g in gaps for d in (+1, -1) for r in range(P)]
    idx = {n: i for i, n in enumerate(nodes)}
    edges = []
    for g, d, r in nodes:
        for gp in gaps:
            if d == +1 and gp <= g:
                continue
            if d == -1 and gp >= g:
                continue
            v = idx[(gp, -d, (r + gp) % P)]
            edges.append((idx[(g, d, r)], v, gp))
    return nodes, idx, edges, P, gaps

def karp_min_mean(N, edges):
    """edges = [(u,v,w)], exact Fraction min mean cycle."""
    INF = Fraction(10**12)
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

def search(qs, Gmax, ret_cycle=False):
    qs = list(qs)
    nodes, idx, edges, P, gaps = build(qs, Gmax)
    best = None
    best_combo = None
    best_cycle = None
    for combo in product(*[range(q) for q in qs]):
        forb = set()
        for r in range(P):
            for q, m in zip(qs, combo):
                if r % q == m:
                    forb.add(r)
                    break
        keep = [n for n in nodes if n[2] not in forb]
        if not keep:
            continue
        kidx = {n: i for i, n in enumerate(keep)}
        E = []
        for (u, v, w) in edges:
            a = nodes[u]; b = nodes[v]
            if a[2] in forb or b[2] in forb:
                continue
            E.append((kidx[a], kidx[b], w))
        if not E:
            continue
        mu = karp_min_mean(len(keep), E)
        if mu is not None and (best is None or mu < best):
            best = mu
            best_combo = combo
    return best, best_combo

if __name__ == "__main__":
    qs = [int(x) for x in sys.argv[1].split(',')]
    Gmax = int(sys.argv[2])
    b, combo = search(qs, Gmax)
    print(f"Q={qs} Gmax={Gmax}: min span-rate = {b}  (missed residues {combo})")
