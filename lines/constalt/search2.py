#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
search2 — scalable exact search for admissible mean<0 periodic words over a small
even alphabet {2,4} or {2,4,6}.  Enumerates by period length L and # of non-2 gaps,
using combinations (alphabet {2,4}) or recursion with sum-pruning (larger alphabet).
Finds min span-rate, witnesses, and the sharpest aperiodic (min const-run) word.
"""
import sys
from fractions import Fraction
from itertools import combinations
from math import comb
sys.path.insert(0, r"F:\GoldBach\hpe_work\constalt")
from core import mean_of_gapword, admissible_all, max_const_alt_run

def primorial(Q):
    p = 1
    for q in Q:
        p *= q
    return p

def search_24(Q, Lmax, Dmax):
    """alphabet {2,4}.  D = 2(L + k), k = #4's.  require D % P == 0 (P=primorial)."""
    P = primorial(Q)
    best = None; best_wit = []
    aper = None
    for L in range(2, Lmax + 1):
        for k in range(0, L + 1):
            D = 2 * (L + k)
            if D > Dmax:
                break
            if D % P != 0:
                continue
            rate = Fraction(D, L)
            if best is not None and rate > best:
                continue
            # choose k positions (1-indexed) for the 4's among L
            if k == 0:
                words = [tuple([2] * L)]
            elif k == L:
                words = [tuple([4] * L)]
            else:
                if comb(L, k) > 5_000_000:
                    continue  # skip unfeasible (L,k)
                words = []
                for pos in combinations(range(L), k):
                    w = [2] * L
                    for p in pos:
                        w[p] = 4
                    words.append(tuple(w))
            for w in words:
                if mean_of_gapword(w) >= 0:
                    continue
                if not admissible_all(w, Q):
                    continue
                if best is None or rate < best:
                    best = rate; best_wit = [w]
                elif rate == best:
                    best_wit.append(w)
                cr = max_const_alt_run(w)
                if aper is None or (cr, rate) < (aper[0], aper[1]):
                    aper = (cr, rate, w)
    return best, best_wit, aper

def search_246(Q, Lmax, Dmax):
    """alphabet {2,4,6}, recursive with sum pruning."""
    P = primorial(Q)
    best = [None]; best_wit = []; aper = [None]
    def rec(w, s, L):
        if len(w) == L:
            if s % P == 0 and mean_of_gapword(w) < 0 and admissible_all(w, Q):
                rate = Fraction(s, L)
                if best[0] is None or rate < best[0]:
                    best[0] = rate; best_wit[:] = [tuple(w)]
                elif rate == best[0]:
                    best_wit.append(tuple(w))
                cr = max_const_alt_run(w)
                if aper[0] is None or (cr, Fraction(s, L)) < (aper[0][0], aper[0][1]):
                    aper[0] = (cr, Fraction(s, L), tuple(w))
            return
        for g in (2, 4, 6):
            if s + g > Dmax:
                break
            w.append(g); rec(w, s + g, L); w.pop()
    for L in range(2, Lmax + 1):
        rec([], 0, L)
    return best[0], best_wit, aper[0]

if __name__ == "__main__":
    Q = [int(x) for x in sys.argv[1].split(',')]
    Lmax = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    Dmax = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    alpha = sys.argv[4] if len(sys.argv) > 4 else "24"
    P = primorial(Q)
    if alpha == "24":
        br, bw, ap = search_24(Q, Lmax, Dmax)
    else:
        br, bw, ap = search_246(Q, Lmax, Dmax)
    print(f"Q={Q}  P={P}  alphabet={alpha}  L<={Lmax}  D<={Dmax}")
    print(f"  min span-rate = {br}")
    for w in bw[:6]:
        print(f"    {w}  rate={Fraction(sum(w),len(w))}  mean={mean_of_gapword(w)}  "
              f"const_run={max_const_alt_run(w)}")
    if ap:
        print(f"  sharpest aperiodic: const_run={ap[0]}  rate={ap[1]}  word={ap[2]}")
