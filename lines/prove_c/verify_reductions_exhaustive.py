#!/usr/bin/env python3
"""prove_c: exhaustive + randomized verification of the exact U/L one-round
reductions of L-goldbach-hpe18v-peaks (pure combinatorics).

Mirrors the Lean file PeakReductions.lean (same semantics as REPORT.md of
prove_b).  Convention: gaps g of length L = n-1 (n elements), interior
positions p in [1, L-2] (1-based); strict peak at p iff
g[p-1] < g[p] > g[p+1]; m = # peaks; components under adjacency p ~ p+2;
c = # components; b = # pairs of peaks at distance 2; R, E, lam from maximal
runs of consecutive non-peak interior positions.

All identities are checked in EXACT integer arithmetic (no floats):
  I1   m = c + b
  I3   c <= (n-4)//3 + 1
  I4   (5m > 2n) == (5b > 2n - 5c)                 [ b > 2n/5 - c ]
  I5   (15b <= n) ==> not (5m > 2n)                [ b <= n/15 => 5m <= 2n ]
  I5'  (5m > 2n) ==> b >= n//15 + 1                [ failure, integer floor ]
  I6   max(L-2, 0) - m = 3R + E - lam   [= n-3-m; the interior-position count
        n-3 is truncated at 0 for L<2, matching the Lean list length g.length-2]
  I7   E >= n - 4m - 6
  I7b  lam <= 3R and R <= m + 1
  I8   (5m < n) == (5*(3R + E - lam) > 4n - 15)    [ 3R+E-lam > 4n/5 - 3 ]
  I9b  (5E + 30 <= n) ==> not (5m < n)             [ E <= n/5 - 6 => 5m >= n ]
  I9b' (5m < n) ==> n < 5E + 30                    [ E > n/5 - 6 ]
  I10  (5m > 2n) ==> b >= 1                         [ CorU ]
  I11  n >= 30 and 5m < n ==> maxrun >= 4           [ CorL ]

Cross-check: the component scan is compared against a direct transcription of
the Lean `comps` merge recursion (comps_merge), so the two implementations
validate each other's logic as well as the identities.

Usage: python verify_reductions_exhaustive.py
Exit code 0 = all identities verified, no violations.
"""

import itertools
import random


def analyze(gaps):
    """Return dict(n, m, c, b, R, E, lam, maxrun, gapsAtLeast2, positions)."""
    L = len(gaps)
    n = L + 1
    res = dict(n=n, m=0, c=0, b=0, R=0, E=0, lam=0, maxrun=0,
               gapsAtLeast2=True, positions=[])
    if L < 3:
        return res
    pk = [gaps[p - 1] < gaps[p] > gaps[p + 1] for p in range(1, L - 1)]
    # pk[p-1] = peak at 1-based position p, p in 1..L-2  (length L-2 = n-3)
    pos = [p for p in range(1, L - 1) if pk[p - 1]]
    res['positions'] = pos
    res['m'] = len(pos)
    for a, b in zip(pos, pos[1:]):
        if b - a < 2:
            res['gapsAtLeast2'] = False
    # component scan (equivalent to Lean `comps` merge)
    c = b = 0
    j = 0
    while j < len(pos):
        k = j
        while k + 1 < len(pos) and pos[k + 1] == pos[k] + 2:
            k += 1
        c += 1
        b += k - j
        j = k + 1
    res['c'], res['b'] = c, b
    # non-peak runs over positions 1..L-2
    R = E = lam = 0
    maxrun = 0
    p = 1
    while p <= L - 2:
        if pk[p - 1]:
            p += 1
            continue
        q = p
        while q <= L - 2 and not pk[q - 1]:
            q += 1
        ell = q - p
        R += 1
        maxrun = max(maxrun, ell)
        if ell > 3:
            E += ell - 3
        else:
            lam += 3 - ell
        p = q
    res.update(R=R, E=E, lam=lam, maxrun=maxrun)
    return res


def comps_merge(positions):
    """Direct transcription of the Lean `comps` recursion on List Nat
    (strictly increasing 0-based positions).  Returns list of (start, size)."""
    if not positions:
        return []
    if len(positions) == 1:
        return [(positions[0], 1)]
    p, q = positions[0], positions[1]
    rest = positions[2:]
    if q == p + 2:
        sub = comps_merge([q] + rest)
        (r, s), t = sub[0], sub[1:]
        return [(p, s + 1)] + t
    sub = comps_merge([q] + rest)
    return [(p, 1)] + sub


def check(g, stats):
    r = analyze(g)
    n, m, c, b, R, E, lam = (r[k] for k in "n m c b R E lam".split())
    stats['total'] += 1
    f = stats['fails']
    # cross-check the Lean comps_merge recursion against the scan
    cm = comps_merge(r['positions'])
    if len(cm) != c:
        f['comps_len'] += 1
    if sum(x[1] for x in cm) != m:
        f['comps_sum'] += 1
    if sum(x[1] - 1 for x in cm) != b:
        f['comps_pred'] += 1
    if not r['gapsAtLeast2']:
        f['gap2'] += 1
    if m != c + b:
        f['I1'] += 1
    if c > (n - 4) // 3 + 1:
        f['I3'] += 1
    if (5 * m > 2 * n) != (5 * b > 2 * n - 5 * c):
        f['I4'] += 1
    if 15 * b <= n and 5 * m > 2 * n:
        f['I5'] += 1
    if 5 * m > 2 * n and not (b >= n // 15 + 1):
        f['I5p'] += 1
    if max(len(g) - 2, 0) - m != 3 * R + E - lam:
        f['I6'] += 1
    if E < n - 4 * m - 6:
        f['I7'] += 1
    if lam > 3 * R:
        f['I7b_lam'] += 1
    if R > m + 1:
        f['I7b_R'] += 1
    if (5 * m < n) != (5 * (3 * R + E - lam) > 4 * n - 15):
        f['I8'] += 1
    if 5 * E + 30 <= n and 5 * m < n:
        f['I9b'] += 1
    if 5 * m < n and not (n < 5 * E + 30):
        f['I9bp'] += 1
    if 5 * m > 2 * n and b < 1:
        f['I10'] += 1
    if n >= 30 and 5 * m < n and r['maxrun'] < 4:
        f['I11'] += 1


def main():
    stats = {'total': 0,
             'fails': {k: 0 for k in
                       "comps_len comps_sum comps_pred gap2 I1 I3 I4 I5 I5p I6 "
                       "I7 I7b_lam I7b_R I8 I9b I9bp I10 I11".split()}}
    # ---- exhaustive over small alphabets ----
    for alpha, Lmax, tag in ([(1, 2, 3, 4), 8, "alphabet {1..4}, L<=8"],
                             [(1, 2, 3, 4, 5), 7, "alphabet {1..5}, L<=7"],
                             [(2, 4, 6), 8, "even {2,4,6}, L<=8"],
                             [(1, 2, 3), 9, "alphabet {1..3}, L<=9"]):
        cnt = 0
        for L in range(1, Lmax + 1):
            for g in itertools.product(alpha, repeat=L):
                check(list(g), stats)
                cnt += 1
        print(f"exhaustive {tag}: {cnt} sequences done")
    # ---- directed edge cases ----
    for L in range(1, 40):
        check([1] * L, stats)
        check(list(range(1, L + 1)), stats)
        check(list(range(L, 0, -1)), stats)
        check([1 if i % 2 == 0 else L for i in range(L)], stats)
        check([L if i % 2 == 0 else 1 for i in range(L)], stats)
    # ---- random large ----
    rng = random.Random(20261220)
    for _ in range(300000):
        L = rng.randint(3, 100)
        alpha = rng.choice([5, 20, 60])
        check([rng.randint(1, alpha) for _ in range(L)], stats)
    # ---- report ----
    f = stats['fails']
    nfail = sum(f.values())
    print(f"instances checked: {stats['total']}")
    print("violations:", {k: v for k, v in f.items()})
    if nfail == 0:
        print("ALL IDENTITIES VERIFIED (0 violations)")
        return 0
    print(f"FAILURES: {nfail}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
