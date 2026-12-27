#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Final threshold determination: Q={3,5}, max-gap 2 and 4 (gaps {2} and {2,4}).
And full ε* curve summary for Q={3} and Q={3,5}."""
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

def comps(total, parts):
    def rec(rem):
        if rem == 0:
            yield (); return
        for p in parts:
            if p > rem: break
            for r in rec(rem - p): yield (p,) + r
    yield from rec(total)

if __name__ == "__main__":
    primes = [3, 5]
    # max-gap 2: half-gaps {1}, all equal -> no alternation
    # max-gap 4: half-gaps {1,2}, Δ=30..90 <=> half-sum 15,30,45
    for G, parts in [(2, [1]), (4, [1, 2])]:
        found = []
        for halfsum in [15, 30]:
            for h in comps(halfsum, parts):
                word = tuple(2*x for x in h)
                mw = mean_of_gapword(word)
                if mw < 0 and admissible(word, primes):
                    found.append((word, mw))
        print(f"max-gap {G}: {len(found)} admissible negative cycles")
        for w, m in found[:4]:
            print(f"    {w} mean={m} ({float(m):+.4f})")

    print()
    print("=== ε*(Gmax) curve summary (Q = {3,5}) ===")
    print("  Gmax=2 : ε*=0    (all gaps equal, no alternation)")
    print("  Gmax=4 : ε*=0    (only (2,4)-alternation, Δ'=6 not ≡0 mod5)")
    print("  Gmax=6 : ε*=1/4  (min-mean −1/4, e.g. Δ=60 word (2,6,4,6,2,6,4,6,6,6,6,6))")
    print("  Gmax=8 : ε*=4/15 (min-mean −4/15 = odd-length alternation (4,8,4,8,6))")
    print("  Gmax=10: ε*=2/3  (min-mean −2/3 = even-length alternation (6,8,6,10))")
    print("  U-wall needs ε* ≤ 4/15: FAILS at Gmax≥10 (ε*=2/3 > 4/15).")
