#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
bridge_sign.py — ATP attack on the open bridge:
   "any long (cyclic) sign word with mean(w)<0  (turn-fraction R/n > 2/3)
    contains a long alternating-SIGN stretch (consecutive singleton runs)."

Model (faithful to automaton/constalt/pump, ties excluded => strict +-1 signs):
  sign word s in {+1,-1}^n, cyclic (s[n]=s[0]).
  R = number of sign changes around the cycle = number of runs (even).
  mean(w) = 4/3 - 2R/n   (identity 3*sum(w) = 4n - 6R, see lemmas.py).
  mean(w) < 0  <=>  R > 2n/3   <=>  3R > 2n.
  alternating stretch of length ell = contiguous (cyclic) subword s[i..i+ell-1]
     that strictly alternates;  a = max stretch.

Sharp result (this script establishes, exact + z3):
  For a cyclic +-1 word with max alternating stretch a (2<=a<=n-1):
      R <= n*(a-1)/a      (sharp; attained by the "padded alternation" family).
  Hence  R > 2n/3  =>  a >= 4  (a=4 already gives R/n = 3/4 > 2/3).
  =>  "negative mean => LONG alternating stretch" is REFUTED: the forced stretch
      is the CONSTANT 4 (sharp), not a growing function of n.
  The sharpest counterexample is the PERIODIC word  +-++-+--  (period 8),
      R/n = 3/4, max stretch = 4 -- so periodicity does NOT rescue the bridge.
"""
import sys
from fractions import Fraction

import z3


# ------------------------------------------------------------------ pure
def runs_and_stretch(s):
    """s: tuple of 0/1 (0='-',1='+'), cyclic. Return (R, max_alt_stretch)."""
    n = len(s)
    R = sum(1 for i in range(n) if s[i] != s[(i + 1) % n])
    best = 0
    for i in range(n):
        r = 1
        while r < n and s[(i + r) % n] == (s[i] ^ (r & 1)):
            r += 1
        best = max(best, r)
    return R, best


def brute(nmax):
    """Exact: for each n, MINIMUM max-stretch among words with 3R>2n (the sharp
    lower bound forced by negative mean), plus witness."""
    print("=" * 72)
    print("BRUTE FORCE (exact, cyclic +-1 words)")
    print("=" * 72)
    print(f"{'n':>3} | min_stretch(3R>2n) | witness (R, R/n)")
    for n in range(4, nmax + 1):
        best_a = n + 1
        wit = None
        for mask in range(1 << n):
            s = tuple((mask >> i) & 1 for i in range(n))
            R, a = runs_and_stretch(s)
            if 3 * R > 2 * n and a < best_a:
                best_a = a
                wit = (s, R)
        wstr = "".join("+" if b else "-" for b in wit[0]) if wit else "-"
        R = wit[1] if wit else 0
        print(f"{n:>3} | {best_a:>18} | {wstr}  (R={R}, {Fraction(R,n)})")
    return


def sharp_bound_check(nmax):
    """Verify the tight sharp bound  R <= n*(a-1)/a  for a <= n-1 (exact).
    The only exception a=n is the fully-alternating word (R=n)."""
    print("\n" + "=" * 72)
    print("SHARP BOUND  R <= n*(a-1)/a   (for max-stretch a <= n-1)  exact")
    print("=" * 72)
    bad = 0
    tight = {}
    for n in range(4, nmax + 1):
        for mask in range(1 << n):
            s = tuple((mask >> i) & 1 for i in range(n))
            R, a = runs_and_stretch(s)
            if a == n:
                continue
            if a >= 2 and R * a > n * (a - 1):
                bad += 1
                if bad <= 5:
                    print("VIOLATION n=%d a=%d R=%d s=%s" %
                          (n, a, R, "".join("+" if b else "-" for b in s)))
            if a >= 2:
                tight.setdefault(a, 0)
                if R == n * (a - 1) // a:
                    tight[a] += 1
    print("violations of R <= n*(a-1)/a  (2<=a<=n-1):", bad)
    print("corollary: R > 2n/3  =>  (a-1)/a > 2/3  =>  a >= 4  (stretch >= 4).")
    print("a=4 is attained with R/n=3/4 (see periodic family below).")


def periodic_family():
    """The sharpest counterexample is PERIODIC: base +-++-+-- (period 8)."""
    print("\n" + "=" * 72)
    print("PERIODIC counterexample family  (+-++-+--)^k   (period 8)")
    print("=" * 72)
    base = (1, 0, 1, 1, 0, 1, 0, 0)  # + - + + - + - -
    for k in (1, 2, 3, 4, 8, 16, 64):
        n = 8 * k
        s = tuple((base * k))
        R, a = runs_and_stretch(s)
        print(f"n={n:>4}  R={R:>4}  R/n={Fraction(R,n)}  max_stretch={a}  "
              f"mean(w)={Fraction(4,3) - Fraction(2*R, n)}")
    print("=> mean(w) = -1/6 < 0 for every k, max stretch = 4 = CONSTANT.")


# ------------------------------------------------------------------ z3
def z3_model(n, ell):
    """SAT: exists cyclic word of length n with 3R>2n and NO stretch >= ell.
    Returns list of 0/1 (the model) or None if UNSAT."""
    s = [z3.Int(f"s{i}") for i in range(n)]
    sol = z3.Solver()
    sol.set("timeout", 60000)
    for x in s:
        sol.add(x >= 0, x <= 1)
    R = z3.Sum([z3.If(s[i] != s[(i + 1) % n], 1, 0) for i in range(n)])
    sol.add(3 * R > 2 * n)
    for i in range(n):
        breaks = []
        for j in range(ell):
            expected = z3.If((j & 1) == 1, 1 - s[i], s[i])
            breaks.append(s[(i + j) % n] != expected)
        sol.add(z3.Or(breaks))
    r = sol.check()
    if r == z3.sat:
        m = sol.model()
        return [int(m.eval(x).as_long()) for x in s]
    return None


def z3_certificates():
    print("\n" + "=" * 72)
    print("z3 SMT certificates  (locate the forced stretch exactly)")
    print("=" * 72)
    for n in (8, 12, 16, 20, 24):
        row = []
        for ell in (3, 4, 5):
            w = z3_model(n, ell)
            row.append("UNSAT" if w is None else "SAT")
        print(f"n={n:>3}:  no stretch>=3 -> {row[0]};  no stretch>=4 -> {row[1]};  "
              f"no stretch>=5 -> {row[2]}")
    # a clean witness for the 'no stretch>=5' SAT at n=16
    w = z3_model(16, 5)
    if w:
        R, a = runs_and_stretch(tuple(w))
        print(f"n=16 witness (3R>2n, no stretch>=5): "
              f"{''.join('+' if b else '-' for b in w)}  R={R} R/n={Fraction(R,16)} a={a}")


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    brute(nmax)
    sharp_bound_check(nmax)
    periodic_family()
    z3_certificates()
