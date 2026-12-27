#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
mean_trend — compute the mean of the extremal (miss-1) word for Q = {3,5,...,p}
efficiently via CRT enumeration of allowed residues, to confirm mean < 0 persists
as Q grows (S_neg = S_free for all full primorial sets).
"""
import sys
from fractions import Fraction
from itertools import product
sys.path.insert(0, r"F:\GoldBach\hpe_work\srate")
from srate_core import primes_upto, primorial, phi_primorial, S_free_exact

def allowed_sorted(Q, residues):
    """sorted allowed even residues in [0,2P): t even, t != r_q mod q."""
    P = primorial(Q)
    # CRT: t = sum over q of (r'_q) with t == a_q mod q, t == 0 mod 2.
    # We'll generate t = 2*s for s in [0,P), s != (r_q * inv2) mod q.
    # Simpler: iterate over product of residue choices (a_q in range(q) \ {r_q}),
    # reconstruct t mod P via CRT, then t even means t == 0 mod 2 handled by *2.
    # To keep memory low, generate and sort.
    res = []
    rng = [ [a for a in range(q) if a != residues[q]] for q in Q ]
    # CRT coefficients: t = sum a_q * M_q * inv(M_q, q)  (mod P), with M_q = P/q.
    P = primorial(Q)
    M = [P // q for q in Q]
    inv = []
    for q, m in zip(Q, M):
        inv.append(pow(m % q, -1, q))
    for combo in product(*rng):
        t = sum(a * m * iv for a, m, iv in zip(combo, M, inv)) % P
        # now t is the odd-prime residue; make it even by t = 2*s (s in [0,P))
        # actually the offsets are even; the "reduced" offset u = t/2 must be
        # coprime-free... we need t (the actual offset) even and t != r_q mod q.
        # We generated t mod P with t != r_q mod q. The actual offset is 2*u where
        # u runs 0..P-1, and 2u != r_q mod q  <=>  u != r_q/2 mod q.
        # So residue of u mod q avoids r_q/2.  Let's just rebuild directly.
        res.append(t)
    return res

def mean_miss1(Q):
    """mean of the miss-1 extremal word, computed via sorted allowed offsets mod 2P.
    offset t even, t != 1 mod q.  Equivalent: u = t/2 in [0,P), and 2u != 1 mod q
    i.e. u != inv2(1) mod q."""
    P = primorial(Q)
    phi = phi_primorial(Q)
    if phi > 200_000_000:
        return None
    # residues of u mod q that are forbidden: u == inv2 * 1 mod q, where 2*inv2 == 1.
    forb = []
    for q in Q:
        inv2 = pow(2, -1, q)
        forb.append((inv2 * 1) % q)
    M = [P // q for q in Q]
    inv = [pow(m % q, -1, q) for q, m in zip(Q, M)]
    rng = [[a for a in range(q) if a != f] for q, f in zip(Q, forb)]
    us = []
    for combo in product(*rng):
        u = sum(a * m * iv for a, m, iv in zip(combo, M, inv)) % P
        us.append(u)
    assert len(us) == phi, (len(us), phi)
    us.sort()
    # offsets t = 2*u; gaps between consecutive offsets (cyclic) = 2*(u_{i+1}-u_i),
    # with wrap u_last -> P -> 0.
    L = phi
    # sign runs over the cyclic gap sequence
    # A_i = sgn(g_i - g_{i-1}); count S = # i with A_i == A_{i+1}
    # compute gaps
    gaps = [2 * (us[(i + 1) % L] - us[i]) for i in range(L)]
    gaps[-1] = 2 * (P - us[-1])
    # sign sequence
    A = [ (gaps[i] > gaps[(i-1) % L]) - (gaps[i] < gaps[(i-1) % L]) for i in range(L) ]
    S = sum(1 for i in range(L) if A[i] == A[(i+1) % L])
    mean = Fraction(2*S, L) - Fraction(2, 3)
    return mean, S, L

if __name__ == "__main__":
    allQ = primes_upto(97)
    for pmax in [3,5,7,11,13,17,19,23,29]:
        Q = [q for q in allQ if q <= pmax]
        Sf = S_free_exact(Q)[0]
        r = mean_miss1(Q)
        if r is None:
            print(f"Q<={pmax}: phi too large", flush=True)
            continue
        mean, S, L = r
        print(f"Q<={pmax}: S_free={Sf}  mean={mean} = {float(mean):.6f}  "
              f"S/L={Fraction(S,L)} = {float(S)/L:.6f}", flush=True)
