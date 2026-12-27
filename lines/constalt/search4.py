#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
search4 — rate-pruned DFS over even alphabet {2,4,...,G} for min span-rate of
admissible mean<0 periodic words (period sum D = 2P*mult).  Iterates mult then
L descending; recursion prunes on the running-sum feasibility.
"""
import sys
from fractions import Fraction
sys.path.insert(0, r"F:\GoldBach\hpe_work\constalt")
from core import mean_of_gapword, admissible_all, max_const_alt_run

def primorial(Q):
    p = 1
    for q in Q:
        p *= q
    return p

def search(Q, G, Lmax, Dmult_max):
    P = primorial(Q)
    gaps = list(range(2, G + 1, 2))
    best = [None]
    best_wit = []
    aper = [None]
    checked = [0]

    def rec(w, s, L, D):
        if len(w) == L:
            if s == D:
                checked[0] += 1
                if mean_of_gapword(w) >= 0:
                    return
                if not admissible_all(w, Q):
                    return
                rate = Fraction(D, L)
                if best[0] is None or rate < best[0]:
                    best[0] = rate
                    best_wit[:] = [tuple(w)]
                elif rate == best[0] and len(best_wit) < 6:
                    best_wit.append(tuple(w))
                cr = max_const_alt_run(w)
                if aper[0] is None or (cr, rate) < (aper[0][0], aper[0][1]):
                    aper[0] = (cr, rate, tuple(w))
            return
        rem = L - len(w)
        lo = s + rem * 2
        hi = s + rem * G
        if D < lo or D > hi:
            return
        for g in gaps:
            if s + g + (rem - 1) * 2 > D:
                break
            w.append(g)
            rec(w, s + g, L, D)
            w.pop()

    for mult in range(1, Dmult_max + 1):
        D = 2 * P * mult
        Lhi = min(Lmax, D // 2)
        for L in range(Lhi, 2, -1):
            if best[0] is not None and Fraction(D, L) >= best[0]:
                break
            rec([], 0, L, D)
    return best[0], best_wit, aper[0], checked[0]

if __name__ == "__main__":
    Q = [int(x) for x in sys.argv[1].split(',')]
    G = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    Lmax = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    Dmult = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    P = primorial(Q)
    br, bw, ap, chk = search(Q, G, Lmax, Dmult)
    print(f"Q={Q} P={P} alphabet<= {G}  Lmax={Lmax} Dmult<={Dmult} checked={chk}")
    print(f"  min span-rate = {br}")
    for w in bw:
        print(f"    {w}  rate={Fraction(sum(w),len(w))}  mean={mean_of_gapword(w)}  "
              f"const_run={max_const_alt_run(w)}")
    if ap:
        print(f"  sharpest aperiodic: const_run={ap[0]}  rate={ap[1]}  word={ap[2]}")
