#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Final exact: Q={3,5}, min-mean (most negative) admissible cycle at max-gap 6,8,10,
over Δ ∈ {30,60,90} (half-sum 15,30,45), length ≤ 18.  Small & fast (parts ≤ 5)."""
from fractions import Fraction
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

def sgn(x): return (x > 0) - (x < 0)
def mean_of_gapword(word):
    L = len(word); tot = Fraction(0)
    for i in range(L):
        a = word[(i-1) % L]; b = word[i]; c = word[(i+1) % L]
        tot += Fraction(3*sgn(b-a)*sgn(c-b) + 1, 3)
    return tot / L
def fundamental_period(word):
    L = len(word)
    for Lp in range(1, L+1):
        if L % Lp == 0 and all(word[i] == word[(i + Lp) % L] for i in range(L)):
            return Lp
    return L
def admissible(word, primes):
    Lp = fundamental_period(word); D = sum(word[:Lp])
    for q in primes:
        if D % q != 0: return False
    for q in primes:
        cnt = [0]*q; s = 0
        for i in range(Lp):
            s += word[i % Lp]; cnt[s % q] += 1
        if min(cnt) > 1: return False
    return True

def comps_len(total, parts, L):
    def rec(rem, k):
        if k == 0:
            if rem == 0: yield ()
            return
        if rem < k or rem > k*max(parts): return
        for p in parts:
            if p > rem: break
            for r in rec(rem - p, k - 1): yield (p,) + r
    yield from rec(total, L)

if __name__ == "__main__":
    primes = [3, 5]
    for G in [6, 8, 10]:
        parts = list(range(1, G//2 + 1))
        best = None; bestw = None
        for halfsum in [15, 30, 45]:
            maxlen = min(18, halfsum)
            for L in range(2, maxlen + 1):
                for h in comps_len(halfsum, parts, L):
                    word = tuple(2*x for x in h)
                    mw = mean_of_gapword(word)
                    if mw < 0 and admissible(word, primes):
                        if best is None or mw < best:
                            best = mw; bestw = word
        if best is None:
            print(f"max-gap {G:2d}: NO admissible negative cycle (ε*=0)")
        else:
            print(f"max-gap {G:2d}: min-mean = {best} ({float(best):+.4f})  ε* = {-best}  witness={bestw}")
