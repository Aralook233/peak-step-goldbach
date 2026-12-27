# -*- coding: utf-8 -*-
"""Ternary M=3 exact + binary P=35 (Σ=35) exact + full-alt witnesses."""
from fractions import Fraction
from itertools import combinations, product
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
except Exception:
    pass

def sgn(x):
    return (x > 0) - (x < 0)

def mean_of_gapword(word):
    L = len(word)
    tot = Fraction(0)
    for i in range(L):
        a = word[i-1]; b = word[i]; c = word[(i+1) % L]
        tot += Fraction(3*sgn(b-a)*sgn(c-b) + 1, 3)
    return tot / L

def fundamental_period(word):
    L = len(word)
    for Lp in range(1, L+1):
        if L % Lp == 0 and all(word[i] == word[i % Lp] for i in range(L)):
            return Lp
    return L

def admissible(word, primes):
    Lp = fundamental_period(word)
    D = sum(word[:Lp])
    for q in primes:
        if D % q != 0:
            return False
    for q in primes:
        cnt = [0]*q
        s = 0
        for i in range(Lp):
            s += word[i % Lp]
            cnt[s % q] += 1
        if min(cnt) > 1:
            return False
    return True

def ternary_min_mean(P, primes, Lmax):
    best = None; bestw = None
    for L in range(2, Lmax + 1):
        for word in product((1, 2, 3), repeat=L):
            if sum(word) % P != 0:
                continue
            if fundamental_period(word) != L:
                continue
            if not admissible(word, primes):
                continue
            m = mean_of_gapword(word)
            if m < 0 and (best is None or m < best):
                best = m; bestw = word
    return best, bestw

def binary_P35_min_mean(Llo, Lhi):
    """binary {1,2}, sum ≡ 0 mod 35, via combinations (Σ=35 => b = 35-L twos)."""
    best = None; bestw = None
    for L in range(Llo, Lhi + 1):
        b = 35 - L
        if b < 0:
            continue
        if b > L:
            continue
        for twos in combinations(range(L), b):
            w = [1]*L
            for i in twos:
                w[i] = 2
            if fundamental_period(w) != L:
                continue
            if not admissible(w, [5, 7]):
                continue
            m = mean_of_gapword(w)
            if m < 0 and (best is None or m < best):
                best = m; bestw = tuple(w)
    return best, bestw

def find_full_alt(M, P, primes, max_len):
    for L in range(2, max_len + 1, 2):
        k = L // 2
        for valleys in product(range(1, M+1), repeat=k):
            for peaks in product(range(1, M+1), repeat=k):
                if all(valleys[i] < peaks[i] and valleys[i] < peaks[(i-1) % k] for i in range(k)):
                    w = [0]*L
                    for i in range(k):
                        w[2*i] = valleys[i]; w[2*i+1] = peaks[i]
                    if sum(w) % P == 0 and fundamental_period(w) == L and admissible(w, primes):
                        return tuple(w), L, sum(w)
    return None

if __name__ == "__main__":
    print("== ternary M=3 exact ==", flush=True)
    for name, primes, P in [("{5}", [5], 5), ("{7}", [7], 7),
                             ("{3,5}", [3, 5], 15), ("{5,7}", [5, 7], 35)]:
        best, bestw = ternary_min_mean(P, primes, 12)
        if best is None:
            print(f"  Q'={name} M=3: ε*=0")
        else:
            print(f"  Q'={name} M=3: min-mean={best}  ε*={-best}  m={bestw}  L={len(bestw)}")
        sys.stdout.flush()

    print("\n== binary P=35 (Σ=35, L=18..35) exact ==", flush=True)
    best, bestw = binary_P35_min_mean(18, 35)
    if best is None:
        print("  Q'={5,7} M=2 Σ=35: no admissible negative word")
    else:
        print(f"  Q'={5,7} M=2 Σ=35: min-mean={best}  ε*={-best}  m={bestw}  L={len(bestw)}")
    sys.stdout.flush()

    print("\n== full-alternation witnesses at M=3 ==", flush=True)
    for name, primes, P in [("{5}", [5], 5), ("{7}", [7], 7),
                             ("{3,5}", [3, 5], 15), ("{5,7}", [5, 7], 35)]:
        r = find_full_alt(3, P, primes, 30)
        if r:
            w, L, D = r
            print(f"  Q'={name}: full-alt m={w} L={L} Σm={D}  (gaps {tuple(2*x for x in w)})  mean={mean_of_gapword(tuple(2*x for x in w))}")
        else:
            print(f"  Q'={name}: no full-alt up to L=30")
        sys.stdout.flush()

    print("\ndone.", flush=True)
