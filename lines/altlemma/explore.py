#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Varying-gap alternating-stretch cover lemma -- exploration.

Reproduce automaton's cover-fact convention, then search:
  (a) longest admissible alternating stretch mod q (exact BFS);
  (b) max number of 'unbalanced' pairs (p_i = g_{2i-1}+g_{2i} !≡ 0 mod q) in an
      admissible alternating stretch, to discover the sharp structure theorem.
All integer arithmetic (no floats in any claim).
"""
from itertools import product
from math import gcd

def offsets(word):
    s = 0; out = [0]
    for g in word:
        s += g; out.append(s)
    return out

def admissible_mod_q(t, q):
    """t = list of offsets; admissible iff some residue count <= 1."""
    cnt = [0]*q
    for x in t:
        cnt[x % q] += 1
    return min(cnt) <= 1

def cover_fact_len(word, q, nmax):
    """max n admissible for periodic word (automaton convention)."""
    t = [0]; s = 0
    for i in range(1, nmax):
        s += word[(i-1) % len(word)]; t.append(s)
    cnt = [0]*q
    for x in t: cnt[x % q] += 1
    best = 0
    cntc = [0]*q; s = 0; cntc[0] = 1
    if min(cntc) <= 1: best = 1
    for i in range(1, nmax):
        s += word[(i-1) % len(word)]; r = s % q
        cntc[r] += 1
        if min(cntc) <= 1: best = i+1
        else: break
    return best

def san_check():
    """Verify automaton claims: (2,4) mod 5, and max admissible length over
    negative-mean words len<=7 gaps<=12, primes {3,5,7,11,13}, nmax=60."""
    # (2,4) mod 5 at n=10..12
    for n in (10, 11, 12):
        t = [0]; s = 0
        for i in range(1, n):
            s += (2 if (i-1) % 2 == 0 else 4); t.append(s)
        print(f"  (2,4) mod5 n={n}: admissible={admissible_mod_q(t,5)}  "
              f"counts={[sum(1 for x in t if x%5==r) for r in range(5)]}")
    # negative-mean words
    from automaton import mean_of_gapword
    primes = [3,5,7,11,13]; nmax = 60
    gaps = list(range(2,14,2))
    res = []
    for L in range(2,7):
        for word in product(gaps, repeat=L):
            mw = mean_of_gapword(word)
            if mw <= __import__('fractions').Fraction(-1,12):
                nlim = min(cover_fact_len(word,q,nmax) for q in primes)
                res.append((word, nlim))
    mx = max(r[1] for r in res)
    nb = sum(1 for r in res if r[1]==nmax)
    print(f"  neg-mean words: {len(res)}, max admissible len={mx}, "
          f"survivors-to-{nmax}={nb}")
    # top few
    res.sort(key=lambda r:-r[1])
    for w, nl in res[:5]:
        print(f"    {w} -> {nl}")

if __name__ == "__main__":
    san_check()
