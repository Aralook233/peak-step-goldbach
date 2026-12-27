# -*- coding: utf-8 -*-
"""Reproduce the TV/(nD) table for real G(N), and histogram the curvature d_i."""
import sys, math
sys.path.insert(0, r"F:\GoldBach\hpe_work\template")
from core import sieve_upto, goldbach_full, stats_from_gaps

def analyze(N):
    isp = sieve_upto(N)
    G = goldbach_full(N, isp)
    n = len(G)
    g = [G[i+1]-G[i] for i in range(n-1)]
    st = stats_from_gaps(g)
    TV = st['TV']
    D = max(abs(g[i]-g[i-1]) for i in range(1, n-1)) if n >= 3 else 0
    avg = (N-6)/(n-1) if n > 1 else 0
    return dict(N=N, n=n, TV=TV, D=D, ratio=TV/(n*D) if D else float('nan'),
                avg=avg, D_over_avg=D/avg)

if __name__ == '__main__':
    print(f"{'N':>10} {'n':>8} {'avg':>9} {'D':>8} {'D/avg':>7} {'TV':>10} {'TV/(nD)':>9}")
    for k in range(10, 28):
        N = 2**k
        r = analyze(N)
        print(f"{r['N']:>10} {r['n']:>8} {r['avg']:>9.2f} {r['D']:>8} "
              f"{r['D_over_avg']:>7.3f} {r['TV']:>10} {r['ratio']:>9.4f}")
