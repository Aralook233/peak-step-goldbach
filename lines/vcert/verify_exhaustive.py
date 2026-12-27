# -*- coding: utf-8 -*-
"""
verify_exhaustive.py -- exhaustive engine verification of the V-death families
for all parameters <= 60, producing: per-family classification (IMPOSSIBLE /
PINNED / ADMISSIBLE), witness prime, and the lists of residual + pinned cases.
Uses core.local_analysis exactly (the engine).
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps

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

def three_peak(a, b, c):
    P1 = 2*a + 2; V = 2; Pc = 2*c + 2
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [V] + \
           list(range(4, 2*c+1, 2)) + [Pc]
    return left + left[-2::-1]

def run(g, Q=None):
    offs = offsets_from_gaps(g)
    n = len(offs)
    if Q is None:
        Q = max(n, 2)
    an = local_analysis(offs, Q)
    return an, n

def witness_q(an):
    if an['verdict'] == 'IMPOSSIBLE':
        return an['cert'][0]
    return None

def summarize(name, cases):
    """cases: iterable of (params, gaps)."""
    res = {'IMPOSSIBLE': [], 'PINNED': [], 'ADMISSIBLE': []}
    witnesses = {}
    for params, g in cases:
        an, n = run(g)
        v = an['verdict']
        res[v].append(params)
        if v == 'IMPOSSIBLE':
            witnesses[params] = an['cert'][0]
        elif v == 'PINNED':
            witnesses[params] = ('pin', [p['q'] for p in an['pins']])
    print(f"### {name}")
    print(f"  IMPOSSIBLE : {len(res['IMPOSSIBLE'])} cases")
    print(f"  PINNED     : {len(res['PINNED'])} cases  {res['PINNED']}")
    print(f"  ADMISSIBLE : {len(res['ADMISSIBLE'])} cases  {res['ADMISSIBLE']}")
    return res, witnesses

if __name__ == '__main__':
    print("=== TieFreeVDeath: middle tie-free V, a = 2..60 ===")
    cases = [(a, middle_tiefree(a)) for a in range(2, 61)]
    res, wit = summarize("middle tie-free V", cases)
    # witness table
    print("  witness q (a -> q):")
    for a in range(2, 61):
        w = wit.get(a, 'PINNED' if a in res['PINNED'] else 'ADM')
        print(f"    a={a:2d} -> {w}")

    print()
    print("=== MultiPeakVDeath: single-peak V-arms (exp1 m), m = 2..60 ===")
    cases = [(m, tiefree_v_peak_exp1(m)) for m in range(2, 61)]
    res2, wit2 = summarize("single-peak V-arms", cases)
    print("  witness q (m -> q):")
    for m in range(2, 61):
        print(f"    m={m:2d} -> {wit2.get(m, 'PINNED' if m in res2['PINNED'] else 'ADM')}")
