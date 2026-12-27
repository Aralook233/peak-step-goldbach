# -*- coding: utf-8 -*-
"""
Fusion ① lattice-potential-entropy trio (hpe-fusion1).  No submission.

Exact reduction (proved): lattice(Q) [gaps∈6Z, Gmax=6M] ⟺ free(Q\\{3}) [gaps∈2Z, Gmax=2M]
— identical sign structure and admissibility (mod-3 is automatically satisfied in the
lattice because every gap ≡ 0 mod 3).  ε* = −min admissible cycle mean; U-wall needs ε* ≤ 4/15.

All arithmetic exact (fractions.Fraction).
"""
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

# ------------------------------------------------- brute force (sum%P pruning)
def min_admissible_mean_brute(alphabet, primes, P, Lmax):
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

# -------------------------------------------- full-alternation DFS (min max M)
def find_min_max_full_alt(P, primes, max_M, max_len, max_sum_mult=2):
    for M in range(2, max_M + 1):
        r = _full_alt_fixed_M(M, P, primes, max_len, max_sum_mult)
        if r:
            return (M,) + r
    return None

def _full_alt_fixed_M(M, P, primes, max_len, max_sum_mult):
    cap = max_sum_mult * P
    for L in range(2, max_len + 1, 2):
        w = [0]*L
        found = []
        def rec(pos, s):
            if found:
                return
            if pos == L:
                if s % P == 0 and w[L-1] > w[0]:
                    t = tuple(w)
                    if fundamental_period(t) == L and admissible(t, primes):
                        found.append(t)
                return
            if s > cap:
                return
            prev = w[pos-1]
            if pos % 2 == 1:      # up
                lo, hi = prev + 1, M
            else:                 # down
                lo, hi = 1, prev - 1
            if lo > hi:
                return
            for v in range(lo, hi + 1):
                w[pos] = v
                rec(pos + 1, s + v)
        for v0 in range(1, M + 1):
            w[0] = v0
            rec(1, v0)
            if found:
                return found[0], L, sum(found[0])
    return None

# ------------------------------------------------------------ ε* curve builder
def eps_star_curve(Mmax, gap_base, primes, label):
    P = 1
    for q in primes:
        P *= q
    # full-alternation threshold (where ε* = 2/3) if primes present
    full_M = None
    if primes:
        r = find_min_max_full_alt(P, primes, Mmax, max_len=40)
        if r:
            full_M = r[0]
    curve = {}
    for M in range(1, Mmax + 1):
        alphabet = tuple(gap_base*m for m in range(1, M+1))
        k = M
        if not primes:
            # no constraint: full alternation (2,4) always admissible for M>=2
            best = Fraction(-2, 3) if M >= 2 else None
            bestw = (gap_base, 2*gap_base) if M >= 2 else None
        elif full_M is not None and M >= full_M:
            best = Fraction(-2, 3); bestw = None   # ε* = 2/3, witness via DFS
        else:
            # brute force with L bound by alphabet size
            Lmax = {1: 2, 2: 20, 3: 14, 4: 12, 5: 10}.get(k, 8)
            best, bestw = min_admissible_mean_brute(alphabet, primes, P, Lmax)
        eps = Fraction(0) if best is None else -best
        curve[M] = (eps, bestw)
    return curve

def print_curve(curve, gap_base, label):
    print(f"\n  {label}:")
    for M in sorted(curve):
        eps, w = curve[M]
        Gmax = gap_base * M
        if w is None:
            print(f"    M={M:2d} Gmax={Gmax:3d}: ε* = {eps}")
        else:
            sr = Fraction(sum(w), len(w))
            print(f"    M={M:2d} Gmax={Gmax:3d}: ε* = {eps}   witness={w}  span-rate={sr}")

def threshold(curve, gap_base, frac):
    for M in sorted(curve):
        if curve[M][0] > frac:
            return gap_base * M
    return None

if __name__ == "__main__":
    W = 90
    print("=" * W)
    print("FREE-class ε* (gaps = 2m, Gmax = 2M)  —  ε* = −min admissible cycle mean")
    print("=" * W, flush=True)
    free_defs = [("∅", []), ("{3}", [3]), ("{5}", [5]), ("{7}", [7]),
                 ("{3,5}", [3, 5]), ("{5,7}", [5, 7]), ("{3,5,7}", [3, 5, 7])]
    free_curves = {}
    for name, primes in free_defs:
        c = eps_star_curve(8, 2, primes, name)
        free_curves[name] = c
        print_curve(c, 2, f"Q' = {name}")
        sys.stdout.flush()

    print()
    print("=" * W)
    print("LATTICE ε* (gaps = 6m, Gmax = 6M)  ⟺  free(Q\\{3}) with Gmax ×3")
    print("=" * W, flush=True)
    lattice_defs = [("{3}", [3]), ("{3,5}", [3, 5]), ("{3,5,7}", [3, 5, 7])]
    lattice_curves = {}
    for name, primes in lattice_defs:
        Qp = [q for q in primes if q != 3]
        c = eps_star_curve(8, 6, Qp, name)
        lattice_curves[name] = c
        print_curve(c, 6, f"Q = {name}  (eff. primes {Qp or '∅'})")
        sys.stdout.flush()

    print()
    print("=" * W)
    print("THRESHOLD SUMMARY  (Gmax where ε* first > 0, and first > 4/15)")
    print("=" * W)
    for name, c in lattice_curves.items():
        print(f"  lattice Q={name}:  ε*>0 @ {threshold(c,6,Fraction(0))},  ε*>4/15 @ {threshold(c,6,Fraction(4,15))}")
    for name, c in free_curves.items():
        print(f"  free  Q'={name}:  ε*>0 @ {threshold(c,2,Fraction(0))},  ε*>4/15 @ {threshold(c,2,Fraction(4,15))}")

    print()
    print("=" * W)
    print("WITNESS CROSS-CHECKS")
    print("=" * W)
    for w in [(6, 12), (6, 18, 6, 12), (12, 18), (6, 24, 6, 24, 12, 18),
              (2, 4, 2, 2, 4, 2, 4), (4, 6)]:
        m = mean_of_gapword(w)
        Dp = sum(w[:fundamental_period(w)])
        print(f"  {w}: mean={m}  fund-Δ'={Dp}  adm3={admissible(w,[3])}  "
              f"adm5={admissible(w,[5])}  adm57={admissible(w,[5,7])}  rate={Fraction(sum(w),len(w))}")
    print("\ndone.", flush=True)
