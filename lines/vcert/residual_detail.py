# -*- coding: utf-8 -*-
"""
residual_detail.py -- inspect the residual (ADMISSIBLE) two-peak cases and the
pinned tie-free-V case a=3.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps, primes_upto

def two_peak(a, b):
    P1 = 2*a + 2; C = 4
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [C]
    return left + left[-2::-1]

def middle_tiefree(a):
    left = list(range(2, 2*a+1, 2)) + [2*a+2] + list(range(2*a, 2, -2)) + [2]
    return left + left[:-1][::-1]

for (a,b) in [(18,2),(33,2),(48,2)]:
    g = two_peak(a,b)
    offs = offsets_from_gaps(g)
    n = len(offs)
    an = local_analysis(offs, n)
    print(f"two_peak({a},{b}): n={n} span={sum(g)} verdict={an['verdict']}")
    print(f"  gaps={g}")
    print(f"  offsets={offs}")
    # free classes for small primes
    for q in primes_upto(min(n, 23)):
        free = [r for r in range(q) if r not in set((-s) % q for s in offs)]
        print(f"    q={q}: free={free}")
    print()

print("=== middle tie-free V a=3 (pinned) ===")
g = middle_tiefree(3)
offs = offsets_from_gaps(g)
n = len(offs)
an = local_analysis(offs, n)
print(f"n={n} span={sum(g)} verdict={an['verdict']}")
print(f"gaps={g}")
print(f"offsets={offs}")
print(f"pins={an['pins']}")
# verify the pin: r=11, all r+s prime
r = 11
print(f"r=11: r+s = {[r+s for s in offs]}")
