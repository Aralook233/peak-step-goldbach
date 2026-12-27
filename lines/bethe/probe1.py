#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
hpe-bethe probe 1 — order parameter + transfer-matrix structure of the
admissible-gap-chain ensemble.

Model: cyclic even-gap word g_1..g_n (g_i in {2,4,...,2*mmax}), weight
  prod_i x^{g_i/2} * prod_i y^{A_i A_{i+1}},  A_i = sgn(g_{i+1}-g_i)
  (x = e^{-2 beta}, y = e^{-h}).
Transfer matrix on state (a,b)=(last two gaps):
  T[(a,b),(b,c)] = x^{c/2} * y^{sgn(b-a)*sgn(c-b)}.
Partition fn (unconstrained cyclic) Z_n = Tr(T^n).

Key observables:
  order parameter  m = <(1/n) sum A_i A_{i+1}> = d ln(lambda)/d ln(y)
  weight mean      w = m + 1/3.
"""
from fractions import Fraction
import numpy as np
import sympy as sp

def sgn(x):
    return (x > 0) - (x < 0)

def build_index(mmax):
    gaps = list(range(2, 2*mmax+1, 2))
    nodes = [(a, b) for a in gaps for b in gaps]
    idx = {n: i for i, n in enumerate(nodes)}
    return gaps, nodes, idx

# ---------------------------------------------------------------- numeric T(x,y)
def build_T_numeric(mmax, x=1.0, y=1.0):
    gaps, nodes, idx = build_index(mmax)
    N = len(nodes)
    T = np.zeros((N, N))
    for (a, b) in nodes:
        u = idx[(a, b)]
        sb = sgn(b - a)
        for c in gaps:
            P = sb * sgn(c - b)          # = A_i * A_{i+1}
            v = idx[(b, c)]
            T[u, v] = (x ** (c // 2)) * (y ** P)
    return T, nodes, idx

def perron(T):
    """Perron (dominant) eigenvalue and its right/left eigenvectors."""
    w, V = np.linalg.eig(T)
    k = int(np.argmax(np.abs(w)))
    lam = w[k]
    # right eigenvector
    r = V[:, k]
    r = r / r.sum()
    # left eigenvector = eigenvector of T^T with same eigenvalue
    wl, Vl = np.linalg.eig(T.T)
    kl = int(np.argmin(np.abs(wl - lam)))
    l = Vl[:, kl]
    l = l / (l @ r)   # normalize so l.r = 1
    return lam, r, l

def order_param_numeric(mmax, x=1.0, y=1.0):
    """m = <A_i A_{i+1}> from Perron eigenvectors (exact at x=1,y=1).
    Uses d ln lam / d ln y = (1/lam) sum_{uv} l_u * dT_uv/dln y * r_v / (l.r)."""
    gaps, nodes, idx = build_index(mmax)
    T, _, _ = build_T_numeric(mmax, x, y)
    lam, r, l = perron(T)
    # dT_uv / d ln y  =  P * y^P   (P = sgn(b-a)sgn(c-b))
    acc = 0.0
    for (a, b) in nodes:
        u = idx[(a, b)]
        sb = sgn(b - a)
        for c in gaps:
            P = sb * sgn(c - b)
            v = idx[(b, c)]
            dT = P * (y ** P) * (x ** (c // 2))
            acc += l[u] * dT * r[v]
    m = acc / lam          # since l.r = 1
    return lam, m

# ---------------------------------------------------------------- main
if __name__ == "__main__":
    import sys
    try: sys.stdout.reconfigure(encoding="utf-8")
    except Exception: pass

    print("=" * 72)
    print("A. Order parameter  m = <A_i A_{i+1}>  (x=1 uniform, y=1) vs mmax")
    print("   (exchangeable prediction: m -> -1/3)")
    print("=" * 72)
    for mmax in [2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 30]:
        lam, m = order_param_numeric(mmax)
        print(f"   mmax={mmax:3d} (Gmax={2*mmax:3d})  states={mmax**2:5d}  "
              f"lam={lam:12.8f}  m={m:+.8f}   (m+1/3={m+1/3:+.8f})")
