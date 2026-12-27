#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Max-plus spectral form lambda(theta) and the positive (monotone) side's density."""
from fractions import Fraction
from automaton import build_gap_graph, karp_min_mean, karp_max_mean

def pareto(Gmax, thetas):
    nodes, idx, edges, N, gaps = build_gap_graph(Gmax)
    rows = []
    for th in thetas:
        thF = Fraction(th)
        e = [(u, v, w + thF * s, s) for (u, v, w, s) in edges]
        lam_min = karp_min_mean(N, e)
        lam_max = -karp_min_mean(N, [(u, v, -(w + thF * s), s) for (u, v, w, s) in edges])
        rows.append((th, lam_min, lam_max))
    return rows

if __name__ == "__main__":
    import sys
    print("Max-plus spectral radii lambda(theta) = max/min cycle-mean of (w + theta·span).")
    print("theta<0 penalizes span -> small-span cycles; theta>0 rewards span -> large-span cycles.\n")
    thetas = [Fraction(-2), Fraction(-1), Fraction(-1,2), Fraction(-1,4), Fraction(0),
              Fraction(1,4), Fraction(1,2), Fraction(1), Fraction(2)]
    for Gmax in [10, 20]:
        print(f"Gmax={Gmax}:")
        for th, lmin, lmax in pareto(Gmax, thetas):
            print(f"   theta={str(th):>5}  lambda_min={str(lmin):>8}  lambda_max={str(lmax):>8}  "
                  f"(float min {float(lmin):+.4f}, max {float(lmax):+.4f})")
        print()

    print("=" * 72)
    print("Positive side: unimodal family density -> 0 (L-wall violator).")
    print("unimodal gaps 2,4,...,2k,...,2 : n=2k elements, span=2k^2, E=n-5 (mean(w)->4/3)")
    print("density = n·log^2(span)/span = 2k·log^2(2k^2)/(2k^2) = log^2(2k^2)/k -> 0.")
    import math
    for k in [7, 49, 343, 2401, 16807]:
        span = 2*k*k
        n = 2*k
        dens = n*math.log(span)**2/span
        print(f"   k={k:6d}: n={n:6d} span={span:12d} density={dens:.4f}")
