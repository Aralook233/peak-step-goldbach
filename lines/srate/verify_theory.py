#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_theory — verify S_free(Q) = 2P/phi(P) by explicit construction, compute the
mean of the extremal word, and brute-force S_neg (with mean<0) for small Q.
"""
import sys
from fractions import Fraction
from itertools import product
sys.path.insert(0, r"F:\GoldBach\hpe_work\srate")
from srate_core import (primes_upto, primorial, phi_primorial, S_free_exact,
                        extremal_word_miss_one, mean_of_gapword, is_infinite_admissible,
                        admissible_all, sign)

def verify_extremal(Q):
    P = primorial(Q); phi = phi_primorial(Q)
    w = extremal_word_miss_one(Q)
    if w is None:
        return None
    L = len(w); D = sum(w)
    ok_len = (L == phi)
    ok_sum = (D == 2 * P)
    ok_adm = all(is_infinite_admissible(w, q) for q in Q)
    rate = Fraction(D, L)
    mean = mean_of_gapword(w)
    return dict(P=P, phi=phi, L=L, D=D, ok_len=ok_len, ok_sum=ok_sum,
                ok_adm=ok_adm, rate=rate, mean=mean, w=w)

# ---- brute-force S_neg via enumeration over gap words ----
def even_compositions(D, ell):
    rem = D - 2 * ell
    if rem < 0 or rem % 2 != 0:
        return
    k = rem // 2
    from itertools import combinations
    if k == 0:
        yield (2,) * ell
        return
    for seps in combinations(range(k + ell - 1), ell - 1):
        e = []
        prev = -1
        for s in seps:
            e.append(s - prev - 1); prev = s
        e.append(k + ell - 1 - prev - 1)
        yield tuple(2 + 2 * x for x in e)

def S_neg_brute(Q, max_mult=3, max_gap=None):
    """exact min span-rate over admissible mean<0 words, enumerating period sum
    D = 2P*mult and length ell."""
    P = primorial(Q)
    best = None; witness = None
    for mult in range(1, max_mult + 1):
        D = 2 * P * mult
        for ell in range(2, D // 2 + 1):
            rate = Fraction(D, ell)
            if best is not None and rate >= best:
                continue
            if max_gap is not None and D > ell * max_gap:
                continue
            for w in even_compositions(D, ell):
                if mean_of_gapword(w) >= 0:
                    continue
                if not admissible_all(w, Q):
                    continue
                if best is None or rate < best:
                    best = rate; witness = w
    return best, witness

if __name__ == "__main__":
    print("=== verify S_free = 2P/phi(P) by explicit miss-1 construction ===")
    for Q in ([3], [5], [7], [3,5], [3,7], [5,7], [3,5,7], [3,5,7,11], [3,5,7,11,13]):
        r = verify_extremal(Q)
        S = S_free_exact(Q)[0]
        if r is None:
            print(f"Q={Q}: too large to enumerate")
            continue
        ok = r['ok_len'] and r['ok_sum'] and r['ok_adm'] and r['rate'] == S
        print(f"Q={Q}: phi={r['phi']} L={r['L']} D={r['D']} rate={r['rate']} "
              f"(S_free={S}) mean={r['mean']}  VERIFIED={ok}")
        if r['phi'] <= 48:
            print(f"      word = {r['w']}")

    print()
    print("=== brute-force S_neg (mean<0) for small Q ===")
    for Q, max_mult in [([3],4), ([5],4), ([7],4), ([3,5],3), ([3,7],3), ([5,7],3),
                        ([3,5,7],1), ([3,5,7,11],1)]:
        S = S_free_exact(Q)[0]
        best, wit = S_neg_brute(Q, max_mult=max_mult)
        print(f"Q={Q}: S_free={S}  S_neg={best}  witness={wit}")
