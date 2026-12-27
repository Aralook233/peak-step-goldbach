# -*- coding: utf-8 -*-
"""
verify_residuals.py -- confirm the residual candidates with the FULL engine
(local_analysis, Q=n, including pin detection), and print free classes.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps, primes_upto

def middle_offsets(av):
    left = list(range(2, 2*av+1, 2)) + [2*av+2] + list(range(2*av, 2, -2)) + [2]
    gaps = left + left[:-1][::-1]
    s = 0; vals = [0]
    for g in gaps:
        s += g; vals.append(s)
    return vals

cands = [598, 2035, 2838, 3960, 5740]
for a in cands:
    offs = middle_offsets(a)
    n = len(offs)
    an = local_analysis(offs, n)
    print(f"a={a}: n={n} span={offs[-1]} verdict={an['verdict']}")
    if an['verdict'] == 'ADMISSIBLE':
        # print free class for first few primes
        for q in primes_upto(13):
            free = [r for r in range(q) if r not in set((-s) % q for s in offs)]
            print(f"    q={q}: free={free}")
    elif an['verdict'] == 'PINNED':
        print(f"    pins={an['pins']}")
    else:
        print(f"    witness q={an['cert'][0]}")
