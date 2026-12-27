#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""target35 — targeted search for a {3,5,7} bounded counterexample (const_run<6)."""
import sys
from itertools import product
sys.path.insert(0, r"F:\GoldBach\hpe_work\constalt")
from core import mean_of_gapword, admissible_all, max_const_alt_run

Q = [3, 5, 7]
P = 105
for L in range(6, 15):
    for w in product([2, 4, 6, 28, 30, 58, 60], repeat=L):
        if sum(w) != 210:
            continue
        if mean_of_gapword(w) >= 0:
            continue
        if not admissible_all(w, Q):
            continue
        cr = max_const_alt_run(w)
        if cr < 6:
            print(f"FOUND L={L} word={w} const_run={cr} mean={mean_of_gapword(w)} "
                  f"gmax={max(w)} D={sum(w)}")
            sys.exit(0)
print("none found in alphabet {2,4,6,28,30,58,60}, D=210, L<=14")
