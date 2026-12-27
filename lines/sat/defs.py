# -*- coding: utf-8 -*-
"""
defs.py — exact core definitions for the U-wall SAT/SMT attack.

Objects (matching weakU/cascade.py + multiround + mvbridge conventions):

  gap word   g = [g_0, ..., g_{L-1}],  positive even integers, L gaps.
  n          = L + 1  (number of chain elements)
  span       = sum(g)  (diameter x_{L} - x_0)
  peak       = strict interior local max:  1 <= j <= L-2,  g[j-1] < g[j] > g[j+1]
  m          = number of peaks
  U-wall     5m <= 2n      (upper wall;  "U-bad"  = 5m > 2n  <=> m > 2n/5)
  L-wall     n  <= 5m      (lower wall;  "L-bad"  = 5m < n   <=> m < n/5)
  offsets T  = prefix sums {0, g0, g0+g1, ..., sum(g)}  (n = L+1 values, both ends)
  reflected-admissible mod q  <=>  | T u (T - N) | < q   (a residue is missed mod q)

step operator (left-endpoint): kept elements = left endpoints of strict peaks;
image gaps = sums of gap-blocks between consecutive kept elements.
"""
from fractions import Fraction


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


def step(g):
    """left-endpoint step. returns (peak_indices, image_gaps)."""
    L = len(g)
    peaks = [j for j in range(1, L - 1) if g[j - 1] < g[j] > g[j + 1]]
    new_gaps = [sum(g[peaks[i]:peaks[i + 1]]) for i in range(len(peaks) - 1)]
    return peaks, new_gaps


def peaks_of(g):
    return step(g)[0]


def m_of(g):
    return len(peaks_of(g))


def n_of(g):
    return len(g) + 1


def span_of(g):
    return sum(g)


def offsets(g):
    """full n-element offset set (prefix sums incl. both endpoints)."""
    t = [0]
    s = 0
    for x in g:
        s += x
        t.append(s)
    return t


def is_pal(g):
    return list(g) == list(reversed(g))


def is_even(g):
    return all(x % 2 == 0 for x in g)


def refl_union_size(g, N, q):
    T = set(t % q for t in offsets(g))
    TN = set((t - N) % q for t in offsets(g))
    return len(T | TN)


def is_refl_admissible(g, N, Q):
    return all(refl_union_size(g, N, q) < q for q in Q)


def U_bad(g):
    n, m = n_of(g), m_of(g)
    return 5 * m > 2 * n


def L_bad(g):
    n, m = n_of(g), m_of(g)
    return 5 * m < n


def describe(g, N=None, Q=None):
    n, m = n_of(g), m_of(g)
    sp = span_of(g)
    d = {
        "g": g, "L": len(g), "n": n, "m": m,
        "span": sp, "m/n": Fraction(m, n),
        "pal": is_pal(g), "even": is_even(g),
        "U_bad": U_bad(g), "L_bad": L_bad(g),
        "5m": 5 * m, "2n": 2 * n,
    }
    if N is not None and Q is not None:
        d["admissible"] = is_refl_admissible(g, N, Q)
        d["refl_union"] = {q: refl_union_size(g, N, q) for q in Q}
    return d


if __name__ == "__main__":
    # (1) MISSION upper-wall violator
    v = [2, 10, 2, 10, 2, 4, 2, 10, 2, 10, 2]
    print("MISSION violator:", describe(v))
    print("  peaks:", peaks_of(v), " image:", step(v)[1])

    # (2) hpe-weaku varying-alternation family
    print("\nvarying alt [2,10,4,10]^j + [2]:")
    for j in (3, 5, 10):
        g = ([2, 10, 4, 10] * j) + [2]
        n, m = n_of(g), m_of(g)
        n1, m1 = n_of(step(g)[1]), m_of(step(g)[1])
        print(f"  j={j}: n={n} m={m} U_bad={U_bad(g)} -> image n'={n1} m'={m1} "
              f"m'/n'={Fraction(m1, n1)}")

    # (3) constant alternation (2,4)^k: admissibility mod 3,5,7 vs N
    print("\nconst alt (2,4)^k admissibility:")
    for k in (2, 5, 10, 20):
        g = [2, 4] * k
        n, m = n_of(g), m_of(g)
        print(f"  k={k}: n={n} m={m} U_bad={U_bad(g)} span={span_of(g)}",
              end=" ")
        for q in (3, 5, 7):
            print(f"|mod{q}|={refl_union_size(g, 30, q)}", end=" ")
        print()

    # (4) cascade truth: m' <= floor((m-2)/2) over small palindromes
    print("\ncascade bound check (palindromic even, alphabet 2..10, L<=9):")
    from itertools import product
    viol = 0
    for L in range(3, 10):
        half = (L + 1) // 2
        for head in product((2, 4, 6, 8, 10), repeat=half):
            g = list(head) + list(reversed(head[:L - half]))
            m = m_of(g)
            if m < 2:
                continue
            m1 = m_of(step(g)[1])
            if m1 > (m - 2) // 2:
                viol += 1
                print("  VIOLATION", g, m, m1)
    print(f"  violations of m'<=floor((m-2)/2): {viol}")
