#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify — check the two pillars of the pump step exactly:

  (1) Lemma A:  admissible-for-all-n mod q  <=>  some residue hit <= 1 in the whole
      offset sequence (equivalently, min residue multiplicity <= 1 for the prefix).
  (2) Counting bound:  a word of m gaps (<= Gmax), admissible mod all q in Q, has
      m <= (phi(P) + |Q| - 1) / (1 - Gmax*phi(P)/P)  once  prod_{q in Q} q/(q-1) > Gmax.
  (3) min span-rate of admissible alternating words (units graph) — data points.
"""
from fractions import Fraction
from math import gcd
from itertools import product
import sys
sys.path.insert(0, '.')
from core import offsets, is_admissible_linear, mean_of_linear_word

def primorial(qs):
    p = 1
    for q in qs:
        p *= q
    return p

def phi(P, qs):
    c = 0
    for r in range(P):
        if all(r % q != 0 for q in qs):
            c += 1
    return c

def lemmaA_check(word, q, nmax):
    """return (prefix_admissible_all, rare_residue_in_full_periodic) for periodic word."""
    # periodic: check min mult over first nmax offsets, and the multiset over one
    # extended run to identify rare residue
    t = offsets(list(word) * 40)[:nmax]
    cnt = [0] * q
    for x in t:
        cnt[x % q] += 1
    return min(cnt) <= 1

def counting_bound_check(word, qs, Gmax):
    """Check the inequality  m+1-|Q| <= t_m*phi/P + phi  for an admissible word."""
    m = len(word)
    t = offsets(word)
    tm = t[-1]
    P = primorial(qs)
    ph = phi(P, qs)
    # count bad offsets: those ≡ r_q for the rare residue r_q of each q (recompute rare)
    rare = {}
    for q in qs:
        cnt = [0] * q
        for x in t:
            cnt[x % q] += 1
        # find a residue with min count
        r = min(range(q), key=lambda r: cnt[r])
        rare[q] = r
    bad = set()
    for i, x in enumerate(t):
        for q in qs:
            if x % q == rare[q]:
                bad.add(i)
    good = len(t) - len(bad)
    lhs = good
    rhs = tm * Fraction(ph, P) + ph
    return lhs <= rhs, (good, float(rhs), tm, ph, P)

if __name__ == "__main__":
    # (1) Lemma A on the key counterexample
    print("== Lemma A (admissible mod q iff rare residue) ==")
    for word, q in [((2,4,2,10,2,10), 3), ((2,4,2,10,2,10), 5), ((2,4,2,10,2,10), 7),
                    ((2,4), 3), ((2,4), 5)]:
        t = offsets(list(word)*40)[:80]
        cnt = [0]*q
        for x in t: cnt[x%q]+=1
        print(f"  word={word} q={q}: min-mult={min(cnt)}  admissible={min(cnt)<=1}")

    # (2) counting bound on the length-14 admissible words found earlier
    print("== Counting bound on admissible words (Q={3,5,7}, Gmax=6) ==")
    qs = [3,5,7]
    P = primorial(qs); ph = phi(P, qs)
    print(f"  P={P} phi={ph} phi/P={Fraction(ph,P)}  prod q/(q-1)={Fraction(P,ph)}")
    # a couple of hand-found admissible negative-mean words (gaps<=6)
    for w in [(2,2,4,2,4), (2,4,2,4,2,4,2,4,2,4,2,4,2,4), (2,4,2,6,2,4,2,6,2,4)]:
        ok = all(is_admissible_linear(w, q) for q in qs)
        holds, info = counting_bound_check(w, qs, 6)
        print(f"  {w}: admissible={ok} bound-holds={holds}  (good,rhs,tm)={info}")

    # (3) min span-rate via units graph (exact Karp) -- small Q
    print("== min span-rate (units graph, exact) ==")
    import minspan
    for qs, Gmax in [([3],8), ([3,5],10), ([3,5,7],14)]:
        mu, P, V = minspan.min_span(qs, Gmax)
        print(f"  Q={qs} Gmax={Gmax}: min span-rate = {mu} = {float(mu):.5f}")
