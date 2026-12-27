# -*- coding: utf-8 -*-
"""
dump_families.py -- reproduce the exact engine cases for the V-death families
and dump gap sequences, offsets, witness primes and mod-q class structure.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps

def analyze(g, label, Q=None):
    offs = offsets_from_gaps(g)
    n = len(offs)
    if Q is None:
        Q = max(n, 2)
    an = local_analysis(offs, Q)
    print(f"== {label} ==")
    print(f"  gaps   = {g}")
    print(f"  offsets= {offs}")
    print(f"  n={n} span={sum(g)} verdict={an['verdict']}")
    if an['verdict'] == 'IMPOSSIBLE':
        q, classes = an['cert']
        print(f"  witness q={q}")
        # classes: s%q -> [indices]
        for r in sorted(classes):
            print(f"    class {r}: offsets {[offs[i] for i in classes[r]]}")
    elif an['verdict'] == 'PINNED':
        print(f"  pins={an['pins']}")
    else:
        print(f"  free classes: q=3 -> {an['Fq'][3]}")
    print()

def tiefree_v_peak_exp1(m):
    """exp1 single_peak_V_arms: arm = [2m,2m-2,...,2,4,...,2m], peak 2m+2."""
    arm = list(range(2*m, 0, -2)) + list(range(4, 2*m+2, 2))
    peak = 2*m + 2
    half = arm + [peak]
    return half + half[-2::-1]

def tiefree_v_peak_ab(a, b):
    """single peak + two tie-free V arms of arm-lengths (a,b) [a down + min + b up]."""
    arm = list(range(2*(a+1), 0, -2)) + list(range(4, 2*(b+1)+2, 2))
    peak = 2*max(a, b) + 4
    half = arm + [peak]
    return half + half[-2::-1]

def two_peak(a, b):
    P1 = 2*a + 2
    C = 4
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [C]
    return left + left[-2::-1]

def three_peak(a, b, c):
    P1 = 2*a + 2
    V = 2
    Pc = 2*c + 2
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [V] + \
           list(range(4, 2*c+1, 2)) + [Pc]
    return left + left[-2::-1]

if __name__ == '__main__':
    print("################ TieFreeV: single-peak V-arms, exp1 parametrization m ################")
    for m in (2, 3, 4, 5, 6, 7, 8):
        analyze(tiefree_v_peak_exp1(m), f"exp1 m={m}")

    print("################ TieFreeV: single-peak V-arms, (a,b) parametrization ################")
    for a, b in [(2,2),(3,3),(4,4),(5,5),(6,6),(8,8)]:
        analyze(tiefree_v_peak_ab(a, b), f"ab a={a} b={b}")

    print("################ MultiPeak: two-peak (central valley) ################")
    for a, b in [(2,2),(3,3),(4,4),(5,5),(6,6),(8,8)]:
        analyze(two_peak(a, b), f"2peak a={a} b={b}")

    print("################ MultiPeak: three-peak (central peak) ################")
    for a, b, c in [(2,2,2),(3,3,3),(4,4,4),(5,5,5)]:
        analyze(three_peak(a, b, c), f"3peak a={a} b={b} c={c}")
