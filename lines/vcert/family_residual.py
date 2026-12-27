# -*- coding: utf-8 -*-
"""
family_residual.py -- residual scan for exp1 single-peak V-arms and two-peak,
using precomputed C_q residue sets (coverage mod q depends only on params mod q).
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import offsets_from_gaps, primes_upto

def covers(offs, q):
    return len(set(s % q for s in offs)) == q

def tiefree_v_peak_exp1(m):
    arm = list(range(2*m, 0, -2)) + list(range(4, 2*m+2, 2))
    peak = 2*m + 2
    half = arm + [peak]
    return half + half[-2::-1]

def two_peak(a, b):
    P1 = 2*a + 2; C = 4
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [C]
    return left + left[-2::-1]

def Cq_1param(family, q, T=5):
    """C_q for a 1-parameter family: residues r with coverage for a=r+q*t."""
    Cq = []
    for r in range(q):
        if all(covers(offsets_from_gaps(family(r + q*t)), q) for t in range(2, T+2)):
            Cq.append(r)
    return set(Cq)

def Cq_2param(family, q):
    """C_q for two_peak: set of (a mod q, b mod q) pairs with coverage."""
    Cq = set()
    for ra in range(q):
        for rb in range(q):
            ok = all(covers(offsets_from_gaps(family(ra + q*t, rb + q*t)), q) for t in (3,4,5))
            if ok:
                Cq.add((ra, rb))
    return Cq

QBOUND = 500
ps = primes_upto(QBOUND)

print("=== exp1 single-peak V-arms residual scan (m up to 5000) ===")
C_exp1 = {q: Cq_1param(tiefree_v_peak_exp1, q) for q in ps if q >= 3}
resid = []
maxq = 0; maxq_m = None
for m in range(2, 5001):
    q = None
    for qq in ps:
        if qq >= 3 and m % qq in C_exp1[qq]:
            q = qq; break
    if q is None:
        resid.append(m)
    elif q > maxq:
        maxq = q; maxq_m = m
print(f"  residual m: {resid[:30]} (count {len(resid)})")
print(f"  max witness q = {maxq} at m={maxq_m}")

print()
print("=== two-peak residual scan (a,b up to 300) ===")
# two_peak C_q is expensive (q^2 per prime).  Instead directly scan with coverage.
resid2 = []
for a in range(2, 301):
    for b in range(2, 301):
        offs = offsets_from_gaps(two_peak(a, b))
        n = len(offs)
        cov = False
        for qq in primes_upto(n):
            if covers(offs, qq):
                cov = True; break
        if not cov:
            resid2.append((a, b))
print(f"  residual (a,b): {resid2}")
