#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Periodic-word admissibility threshold + structure experiments (exact ints).
"""
from itertools import product
from math import gcd

def offsets_prefix(word, n):
    t=[0]; s=0
    for i in range(1, n):
        s += word[(i-1) % len(word)]; t.append(s)
    return t

def is_admissible_free(t, q):
    cnt=[0]*q
    for x in t: cnt[x%q]+=1
    return min(cnt) <= 1

def n0(word, q, nmax):
    """smallest n (>=2) with every residue count>=2; return None if none up to nmax."""
    for n in range(2, nmax+1):
        t = offsets_prefix(word, n)
        if not is_admissible_free(t, q):
            return n
    return None

def min_span_adm(word, q, nmax):
    """smallest n where inadmissible (span at that n = sum first n-1 gaps)."""
    n = n0(word, q, nmax)
    if n is None: return None
    return sum(offsets_prefix(word,n)[1:])

def test_periodic():
    print("Periodic words: n0 (first inadmissible length) vs q|Δ")
    print("word       Δ      q  q|Δ?   n0   (2q)")
    cases = [(2,4),(2,8),(2,6),(2,10),(4,6),(2,4,2,12),(2,4,2,8),(2,6,2,8),
             (2,4,6,8),(2,8,2,8)]
    for w in cases:
        D = sum(w)
        for q in [3,5,7]:
            n = n0(w,q,80)
            print(f"  {str(w):14s} Δ={D:3d}  q={q}  {D%q==0!s:5s}  n0={n}  (2q={2*q})")

def test_counterexample():
    print("\n[2,4,2,12] (period4, Δ=20):")
    for q in [3,5,7]:
        n = n0((2,4,2,12), q, 80)
        t = offsets_prefix((2,4,2,12), 12)
        cnt=[0]*q
        for x in t: cnt[x%q]+=1
        print(f"  q={q}: n0={n}, counts(first12)={cnt}")

if __name__=="__main__":
    test_periodic()
    test_counterexample()
