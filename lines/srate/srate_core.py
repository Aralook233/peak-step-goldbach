#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
srate_core — exact machinery for S(Q) = min span-rate of infinite cover-fact
admissible gap words (mod all primes q in Q).

Key facts (proved in the report):
  * A periodic gap word w (period L, sum D=Delta) is admissible mod q for ALL
    lengths  <=>  q | D  AND  the offset set {t_0..t_{L-1}} mod q misses a residue.
  * Lower bound:  span-rate = D/L >= 2P/phi(P) = 2 * prod_{q in Q} q/(q-1),
    where P = primorial(Q), phi = Euler phi(P) = prod (q-1).  (Exact: the L
    offsets are distinct even integers avoiding one residue mod each q, and the
    number of even integers in [0, 2P*m) avoiding one residue mod each q is
    exactly m*phi(P); with D = 2P*m this forces L <= m*phi(P).)
  * Achievement:  the word whose offsets are ALL even integers >= 0 with
    t =/= r_q (mod q) for every q (for any chosen missed residues r_q != 0) is
    periodic with period phi(P) and period sum 2P, hence rate exactly 2P/phi(P).
    Therefore  S_free(Q) = 2P/phi(P)  exactly.
"""
from fractions import Fraction
from math import gcd, log

EULER_GAMMA = 0.57721566490153286060651209008240243104215933593992

def primes_upto(n):
    """odd primes 3..n"""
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

def phi_primorial(Q):
    """prod (q-1) over q in Q (equals Euler phi of primorial since squarefree odd)."""
    p = 1
    for q in Q:
        p *= (q - 1)
    return p

def S_free_exact(Q):
    """min span-rate without mean constraint = 2P/phi(P) (exact Fraction)."""
    P = primorial(Q)
    phi = phi_primorial(Q)
    return Fraction(2 * P, phi), P, phi

def mertens_lower(Q):
    """2*prod_{q<=Q} q/(q-1) as exact Fraction, plus the e^gamma log Q asymptote."""
    num = 2
    den = 1
    for q in Q:
        num *= q
        den *= (q - 1)
    return Fraction(num, den)

def sign(x):
    return (x > 0) - (x < 0)

def mean_of_gapword(word):
    L = len(word)
    if L < 3:
        return Fraction(0)
    tot = Fraction(0)
    for i in range(L):
        a = word[(i - 1) % L]
        b = word[i]
        c = word[(i + 1) % L]
        P = sign(b - a) * sign(c - b)
        tot += Fraction(3 * P + 1, 3)
    return tot / L

def is_infinite_admissible(word, q):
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

def admissible_all(word, primes):
    return all(is_infinite_admissible(word, q) for q in primes)

def extremal_word_miss_one(Q):
    """The word achieving 2P/phi(P): offsets = all even integers in [0,2P) that
    are != 1 mod q for every q in Q (missed residue r_q = 1 for all q).
    Returns the cyclic gap word (tuple), or None if too large to enumerate."""
    P = primorial(Q)
    phi = phi_primorial(Q)
    if phi > 50_000_000:
        return None
    allowed = []
    for t in range(0, 2 * P, 2):
        if all(t % q != 1 for q in Q):
            allowed.append(t)
    assert len(allowed) == phi, (len(allowed), phi)
    allowed.sort()
    # cyclic gaps
    gaps = []
    for i in range(len(allowed)):
        a = allowed[i]
        b = allowed[(i + 1) % len(allowed)]
        gaps.append((b - a) % (2 * P))
    # the last gap wraps: b = 2P (= 0 mod 2P); make it positive
    gaps[-1] = 2 * P - allowed[-1]
    return tuple(gaps)

if __name__ == "__main__":
    print("S_free(Q) = 2P/phi(P)  table (exact), Q = primes <= p")
    print("=" * 78)
    ps = [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,
          101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199]
    allQ = primes_upto(199)
    rows = []
    for p in ps:
        Q = [q for q in allQ if q <= p]
        S, P, phi = S_free_exact(Q)
        fl = float(S)
        lg = log(p)
        rows.append((p, len(Q), S, fl, fl / lg, lg))
        print(f"p={p:3d}  |Q|={len(Q):2d}  S_free={S}  = {fl:.6f}   "
              f"S/e^g*log ~ {fl/(1.78107241799*lg):.4f}   S/log~{fl/lg:.4f}")
