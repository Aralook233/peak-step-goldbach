# -*- coding: utf-8 -*-
"""Confirm: primorial(Q)-scaled varying alternation is FULLY reflected-admissible
mod every q <= Q, while remaining U-bad with non-L-bad image."""
from fractions import Fraction


def step(g):
    L = len(g)
    peaks = [j for j in range(1, L - 1) if g[j - 1] < g[j] > g[j + 1]]
    new_gaps = [sum(g[peaks[i]:peaks[i + 1]]) for i in range(len(peaks) - 1)]
    return peaks, new_gaps


def offsets(g):
    L = len(g); t = [0] * L; s = 0
    for i in range(L):
        t[i] = s; s += g[i]
    return t


def refl_union_size(g, N, q):
    T = set(t % q for t in offsets(g))
    TN = set((t - N) % q for t in offsets(g))
    return len(T | TN)


def primes_upto(n):
    ps = []
    for x in range(2, n + 1):
        if all(x % p for p in ps):
            ps.append(x)
    return ps


def primorial(k):
    p = 1
    for q in primes_upto(k):
        p *= q
    return p


if __name__ == '__main__':
    base = [2, 10, 4, 10, 2, 10, 4, 10, 2, 10, 4, 10, 2, 10, 4, 10, 2, 10, 4, 10, 2]
    n = len(base) + 1
    Q = n + 2
    P = primorial(Q)
    g = [x * P for x in base]
    pk, img = step(g)
    m = len(pk); n1 = len(pk); m1 = len(step(img)[0])
    print(f"n={n}, Q={Q}, P=primorial({Q}) has {len(str(P))} digits")
    print(f"m={m}, U-bad={5*m > 2*n}  (5m={5*m} vs 2n={2*n})")
    print(f"image n'={n1}, m'={m1}, m'/n'={Fraction(m1,n1)}, image L-bad={5*m1 < n1}")
    # full reflected admissibility mod every q <= Q
    bad = []
    N = 2 * P + 6   # any even N; reflected union size is N-invariant-ish, use a fixed N
    for q in primes_upto(Q):
        u = refl_union_size(g, N, q)
        if u >= q:
            bad.append((q, u))
    print(f"reflected-admissible mod every q<={Q} (N=2P+6): {'YES' if not bad else bad}")
    # also confirm a smaller N works (N just above span)
    span = sum(g)
    for N in (span + 2, 2 * span, 10**6):
        if N % 2 == 0:
            ok = all(refl_union_size(g, N, q) < q for q in primes_upto(Q))
            print(f"  N={N}: all q<={Q} admissible? {ok}")
