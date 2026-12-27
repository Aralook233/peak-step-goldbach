# -*- coding: utf-8 -*-
"""census2.py -- full real-G(N) census to Nmax with per-condition worst cases."""
import sys, json
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
from attack import step_analysis, conds, all_conds, admissible_offsets
from core import goldbach_full, sieve_upto, offsets_from_gaps

Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
isp = sieve_upto(Nmax)
viol = []          # (N, n, m, n1, m1, b1, E1, verdict, c1)
worst = {'U1': (0, None), 'L1': (0, None), 'Sup1': (0, None), 'Slo1': (0, None)}
by_verdict = {'ADMISSIBLE': 0, 'PINNED': 0, 'IMPOSSIBLE': 0}
n_valid0 = 0
n_valid1 = 0
for N in range(4, Nmax, 2):
    G = goldbach_full(N, isp)
    if len(G) < 4:
        continue
    g = [G[i + 1] - G[i] for i in range(len(G) - 1)]
    st = step_analysis(g)
    st1 = step_analysis(st['new_gaps'])
    c0 = conds(st)
    c1 = conds(st1)
    if all_conds(st):
        n_valid0 += 1
        if all_conds(st1):
            n_valid1 += 1
    marg = dict(U1=15 * st1['b'] - st1['n'], L1=5 * st1['E'] + 30 - st1['n'],
                Sup1=5 * st1['m'] - 2 * st1['n'], Slo1=st1['n'] - 5 * st1['m'])
    for k in marg:
        if marg[k] > worst[k][0]:
            worst[k] = (marg[k], N)
    if all_conds(st) and not all_conds(st1):
        an = admissible_offsets(offsets_from_gaps(g))
        by_verdict[an['verdict']] += 1
        viol.append(dict(N=N, n=len(G), m=st['m'], n1=st1['n'], m1=st1['m'],
                         b1=st1['b'], E1=st1['E'], c1=c1, ver=an['verdict'],
                         g=g if len(g) <= 44 else None))
json.dump(dict(Nmax=Nmax, worst=worst, n_valid0=n_valid0, n_valid1=n_valid1,
               n_viol=len(viol), by_verdict=by_verdict, viol=viol),
          open(r'F:\GoldBach\hpe_work\propagation\census2.json', 'w'), indent=1)
print(json.dumps(dict(Nmax=Nmax, worst=worst, n_valid0=n_valid0, n_valid1=n_valid1,
                      n_viol=len(viol), by_verdict=by_verdict), default=str))
