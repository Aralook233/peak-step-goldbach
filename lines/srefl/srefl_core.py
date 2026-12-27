#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
srefl_core — REFLECTED-admissibility span-rate law (exact rationals).

Correct reflected condition (matches u24's nu(p) = |{-h_j} U {N-h_j}|):
  both chains avoid 0  <=>  exists placement p0 with
      p0 + t_j != 0 (mod q)  and  N - p0 - t_j != 0 (mod q)  for all j
    <=>  p0 notin (-T) U (N - T)   <=>   |(-T) U (N - T)| < q
    <=>  |T U (T - N)| < q   (translation by N mod q).

Offsets t_j = 2 s_j (even gaps); s_j in Z/P.  Period Delta = 2P*m.
Local capacity of a reflected-admissible S (subset of Z/P):
    q | N  (N_q = 0):  T U (T-0) = T proper  -> |S mod q| <= q-1
    q !| N (N_q != 0):  T U (T-N_q) proper   -> |S mod q| <= q-2
Hence (Kleitman / projection bound, attained by the box missing the forbidden
translate-pairs):
    L_max(Q; N) = prod_{q|N}(q-1) * prod_{q!|N}(q-2)
    S_refl(Q; N) = 2P / L_max(Q; N).

Sweeping the mirror parameter c (fixed point N/2 mod q; c==0 <=> q|N) over all
residue classes mod P:
    min_c S_refl = 2P/phi(P)      (N == 0 mod P,  every q|N)
    max_c S_refl = 2P/prod(q-2)   (N coprime to P, no q|N)
"""
from fractions import Fraction
from math import log

EULER_GAMMA = 0.57721566490153286060651209008240243104215933593992
TWIN = 0.6601618158468695739278121100145557784326233602847334133194483353

def primes_upto(n):
    out = []
    for x in range(3, n + 1, 2):
        if all(x % p for p in range(3, int(x**0.5) + 1, 2)):
            out.append(x)
    return out

def primorial(Q):
    p = 1
    for q in Q:
        p *= q
    return p

def phi(Q):
    p = 1
    for q in Q:
        p *= (q - 1)
    return p

def S_free(Q):
    """one-sided min span-rate = 2P/phi(P)"""
    P = primorial(Q)
    return Fraction(2 * P, phi(Q)), P

def S_refl(Q, N):
    """reflected min span-rate for Goldbach number N (exact Fraction), and L_max."""
    P = primorial(Q)
    L = 1
    for q in Q:
        L *= (q - 1) if (N % q == 0) else (q - 2)
    return Fraction(2 * P, L), L

def S_refl_min(Q):
    P = primorial(Q)
    return Fraction(2 * P, phi(Q)), P, phi(Q)

def S_refl_max(Q):
    P = primorial(Q)
    L = 1
    for q in Q:
        L *= (q - 2)
    return Fraction(2 * P, L), P, L


# ---------------- brute force cross-check of L_max ----------------

def brute_L_max(Q, N, cap_bits=None):
    """Exhaustively maximize |S| over S subset of Z/P satisfying the correct
    reflected condition (|(-T) U (N-T)| < q for all q in Q, T = 2S mod q).
    Returns (L_max, witness mask)."""
    P = primorial(Q)
    Q = list(Q)
    # precompute per-element roots contribution is additive in S; we check masks directly
    best = -1
    best_mask = 0
    full = (1 << P)
    if cap_bits and P > cap_bits:
        return None
    # admissible check as bitmask over q: for each q, track root set size
    for mask in range(full):
        L = bin(mask).count("1")
        if L <= best:
            continue
        ok = True
        for q in Q:
            roots = set()
            # T = {2s mod q : s in S}
            s = 0
            m = mask
            while m:
                if m & 1:
                    roots.add((-2 * s) % q)   # root from element  p0 + 2s == 0  -> p0 == -2s
                    roots.add((N - 2 * s) % q)  # root from mirror  N - p0 - 2s == 0 -> p0 == N-2s
                s += 1
                m >>= 1
            if len(roots) >= q:
                ok = False
                break
        if ok:
            best = L
            best_mask = mask
    return best, best_mask


if __name__ == "__main__":
    print("srefl_core loaded")
