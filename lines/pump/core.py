#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
core — exact shared utilities for the pump step (L-goldbach-hpe18v-peaks).
Conventions match ../automaton/automaton.py and ../automaton/final.py.
"""
from fractions import Fraction

THIRD = Fraction(1, 3)

def sgn(x):
    return (x > 0) - (x < 0)

def primes_upto(n):
    out = []
    for x in range(3, n + 1, 2):
        if all(x % p for p in range(3, int(x**0.5) + 1, 2)):
            out.append(x)
    return out

def offsets(word):
    """prefix offsets t_0..t_m of a gap word (list of even ints)."""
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

def mean_of_linear_word(word):
    """mean(w) over the *linear* window w_i = sgn(g_i - g_{i-1})*sgn(g_{i+1}-g_i)+1/3,
    i = 1..L-2 (interior). Exact Fraction (0 if too short)."""
    L = len(word)
    if L < 3:
        return Fraction(0)
    tot = Fraction(0)
    for i in range(1, L - 1):
        a = word[i - 1]
        b = word[i]
        c = word[i + 1]
        P = sgn(b - a) * sgn(c - b)
        tot += Fraction(3 * P + 1, 3)
    return tot / (L - 2)

def sign_runs(word):
    """A_i = sgn(g_i - g_{i-1}) for i=1..L-1.  Return (n, R, R1, run_lengths).
    R = number of sign-runs, R1 = number of singleton runs, n = L-1 sign terms."""
    L = len(word)
    A = [sgn(word[i] - word[i - 1]) for i in range(1, L)]
    if not A:
        return 0, 0, 0, []
    runs = []
    cur = A[0]
    ln = 1
    for x in A[1:]:
        if x == cur:
            ln += 1
        else:
            runs.append(ln)
            cur = x
            ln = 1
    runs.append(ln)
    R = len(runs)
    R1 = sum(1 for r in runs if r == 1)
    return len(A), R, R1, runs

def cover_fact_admissible_len(word, q, nmax):
    """largest n<=nmax with min residue multiplicity <=1 (free starting residue)."""
    L = len(word)
    cnt = [0] * q
    s = 0
    cnt[0] = 1
    best = 1
    for i in range(1, nmax):
        s += word[(i - 1) % L]
        r = s % q
        cnt[r] += 1
        if min(cnt) <= 1:
            best = i + 1
        else:
            break
    return best

def max_admissible_len_all(word, primes, nmax):
    best = nmax
    for q in primes:
        Lq = cover_fact_admissible_len(word, q, nmax)
        if Lq < best:
            best = Lq
    return best

def is_admissible_linear(gaps, q):
    """cover-fact admissible mod q for the finite (linear) gap list: min residue count
    of offsets <= 1."""
    t = offsets(gaps)
    cnt = [0] * q
    for x in t:
        cnt[x % q] += 1
    return min(cnt) <= 1
