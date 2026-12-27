#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TRUE threshold search for the telescoping potential Φ.

Finding: the min-mean −2/3 is attained by EVERY fully alternating-sign word
(up,down,up,down,...), not only 2-gap constant alternation.  A periodic word is
unbounded-admissible (cover fact) iff  Δ ≡ 0 (mod primorial(Q))  and the free-s_1
residue test passes (per odd q ≤ Q, some residue class hit ≤ 1 time).

So the correct threshold Gmax*(Q) = min max-gap over admissible NEGATIVE-mean cycles,
and the ε*(Gmax,Q) curve = −(min admissible cycle mean) is a descending step function
0 → … → 4/15 → 2/3 (not a single jump at primorial(Q)/2+1).

All exact (fractions.Fraction).
"""
from fractions import Fraction
from itertools import product
from math import log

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
        if q > k:
            break
        p *= q
    return p

def odd_primes_le(Q):
    return [q for q in PRIMES if q <= Q and q != 2]

def sgn(x):
    return (x > 0) - (x < 0)

def mean_of_gapword(word):
    L = len(word)
    tot = Fraction(0)
    for i in range(L):
        a = word[(i - 1) % L]; b = word[i]; c = word[(i + 1) % L]
        P = sgn(b - a) * sgn(c - b)
        tot += Fraction(3 * P + 1, 3)
    return tot / L

def sign_runs(word):
    """number of sign runs in the cyclic sign sequence."""
    L = len(word)
    runs = 0
    for i in range(L):
        si = sgn(word[(i + 1) % L] - word[i])
        sj = sgn(word[(i + 2) % L] - word[(i + 1) % L])
        if si != sj:
            runs += 1
    return runs

def cover_fact_admissible_cycle(word, primes):
    L = len(word); Delta = sum(word)
    for q in primes:
        if Delta % q != 0:
            return False, q
    for q in primes:
        cnt = [0] * q
        s = 0
        for i in range(L):
            s += word[i % L]
            cnt[s % q] += 1
        if min(cnt) > 1:
            return False, q
    return True, None

def compositions(target, allowed, L):
    """all length-L tuples of `allowed` (positive ints) summing to target."""
    if L == 1:
        if target in allowed:
            yield (target,)
        return
    for x in allowed:
        if x > target:
            break
        for rest in compositions(target - x, allowed, L - 1):
            yield (x,) + rest

def min_negative_admissible(Q, Gmax, Lmax, max_target_mult=4):
    """Smallest (most negative) mean among cover-fact-admissible cycles with
    gaps <= Gmax, length <= Lmax, period sum = m·primorial(Q) (m=1..max_target_mult).
    Returns (mu, witness) or (None, None) if none.  Also returns the set of all
    distinct min means found (for the ε curve)."""
    primes = odd_primes_le(Q)
    P = primorial(Q)
    allowed = list(range(2, Gmax + 1, 2))
    best = None; bestw = None
    found_means = set()
    for m in range(1, max_target_mult + 1):
        target = m * P
        if target > Gmax * Lmax:
            break
        for L in range(2, Lmax + 1):
            if target < 2 * L:      # min sum = 2L
                continue
            if target > Gmax * L:
                continue
            for word in compositions(target, allowed, L):
                mw = mean_of_gapword(word)
                if mw >= 0:
                    continue
                ok, _ = cover_fact_admissible_cycle(word, primes)
                if ok:
                    found_means.add(mw)
                    if best is None or mw < best:
                        best = mw; bestw = word
    return best, bestw, found_means

if __name__ == "__main__":
    W = 78
    print("=" * W)
    print("TRUE threshold: min Gmax admitting an admissible negative cycle, per Q")
    print("=" * W)
    for Q, Lmax, mts in [(3, 12, 6), (5, 10, 3), (7, 8, 2)]:
        P = primorial(Q)
        print(f"\n  Q = primes <= {Q}   primorial = {P}")
        thresh = None
        curve = []
        for Gmax in range(2, 26, 2):
            mu, w, means = min_negative_admissible(Q, Gmax, Lmax, mts)
            if mu is not None:
                eps = -mu
                curve.append((Gmax, eps, w))
                if thresh is None:
                    thresh = Gmax
        if thresh is None:
            print(f"    no admissible negative cycle for Gmax <= 24 (Lmax={Lmax})")
        else:
            print(f"    threshold Gmax* = {thresh}   (first admissible negative cycle)")
            print(f"    ε*(Gmax) curve (ε* = −min-mean;  0 = no neg cycle):")
            for Gmax, eps, w in curve:
                print(f"      Gmax={Gmax:3d}  ε*={eps}  ({float(eps):.4f})  witness={w}")

    print()
    print("=" * W)
    print("ε* values vs the U-wall constant 4/15 = 0.2667  and 2/3 = 0.6667")
    print("=" * W)
    print("  • ε* = 0      : no admissible negative cycle  ⟹ E_N ≥ O(1) = o(n)")
    print("  • ε* = 4/15   : shortest admissible neg cycle is odd-length alternation")
    print("                 ⟹ potential gives E_N ≥ −4n/15 EXACTLY = the U-wall")
    print("  • ε* = 2/3    : even-length alternation admissible ⟹ E_N ≥ −2n/3 (wall FAILS)")

    print()
    print("=" * W)
    print("Detailed: Q = {3,5} (primes 3,5), find the exact first cycles")
    print("=" * W)
    primes = odd_primes_le(5)
    P = primorial(5)
    allowed = list(range(2, 30, 2))
    hits = []
    for L in range(2, 9):
        for m in range(1, 3):
            target = m * P
            if target < 2 * L or target > 28 * L:
                continue
            for word in compositions(target, allowed, L):
                mw = mean_of_gapword(word)
                if mw >= 0:
                    continue
                ok, wq = cover_fact_admissible_cycle(word, primes)
                if ok:
                    hits.append((max(word), word, mw))
    hits.sort(key=lambda r: (r[0], -r[2]))
    print(f"  admissible negative cycles (gaps<=28, L<=8, Δ∈{{30,60}}), sorted by max gap:")
    seen = set()
    for mg, word, mw in hits:
        key = (mg, tuple(sorted(word)), mw)
        if key in seen:
            continue
        seen.add(key)
        print(f"    max-gap={mg:3d}  mean={mw} ({float(mw):+.4f})  word={word}")
