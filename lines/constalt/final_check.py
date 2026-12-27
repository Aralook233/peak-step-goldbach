#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""final_check — verify the sharpest counterexample family + compute Q=97 lower bound."""
import sys
from fractions import Fraction
from itertools import product
sys.path.insert(0, r"F:\GoldBach\hpe_work\constalt")
from core import (mean_of_gapword, admissible_all, max_const_alt_run,
                  has_const_alt_run_ge, primes_upto)

def rep(v):
    return "inf" if v == float('inf') else str(v)

print("=" * 78)
print("Sharpest counterexample: (2,4,8,6,10)  [const_run = 2 = minimum possible]")
print("=" * 78)
base = (2, 4, 8, 6, 10)
print(f"  base={base}  mean={mean_of_gapword(base)}  D={sum(base)}  "
      f"const_run={rep(max_const_alt_run(base))}  "
      f"has_run>=3={has_const_alt_run_ge(base,3)}  has_run>=6={has_const_alt_run_ge(base,6)}")
for q in [3, 5, 7]:
    from core import is_infinite_admissible
    print(f"    mod {q}: D%q={sum(base)%q}  admissible={is_infinite_admissible(base,q)}")

print()
print("lifting (2,4,8,6,10) by successive primes: const_run stays 2, admissible grows")
w = base
Q = [3, 5]
print(f"  Q={Q} admissible={admissible_all(w,Q)}  const_run={rep(max_const_alt_run(w))}  "
      f"mean={mean_of_gapword(w)}  maxgap={max(w)}")
for r in [7, 11, 13, 17, 19, 23]:
    w = tuple(r * g for g in w)
    Q = Q + [r]
    print(f"  lift-{r:2d}: Q={Q} admissible={admissible_all(w,Q)}  "
          f"const_run={rep(max_const_alt_run(w))}  mean={mean_of_gapword(w)}  maxgap={max(w)}")

print()
print("=" * 78)
print("Q=97 lower bound  P/phi(P) = prod_{q<=97} q/(q-1)  (exact Fraction)")
print("=" * 78)
ps = primes_upto(97)
P = 1
for q in ps:
    P *= q
phi = P
for q in ps:
    phi = phi * (q - 1) // q
print(f"  primes up to 97: {ps}  ({len(ps)} primes)")
print(f"  primorial(97) = {P}")
print(f"  P/phi(P) = {Fraction(P, phi)} = {float(Fraction(P, phi)):.6f}")
# exact float via Fraction
print(f"  lower bound on span-rate for Q=97: >= {Fraction(P, phi)}")

print()
print("=" * 78)
print("min-Gmax counterexample (admissible, mean<0, const_run<6) for {3,5}")
print("=" * 78)
from core import is_infinite_admissible
best = None
for G in [4, 6, 8, 10]:
    gaps = list(range(2, G + 1, 2))
    found = None
    for L in range(3, 14):
        for w in product(gaps, repeat=L):
            if sum(w) % 15 != 0:
                continue
            if mean_of_gapword(w) >= 0:
                continue
            if not admissible_all(w, [3, 5]):
                continue
            cr = max_const_alt_run(w)
            if cr < 6:
                found = (w, cr, mean_of_gapword(w))
                break
        if found:
            break
    print(f"  Gmax={G}: " + (f"counterexample {found[0]} const_run={found[1]} mean={found[2]}"
                             if found else "none"))
    if found:
        break
