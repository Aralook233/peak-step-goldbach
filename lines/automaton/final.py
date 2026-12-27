#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final analysis for the RELAXED class.  Exact rationals throughout.

Relaxed class R(Gmax, Q):
  - palindromic even-gap chain, elements s_1 < ... < s_n (odd), gaps even in {2..Gmax},
    span N = s_n - s_1, center N/2.
  - Constraint 2 (cover fact, faithful to G(N) §5.6): for each prime q <= Q,
    at most one chain element is ≡ 0 (mod q).
  - Constraint 3: span <= N, density  ρ = n·log^2(span)/span >= c > 0.

Objective w_i = A_i A_{i+1} + 1/3, E_N = Σ w_i.  Claim: E_N = o(n) (mean(w) -> 0).

Key facts established here:
  (A) unconditional automaton min-mean = -2/3 (alternation), max-mean -> 4/3 (monotone).
  (B) mean(w) < 0  ⟺  turn-fraction > 2/3  ⟺  #sign-runs R > 2n/3.
  (C) Alternation-return lemma: 2q consecutive gaps in strict constant alternation
      (a,b,a,b,...,a,b) with q ∤ (a+b) place every residue class mod q exactly twice
      among their offsets ⟹ >=2 elements ≡ 0 (mod q) ⟹ cover-fact violated.
  (D) CRT obstruction: a cover-fact-admissible constant-alternation block of length
      2q needs q | (a+b) for every q <= Q, i.e. (a+b) ≡ 0 mod primorial(Q); its
      span-rate (a+b)/2 >= primorial(Q)/2 -> ∞, density -> 0.
"""
from fractions import Fraction
from itertools import product
from math import gcd, log
from automaton import sgn, THIRD, build_gap_graph, karp_min_mean, karp_max_mean, \
    mean_of_gapword, PRIMES_97

def offsets(word):
    s = 0
    out = [0]
    for g in word:
        s += g
        out.append(s)
    return out

def cover_fact_admissible_len(word, q, nmax):
    """For the periodic gap word, return the largest n <= nmax such that the chain
    s_1..s_n (offsets t_0..t_{n-1} relative to s_1) admits a residue c = -s_1 (mod q)
    with #{i : t_i ≡ c (mod q)} <= 1.  Returns 0 if already n=1 fails.
    (n < 2q is always admissible by pigeonhole; this returns nmax when admissible.)"""
    L = len(word)
    t = [0]
    s = 0
    for i in range(1, nmax):
        s += word[(i - 1) % L]
        t.append(s)
    # counts of residues
    cnt = [0] * q
    for x in t:
        cnt[x % q] += 1
    # find max admissible n: n admissible iff some residue count <= 1
    # (counts computed for full nmax; but admissibility is monotone-ish only for
    #  periodic drift.  We do an exact incremental check.)
    best = 0
    cntc = [0] * q
    s = 0
    cntc[0] = 1
    if min(cntc) <= 1:
        best = 1
    for i in range(1, nmax):
        s += word[(i - 1) % L]
        r = s % q
        cntc[r] += 1
        if min(cntc) <= 1:
            best = i + 1
        else:
            break
    return best

def max_admissible_len_all(word, primes, nmax):
    best = nmax
    for q in primes:
        if q == 2:
            continue  # all elements odd -> never ≡ 0 mod 2 (vacuous)
        Lq = cover_fact_admissible_len(word, q, nmax)
        if Lq < best:
            best = Lq
    return best

def alternation_return_check():
    print("=" * 78)
    print("(C) Alternation-return lemma (mod q): 2q-gap constant alternation,")
    print("    q ∤ (a+b)  ⟹  every residue hit >=2x among offsets  ⟹  >=2 ≡ 0 (mod q).")
    print("=" * 78)
    for q in [3, 5, 7]:
        for a, b in [(2, 4), (2, 8), (4, 2), (2, 10), (4, 6), (6, 8)]:
            if (a + b) % q == 0:
                continue
            offs = offsets([a, b] * q)          # 2q gaps
            cnt = [0] * q
            for x in offs:
                cnt[x % q] += 1
            minc = min(cnt)
            zeros = cnt[0]
            print(f"  q={q} a={a:2d} b={b:2d}: offsets cover min-mult {minc}, "
                  f"#(≡0)={zeros}  -> {'VIOLATES' if zeros>=2 else 'ok'}")

def primorial(k):
    p = 1
    for q in PRIMES_97:
        if q > k:
            break
        p *= q
    return p

def min_span_alternation(n):
    """Exact min span of a cover-fact-admissible constant-alternation palindromic
    template with n elements (n even).  Alternation gaps (a,b,a,b,...) with d=a+b;
    cover-fact-admissible (mod q, length>=2q)  ⟺  q | d  (alternation-return lemma).
    So d ≡ 0 mod primorial(Q) is required for admissibility mod every q <= Q.
    Returns minimal span over even a,b>=2 with (a+b) % P == 0."""
    k = n // 2 - 1   # k+1 peaks
    P = primorial(k + 1)
    best = None
    bp = None
    for a in range(2, 2 * P + 2, 2):
        for b in range(2, 2 * P + 2, 2):
            d = a + b
            if d % P == 0:
                # span of the alternating palindrome of n elements (n-1 gaps):
                span = 0
                g = a
                for _ in range(n - 1):
                    span += g
                    g = b if g == a else a
                if best is None or span < best:
                    best = span
                    bp = (a, b)
    return best, bp

def crt_obstruction():
    print()
    print("=" * 78)
    print("(D) CRT obstruction: min span of cover-fact-admissible constant alternation")
    print("    (admissible ⟹ primorial(k+1) | d=a+b;  span-rate = d/2 -> ∞)")
    print("=" * 78)
    for n in [8, 10, 12, 14]:
        best, bp = min_span_alternation(n)
        k = n // 2 - 1
        P = primorial(k + 1)
        print(f"  n={n:2d} (k+1={k+1} peaks): primorial={P:6d}  min span={best}  (a,b)={bp}  "
              f"span-rate~{Fraction(best, n)}")

if __name__ == "__main__":
    print("=" * 78)
    print("(A) Unconditional automaton: exact min/max mean-cycle weight (Karp)")
    print("=" * 78)
    for Gmax in [6, 10, 16, 20, 30, 60]:
        nodes, idx, edges, N, gaps = build_gap_graph(Gmax)
        mn = karp_min_mean(N, edges)
        mx = karp_max_mean(N, edges)
        print(f"  Gmax={Gmax:3d} states={N:5d}  min-mean={mn}  max-mean={mx}")

    alternation_return_check()
    crt_obstruction()

    print()
    print("=" * 78)
    print("(E) negative-mean periodic words vs cover-fact admissibility length")
    print("=" * 78)
    primes = [3, 5, 7, 11, 13]
    nmax = 60
    res = []
    gaps = list(range(2, 14, 2))  # 2..12
    for L in range(2, 7):
        for word in product(gaps, repeat=L):
            mw = mean_of_gapword(word)
            if mw <= Fraction(-1, 12):
                nlim = max_admissible_len_all(word, primes, nmax)
                res.append((word, mw, nlim, Fraction(sum(word), L)))
    res.sort(key=lambda r: -(r[2] if r[2] is not None else -1))
    print(f"  {len(res)} negative-mean words (mean <= -1/12) over gaps<=14, len<=7")
    print(f"  max admissible length (cover fact, q<=13, nmax={nmax}):")
    for w, mw, nlim, sr in res[:10]:
        print(f"    word={w}  mean(w)={float(mw):+.4f}  span-rate={sr}  nlim={nlim}")
    unb = [r for r in res if r[2] == nmax]
    print(f"  words admissible up to nmax={nmax}: {len(unb)}  (should be 0)")
    if unb:
        for w, mw, nlim, sr in unb[:5]:
            print(f"    SURVIVOR: word={w} mean={float(mw):+.4f} span-rate={sr}")
