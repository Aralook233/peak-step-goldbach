# -*- coding: utf-8 -*-
"""
propupper/verify_final.py -- exact round-by-round table for the sharpest
real counterexamples to S-upper propagation under the D-bound.
"""
import sys, math
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import goldbach_full
from attack import step_analysis


def D_of(g):
    if len(g) < 2:
        return 0
    return max(abs(g[i] - g[i - 1]) for i in range(1, len(g)))


def all_rounds(g):
    recs = []
    cur = list(g)
    while len(cur) >= 1:
        st = step_analysis(cur)
        n, m = st['n'], st['m']
        recs.append(dict(n=n, m=m, b=st['b'], E=st['E'], D=D_of(cur),
                         Sup=5 * m <= 2 * n, Slo=n <= 5 * m, ngaps=len(cur) - 1))
        cur = st['new_gaps']
    return recs


for N in (2270, 2398, 4814, 650):
    G = goldbach_full(N)
    g = [G[i + 1] - G[i] for i in range(len(G) - 1)]
    recs = all_rounds(g)
    log2 = math.log(N) ** 2
    print(f"\n===== G({N})  n={len(G)}  log^2 N = {log2:.3f} =====")
    for t, r in enumerate(recs):
        print(f"  round {t}: n={r['n']:>4} m={r['m']:>3} b={r['b']:>3} E={r['E']:>3} "
              f"D={r['D']:>4}  Sup={int(r['Sup'])} (5m={5*r['m']:>4} vs 2n={2*r['n']:>4}) "
              f"Slo={int(r['Slo'])}")
    maxD = max(r['D'] for r in recs)
    print(f"  max over rounds D = {maxD} = {maxD/log2:.3f} * log^2 N")
