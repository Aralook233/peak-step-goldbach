# -*- coding: utf-8 -*-
"""
exp1.py -- attack the log2 factor: search for admissible palindromic even
gap templates whose E = sum (ell_r - 3)_+ exceeds sqrt(2*span)*(1+o(1)).

Key question: can a "tie-free V" arm (single valley, no tie) be admissible,
and does a single-peak template with V-arms beat the unimodal bound
E = 2k-10 at span 2k^2  (i.e. E ~ sqrt(2 span))?

Engine: template/core.py local_analysis (exact admissibility, Q = n).
"""
import sys, itertools, math
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps, primes_upto

def admissible(g, Q=None):
    offs = offsets_from_gaps(g)
    n = len(offs)
    if Q is None:
        Q = max(n, 2)
    return local_analysis(offs, Q)

def E_nonpeak(g):
    """E = sum (ell-3)_+ over maximal runs of consecutive non-peak positions
    (1-based positions 2..n-2). Matches knapsack.py E_nonpeak."""
    L = len(g)
    peaks = set(p for p in range(2, L) if g[p-2] < g[p-1] > g[p])
    E, cur, runs = 0, 0, []
    for p in range(2, L):
        if p not in peaks:
            cur += 1
        else:
            if cur >= 4:
                E += cur - 3
                runs.append(cur)
            cur = 0
    if cur >= 4:
        E += cur - 3
        runs.append(cur)
    return E, runs

def span(g):
    return sum(g)

# ---------------------------------------------------------------- tests

def test_tiefree_V_valley():
    """A tie-free valley window (single 2 at bottom, no adjacent-equal) as a
    palindrome template.  Check admissibility and the E / sqrt(2 span) ratio."""
    print("=" * 70)
    print("TEST: tie-free V-valley windows (single valley, no tie)")
    print("=" * 70)
    for m in (4, 6, 8, 10, 16, 32):
        # tie-free valley left half: 2m,2m-2,...,4,2,4,...,2m  (2m-1 gaps)
        left = list(range(2*m, 0, -2)) + list(range(4, 2*m+2, 2))
        g = left + left[::-1]   # palindrome, no central peak (valley is min)
        n = len(g) + 1
        an = admissible(g, max(n, 2))
        st_span = span(g)
        E, runs = E_nonpeak(g)
        print(f"  m={m:>3} n={n:>4} span={st_span:>8} E={E:>5} "
              f"E/sqrt(2span)={E/math.sqrt(2*st_span):.4f} "
              f"verdict={an['verdict']:<11} witness={an['cert'] and an['cert'][0]}")

def single_peak_V_arms():
    """Single peak at center, arms are tie-free V-shapes.  n=2k, central peak.
    Left half h = [2a, 2a-2, ..., 2, 4, ..., 2b, PEAK] with arm tie-free V
    ending just below the peak PEAK = h[-1] > h[-2].
    We parametrize: left arm = decreasing then increasing (tie-free valley),
    then the peak.  Test admissibility and E/sqrt(2 span)."""
    print()
    print("=" * 70)
    print("TEST: single-peak palindromic, V-shaped (tie-free) arms")
    print("=" * 70)
    best = None
    for m in (3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 40, 48):
        # arm = V with arms of size m each: 2m,2m-2,...,2,4,...,2m  (2m-1 gaps)
        # then peak = 2m+2 (just above the arm top 2m)
        arm = list(range(2*m, 0, -2)) + list(range(4, 2*m+2, 2))  # tie-free V, 2m-1 gaps
        peak = 2*m + 2
        half = arm + [peak]
        g = half + half[-2::-1]   # palindrome, central peak = 2m+2
        n = len(g) + 1
        an = admissible(g, max(n, 2))
        st_span = span(g)
        E, runs = E_nonpeak(g)
        ratio = E / math.sqrt(2 * st_span)
        print(f"  m={m:>3} n={n:>4} span={st_span:>8} E={E:>5} runs={runs} "
              f"E/sqrt(2span)={ratio:.4f} verdict={an['verdict']:<11} "
              f"witness={an['cert'] and an['cert'][0]}")
        if an['verdict'] == 'ADMISSIBLE' and (best is None or ratio > best[0]):
            best = (ratio, m, n, st_span, E, runs, g)
    if best:
        ratio, m, n, st_span, E, runs, g = best
        print(f"  BEST admissible: m={m} n={n} span={st_span} E={E} "
              f"E/sqrt(2span)={ratio:.4f}")
        print(f"  gaps={g}")

def unimodal_reference():
    print()
    print("=" * 70)
    print("REFERENCE: unimodal (monotone arms, single peak) E vs sqrt(2 span)")
    print("=" * 70)
    for k in (7, 49, 181, 362, 724, 1448):
        g = list(range(2, 2*k+1, 2)) + list(range(2*k-2, 1, -2))
        n = len(g) + 1
        an = admissible(g, max(n, 2))
        st_span = span(g)
        E, runs = E_nonpeak(g)
        print(f"  k={k:>5} n={n:>5} span={st_span:>9} E={E:>6} "
              f"E/sqrt(2span)={E/math.sqrt(2*st_span):.4f} verdict={an['verdict']}")

if __name__ == '__main__':
    test_tiefree_V_valley()
    single_peak_V_arms()
    unimodal_reference()
