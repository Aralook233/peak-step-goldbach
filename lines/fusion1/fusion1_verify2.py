# -*- coding: utf-8 -*-
"""Final focused exact ε* verification (hpe-fusion1). Bitmask/binary + base-3."""
from fractions import Fraction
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

# ---- binary (values {1,2}) exhaustive via bitmask: value[i] = 1 + bit(i)
def binary_min_mean(P, primes, Lmax):
    best = None; bestw = None
    for L in range(2, Lmax + 1):
        full = 1 << L
        for mask in range(full):
            b = mask.bit_count()          # number of 2s
            if (L + b) % P != 0:          # sum = L + b
                continue
            # build word (values 1/2)
            w = [(1 + ((mask >> i) & 1)) for i in range(L)]
            if fundamental_period(w) != L:
                continue
            if not admissible(w, primes):
                continue
            m = mean_of_gapword(w)
            if m < 0 and (best is None or m < best):
                best = m; bestw = tuple(w)
    return best, bestw

# ---- ternary (values {1,2,3}) exhaustive via base-3 integer
def ternary_min_mean(P, primes, Lmax):
    best = None; bestw = None
    pow3 = [3**i for i in range(Lmax + 1)]
    for L in range(2, Lmax + 1):
        full = pow3[L]
        for num in range(full):
            s = 0
            w = [0]*L
            x = num
            ok_sum = True
            for i in range(L):
                d = x % 3
                x //= 3
                w[i] = d + 1           # value 1,2,3
                s += w[i]
            if s % P != 0:
                continue
            if fundamental_period(w) != L:
                continue
            if not admissible(w, primes):
                continue
            m = mean_of_gapword(w)
            if m < 0 and (best is None or m < best):
                best = m; bestw = tuple(w)
    return best, bestw

if __name__ == "__main__":
    print("== binary (M=2) exact ==", flush=True)
    for name, primes, P, Lmax in [("{5}", [5], 5, 24), ("{7}", [7], 7, 24),
                                   ("{3,5}", [3, 5], 15, 24), ("{5,7}", [5, 7], 35, 24)]:
        best, bestw = binary_min_mean(P, primes, Lmax)
        if best is None:
            print(f"  Q'={name} M=2: ε*=0")
        else:
            print(f"  Q'={name} M=2: min-mean={best}  ε*={-best}  m={bestw}  L={len(bestw)}")
        sys.stdout.flush()

    print("\n== ternary (M=3) exact ==", flush=True)
    for name, primes, P, Lmax in [("{5}", [5], 5, 13), ("{7}", [7], 7, 13),
                                   ("{3,5}", [3, 5], 15, 13), ("{5,7}", [5, 7], 35, 13)]:
        best, bestw = ternary_min_mean(P, primes, Lmax)
        if best is None:
            print(f"  Q'={name} M=3: ε*=0")
        else:
            print(f"  Q'={name} M=3: min-mean={best}  ε*={-best}  m={bestw}  L={len(bestw)}")
        sys.stdout.flush()

    print("\ndone.", flush=True)
