#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
core — exact utilities for the constant-alternation stretch question.
Conventions match ../automaton/automaton.py and ../pump/core.py.
All arithmetic exact (Fraction / int); no floats in any claim.

Key definitions
---------------
gap word w = (g_1,...,g_L), all g_i positive EVEN.  offsets t_0=0, t_i = sum_{j<=i} g_j.
mean(w) [cyclic, periodic word] = (1/L) * sum_i [ A_i A_{i+1} + 1/3 ],  A_i = sgn(g_i - g_{i-1}).
mean(w) < 0  <=>  sign-run fraction R/n > 2/3  (alternation-dominated).

INFINITE cover-fact admissibility mod q (the strict notion used by the target):
  a periodic word (period L, period sum D) is admissible for ALL lengths n iff
      q | D   AND   the offset set {t_0..t_{L-1}} mod q MISSES a residue.
(Lemma A: admissible for all n <=> some residue hit <=1 time total; for a periodic
 word with q|D a residue hit once is hit infinitely often, so <=1  <=>  missed.)
"""
from fractions import Fraction

def sgn(x):
    return (x > 0) - (x < 0)

def primes_upto(n):
    out = []
    for x in range(3, n + 1, 2):
        if all(x % p for p in range(3, int(x**0.5) + 1, 2)):
            out.append(x)
    return out

def offsets(word):
    s = 0
    out = [0]
    for g in word:
        s += g
        out.append(s)
    return out

def mean_of_gapword(word):
    """mean(w) of a *periodic* (cyclic) gap word, exact Fraction."""
    L = len(word)
    if L < 3:
        return Fraction(0)
    tot = Fraction(0)
    for i in range(L):
        a = word[(i - 1) % L]
        b = word[i]
        c = word[(i + 1) % L]
        P = sgn(b - a) * sgn(c - b)
        tot += Fraction(3 * P + 1, 3)
    return tot / L

def is_infinite_admissible(word, q):
    """periodic word admissible for ALL lengths mod q  <=>  q|D and missed residue."""
    L = len(word)
    D = sum(word)
    if D % q != 0:
        return False
    seen = set()
    s = 0
    for i in range(L):
        seen.add(s % q)
        s += word[i]
    return len(seen) < q

def missed_residues(word, q):
    """set of residues mod q NOT hit by the offset set (empty if none)."""
    L = len(word)
    seen = set()
    s = 0
    for i in range(L):
        seen.add(s % q)
        s += word[i]
    return [r for r in range(q) if r not in seen]

def admissible_all(word, primes):
    return all(is_infinite_admissible(word, q) for q in primes)

def max_const_alt_run(word):
    """longest contiguous period-2 stretch (a,b,a,b,... with a != b) in the INFINITE
    periodic word (period L).  Returns an int >= 2, or float('inf') if the word is
    itself period-2 (an infinite constant-alternation)."""
    L = len(word)
    if L < 2:
        return 0
    if all(word[i] == word[(i + 2) % L] for i in range(L)) and word[0] != word[1]:
        return float('inf')
    w = word * 3
    n = 3 * L
    best = 0
    for i in range(n - 1):
        a = w[i]
        b = w[i + 1]
        if a == b:
            continue
        run = 2
        k = i + 2
        while k < n and w[k] == (a if (k - i) % 2 == 0 else b):
            run += 1
            k += 1
        best = max(best, run)
    # a non-period-2 word cannot carry a period-2 stretch longer than its period L.
    return min(best, L)

def has_const_alt_run_ge(word, L0):
    """does the infinite periodic word contain a constant (a,b)-alternation stretch
    of length >= L0 gaps?"""
    L = len(word)
    if L0 <= 2:
        return any(word[i] != word[(i + 1) % L] for i in range(L))
    if all(word[i] == word[(i + 2) % L] for i in range(L)) and word[0] != word[1]:
        return True  # infinite constant alternation
    if L0 > L:
        return False  # non-period-2 => no stretch longer than the period
    w = word * 3
    for i in range(3 * L - L0 + 1):
        a = w[i]
        b = w[i + 1]
        if a == b:
            continue
        ok = True
        for j in range(L0):
            expected = a if j % 2 == 0 else b
            if w[i + j] != expected:
                ok = False
                break
        if ok:
            return True
    return False

def has_const_alt_run_ge(word, L0):
    """does the word contain a constant (a,b)-alternation stretch of length >= L0?"""
    return max_const_alt_run(word) >= L0

def pair_sequence(word):
    """disjoint consecutive pairs (g_1,g_2),(g_3,g_4),..."""
    L = len(word)
    return [tuple(word[i:i+2]) for i in range(0, L - 1, 2)]
