# -*- coding: utf-8 -*-
"""
cascade.py — attack the U-wall via cascade reduction for L-goldbach-hpe18v-peaks.

Step operator (left-endpoint convention, matches HpeGlue.step_eq_image and
PeakReductions / attack.py): a *strict interior peak* of the gap word g is a
0-based index j with 1 <= j <= len(g)-2 and g[j-1] < g[j] > g[j+1].
The kept elements are the LEFT endpoints of peak gaps; image gaps are the sums
of gap-blocks between consecutive kept elements.

Walls (statement level):
  U-wall  5m <= 2n   (m = #peaks, n = #elements = len(g)+1)
  L-wall  n  <= 5m
So "U-bad" = 5m > 2n (i.e. m > 2n/5), "L-bad" = 5m < n (i.e. m < n/5).
"""
from fractions import Fraction


def step(g):
    """left-endpoint step. returns (peak_indices, image_gaps)."""
    L = len(g)
    peaks = [j for j in range(1, L - 1) if g[j - 1] < g[j] > g[j + 1]]
    new_gaps = [sum(g[peaks[i]:peaks[i + 1]]) for i in range(len(peaks) - 1)]
    return peaks, new_gaps


def stats(g):
    n = len(g) + 1
    peaks, img = step(g)
    m = len(peaks)
    return n, m, img


def U_bad(g):
    n, m, _ = stats(g)
    return 5 * m > 2 * n


def L_bad(g):
    n, m, _ = stats(g)
    return 5 * m < n


def is_palindrome(g):
    return list(g) == list(reversed(g))


def is_even(g):
    return all(x % 2 == 0 for x in g)


def offsets(g):
    L = len(g); t = [0] * L; s = 0
    for i in range(L):
        t[i] = s; s += g[i]
    return t


def refl_union_size(g, N, q):
    T = set(t % q for t in offsets(g))
    TN = set((t - N) % q for t in offsets(g))
    return len(T | TN)


def is_refl_admissible(g, N, Q):
    return all(refl_union_size(g, N, q) < q for q in Q)


if __name__ == '__main__':
    # counterexample candidate: varying alternation
    g = [2, 10, 4, 10, 2, 10, 4, 10, 2, 10, 4, 10, 2, 10, 4, 10, 2, 10, 4, 10, 2]
    n, m, img = stats(g)
    print("counterexample g =", g)
    print(f"  len(g)={len(g)}, n={n}, m={m}, palindrome={is_palindrome(g)}, even={is_even(g)}")
    print(f"  U-bad (5m>2n): {U_bad(g)}  (5m={5*m} vs 2n={2*n})")
    print(f"  image gaps = {img}")
    n1, m1, img2 = stats(img)
    print(f"  image: n'={n1}, m'={m1}")
    print(f"  L-bad (5m'<n'): {L_bad(img)}  (5m'={5*m1} vs n'={n1})")
    print(f"  m'/n' = {Fraction(m1, n1)}   (need <= 1/5 for the cascade claim)")
    print()

    # constant alternation (lead's extreme case)
    for k in (3, 5, 10):
        w = [2, 4] * k
        nw, mw, iw = stats(w)
        print(f"const-alt (2,4)^{k}: n={nw}, m={mw}, U-bad={U_bad(w)}, image={iw}, "
              f"m'={len(step(w)[0])}")
    print()

    # the varying-alternation family, scaling k
    print("varying-alternation family [2,10,4,10]^j + [2], U-bad and image peak fraction:")
    for j in (1, 2, 3, 4, 5, 10, 25):
        g = ([2, 10, 4, 10] * j) + [2]
        n, m, img = stats(g)
        n1, m1, _ = stats(img)
        print(f"  j={j}: n={n}, m={m}, m/n={Fraction(m,n)}, "
              f"U-bad={U_bad(g)}, image n'={n1} m'={m1}, m'/n'={Fraction(m1,n1) if n1 else 0}")
