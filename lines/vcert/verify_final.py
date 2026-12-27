# -*- coding: utf-8 -*-
"""
verify_final.py -- FINAL exhaustive verification of all V-death families for
parameters <= 60 (asymmetric included), producing the deliverable tables.
Uses core.local_analysis exactly (the engine).
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps

def tiefree_v_peak_ab(a, b):
    """single peak + two tie-free V arms of arm-lengths (a,b) [a down + min + b up]."""
    arm = list(range(2*(a+1), 0, -2)) + list(range(4, 2*(b+1)+2, 2))
    peak = 2*max(a, b) + 4
    half = arm + [peak]
    return half + half[-2::-1]

def two_peak(a, b):
    P1 = 2*a + 2; C = 4
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [C]
    return left + left[-2::-1]

def three_peak(a, b, c):
    P1 = 2*a + 2; V = 2; Pc = 2*c + 2
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [V] + \
           list(range(4, 2*c+1, 2)) + [Pc]
    return left + left[-2::-1]

def run(g):
    offs = offsets_from_gaps(g)
    n = len(offs)
    return local_analysis(offs, max(n, 2))

def scan_2param(family, B=60):
    imp = pin = adm = 0
    adm_list, pin_list = [], []
    wit = {}
    for a in range(2, B+1):
        for b in range(2, B+1):
            an = run(family(a, b))
            v = an['verdict']
            if v == 'IMPOSSIBLE':
                imp += 1
                q = an['cert'][0]
                wit[q] = wit.get(q, 0) + 1
            elif v == 'PINNED':
                pin += 1; pin_list.append((a, b, [p['q'] for p in an['pins']]))
            else:
                adm += 1; adm_list.append((a, b))
    return imp, pin, adm, adm_list, pin_list, wit

print("### 1. TieFreeVDeath — single-peak V-arms, asymmetric (a,b) in [2,60]^2")
imp, pin, adm, adm_list, pin_list, wit = scan_2param(tiefree_v_peak_ab)
print(f"    IMPOSSIBLE={imp} PINNED={pin} ADMISSIBLE={adm}")
print(f"    witness histogram: {dict(sorted(wit.items()))}")
print(f"    ADMISSIBLE (residual): {adm_list}")
print(f"    PINNED: {pin_list[:10]}")

print()
print("### 2. MultiPeakVDeath — two-peak (central valley), (a,b) in [2,60]^2")
imp, pin, adm, adm_list, pin_list, wit = scan_2param(two_peak)
print(f"    IMPOSSIBLE={imp} PINNED={pin} ADMISSIBLE={adm}")
print(f"    witness histogram: {dict(sorted(wit.items()))}")
print(f"    ADMISSIBLE (residual): {adm_list}")

print()
print("### 3. MultiPeakVDeath — three-peak (central peak), (a,b,c) in [2,30]^3")
imp = pin = adm = 0
adm_list = []
wit = {}
for a in range(2, 31):
    for b in range(2, 31):
        for c in range(2, 31):
            an = run(three_peak(a, b, c))
            if an['verdict'] == 'IMPOSSIBLE':
                imp += 1; wit[an['cert'][0]] = wit.get(an['cert'][0], 0) + 1
            elif an['verdict'] == 'PINNED':
                pin += 1
            else:
                adm += 1; adm_list.append((a,b,c))
print(f"    IMPOSSIBLE={imp} PINNED={pin} ADMISSIBLE={adm}")
print(f"    witness histogram: {dict(sorted(wit.items()))}")
print(f"    ADMISSIBLE (residual): {adm_list[:10]}")
