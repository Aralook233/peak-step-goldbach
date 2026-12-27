#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_base — check base counterexample, lifting lemma, and the altlemma table.
"""
import sys
from fractions import Fraction
sys.path.insert(0, r"F:\GoldBach\hpe_work\constalt")
from core import (mean_of_gapword, is_infinite_admissible, admissible_all,
                  missed_residues, max_const_alt_run, offsets, primes_upto)

def show(word, Q):
    D = sum(word)
    mw = mean_of_gapword(word)
    mr = max_const_alt_run(word)
    adm = {q: is_infinite_admissible(word, q) for q in Q}
    miss = {q: missed_residues(word, q) for q in Q}
    print(f"word={word}  L={len(word)}  D={D}  mean={mw}  "
          f"span-rate={Fraction(D,len(word))}  max_const_alt_run={mr}")
    for q in Q:
        print(f"    mod {q}: D%q={D%q}  admissible={adm[q]}  missed={miss[q]}")
    return adm

print("=" * 78)
print("1) Base counterexample (2,4,2,10,2,10) — refutes claim at n=5 (Q={3,5})")
print("=" * 78)
show((2, 4, 2, 10, 2, 10), [3, 5])

print()
print("=" * 78)
print("2) Lifting by 7: 7*(2,4,2,10,2,10) = (14,28,14,70,14,70) — admissible {3,5,7}")
print("=" * 78)
show((14, 28, 14, 70, 14, 70), [3, 5, 7])

print()
print("=" * 78)
print("3) altlemma's Q={3,5,7} witness (14,28,14,28,14,28,14,70) — check strict admissibility")
print("=" * 78)
show((14, 28, 14, 28, 14, 28, 14, 70), [3, 5, 7])

print()
print("=" * 78)
print("4) base (2,4,2,10) period-4 — admissible {3}, no const run >= 2 pairs")
print("=" * 78)
show((2, 4, 2, 10), [3, 5])

print()
print("=" * 78)
print("5) Lifting lemma sanity: scale by successive primes, admissibility accumulates")
print("=" * 78)
w = (2, 4, 2, 10)
Q = [3]
for r in [5, 7, 11, 13]:
    w = tuple(r * g for g in w)
    Q = Q + [r]
    mw = mean_of_gapword(w)
    mr = max_const_alt_run(w)
    adm = admissible_all(w, Q)
    print(f"  scale-by-{r}: w={w}  mean={mw}  max_run={mr}  "
          f"admissible_all{Q}={adm}  span-rate={Fraction(sum(w),len(w))}")

print()
print("=" * 78)
print("6) (2,4,2,12): altlemma §1 example — admissible mod 5 but NOT mod 3")
print("=" * 78)
show((2, 4, 2, 12), [3, 5, 7])
