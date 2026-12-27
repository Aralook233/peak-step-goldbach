# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps

def E_nonpeak(g):
    L = len(g)
    peaks = set(p for p in range(2, L) if g[p-2] < g[p-1] > g[p])
    E, cur, runs = 0, 0, []
    for p in range(2, L):
        if p not in peaks:
            cur += 1
        else:
            if cur >= 4:
                E += cur - 3; runs.append(cur)
            cur = 0
    if cur >= 4:
        E += cur - 3; runs.append(cur)
    return E, runs

def tiefree_v_peak_ab(a, b):
    arm = list(range(2*(a+1), 0, -2)) + list(range(4, 2*(b+1)+2, 2))
    peak = 2*max(a, b) + 4
    half = arm + [peak]
    return half + half[-2::-1]

def two_peak(a, b):
    P1 = 2*a + 2; C = 4
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [C]
    return left + left[-2::-1]

print("V-arm residuals: E, runs, span vs closed span=2[(a+1)(a+2)+(b+1)(b+2)-2]+2max+4")
for (a,b) in [(2,6),(2,11),(2,27),(2,32),(2,39),(2,41),(2,60),(3,41),(4,41),(21,3),(29,2)]:
    g = tiefree_v_peak_ab(a,b)
    sp = sum(g); E, runs = E_nonpeak(g)
    closed = 2*((a+1)*(a+2)+(b+1)*(b+2)-2) + 2*max(a,b) + 4
    print(f"  a={a:>2} b={b:>2}  E={E:>3} runs={runs} span={sp} closed={closed} match={sp==closed}")

print("\ntwo_peak(a,2): verify E=2a-8, span=2(a+1)(a+2)+12")
for a in (18,33,48,63,81):
    g = two_peak(a,2); sp = sum(g); E, runs = E_nonpeak(g)
    print(f"  a={a:>2}  E={E} (2a-8={2*a-8}, match={E==2*a-8})  span={sp} "
          f"(closed {2*(a+1)*(a+2)+12}, match={sp==2*(a+1)*(a+2)+12})  runs={runs}")
