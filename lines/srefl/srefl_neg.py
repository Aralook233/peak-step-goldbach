#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
from fractions import Fraction
from itertools import combinations
sys.path.insert(0, r"F:\GoldBach\hpe_work\srefl")
sys.path.insert(0, r"F:\GoldBach\hpe_work\srate")
from srate_core import primorial, phi_primorial, mean_of_gapword
from srefl_core import S_refl, S_refl_min, S_refl_max

def reflected_admissible(word, Q, N):
    """both chains avoid 0 <=> |(-T) U (N-T)| < q for all q in Q."""
    L = len(word)
    D = sum(word)
    for q in Q:
        if D % q != 0:
            return False
        roots = set()
        t = 0
        for g in word:
            roots.add((-t) % q)
            roots.add((N - t) % q)
            t += g
        if len(roots) >= q:
            return False
    return True

def even_compositions(D, ell):
    rem = D - 2 * ell
    if rem < 0 or rem % 2:
        return
    k = rem // 2
    if k == 0:
        yield (2,) * ell; return
    for seps in combinations(range(k + ell - 1), ell - 1):
        e = []; prev = -1
        for s in seps:
            e.append(s - prev - 1); prev = s
        e.append(k + ell - 1 - prev - 1)
        yield tuple(2 + 2 * x for x in e)

def S_refl_brute(Q, N, max_mult, mean_constraint):
    P = primorial(Q)
    best = None; wit = None
    for m in range(1, max_mult + 1):
        D = 2 * P * m
        for ell in range(2, D // 2 + 1):
            rate = Fraction(D, ell)
            if best is not None and rate >= best:
                continue
            for w in even_compositions(D, ell):
                if not reflected_admissible(w, Q, N):
                    continue
                if mean_constraint and mean_of_gapword(w) >= 0:
                    continue
                if best is None or rate < best:
                    best = rate; wit = w
    return best, wit

def box_word(Q, N, r_default=0):
    """extremal reflected word: offsets = 2s, s in [0,P) avoiding forbidden residues.
    forbidden: q|N -> {r}; q!|N -> {r, r+N/2 mod q}.  Returns cyclic gap word or None."""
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
    # expected L_max
    Lc = 1
    for q in Q:
        Lc *= (q - 1) if N % q == 0 else (q - 2)
    assert L == Lc, (Q, N, L, Lc)
    allowed.sort()
    gaps = []
    for i in range(L):
        a = allowed[i]; b = allowed[(i + 1) % L]
        gaps.append((b - a) % (2 * P))
    gaps[-1] = 2 * P - allowed[-1]
    return tuple(gaps), allowed

print("=" * 88)
print("S_refl_neg: extremal reflected (box) word mean, and brute-force S_refl / S_refl_neg")
print("=" * 88)

for Q, Ns in [({3}, [0,1,2]), ({5}, [0,1,2]), ({3,5}, [0,1,5,6]), ({3,7}, [0,1])]:
    for N in Ns:
        Sref, L = S_refl(Q, N)
        w, allowed = box_word(Q, N)
        mw = mean_of_gapword(w)
        tag = "mean<0" if mw < 0 else ("mean=0" if mw == 0 else "mean>0")
        print(f"Q={sorted(Q)} N mod P={N % primorial(Q):2d}  S_refl={str(Sref):>8}  "
              f"box word mean={float(mw):+.4f} ({tag})  L={L}")
    print()

print("Brute-force S_refl (no mean) and S_refl_neg (mean<0):")
print("  Q           N | S_refl(theory)  brute(no-mean)  S_refl_neg(mean<0)")
print("-" * 72)
for Q, mm, Ns in [({3}, 6, [0,1,2]), ({5}, 4, [0,1,2,3,4]), ({3,5}, 2, [0,1,6])]:
    for N in Ns:
        theory, L = S_refl(Q, N)
        b, w = S_refl_brute(Q, N, mm, False)
        bn, wn = S_refl_brute(Q, N, mm, True)
        print(f"  {str(sorted(Q)):>9} {N:>2} | {str(theory):>13}  {str(b):>13}  {str(bn):>16}  "
              f"{('witness '+str(wn)) if wn else 'NONE (mean<0 impossible)'}")
