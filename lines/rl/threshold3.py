#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CONCISE final threshold & ε-curve computation.

Min-mean −2/3 is attained by EVERY fully alternating-sign word.  Admissibility
(free s_1) requires the FUNDAMENTAL period sum Δ' ≡ 0 (mod primorial(Q)) and a
per-q residue class hit ≤ 1 time.

For each Q and each max-gap G we report:
  μ(G) = min mean over admissible cycles with all gaps ≤ G  (None = no such cycle)
  ε*(G) = −μ(G)  (0 = no negative cycle).
"""
from fractions import Fraction
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
          53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

def primorial(k):
    p = 1
    for q in PRIMES:
        if q > k: break
        p *= q
    return p

def odd_primes_le(Q):
    return [q for q in PRIMES if q <= Q and q != 2]

def sgn(x):
    return (x > 0) - (x < 0)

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
    Lp = fundamental_period(word)
    D = sum(word[:Lp])
    for q in primes:
        if D % q != 0:
            return False
    for q in primes:
        cnt = [0]*q; s = 0
        for i in range(Lp):
            s += word[i % Lp]
            cnt[s % q] += 1
        if min(cnt) > 1:
            return False
    return True

def compositions(target, allowed, L):
    if L == 1:
        if target in allowed:
            yield (target,)
        return
    for x in allowed:
        if x > target: break
        for r in compositions(target - x, allowed, L - 1):
            yield (x,) + r

def min_mean_for_maxgap(Q, maxgap, m, Lmax):
    """min mean over admissible cycles with gaps ≤ maxgap, Δ = m·primorial(Q),
    length ≤ Lmax.  None if none."""
    P = primorial(Q); target = m * P
    primes = odd_primes_le(Q)
    allowed = list(range(2, maxgap + 1, 2))
    best = None
    for L in range(2, Lmax + 1):
        if target < 2*L or target > maxgap*L: continue
        for word in compositions(target, allowed, L):
            mw = mean_of_gapword(word)
            if mw >= 0: continue
            if best is not None and mw >= best: continue
            if admissible(word, primes):
                best = mw
    return best

if __name__ == "__main__":
    W = 76
    for Q, mlist, Lmax in [(3, [1,2,3,4], 14), (5, [1,2], 12)]:
        print("=" * W)
        print(f"Q = primes <= {Q}   primorial = {primorial(Q)}")
        print("=" * W)
        print(f"{'max-gap G':>10} {'μ(G) min mean':>18} {'ε*= −μ':>12}  notes")
        for G in range(2, 22, 2):
            best = None
            for m in mlist:
                b = min_mean_for_maxgap(Q, G, m, Lmax)
                if b is not None and (best is None or b < best):
                    best = b
            if best is None:
                print(f"{G:10d} {'(none)':>18} {'0':>12}   no admissible neg cycle")
            else:
                eps = -best
                tag = "= U-wall 4/15" if best == Fraction(-4,15) else \
                      ("= 2/3 (wall FAILS)" if best == Fraction(-2,3) else "")
                print(f"{G:10d} {str(best):>18} {str(eps):>12}  {tag}")

    # lower bound check: can max-gap 6 or 8 occur for Q={3,5}? enumerate Δ=30 exactly
    print()
    print("=" * W)
    print("Q={3,5} exact min-mean by max-gap, Δ = 30 only (m=1), length ≤ 15")
    print("=" * W)
    primes = odd_primes_le(5)
    for G in [2, 4, 6, 8, 10]:
        best = None; bestw = None
        allowed = list(range(2, G+1, 2))
        for L in range(2, 16):
            if 30 < 2*L or 30 > G*L: continue
            for word in compositions(30, allowed, L):
                mw = mean_of_gapword(word)
                if mw >= 0: continue
                if admissible(word, primes):
                    if best is None or mw < best:
                        best = mw; bestw = word
        if best is None:
            print(f"  max-gap {G:2d}: no admissible negative cycle with Δ=30")
        else:
            print(f"  max-gap {G:2d}: min mean = {best} ({float(best):+.4f})  witness={bestw}")
