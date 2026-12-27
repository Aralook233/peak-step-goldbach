# -*- coding: utf-8 -*-
"""
fast_residual2.py -- use the residue characterization C_q (coverage mod q
depends only on a mod q) to scan for residual cases efficiently.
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

def covers(offs, q):
    return len(set(s % q for s in offs)) == q

# Precompute C_q for primes up to QBOUND, using representative a = r + q*t (t=3,4,5)
QBOUND = 1000
C = {}
for q in primes_upto(QBOUND):
    Cq = []
    for r in range(q):
        ok = True
        for t in (3, 4, 5):
            if not covers(middle_offsets(r + q*t), q):
                ok = False; break
        if ok:
            Cq.append(r)
    C[q] = set(Cq)

print("C_q sizes (sample):", {q: len(C[q]) for q in list(C)[:10]})

def witness_via_C(a):
    for q in primes_upto(QBOUND):
        if a % q in C[q]:
            return q
    return None

resid = []
maxq = 0; maxq_a = None
for a in range(2, 20001):
    q = witness_via_C(a)
    if q is None:
        resid.append(a)
    elif q > maxq:
        maxq = q; maxq_a = a
print(f"residual (no cover) a in [2,20000]: {resid}")
print(f"max witness q = {maxq} at a={maxq_a}")
