# -*- coding: utf-8 -*-
"""
verify_multipeak.py -- exhaustive engine verification of two-peak and
three-peak families for a,b,c <= 60.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps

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
    an = local_analysis(offs, max(n, 2))
    return an

print("=== two-peak (central valley), a,b = 2..60 ===")
imp = pin = adm = 0
adm_list = []
pin_list = []
wit_count = {}
for a in range(2, 61):
    for b in range(2, 61):
        an = run(two_peak(a, b))
        v = an['verdict']
        if v == 'IMPOSSIBLE':
            imp += 1
            q = an['cert'][0]
            wit_count[q] = wit_count.get(q, 0) + 1
        elif v == 'PINNED':
            pin += 1
            pin_list.append((a, b, [p['q'] for p in an['pins']]))
        else:
            adm += 1
            adm_list.append((a, b))
print(f"  IMPOSSIBLE={imp}  PINNED={pin}  ADMISSIBLE={adm}")
print(f"  witness prime histogram: {dict(sorted(wit_count.items()))}")
if pin_list:
    print(f"  PINNED cases (a,b,q): {pin_list[:40]}{'...' if len(pin_list)>40 else ''}")
if adm_list:
    print(f"  ADMISSIBLE (residual) cases: {adm_list}")

print()
print("=== three-peak (central peak), a,b,c = 2..30 (symmetric scan + a few asym) ===")
imp = pin = adm = 0
adm_list = []
pin_list = []
wit = {}
for a in range(2, 31):
    for b in range(2, 31):
        for c in range(2, 31):
            an = run(three_peak(a, b, c))
            v = an['verdict']
            if v == 'IMPOSSIBLE':
                imp += 1
                q = an['cert'][0]
                wit[q] = wit.get(q, 0) + 1
            elif v == 'PINNED':
                pin += 1
                pin_list.append((a,b,c,[p['q'] for p in an['pins']]))
            else:
                adm += 1
                adm_list.append((a,b,c))
print(f"  IMPOSSIBLE={imp}  PINNED={pin}  ADMISSIBLE={adm}")
print(f"  witness prime histogram: {dict(sorted(wit.items()))}")
if pin_list:
    print(f"  PINNED cases: {pin_list[:20]}")
if adm_list:
    print(f"  ADMISSIBLE (residual) cases: {adm_list[:30]}")
