# -*- coding: utf-8 -*-
"""
cover_profile.py -- which small primes cover each family? find a uniform prime.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import offsets_from_gaps

def covers(offsets, q):
    return len(set(s % q for s in offsets)) == q

def middle_tiefree(a):
    left = list(range(2, 2*a+1, 2)) + [2*a+2] + list(range(2*a, 2, -2)) + [2]
    return left + left[:-1][::-1]

def tiefree_v_peak_exp1(m):
    arm = list(range(2*m, 0, -2)) + list(range(4, 2*m+2, 2))
    peak = 2*m + 2
    half = arm + [peak]
    return half + half[-2::-1]

def two_peak(a, b):
    P1 = 2*a + 2; C = 4
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [C]
    return left + left[-2::-1]

SMALL = [3,5,7,11,13,17,19,23,29,31,37,41,43,47]

def profile(g):
    offs = offsets_from_gaps(g)
    return [q for q in SMALL if covers(offs, q)]

print("=== middle tie-free V: small primes covering, a = 2..20 ===")
for a in range(2, 21):
    print(f"  a={a:2d}: covers {profile(middle_tiefree(a))}")

print()
print("=== exp1 single-peak V-arms: m = 2..20 ===")
for m in range(2, 21):
    print(f"  m={m:2d}: covers {profile(tiefree_v_peak_exp1(m))}")

print()
print("=== two-peak: (a,b) = (2..8, 2..8) common covering primes ===")
for a in range(2, 9):
    row = []
    for b in range(2, 9):
        cov = profile(two_peak(a, b))
        row.append(cov[0] if cov else 'NONE')
    print(f"  a={a}: {row}")
