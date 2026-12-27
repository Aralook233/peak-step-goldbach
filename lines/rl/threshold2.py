#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TRUE threshold search v2 — with fundamental-period-correct admissibility.

A periodic gap word is cover-fact-admissible (free s_1) iff its FUNDAMENTAL period
sum Δ' satisfies  q | Δ'  for every odd q ≤ Q  (else drift covers every residue),
and over one fundamental period some residue class is hit ≤ 1 time.

min-mean = −2/3 attained by EVERY fully alternating-sign word (even length);
odd-length full alternation gives mean −4/15 = the U-wall constant.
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
        P = sgn(b-a) * sgn(c-b)
        tot += Fraction(3*P + 1, 3)
    return tot / L

def fundamental_period(word):
    L = len(word)
    for Lp in range(1, L+1):
        if L % Lp == 0 and all(word[i] == word[(i + Lp) % L] for i in range(L)):
            return Lp
    return L

def cover_fact_admissible_cycle(word, primes):
    Lp = fundamental_period(word)
    Delta = sum(word[:Lp])
    for q in primes:
        if Delta % q != 0:
            return False, q
    for q in primes:
        cnt = [0]*q; s = 0
        for i in range(Lp):
            s += word[i % Lp]
            cnt[s % q] += 1
        if min(cnt) > 1:
            return False, q
    return True, None

def compositions(target, allowed, L):
    if L == 1:
        if target in allowed:
            yield (target,)
        return
    for x in allowed:
        if x > target: break
        for rest in compositions(target - x, allowed, L - 1):
            yield (x,) + rest

# ---- exact Δ = primorial(Q) and Δ = 2·primorial(Q) enumeration (small Q) ----
def enumerate_delta(Q, m, maxgap):
    P = primorial(Q)
    target = m * P
    primes = odd_primes_le(Q)
    allowed = list(range(2, maxgap + 1, 2))
    out = []
    for L in range(2, target // 2 + 1):
        if target > maxgap * L: continue
        if target < 2 * L: continue
        for word in compositions(target, allowed, L):
            mw = mean_of_gapword(word)
            if mw >= 0: continue
            ok, wq = cover_fact_admissible_cycle(word, primes)
            if ok:
                out.append((max(word), word, mw))
    return out

if __name__ == "__main__":
    W = 78
    print("=" * W)
    print("Q = {3}  (primorial 6)")
    print("=" * W)
    for m in [1, 2, 3]:
        hits = enumerate_delta(3, m, 12)
        hits.sort(key=lambda r: (r[0], -r[2]))
        seen = set()
        for mg, word, mw in hits:
            key = (mg, mw, tuple(word))
            if key in seen: continue
            seen.add(key)
            print(f"  Δ={m*6:3d}  max-gap={mg:3d}  mean={mw} ({float(mw):+.4f})  word={word}")
        if not hits:
            print(f"  Δ={m*6:3d}: no admissible negative word with max-gap<=12")

    print()
    print("=" * W)
    print("Q = {3,5}  (primorial 30)  — exact Δ=30 and Δ=60")
    print("=" * W)
    for m in [1, 2]:
        hits = enumerate_delta(5, m, 16)
        hits.sort(key=lambda r: (r[0], -r[2]))
        seen = set()
        for mg, word, mw in hits:
            key = (mg, mw, tuple(word))
            if key in seen: continue
            seen.add(key)
            print(f"  Δ={m*30:3d}  max-gap={mg:3d}  mean={mw} ({float(mw):+.4f})  word={word}")
        if not hits:
            print(f"  Δ={m*30:3d}: no admissible negative word with max-gap<=16")
