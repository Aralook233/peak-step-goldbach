#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify2 — re-verify with corrected max_const_alt_run, and run the lifting family."""
import sys
from fractions import Fraction
sys.path.insert(0, r"F:\GoldBach\hpe_work\constalt")
from core import (mean_of_gapword, is_infinite_admissible, admissible_all,
                  max_const_alt_run, has_const_alt_run_ge, primes_upto)

def rep(v):
    return "inf" if v == float('inf') else str(v)

print("1) period-2 words are infinite constant alternation:")
for w in [(2, 4), (2, 8), (2, 4, 2, 4)]:
    print(f"   {w}: max_run={rep(max_const_alt_run(w))}  has_run>=6={has_const_alt_run_ge(w,6)}")

print()
print("2) true counterexamples (NOT period-2):")
for w in [(2, 4, 2, 10), (2, 4, 2, 10, 2, 10)]:
    print(f"   {w}: max_run={rep(max_const_alt_run(w))}  has_run>=6={has_const_alt_run_ge(w,6)}  "
          f"mean={mean_of_gapword(w)}")

print()
print("3) lifting family: admissible for growing Q, mean=-2/3, max_run preserved, gaps grow")
w = (2, 4, 2, 10)   # period 4, D=18=2*3^2, admissible {3}, max_run=3
Q = [3]
for r in [5, 7, 11, 13, 17, 19, 23]:
    w = tuple(r * g for g in w)
    Q = Q + [r]
    adm = admissible_all(w, Q)
    mr = max_const_alt_run(w)
    D = sum(w)
    print(f"   lift-by-{r:2d}: Q={Q} admissible={adm}  mean={mean_of_gapword(w)}  "
          f"max_run={rep(mr)}  D={D}  maxgap={max(w)}")

print()
print("4) the base word alone: admissible for {3} (D=18), NOT for {5} (5∤18)")
w = (2, 4, 2, 10)
for q in [3, 5, 7]:
    print(f"   q={q}: D%q={sum(w)%q} admissible={is_infinite_admissible(w,q)}")

print()
print("5) (2,4,2,10,2,10): admissible {3,5}, mean -2/3, max_run=5 (<6) => refutes claim at n=5")
w = (2, 4, 2, 10, 2, 10)
print(f"   mean={mean_of_gapword(w)}  admissible{{3,5}}={admissible_all(w,[3,5])}  "
      f"max_run={rep(max_const_alt_run(w))}  has_run>=6={has_const_alt_run_ge(w,6)}")
