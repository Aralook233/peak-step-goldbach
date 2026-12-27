# -*- coding: utf-8 -*-
"""
ground_truth.py -- residual-aware sharp E-bound: ground-truth computation.

Reconstruct every residual family exactly as in vcert/verify_*.py, run the
engine (core.local_analysis, Q = n complete), and compute
    E = sum_r (ell_r - 3)_+        (E_nonpeak, same as exp3.py)
    span = sum(g)
    gap = E - sqrt(2*span)         (the logstrip target "<= -10 + O(log span)")
    ratio = E / sqrt(2*span)       (the corrected leading-constant probe)

Deliverable: confirm/refute  E <= sqrt(2*span) - 10 + O(log span)  over the
residual V-shapes, and pin the corrected sharp constant.
"""
import sys, math
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps, primes_upto

def E_nonpeak(g):
    L = len(g)
    peaks = set(p for p in range(2, L) if g[p-2] < g[p-1] > g[p])
    E, cur, runs = 0, 0, []
    for p in range(2, L):
        if p not in peaks:
            cur += 1
        else:
            if cur >= 4:
                E += cur - 3
                runs.append(cur)
            cur = 0
    if cur >= 4:
        E += cur - 3
        runs.append(cur)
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

def three_peak(a, b, c):
    P1 = 2*a + 2; V = 2; Pc = 2*c + 2
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [V] + \
           list(range(4, 2*c+1, 2)) + [Pc]
    return left + left[-2::-1]

def middle_tiefree(a):
    left = list(range(2, 2*a+1, 2)) + [2*a+2] + list(range(2*a, 2, -2)) + [2]
    return left + left[:-1][::-1]

def unimodal(k):
    return list(range(2, 2*k+1, 2)) + list(range(2*k-2, 1, -2))

def row(g, label, Q_override=None):
    offs = offsets_from_gaps(g)
    n = len(offs)
    Q = Q_override if Q_override is not None else n
    an = local_analysis(offs, Q)
    sp = sum(g)
    E, runs = E_nonpeak(g)
    gap = E - math.sqrt(2*sp)
    ratio = E / math.sqrt(2*sp) if sp > 0 else float('nan')
    return dict(label=label, n=n, span=sp, E=E, runs=runs, gap=gap,
                ratio=ratio, verdict=an['verdict'], wit=an['cert'] and an['cert'][0])

def show(r):
    print(f"{r['label']:<26} n={r['n']:>5} span={r['span']:>9} E={r['E']:>5} "
          f"gap={r['gap']:>9.2f} ratio={r['ratio']:.4f} {r['verdict']:<11} w={r['wit']}")

print("="*100)
print("1. UNIMODAL (monotone, single peak) -- the claimed extremizer E=sqrt(2span)-10")
print("="*100)
for k in (7, 49, 343, 2401):
    r = row(unimodal(k), f"unimodal k={k}")
    show(r)

print()
print("="*100)
print("2. MIDDLE TIE-FREE V (two peaks + central valley) -- residual a")
print("="*100)
for a in (2, 3, 4, 6, 10, 598, 2035, 2838, 3960, 5740):
    r = row(middle_tiefree(a), f"midV a={a}")
    show(r)

print()
print("="*100)
print("3. TWO-PEAK (short central peak) residuals")
print("="*100)
for (a, b) in [(18,2),(33,2),(48,2),(63,2),(81,2)]:
    r = row(two_peak(a, b), f"2peak a={a} b={b}")
    show(r)

print()
print("="*100)
print("4. SINGLE-PEAK V-ARMS residuals (a,b)")
print("="*100)
for (a, b) in [(2,6),(2,11),(2,27),(2,32),(2,39),(2,41),(2,60),(3,41),(4,41),(21,3),(29,2)]:
    r = row(tiefree_v_peak_ab(a, b), f"Varm a={a} b={b}")
    show(r)

print()
print("="*100)
print("5. THREE-PEAK (central peak) -- should all die mod 3")
print("="*100)
for (a, b, c) in [(4,4,4),(6,6,6),(10,10,10),(3,3,6)]:
    r = row(three_peak(a, b, c), f"3peak a={a} b={b} c={c}")
    show(r)
