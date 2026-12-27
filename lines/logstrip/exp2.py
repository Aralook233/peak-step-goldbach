# -*- coding: utf-8 -*-
"""
exp2.py -- search multi-peak palindromic "mountain range" shapes for E-carriers
that could beat the unimodal bound E ~ sqrt(2 span).  Also a randomized
adversarial search over palindromic even templates.

Engine: template/core.py local_analysis (exact, Q = n).
"""
import sys, itertools, math, random
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps

def admissible(g, Q=None):
    offs = offsets_from_gaps(g)
    n = len(offs)
    if Q is None:
        Q = max(n, 2)
    return local_analysis(offs, Q)

def E_nonpeak(g):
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

def report(name, g):
    an = admissible(g)
    n = len(g) + 1
    sp = sum(g)
    E, runs = E_nonpeak(g)
    return (name, n, sp, E, runs, E/math.sqrt(2*sp), an['verdict'],
            an['cert'] and an['cert'][0])

def show(r):
    name, n, sp, E, runs, ratio, v, w = r
    print(f"  {name:<28} n={n:>4} span={sp:>9} E={E:>5} runs={runs} "
          f"E/sqrt(2span)={ratio:.4f} {v} w={w}")

# ---------------------------------------------------------------- mountain ranges

def two_peak(a, b):
    """n = 2(a+b+2) even.  Left half (up to central gap):
    [2,4,...,2a, P1, 2b, 2b-2,...,2, C]  where P1 = 2a+2 (peak 1),
    and C = central valley = 4 (the low point between the two peaks).
    Mirror to full palindrome.  Arms: run0 = up to P1 (a+1 gaps incl P1? no).
    Concretely: g = up(2..2a), peak P1=2a+2, down(2b..2), valley C=4,
    then mirror.  Peaks at P1 and mirror of P1."""
    P1 = 2*a + 2
    C = 4
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [C]
    g = left + left[-2::-1]
    return g

def three_peak(a, b, c):
    """Three peaks (two symmetric + central peak), monotone arms between.
    Left half = up(2..2a), P1=2a+2, down(2b..2), then ... central peak at the
    middle.  We build the full left half ending at the central gap (a peak)."""
    # peaks: P1 (mirrored pair) and central peak Pc.
    # left half (g_0 .. g_central): up to P1, down to valley, up to Pc.
    P1 = 2*a + 2
    V = 2   # valley gap (small)
    Pc = 2*c + 2
    left = list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [V] + \
           list(range(4, 2*c+1, 2)) + [Pc]
    g = left + left[-2::-1]
    return g

if __name__ == '__main__':
    print("=" * 70)
    print("Two-peak (central valley) shapes")
    print("=" * 70)
    for a, b in [(2,2),(3,3),(4,4),(5,5),(6,6),(8,8),(4,8),(8,4),(6,2),(2,6)]:
        show(report(f"2peak a={a} b={b}", two_peak(a,b)))

    print()
    print("=" * 70)
    print("Three-peak (central peak) shapes")
    print("=" * 70)
    for a, b, c in [(2,2,2),(3,3,3),(4,4,4),(5,5,5),(3,3,6),(6,3,3),(4,2,4)]:
        show(report(f"3peak a={a} b={b} c={c}", three_peak(a,b,c)))

    print()
    print("=" * 70)
    print("Randomized adversarial search: palindromic even templates, gaps<=G")
    print("=" * 70)
    random.seed(12345)
    best = None
    G = 40
    for trial in range(4000):
        k = random.randint(2, 12)          # left-half length (incl center)
        half = [random.randrange(2, G+1, 2) for _ in range(k)]
        g = half + half[-2::-1]
        n = len(g) + 1
        if n > 24:
            continue
        an = admissible(g)
        if an['verdict'] != 'ADMISSIBLE':
            continue
        sp = sum(g)
        E, runs = E_nonpeak(g)
        ratio = E / math.sqrt(2*sp)
        if E >= 4 and (best is None or ratio > best[0]):
            best = (ratio, g, n, sp, E, runs)
    if best:
        ratio, g, n, sp, E, runs = best
        print(f"  BEST random admissible: ratio={ratio:.4f} n={n} span={sp} "
              f"E={E} runs={runs}")
        print(f"  gaps={g}")
    else:
        print("  (no admissible random template with E>=4 found)")

    print()
    print("=" * 70)
    print("Structured single-peak scan: all monotone arms (unimodal) is baseline")
    print("=" * 70)
    for k in (20, 40, 80, 160):
        g = list(range(2, 2*k+1, 2)) + list(range(2*k-2, 1, -2))
        show(report(f"unimodal k={k}", g))
