# -*- coding: utf-8 -*-
"""
fast_residual.py -- coverage-only residual scan (no Miller-Rabin), a up to 20000.
Finds every a whose middle tie-free V offset set covers NO prime q <= n.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import offsets_from_gaps, primes_upto

def middle_offsets(av):
    left = list(range(2, 2*av+1, 2)) + [2*av+2] + list(range(2*av, 2, -2)) + [2]
    gaps = left + left[:-1][::-1]
    s = 0; vals = [0]
    for g in gaps:
        s += g; vals.append(s)
    return vals

def witness(offs, Q):
    for q in primes_upto(Q):
        if len(set(s % q for s in offs)) == q:
            return q
    return None

resid = []
maxq = 0; maxq_a = None
for a in range(2, 20001):
    offs = middle_offsets(a)
    n = len(offs)
    q = witness(offs, n)
    if q is None:
        resid.append(a)
    elif q > maxq:
        maxq = q; maxq_a = a
print(f"residual (no cover) a in [2,20000]: {resid}")
print(f"max witness q = {maxq} at a={maxq_a}")
