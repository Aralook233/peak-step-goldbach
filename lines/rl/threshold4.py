#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Targeted: for Q={3,5} and Q={3}, is there an admissible negative cycle with
max-gap ≤ G, for G = 2,4,6,8,10 ?  DFS over half-gaps with sum ≡ 0 (mod 15) and
fundamental-period-correct admissibility.  Bounded, concise."""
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
    Lp = fundamental_period(word)
    D = sum(word[:Lp])
    for q in primes:
        if D % q != 0: return False
    for q in primes:
        cnt = [0]*q; s = 0
        for i in range(Lp):
            s += word[i % Lp]; cnt[s % q] += 1
        if min(cnt) > 1: return False
    return True

def search(Q, maxgap, Lmax, multmax):
    """return (min_mean, witness) or None if no admissible negative cycle with gaps<=maxgap."""
    primes = [q for q in [3,5,7,11,13] if q <= Q and q != 2]
    P = 1
    for q in primes: P *= q
    P *= 2  # primorial incl. factor 2 (period sum must be even multiple)
    halfgaps = list(range(1, maxgap // 2 + 1))
    best = None; bestw = None; nodes = 0

    def dfs(word, s):
        nonlocal best, bestw, nodes
        L = len(word)
        nodes += 1
        if nodes > 3_000_000:
            return
        if L >= 2 and s > 0 and s % P == 0:
            mw = mean_of_gapword(word)
            if mw < 0 and (best is None or mw < best):
                if admissible(word, primes):
                    best = mw; bestw = tuple(word)
        if L >= Lmax:
            return
        # prune: remaining capacity
        rem = Lmax - L
        if s + rem * maxgap < (P if s == 0 else ((s // P) + 1) * P) and s % P != 0:
            # can still reach next multiple
            pass
        for h in halfgaps:
            dfs(word + [2*h], s + 2*h)

    dfs([], 0)
    return best, bestw

if __name__ == "__main__":
    for Q, Lmax, mult in [(3, 12, 1), (5, 16, 1)]:
        print(f"Q={Q}:")
        for G in [2, 4, 6, 8, 10, 12]:
            b, w = search(Q, G, Lmax, mult)
            if b is None:
                print(f"  max-gap {G:2d}: no admissible negative cycle")
            else:
                print(f"  max-gap {G:2d}: min mean = {b} ({float(b):+.4f})  ε*={-b}  witness={w}")
