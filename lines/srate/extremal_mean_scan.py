#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fast scan of missed-residue choices for the extremal (S_free-achieving) word."""
import sys
from fractions import Fraction
from itertools import product
sys.path.insert(0, r"F:\GoldBach\hpe_work\srate")
from srate_core import primorial, phi_primorial, S_free_exact, mean_of_gapword

def extremal_word(Q, residues):
    P = primorial(Q)
    phi = phi_primorial(Q)
    allowed = [t for t in range(0, 2 * P, 2)
               if all(t % q != residues[q] for q in Q)]
    assert len(allowed) == phi
    allowed.sort()
    gaps = []
    for i in range(phi):
        gaps.append((allowed[(i + 1) % phi] - allowed[i]) % (2 * P))
    gaps[-1] = 2 * P - allowed[-1]
    return tuple(gaps)

def scan(Q):
    choices = list(product(*[range(1, q) for q in Q]))
    best = Fraction(2); best_res = None
    worst = Fraction(-2); worst_res = None
    neg_count = 0
    for res in choices:
        rd = dict(zip(Q, res))
        w = extremal_word(Q, rd)
        m = mean_of_gapword(w)
        if m < best:
            best = m; best_res = rd
        if m > worst:
            worst = m; worst_res = rd
        if m < 0:
            neg_count += 1
    return best, best_res, worst, worst_res, neg_count, len(choices)

if __name__ == "__main__":
    for Q in ([3], [5], [7], [3,5], [3,7], [5,7], [3,5,7], [3,5,7,11], [3,5,7,11,13]):
        S = S_free_exact(Q)[0]
        best, br, worst, wr, neg, tot = scan(Q)
        print(f"Q={Q}: S_free={S}  mean_range=[{best}, {worst}]  "
              f"#mean<0={neg}/{tot}  best_res={br}", flush=True)
