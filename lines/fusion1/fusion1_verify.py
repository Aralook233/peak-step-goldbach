# -*- coding: utf-8 -*-
"""Focused exact ε* verification (hpe-fusion1).  k=2,3 exhaustive + full-alt DFS."""
from fractions import Fraction
from itertools import product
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

def exhaustive_min_mean(alphabet, primes, P, Lmax):
    best = None; bestw = None
    for L in range(2, Lmax + 1):
        for word in product(alphabet, repeat=L):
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

def full_alt_words(M, L):
    """All full-alternation words of even length L, values in [1,M], valley at 0."""
    k = L // 2
    out = []
    for valleys in product(range(1, M+1), repeat=k):
        for peaks in product(range(1, M+1), repeat=k):
            ok = all(valleys[i] < peaks[i] and valleys[i] < peaks[(i-1) % k] for i in range(k))
            if ok:
                w = [0]*L
                for i in range(k):
                    w[2*i] = valleys[i]; w[2*i+1] = peaks[i]
                out.append(tuple(w))
    return out

def find_admissible_full_alt(M, P, primes, max_len):
    for L in range(2, max_len+1, 2):
        for w in full_alt_words(M, L):
            if sum(w) % P == 0 and fundamental_period(w) == L and admissible(w, primes):
                return w, L, sum(w)
    return None

if __name__ == "__main__":
    cases = [
        ("{5}",     [5],     5),
        ("{7}",     [7],     7),
        ("{3,5}",   [3, 5], 15),
        ("{5,7}",   [5, 7], 35),
    ]
    print("== k=2 exhaustive (M=2, gaps {2,4}) ==", flush=True)
    for name, primes, P in cases:
        best, bestw = exhaustive_min_mean((2, 4), primes, P, 24)
        if best is None:
            print(f"  Q'={name} M=2: no negative admissible cycle (ε*=0)")
        else:
            print(f"  Q'={name} M=2: min-mean={best}  ε*={-best}  witness(m)={tuple(x//2 for x in bestw)}  L={len(bestw)}")
        sys.stdout.flush()

    print("\n== k=3 exhaustive (M=3, gaps {2,4,6}) ==", flush=True)
    for name, primes, P in cases:
        best, bestw = exhaustive_min_mean((2, 4, 6), primes, P, 14)
        if best is None:
            print(f"  Q'={name} M=3: no negative admissible cycle (ε*=0)")
        else:
            print(f"  Q'={name} M=3: min-mean={best}  ε*={-best}  witness(m)={tuple(x//2 for x in bestw)}  L={len(bestw)}")
        sys.stdout.flush()

    print("\n== full-alternation search at M=3 (independent) ==", flush=True)
    for name, primes, P in cases:
        r = find_admissible_full_alt(3, P, primes, 40)
        if r:
            w, L, D = r
            gaps = tuple(2*x for x in w)
            print(f"  Q'={name} M=3: admissible full-alt FOUND  m={w}  L={L}  Σm={D}  gaps={gaps}  mean={mean_of_gapword(gaps)}")
        else:
            print(f"  Q'={name} M=3: no admissible full-alt up to L=40")
        sys.stdout.flush()

    print("\n== explicit witness re-verification ==", flush=True)
    for w in [(2,2,4,2,4,2,4,2,4,4), (4,6), (2,4,2,6,2,6,2,6), (2,4,2,4,2,4,2,4,2,4)]:
        m = mean_of_gapword(w)
        print(f"  {w}: mean={m}  adm{{3}}={admissible(w,[3])}  adm{{5}}={admissible(w,[5])}  adm{{3,5}}={admissible(w,[3,5])}  fund-L={fundamental_period(w)}  Σ={sum(w)}")
    print("\ndone.", flush=True)
