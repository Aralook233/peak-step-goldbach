#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Minimal, exact: Q={3,5} max-gap<=6 — enumerate primitive words over {2,4,6}
with Δ = 30 only (minimal period sum), plus single witness checks at max-gap 8,10.
Half-gap compositions of 15 over {1,2,3} = small (~5.7k)."""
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
            yield ()
            return
        for p in parts:
            if p > rem: break
            for r in rec(rem - p):
                yield (p,) + r
    yield from rec(total)

if __name__ == "__main__":
    primes = [3, 5]
    # Δ=30 <=> half-gap sum 15, parts {1,2,3} (gaps {2,4,6})
    neg = []
    for h in comps(15, [1, 2, 3]):
        word = tuple(2*x for x in h)
        mw = mean_of_gapword(word)
        if mw < 0 and admissible(word, primes):
            neg.append((word, mw))
    print(f"Q={{3,5}}, gaps≤6, Δ=30: {len(neg)} admissible negative cycles")
    for w, m in neg[:5]:
        print(f"   {w}  mean={m} ({float(m):+.4f})")

    # also Δ=60 (half-sum 30) — bounded: check only length ≤ 12 (parts {1,2,3})
    neg2 = []
    def comps_len(total, parts, L):
        def rec(rem, k):
            if k == 0:
                if rem == 0: yield ()
                return
            for p in parts:
                if p > rem: break
                for r in rec(rem - p, k - 1):
                    yield (p,) + r
        yield from rec(total, L)
    for L in range(2, 13):
        for h in comps_len(30, [1, 2, 3], L):
            word = tuple(2*x for x in h)
            mw = mean_of_gapword(word)
            if mw < 0 and admissible(word, primes):
                neg2.append((word, mw))
    print(f"Q={{3,5}}, gaps≤6, Δ=60 (len≤12): {len(neg2)} admissible negative cycles")
    for w, m in neg2[:5]:
        print(f"   {w}  mean={m} ({float(m):+.4f})")

    print("\nwitness checks:")
    for w, lbl in [((4,8,4,8,6), "max-gap 8"), ((6,8,6,10), "max-gap 10")]:
        print(f"   {lbl} {w}: mean={mean_of_gapword(w)} ({float(mean_of_gapword(w)):+.4f}) admissible={admissible(w, primes)}")
