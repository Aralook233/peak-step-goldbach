#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rsearch — randomized construction of admissible mean<0 words with gaps in {2,4}.
Uses the skip-covering structure: mostly gaps 2, with gaps 4 at a chosen subset,
target period sum D = 2P*mult (D = 2(L+k), L+k = P*mult).  Random subsets of
positions for the 4's, check mean<0 and admissibility.  Reports best span-rate
and the sharpest (min const-run) witness found.
"""
import sys, random
from fractions import Fraction
sys.path.insert(0, r"F:\GoldBach\hpe_work\constalt")
from core import mean_of_gapword, admissible_all, max_const_alt_run

def primorial(Q):
    p = 1
    for q in Q:
        p *= q
    return p

def run(Q, L, k, trials):
    P = primorial(Q)
    best_rate = None; best_wit = []
    aper = None
    L = int(L); k = int(k)
    for _ in range(trials):
        # random subset of k positions (among L) for the 4's
        pos = random.sample(range(L), k)
        w = [2] * L
        for p in pos:
            w[p] = 4
        w = tuple(w)
        if mean_of_gapword(w) >= 0:
            continue
        if not admissible_all(w, Q):
            continue
        D = 2 * (L + k)
        rate = Fraction(D, L)
        if best_rate is None or rate < best_rate:
            best_rate = rate; best_wit = [w]
        elif rate == best_rate and len(best_wit) < 5:
            best_wit.append(w)
        cr = max_const_alt_run(w)
        if aper is None or (cr, rate) < (aper[0], aper[1]):
            aper = (cr, rate, w)
    return best_rate, best_wit, aper

if __name__ == "__main__":
    Q = [int(x) for x in sys.argv[1].split(',')]
    P = primorial(Q)
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    print(f"Q={Q} P={P}  randomized {{2,4}} construction, trials={trials}")
    # for each mult and a spread of L, try k = P*mult - L
    best = None
    bestaper = None
    for mult in (1, 2, 3):
        for L in range(2, 3 * P * mult + 1):
            k = P * mult - L
            if k < 0 or k > L:
                continue
            if k == 0 or k == L:
                continue
            # rate = 2(L+k)/L = 2*P*mult/L
            if best is not None and Fraction(2 * P * mult, L) >= best:
                continue
            r, wit, ap = run(Q, L, k, trials)
            if r is not None and (best is None or r < best):
                best = r; bestwit = wit
                print(f"  [mult={mult} L={L} k={k}] rate={r}  e.g. {wit[0]}")
            if ap is not None and (bestaper is None or ap[0] < bestaper[0]):
                bestaper = ap
    print(f"  best rate found = {best}   witnesses={bestwit[:3] if best else None}")
    if bestaper:
        print(f"  sharpest aperiodic: const_run={bestaper[0]} rate={bestaper[1]} word={bestaper[2]}")
