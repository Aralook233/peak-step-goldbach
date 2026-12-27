#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
from fractions import Fraction
sys.path.insert(0, r"F:\GoldBach\hpe_work\srefl")
sys.path.insert(0, r"F:\GoldBach\hpe_work\srate")
from srate_core import primorial, phi_primorial, mean_of_gapword
from srefl_core import S_refl

def box_word(Q, N, r_default=0):
    P = primorial(Q)
    allowed = []
    for s in range(P):
        good = True
        for q in Q:
            if N % q == 0:
                if s % q == r_default:
                    good = False; break
            else:
                Nhalf = (N * pow(2, -1, q)) % q
                if s % q == r_default or s % q == (r_default + Nhalf) % q:
                    good = False; break
        if good:
            allowed.append(2 * s)
    L = len(allowed)
    Lc = 1
    for q in Q:
        Lc *= (q - 1) if N % q == 0 else (q - 2)
    assert L == Lc, (Q, N, L, Lc)
    allowed.sort()
    gaps = []
    for i in range(L):
        a = allowed[i]; b = allowed[(i + 1) % L]
        gaps.append((b - a) % (2 * P))
    if L:
        gaps[-1] = 2 * P - allowed[-1]
    return tuple(gaps), allowed

def mod3_structure(Q, N):
    """what happens at q=3: how many residues of S (s-space) survive."""
    q = 3
    if N % q == 0:
        return "3|N: S misses 1 residue mod 3 -> offsets alternate mod 6 (gaps alternate 2,4 mod 6)"
    else:
        Nhalf = (N * pow(2, -1, q)) % q
        return f"3!|N: S misses 2 residues mod 3 ({{r, r+{Nhalf}}}) -> offsets constant mod 3 -> gaps = 0 mod 6"

print("=" * 86)
print("S_refl_neg: mean of the extremal reflected (box) word, for small Q and N-classes")
print("=" * 86)
print("(mean < 0  <=>  fraction of peak/valley positions < 1/3;  mean=+1/3 = flat)")
print()
for Q in [{3}, {5}, {7}, {3,5}, {3,7}, {3,5,7}, {3,5,7,11}]:
    P = primorial(Q)
    if P > 400000:
        print(f"Q={sorted(Q)}: P={P} too large to enumerate offsets; skipped box-word mean")
        continue
    Ns = [0] + [n for n in range(1, P) if n % 2 == 0 and all(n % q != 0 for q in Q)][:1]
    Ns = [0] + [n for n in range(P) if n % 2 == 0 and all(n % q != 0 for q in Q)][:1]
    # N=0 -> all q|N ; N=2 -> N coprime to all odd q (even)
    for N in Ns:
        Sref, L = S_refl(Q, N)
        w, allowed = box_word(Q, N)
        mw = mean_of_gapword(w) if L else Fraction(0)
        tag = "mean<0" if mw < 0 else ("mean=0" if mw == 0 else "mean>0")
        d = "ALL q|N" if N % P == 0 else "N coprime to Q"
        print(f"Q={str(sorted(Q)):>14}  N mod P={N:>3} ({d:>14})  S_refl={str(Sref):>9}  "
              f"box mean={float(mw):+.5f}  {tag}")
        if 3 in Q:
            print(f"        {mod3_structure(Q, N)}")
    print()

print("=" * 86)
print("Structural theorem (mod-3, the mean<0 mechanism)")
print("=" * 86)
print("  3 | N : reflected constraint = miss 1 residue mod 3 -> offsets alternate mod 6")
print("          -> gaps alternate (2,4 mod 6) -> mean < 0  [same as srate one-sided]")
print("  3 !| N: reflected constraint = miss 2 residues mod 3 -> offsets constant mod 3")
print("          -> all gaps = 0 mod 6 -> box word is FLAT (mean = +1/3 > 0)")
print("  => for N coprime to 3 (incl. N=2^k), mean<0 requires a DIFFERENT word (higher rate).")
