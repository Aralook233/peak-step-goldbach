#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent brute-force verification of the PeakReduce statements.

Mirrors the Lean definitions in PeakReduce.lean:
  IsStrictPeak g n i  := 0 < i and i+1 < n and g[i-1] < g[i] and g[i+1] < g[i]
  m  = number of strict peaks
  T  = number of adjacent equal gaps (tie pairs)
  W  = number of left-rise maximal tie-run starts (a>=1, g[a-1]<g[a]=g[a+1])
  M  = strict peaks after the canonical tie-break: compare (g[i], n-i) lex
  Wb = weak-max maximal tie-runs (boundary allowed, both neighbors smaller)
Checks:
  (1) not_adjacent_peaks
  (2) M = m + W, m <= M <= m + T, W <= T, Wb <= T, Wb <= W + 1
  (3) CorU: 2n < 5m  =>  distance-2 peaks with strictly alternating 5 gaps
  (4) CorL: 30 <= n and 5m < n  =>  run of >= 4 consecutive non-peak
      interior gaps; tie-free runs in the witness are V-shaped
  (5) tieFree_vshape: tie-free sequences with no interior strict peak
      are decreasing-then-increasing
  (6) monotone run of s positive even gaps: span >= s(s+1), s <= isqrt(span)
Exhaustive: all g over alphabet {0,1,2,3} with n <= 9, plus all v over
{0,2,4,6} with s <= 8 for the span law. Random/adversarial for larger n.
"""

import itertools
import math
import random

ALPHA = (0, 1, 2, 3)
MAXN = 9
EVEN_ALPHA = (0, 2, 4, 6)
MAXS = 8

VIOLATIONS = []


def report(tag, g, note):
    VIOLATIONS.append((tag, tuple(g), note))


def is_strict_peak(g, n, i):
    return 0 < i and i + 1 < n and g[i - 1] < g[i] and g[i + 1] < g[i]


def num_peaks(g):
    n = len(g)
    return sum(1 for i in range(n) if is_strict_peak(g, n, i))


def num_ties(g):
    n = len(g)
    return sum(1 for j in range(n - 1) if g[j] == g[j + 1])


def left_rise_run_starts(g):
    n = len(g)
    return sum(1 for a in range(n) if 0 < a and a + 1 < n
               and g[a - 1] < g[a] and g[a] == g[a + 1])


def is_max_const_run(g, n, a, b):
    if not (a <= b < n):
        return False
    if any(g[x] != g[a] for x in range(a, b + 1)):
        return False
    if a != 0 and g[a - 1] == g[a]:
        return False
    if b + 1 != n and g[b + 1] == g[a]:
        return False
    return True


def weak_max_run_starts(g):
    n = len(g)
    cnt = 0
    for a in range(n):
        if a + 1 >= n or g[a] != g[a + 1]:
            continue
        if a != 0 and not (g[a - 1] < g[a]):
            continue
        ok = False
        for b in range(a + 1, n):
            if is_max_const_run(g, n, a, b):
                if b + 1 == n or g[b + 1] < g[a]:
                    ok = True
                break
        if ok:
            cnt += 1
    return cnt


def br_lt(g, n, i, j):
    if g[i] < g[j]:
        return True
    return g[i] == g[j] and (n - i) < (n - j)


def num_br_peaks(g):
    n = len(g)
    cnt = 0
    for i in range(n):
        if 0 < i and i + 1 < n and br_lt(g, n, i - 1, i) and br_lt(g, n, i + 1, i):
            cnt += 1
    return cnt


def check_adjacent(g):
    n = len(g)
    for p in range(n - 1):
        if is_strict_peak(g, n, p) and is_strict_peak(g, n, p + 1):
            report("adjacent_peaks", g, (p,))
            return False
    return True


def check_tiebreak(g):
    n = len(g)
    m = num_peaks(g)
    T = num_ties(g)
    W = left_rise_run_starts(g)
    Wb = weak_max_run_starts(g)
    M = num_br_peaks(g)
    if M != m + W:
        report("M_eq_m_plus_W", g, (m, T, W, Wb, M))
        return False
    if not (m <= M <= m + T):
        report("m_le_M_le_m_plus_T", g, (m, T, W, Wb, M))
        return False
    if W > T:
        report("W_le_T", g, (m, T, W, Wb, M))
        return False
    if Wb > T:
        report("Wb_le_T", g, (m, T, W, Wb, M))
        return False
    if Wb > W + 1:
        report("Wb_le_W_plus_1", g, (m, T, W, Wb, M))
        return False
    return True


def corL_conclusion(g):
    n = len(g)
    for i in range(n):
        if 1 <= i and i + 5 <= n:
            if all(not is_strict_peak(g, n, j) for j in range(i, i + 4)):
                return i
    return None


def check_corL(g):
    n = len(g)
    m = num_peaks(g)
    if 30 <= n and 5 * m < n:
        if corL_conclusion(g) is None:
            report("corL_no_run", g, (n, m))
            return False
    return True


def corU_conclusion(g):
    n = len(g)
    for p in range(n):
        if (1 <= p and p + 4 <= n and g[p - 1] < g[p] and g[p + 1] < g[p]
                and g[p + 1] < g[p + 2] and g[p + 3] < g[p + 2]):
            return p
    return None


def check_corU(g):
    n = len(g)
    m = num_peaks(g)
    if 2 * n < 5 * m:
        p = corU_conclusion(g)
        if p is None:
            report("corU_no_pattern", g, (n, m))
            return False
        if not (is_strict_peak(g, n, p) and is_strict_peak(g, n, p + 2)):
            report("corU_not_distance2", g, (n, m, p))
            return False
    return True


def vshape_holds(v):
    s = len(v)
    for d in range(s + 1):
        left_ok = all(v[j + 1] < v[j] for j in range(s - 1) if j + 1 <= d)
        right_ok = all(v[j] < v[j + 1] for j in range(d, s - 1))
        if left_ok and right_ok:
            return True
    return False


def vshape_antecedent(v):
    s = len(v)
    if any(v[j] == v[j + 1] for j in range(s - 1)):
        return False
    for j in range(1, s - 1):
        if v[j - 1] < v[j] and v[j + 1] < v[j]:
            return False
    return True


def check_vshape(v):
    if vshape_antecedent(v):
        if not vshape_holds(v):
            report("vshape", v, ())
            return False
    return True


def check_corL_shape(g):
    n = len(g)
    m = num_peaks(g)
    if not (30 <= n and 5 * m < n):
        return True
    i = corL_conclusion(g)
    if i is None:
        return False  # already reported by check_corL
    run = g[i:i + 4]
    if any(run[j] == run[j + 1] for j in range(3)):
        return True  # tie case
    if not vshape_holds(run):
        report("corL_run_not_vshape", g, (n, m, i, tuple(run)))
        return False
    return True


def check_monotone_span(v):
    s = len(v)
    up = all(v[j] < v[j + 1] for j in range(s - 1))
    down = all(v[j + 1] < v[j] for j in range(s - 1))
    if not (up or down):
        return True
    if any(v[j] % 2 != 0 for j in range(s)):
        return True
    if any(v[j] <= 0 for j in range(s)):
        return True
    span = sum(v)
    if span < s * (s + 1):
        report("monotone_span_lower", v, (s, span))
        return False
    if s > math.isqrt(span):
        report("monotone_sqrt_bound", v, (s, span))
        return False
    return True


def check_all_runs_span(g):
    n = len(g)
    for a in range(n):
        for b in range(a + 1, n + 1):
            if not check_monotone_span(g[a:b]):
                return False
    return True


def gen_all(alpha, maxlen):
    for n in range(maxlen + 1):
        for tup in itertools.product(alpha, repeat=n):
            yield list(tup)


def main():
    # ---- exhaustive small gap sequences, alphabet {0,1,2,3}, n <= 9 ----
    cnt = 0
    for g in gen_all(ALPHA, MAXN):
        cnt += 1
        check_adjacent(g)
        check_tiebreak(g)
        check_vshape(g)
        check_all_runs_span(g)
        check_corU(g)
        check_corL(g)
        check_corL_shape(g)
    print(f"exhaustive sequences checked: {cnt}")

    # ---- exhaustive even sequences for the span law, s <= 8 ----
    cnt2 = 0
    for v in gen_all(EVEN_ALPHA, MAXS):
        cnt2 += 1
        check_monotone_span(v)
    print(f"exhaustive even sequences checked: {cnt2}")

    rng = random.Random(20261220)

    # ---- random larger sequences, CorU ----
    trigU = 0
    for _ in range(300000):
        n = rng.randint(11, 90)
        g = [rng.choice(ALPHA) for _ in range(n)]
        if 2 * n < 5 * num_peaks(g):
            trigU += 1
        check_corU(g)
    print(f"random n in [11,90]: CorU premise triggered {trigU} times")

    # ---- adversarial high-variance sequences, CorU ----
    trigU = 0
    for _ in range(200000):
        n = rng.randint(11, 60)
        g = [rng.choice((0, 1, 2, 3)) if rng.random() < 0.25 else rng.choice((0, 3))
             for _ in range(n)]
        if 2 * n < 5 * num_peaks(g):
            trigU += 1
        check_corU(g)
    print(f"adversarial CorU: premise triggered {trigU} times")

    # ---- adversarial sparse-peak sequences, CorL ----
    trigL = 0
    for _ in range(300000):
        n = rng.randint(30, 90)
        # sparse isolated peaks inside long flats: peak at a 2 surrounded by 0s
        g = []
        while len(g) < n:
            f = rng.randint(3, 7)
            g.extend([0] * f)
            g.append(2)
        g = g[:n]
        if rng.random() < 0.5:
            # add noise to some entries, keeping peaks sparse
            for k in range(n):
                if rng.random() < 0.1:
                    g[k] = rng.choice((1, 3))
        m = num_peaks(g)
        if 30 <= n and 5 * m < n:
            trigL += 1
        check_corL(g)
        check_corL_shape(g)
    print(f"adversarial CorL: premise triggered {trigL} times")

    # ---- the n = 21 threshold counterexample: no 4-run, 5m < n ----
    g21 = [0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0]
    m21 = num_peaks(g21)
    assert m21 == 4 and 5 * m21 < 21, (m21, g21)
    assert corL_conclusion(g21) is None
    print(f"n=21 threshold example verified: m={m21}, 5m={5 * m21} < 21, no 4-run")

    # ---- true-threshold probe: for n in [22, 29] the conclusion always holds ----
    for n in range(22, 30):
        for _ in range(40000):
            g = []
            while len(g) < n:
                f = rng.randint(3, 7)
                g.extend([0] * f)
                g.append(2)
            g = g[:n]
            m = num_peaks(g)
            if 5 * m < n and corL_conclusion(g) is None:
                report("corL_threshold_probe", g, (n, m))
    print("threshold probe n in [22,29]: done")

    # ---- random even sequences, span law on all monotone sub-runs ----
    for _ in range(200000):
        n = rng.randint(2, 60)
        v = [rng.choice((0, 2, 4, 6, 8)) for _ in range(n)]
        check_all_runs_span(v)
    print("random even sequences: span law checked")

    # ---- random larger sequences, vshape on all sub-runs ----
    for _ in range(200000):
        n = rng.randint(2, 40)
        g = [rng.choice(ALPHA) for _ in range(n)]
        for a in range(n):
            for b in range(a + 1, n + 1):
                check_vshape(g[a:b])
    print("random sub-runs: vshape checked")

    if VIOLATIONS:
        print("VIOLATIONS FOUND:")
        for tag, g, note in VIOLATIONS[:25]:
            print(f"  [{tag}] g={g} note={note}")
        print(f"total violations: {len(VIOLATIONS)}")
    else:
        print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
