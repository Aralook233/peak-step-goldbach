# -*- coding: utf-8 -*-
"""Inspect G(2270), G(2398), G(4834), G(5188) gap + merged-gap structure."""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import goldbach_full
from attack import step_analysis


def D_of(g):
    if len(g) < 2:
        return 0
    return max(abs(g[i] - g[i - 1]) for i in range(1, len(g)))


for N in (2270, 2398, 4834, 5188):
    G = goldbach_full(N)
    g = [G[i + 1] - G[i] for i in range(len(G) - 1)]
    st = step_analysis(g)
    mg = st['new_gaps']
    st1 = step_analysis(mg)
    print(f"\n=== N={N}  n={len(G)}  m={st['m']} b={st['b']}  D0={D_of(g)} ===")
    print("gaps:", g)
    print("peaks(0-based gap idx):", [p for p in range(1, len(g)-1) if g[p-1]<g[p]>g[p+1]])
    print("merged gaps:", mg, " D1=", D_of(mg))
    print("round1: n'=", st1['n'], " m'=", st1['m'], " b'=", st1['b'], " E'=", st1['E'],
          " Sup1=", 5*st1['m'] <= 2*st1['n'])
