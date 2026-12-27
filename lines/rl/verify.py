#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Single-witness verification (instant, exact)."""
from fractions import Fraction
import sys
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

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
        if D % q != 0: return False, f"{q} ∤ Δ'={D}"
    for q in primes:
        cnt = [0]*q; s = 0
        for i in range(Lp):
            s += word[i % Lp]; cnt[s % q] += 1
        if min(cnt) > 1: return False, f"mod {q} min-mult={min(cnt)}>1"
    return True, None

witnesses = [
    (2,8,2,8,4,6),      # max-gap 8, claim mean -2/3
    (2,8,2,8,2,8),      # max-gap 8, 2-gap alternation (2,8) -> fundamental Δ'=10
    (6,8,6,10),         # max-gap 10, -2/3
    (4,8,4,8,6),        # max-gap 8, -4/15 (odd length)
    (2,6,4,6,2,6,4,6,6,6,6,6),  # max-gap 6, -1/4 (Δ=60)
    (4,6,4,6,4,6),      # max-gap 6, -2/3 but inadmissible mod 3
]
for w in witnesses:
    mw = mean_of_gapword(w)
    Lp = fundamental_period(w)
    ok, why = admissible(w, [3, 5])
    print(f"word={w}")
    print(f"   max-gap={max(w)}  mean={mw} ({float(mw):+.4f})  fund-period={Lp}  "
          f"Δ'={sum(w[:Lp])}  admissible={ok}  {why or ''}")
