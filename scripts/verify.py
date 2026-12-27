# -*- coding: utf-8 -*-
"""
verify.py — exact ground-truth verification of the sharpest-word claims, and a
fixed-N scan to locate genuine reflected-admissibility UNSAT (beyond span limit).

(1) Exact min-span: enumerate palindromic even words by span (increasing), check
    U-bad + plain-admissible (N free).  Cross-check the z3 min-span results.
(2) Fixed-N scan: for a grid of even N, does a U-bad reflected-admissible word
    of length L exist with span <= N?  Look for genuine UNSAT.
"""
import sys
from fractions import Fraction
from defs import m_of, n_of, span_of, offsets, U_bad, is_refl_admissible, primes_upto


def palindromic_even_words(L, S):
    """Generate all palindromic even words of length L with sum exactly S.
    Values even >= 2.  Yields lists."""
    half = (L + 1) // 2
    odd = (L % 2 == 1)
    vals = []

    def rec(idx, remaining):
        if idx == half:
            if remaining != 0:
                return
            front = vals[:]
            if odd:
                tail = list(reversed(front[:-1]))
            else:
                tail = list(reversed(front))
            yield front + tail
            return
        # value at idx, even >= 2
        for v in range(2, remaining + 1, 2):
            if odd and idx == half - 1:
                # middle value counted once
                if v == remaining:
                    vals.append(v)
                    yield from rec(idx + 1, 0)
                    vals.pop()
                continue
            # paired value counted twice
            if 2 * v > remaining:
                break
            vals.append(v)
            yield from rec(idx + 1, remaining - 2 * v)
            vals.pop()

    yield from rec(0, S)


def min_span_exact(L, Q, Smax=200):
    """Exact min span of a plain-admissible U-bad palindromic even word, length L."""
    for S in range(2 * L, Smax + 1, 2):
        for w in palindromic_even_words(L, S):
            if not U_bad(w):
                continue
            if Q and not all(len(set(t % q for t in offsets(w))) < q for q in Q):
                continue
            return S, w
    return None, None


def fixedN_scan(L, Q, Nmax):
    """For each even N in [span_min..Nmax], check reflected-admissible U-bad exists."""
    res = []
    for N in range(4, Nmax + 1, 2):
        found = False
        # brute force over palindromic even words with span <= N
        for S in range(2 * L, N + 1, 2):
            for w in palindromic_even_words(L, S):
                if not U_bad(w):
                    continue
                if is_refl_admissible(w, N, Q):
                    found = True
                    break
            if found:
                break
        res.append((N, found))
        if not found:
            print(f"  N={N}: UNSAT (no U-bad reflected-admissible word, L={L})")
    return res


if __name__ == "__main__":
    print("=" * 70)
    print("(1) Exact min-span verification (plain-admissible, N free)")
    print("=" * 70)
    for (L, Q) in [(11, []), (11, [3]), (11, [3, 5]), (11, [3, 5, 7]),
                   (13, [3, 5]), (13, [3, 5, 7])]:
        S, w = min_span_exact(L, Q, Smax=200)
        print(f"  L={L} Q={Q}: min span={S} word={w}")
        if S is not None:
            print(f"      n={n_of(w)} m={m_of(w)} m/n={Fraction(m_of(w), n_of(w))} "
                  f"U_bad={U_bad(w)}")

    print()
    print("=" * 70)
    print("(2) Fixed-N scan for genuine reflected-admissibility UNSAT")
    print("=" * 70)
    # small L so brute force is exact; check N from span_min up
    for (L, Q, Nmax) in [(11, [3], 40), (11, [3, 5], 120)]:
        print(f"  L={L} Q={Q}:")
        fixedN_scan(L, Q, Nmax)
