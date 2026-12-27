# -*- coding: utf-8 -*-
"""
witness_table.py -- comprehensive witness tables for the tie-free V families.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import offsets_from_gaps, primes_upto

def witness(offsets, Q):
    for q in primes_upto(Q):
        if len(set(s % q for s in offsets)) == q:
            return q
    return None

def middle_tiefree(a):
    left = list(range(2, 2*a+1, 2)) + [2*a+2] + list(range(2*a, 2, -2)) + [2]
    return left + left[:-1][::-1]

def tiefree_v_peak_exp1(m):
    arm = list(range(2*m, 0, -2)) + list(range(4, 2*m+2, 2))
    peak = 2*m + 2
    half = arm + [peak]
    return half + half[-2::-1]

print("=== middle tie-free V (TieFreeVDeath) ===  a : q")
for a in range(2, 61):
    g = middle_tiefree(a)
    offs = offsets_from_gaps(g)
    q = witness(offs, len(offs))
    print(f"  {a:2d} : {q}")

print()
print("=== single-peak V-arms (exp1 m) ===  m : q")
for m in range(2, 61):
    g = tiefree_v_peak_exp1(m)
    offs = offsets_from_gaps(g)
    q = witness(offs, len(offs))
    print(f"  {m:2d} : {q}")
