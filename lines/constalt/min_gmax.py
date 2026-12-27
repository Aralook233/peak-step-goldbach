#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
min_gmax — smallest Gmax such that an admissible mean<0 word with max constant-
alternation run < 6 exists (a genuine counterexample with gaps <= Gmax).
Exhaustive over gap alphabet {2,4,...,Gmax}, period L <= Lmax, sum ≡ 0 mod P.
"""
import sys
from fractions import Fraction
from itertools import product
sys.path.insert(0, r"F:\GoldBach\hpe_work\constalt")
from core import mean_of_gapword, admissible_all, max_const_alt_run

def primorial(Q):
    p = 1
    for q in Q:
        p *= q
    return p

def find(Q, Gmax, Lmax):
    P = primorial(Q)
    gaps = list(range(2, Gmax + 1, 2))
    found = []
    for L in range(3, Lmax + 1):
        for w in product(gaps, repeat=L):
            if sum(w) % P != 0:
                continue
            if mean_of_gapword(w) >= 0:
                continue
            if not admissible_all(w, Q):
                continue
            if max_const_alt_run(w) < 6:
                found.append(w)
                if len(found) >= 3:
                    return found
    return found

if __name__ == "__main__":
    Q = [int(x) for x in sys.argv[1].split(',')]
    Lmax = int(sys.argv[2]) if len(sys.argv) > 2 else 14
    Gcap = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    P = primorial(Q)
    print(f"Q={Q} P={P}  smallest Gmax with a const_run<6 counterexample (L<={Lmax})")
    for G in range(4, Gcap + 1, 2):
        f = find(Q, G, Lmax)
        if f:
            print(f"  Gmax={G}: FOUND  e.g. {f[0]}  const_run={max_const_alt_run(f[0])}  "
                  f"mean={mean_of_gapword(f[0])}  D={sum(f[0])}")
            break
        else:
            print(f"  Gmax={G}: none")
