# -*- coding: utf-8 -*-
"""
large_scan.py -- does the middle tie-free V always have a covering prime?
Scan a up to 2000, track max witness and any no-cover (locally admissible) cases.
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

maxq = 0
maxq_a = None
nocover = []
for a in range(2, 2001):
    offs = middle_offsets(a)
    n = len(offs)
    q = witness(offs, n)
    if q is None:
        nocover.append(a)
    else:
        if q > maxq:
            maxq = q; maxq_a = a
print(f"a in [2,2000]: max witness q = {maxq} at a={maxq_a}")
print(f"no-cover (locally admissible) cases: {nocover[:20]} (count {len(nocover)})")
