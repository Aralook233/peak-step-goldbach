#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reflected-admissibility obstructions for W_GB/GCH.
nu(p) = |{ d_0=0, d_1..d_{k-1} } U { N-d_0, ..., N-d_{k-1} }| mod p.
Offset tuple = (d_1, ..., d_{k-1}) in (Z/p)^{k-1}.
Obstruction  <=>  nu(p) = p  (full cover)  <=>  reflected-inadmissible locally.
"""
from itertools import product

def primes_upto(n):
    ps = []
    for x in range(2, n+1):
        if all(x % q for q in ps if q*q <= x):
            ps.append(x)
    return ps

def nu(p, N, offsets):
    """offsets = (d_1..d_{k-1}); d_0 = 0 implicit."""
    ds = [0] + list(offsets)
    S = set()
    for d in ds:
        S.add(d % p)
        S.add((N - d) % p)
    return len(S)

def obstructed(p, N, k):
    """return list of offset tuples (mod p) with nu(p)=p."""
    res = []
    for off in product(range(p), repeat=k-1):
        if nu(p, N, off) == p:
            res.append(off)
    return res

def full_table(k, pmax=97):
    ps = primes_upto(pmax)
    print(f"=== k = {k}  (offsets d_1..d_{k-1}, d_0=0) ===\n")
    for p in ps:
        if p > 2*k:
            # nu(p) <= 2k < p, never obstructs
            print(f"p={p}: nu(p)<=2k={2*k}<{p}  -> NO obstruction possible (always admissible).")
            continue
        for N in range(p):
            obs = obstructed(p, N, k)
            # compact display: each tuple as a string
            if obs:
                toks = [",".join(str(x) for x in t) for t in obs]
                print(f"  p={p} N={N} mod {p}: {len(obs)} obstructed class(es): {toks}")
            else:
                print(f"  p={p} N={N} mod {p}: none (all admissible)")
        print()
    print()

for k in (2, 3, 4):
    full_table(k, 97)
