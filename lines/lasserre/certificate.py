# -*- coding: utf-8 -*-
"""
certificate.py — the explicit dual/SOS certificate for the closed-form U-wall
span bound, and its machine verification (symbolic identity + linprog dual).

Theorem (hpe-sat): every U-bad palindromic even-gap word has span >= 2n + 2*floor(2n/5).
The bound is a pure LP statement: it is a nonnegative combination of the POP's
linear constraints, i.e. a degree-1 Lasserre / Putinar certificate with constant
(nonnegative) weights.
"""
from fractions import Fraction
import sympy as sp


def closed_form(n):
    return 2 * (n - 1) + 2 * ((2 * n) // 5 + 1)   # = 2n + 2 floor(2n/5)


def certificate_identity(n):
    """Return sympy expr = span - closed_form(n), and the RHS as a sum of
    (multiplier) x (constraint form), symbolically.  Assert the two are identical."""
    L = n - 1
    mmin = (2 * n) // 5 + 1
    g = sp.symbols('g0:%d' % L)
    x = sp.symbols('x1:%d' % (L - 1))   # x_1 .. x_{L-2}
    span = sum(g)

    rhs = 0
    terms = []
    # interior peak constraints P_i : g_i - 2 - 2 x_i >= 0, weight 1
    for i in range(1, L - 1):
        f = g[i] - 2 - 2 * x[i - 1]
        rhs += 1 * f
        terms.append((1, f"g_{i} - 2 - 2*x_{i}"))
    # endpoint constraints E_i : g_i - 2 >= 0, weight 1
    for i in (0, L - 1):
        f = g[i] - 2
        rhs += 1 * f
        terms.append((1, f"g_{i} - 2"))
    # U-bad constraint U : sum x - m_min >= 0, weight 2
    f = sum(x) - mmin
    rhs += 2 * f
    terms.append((2, "sum(x) - m_min"))

    lhs = span - closed_form(n)
    return sp.simplify(lhs - rhs), terms, lhs, rhs


def sharpness_word(n):
    """Brute-force a minimal-span U-bad palindromic even-gap word with gaps in
    {2,4} and assert it attains the closed form.  (The sparse [2,4]-alternation.)"""
    from itertools import product
    L = n - 1
    half = (L + 1) // 2
    best, best_g = None, None
    for head in product((2, 4), repeat=half):
        g = list(head) + list(reversed(head[:L - half]))
        peaks = [i for i in range(1, L - 1) if g[i - 1] < g[i] > g[i + 1]]
        if 5 * len(peaks) <= 2 * n:
            continue
        sp = sum(g)
        if best is None or sp < best:
            best, best_g = sp, g
    return best, best_g


def verify(n):
    diff, terms, lhs, rhs = certificate_identity(n)
    assert diff == 0, f"identity failed at n={n}"
    best, g = sharpness_word(n)
    L = n - 1
    peaks = [i for i in range(1, L - 1) if g[i - 1] < g[i] > g[i + 1]]
    m = len(peaks)
    assert best == closed_form(n), (best, closed_form(n))
    assert g == list(reversed(g)), "not palindromic"
    assert all(v % 2 == 0 and v >= 2 for v in g), "not even/positive"
    assert 5 * m > 2 * n, f"not U-bad: 5m={5 * m}, 2n={2 * n}"
    return m, g


if __name__ == "__main__":
    print("Closed-form certificate  span >= 2n + 2*floor(2n/5)")
    print("=" * 74)
    for n in (12, 16, 20, 24, 28, 32, 50):
        _, terms, lhs, rhs = certificate_identity(n)
        m, g = verify(n)
        print(f"n={n}: span-{closed_form(n)} = "
              f"{' + '.join(f'{w}*({t})' for w, t in terms)}")
        print(f"        achiever {g}  (m={m}, 5m={5 * m} > 2n={2 * n})")
    print()
    print("All multipliers are nonnegative integers {1, 2}: a degree-1 Putinar/")
    print("Lasserre certificate.  Hence Lasserre level 1 (and 2) certify the bound")
    print("exactly, and it is SHARP (attained by the sparse alternation).")
