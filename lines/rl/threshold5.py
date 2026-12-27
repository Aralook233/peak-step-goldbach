#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Final targeted check: Q={3,5}, does an admissible negative cycle exist with
max-gap ≤ 6?  Enumerate gap words over {2,4,6} (half-gaps {1,2,3}) whose sum is a
positive even multiple of 15 (i.e. Δ = 30,60,90,...), test mean<0 + admissibility.
Also confirm max-gap 8 witness.  Fast & exact."""
from fractions import Fraction
from itertools import product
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

def half_compositions(total, parts, maxlen):
    # all sequences of length ≤ maxlen over `parts` summing to total
    def rec(rem, k):
        if k == 0:
            if rem == 0: yield ()
            return
        if rem < 0: return
        for p in parts:
            for r in rec(rem - p, k - 1):
                yield (p,) + r
    for L in range(2, maxlen + 1):
        yield from rec(total, L)

def scan_maxgap6():
    primes = [3, 5]
    gaps = [2, 4, 6]
    # half-gap sum ≡ 0 mod 15  <=>  Δ ≡ 0 mod 30 (even multiple of 15)
    for halfsum in [15, 30, 45]:
        # max half-gap = 3, length bound: halfsum ≤ 3L  -> L ≥ halfsum/3
        maxlen = halfsum  # half-gaps ≥1 so L ≤ halfsum
        found = 0
        for h in half_compositions(halfsum, [1, 2, 3], maxlen):
            word = tuple(2 * x for x in h)
            mw = mean_of_gapword(word)
            if mw < 0 and admissible(word, primes):
                found += 1
                if found <= 8:
                    print(f"    Δ={2*halfsum}: word={word} mean={mw} ({float(mw):+.4f})")
        if found:
            print(f"  halfsum={halfsum}: {found} admissible negative cycles (max-gap<=6) FOUND")
        else:
            print(f"  halfsum={halfsum}: 0 admissible negative cycles")

if __name__ == "__main__":
    print("Q={3,5}, max-gap ≤ 6  (gaps ∈ {2,4,6}):")
    scan_maxgap6()
    print()
    print("verify max-gap 8 witness (4,8,4,8,6):")
    w = (4, 8, 4, 8, 6)
    print("  mean =", mean_of_gapword(w), " admissible =", admissible(w, [3, 5]))
    print("verify max-gap 10 witness (6,8,6,10):")
    w2 = (6, 8, 6, 10)
    print("  mean =", mean_of_gapword(w2), " admissible =", admissible(w2, [3, 5]))
