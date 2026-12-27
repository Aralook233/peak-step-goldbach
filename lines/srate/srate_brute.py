#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Brute-force S_free (NO mean constraint) for tiny Q, confirming 2P/phi(P) is exact."""
import sys
from fractions import Fraction
from itertools import combinations
sys.path.insert(0, r"F:\GoldBach\hpe_work\srate")
from srate_core import primorial, phi_primorial, S_free_exact, is_infinite_admissible, admissible_all

def even_compositions(D, ell):
    rem = D - 2 * ell
    if rem < 0 or rem % 2:
        return
    k = rem // 2
    if k == 0:
        yield (2,) * ell; return
    for seps in combinations(range(k + ell - 1), ell - 1):
        e = []; prev = -1
        for s in seps:
            e.append(s - prev - 1); prev = s
        e.append(k + ell - 1 - prev - 1)
        yield tuple(2 + 2 * x for x in e)

def S_free_brute(Q, max_mult=3):
    P = primorial(Q)
    best = None; wit = None; cnt = 0
    for m in range(1, max_mult + 1):
        D = 2 * P * m
        for ell in range(2, D // 2 + 1):
            rate = Fraction(D, ell)
            if best is not None and rate >= best:
                continue
            for w in even_compositions(D, ell):
                cnt += 1
                if not admissible_all(w, Q):
                    continue
                if best is None or rate < best:
                    best = rate; wit = w
    return best, wit, cnt

if __name__ == "__main__":
    for Q, mm in [([3],6), ([5],4), ([7],3), ([3,5],3), ([3,7],2)]:
        S = S_free_exact(Q)[0]
        b, w, c = S_free_brute(Q, max_mult=mm)
        print(f"Q={Q}: S_free(theorem)={S}  brute={b}  witness={w}  checked={c}  "
              f"MATCH={b==S}", flush=True)
