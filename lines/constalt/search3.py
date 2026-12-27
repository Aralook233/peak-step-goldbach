#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
search3 — exact min span-rate search, rate-pruned.  Alphabet {2,4} (gaps 2 or 4).
For prime set Q (P = primorial), period sum D = 2(L+k) with k = #4's must satisfy
D ≡ 0 (mod P)  <=>  L+k ≡ 0 (mod P).  span-rate = D/L = 2(L+k)/L.
Iterate L DESCENDING (rate ascending) and break once rate >= best (prunes the
expensive small-L/large-k region).  Also record the sharpest aperiodic witness.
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

def search(Q, Lmax, Dmult_max):
    P = primorial(Q)
    best = None
    best_wit = []
    aper = None
    checked = 0
    for mult in range(1, Dmult_max + 1):
        D = 2 * P * mult
        Lmax_eff = min(Lmax, D // 2)
        # L descending => rate = D/L ascending
        for L in range(Lmax_eff, 1, -1):
            if best is not None and Fraction(D, L) >= best:
                # rate only increases as L decreases further
                break
            k = (D - 2 * L) // 2
            if (D - 2 * L) % 2 != 0 or k < 0 or k > L:
                continue
            if L + k < P:  # cannot satisfy L+k ≡ 0 mod P within this mult
                # actually L+k must be exactly D/2; D=2P*mult => L+k = P*mult
                pass
            # L+k must equal P*mult (since D=2(L+k)=2P*mult => L+k=P*mult)
            if L + k != P * mult:
                continue
            if k == 0:
                it = [tuple([2] * L)]
            elif k == L:
                it = [tuple([4] * L)]
            else:
                if comb(L, k) > 3_000_000:
                    continue
                it = combinations(range(L), k)
            for pos in it:
                if k not in (0, L):
                    w = [2] * L
                    for p in pos:
                        w[p] = 4
                    w = tuple(w)
                else:
                    w = pos if k == L else pos  # already tuple for k in (0,L)
                checked += 1
                if mean_of_gapword(w) >= 0:
                    continue
                if not admissible_all(w, Q):
                    continue
                rate = Fraction(D, L)
                if best is None or rate < best:
                    best = rate
                    best_wit = [w]
                elif rate == best:
                    if len(best_wit) < 8:
                        best_wit.append(w)
                cr = max_const_alt_run(w)
                if aper is None or (cr, rate) < (aper[0], aper[1]):
                    aper = (cr, rate, w)
    return best, best_wit, aper, checked

if __name__ == "__main__":
    Q = [int(x) for x in sys.argv[1].split(',')]
    Lmax = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    Dmult = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    P = primorial(Q)
    br, bw, ap, chk = search(Q, Lmax, Dmult)
    print(f"Q={Q}  P={P}  alphabet={{2,4}}  Lmax={Lmax}  Dmult<={Dmult}  checked={chk}")
    print(f"  min span-rate = {br}")
    for w in bw:
        print(f"    {w}  rate={Fraction(sum(w),len(w))}  mean={mean_of_gapword(w)}  "
              f"const_run={max_const_alt_run(w)}")
    if ap:
        print(f"  sharpest aperiodic: const_run={ap[0]}  rate={ap[1]}  word={ap[2]}")
