# -*- coding: utf-8 -*-
"""
propupper/recon.py -- reconnaissance for the S-upper propagation question.

Question (lead):
  (round-0 5m <= 2n)  AND  (D(S_t) <= C log^2 N for all rounds t)
  =>  round-1 5m' <= 2n'   ?

Here D = max second difference of the (original / merged / ...) gap list.
Round-1: n' = m (round-0 peak count), m' = peaks of the merged gap list.

Reconnaissance:
  (A) real G(N): find round-1 S-upper failures, report D0, D1, D2.
  (B) reproduce the F46/F4 family facts.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import goldbach_full, offsets_from_gaps, local_analysis, primes_upto
from attack import step_analysis


def D_of(g):
    if len(g) < 2:
        return 0
    return max(abs(g[i] - g[i - 1]) for i in range(1, len(g)))


def rounds(g):
    recs = []
    cur = list(g)
    while True:
        st = step_analysis(cur)
        recs.append(dict(g=cur, D=D_of(cur), n=st['n'], m=st['m'], b=st['b'], E=st['E'],
                         new_gaps=st['new_gaps']))
        cur = st['new_gaps']
        if len(cur) < 1:
            break
    return recs


def report_g(N):
    G = goldbach_full(N)
    g = [G[i + 1] - G[i] for i in range(len(G) - 1)]
    recs = rounds(g)
    print(f"N={N}  n={len(G)}")
    for t, r in enumerate(recs):
        n, m = r['n'], r['m']
        sup = 5 * m <= 2 * n
        slo = n <= 5 * m
        print(f"  round {t}: n={n} m={m} b={r['b']} E={r['E']} D={r['D']} "
              f"Sup={int(sup)} Slo={int(slo)}  ngaps={len(r['g'])-1}")
    return recs


if __name__ == '__main__':
    for N in (672, 1560, 2270, 4834, 5188):
        report_g(N)
        print()
