# -*- coding: utf-8 -*-
"""
scan_witnesses.py -- for each V-death family, scan the witness prime q as a
function of the parameters, and find the minimal covering subset of offsets.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps, primes_upto

def covers_mod(offsets, q):
    seen = set(s % q for s in offsets)
    return len(seen) == q, seen

def minimal_cover_subset(offsets, q):
    """Greedily find a small subset of offsets covering all classes mod q."""
    target = set(range(q))
    used = []
    # simple greedy: repeatedly pick offset covering most uncovered classes
    remaining = set(target)
    idxs = list(range(len(offsets)))
    while remaining:
        best = None
        best_cov = set()
        for i in idxs:
            cov = {offsets[i] % q}
            if cov & remaining:
                if best is None or len(cov & remaining) > len(best_cov):
                    best = i
                    best_cov = cov & remaining
        if best is None:
            break
        used.append(best)
        remaining -= {offsets[best] % q}
    return used

def witness(offsets, Q):
    for q in primes_upto(Q):
        c, seen = covers_mod(offsets, q)
        if c:
            return q
    return None

def tiefree_v_peak_exp1(m):
    arm = list(range(2*m, 0, -2)) + list(range(4, 2*m+2, 2))
    peak = 2*m + 2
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
    print("exp1 single-peak V-arms: witness q as function of m")
    print("  m : q   (m mod 6)")
    for m in range(2, 41):
        g = tiefree_v_peak_exp1(m)
        offs = offsets_from_gaps(g)
        n = len(offs)
        q = witness(offs, n)
        print(f"  {m:2d} : {q}   (m mod 6 = {m % 6})")

    print()
    print("two-peak: witness q as function of (a,b)")
    for a in range(2, 25):
        row = []
        for b in range(2, 25):
            g = two_peak(a, b)
            offs = offsets_from_gaps(g)
            n = len(offs)
            row.append(witness(offs, n))
        print(f"  a={a:2d}: {row}")
