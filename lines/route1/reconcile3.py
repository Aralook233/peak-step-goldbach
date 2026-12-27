# -*- coding: utf-8 -*-
"""reconcile3.py — per-N vectorized failure census (fast)."""
import numpy as np
import sys
sys.path.insert(0, r"F:\GoldBach\hpe_work\route1")
from route1_verify import gap_stats, sieve_upto, walls

X = 200000
primes = sieve_upto(X)
isp = np.zeros(X + 1, dtype=bool)
isp[primes] = True
ps = primes[(primes >= 3) & (primes <= X - 3)]

def failures(nmin, half):
    upN, loN = [], []
    for N in range(64, X + 1, 2):
        idx = ps.searchsorted(N // 2 + 1, side='right')
        p = ps[:idx]
        good = isp[N - p]
        arr = p[good]                       # full set (both orientations)
        if half:
            arr = arr[arr <= N // 2]
        n = len(arr)
        if n < nmin:
            continue
        g = np.diff(arr.astype(np.int64))
        A = np.sign(np.diff(g)).astype(np.int64)
        m = int(((A[:-1] == 1) & (A[1:] == -1)).sum())
        if 5 * m > 2 * n:
            upN.append(N)
        if 5 * m < n:
            loN.append(N)
    return upN, loN

for half, tag in [(False, 'full'), (True, 'half')]:
    for nmin in [3, 30]:
        upN, loN = failures(nmin, half)
        print(f"[{tag}-set] N in [64,{X}] n>={nmin}: upper={len(upN)} lower={len(loN)}")
        if nmin == 30:
            print(f"   upper N's: {upN}")
            print(f"   lower N's: {loN}")

# wall detail for the full-set n>=30 failures
upN, loN = failures(30, False)
print("\nwall details (full set, n>=30):")
for N in sorted(set(upN) | set(loN)):
    idx = ps.searchsorted(N // 2 + 1, side='right')
    arr = ps[:idx][isp[N - ps[:idx]]]
    g = np.diff(arr.astype(np.int64))
    st = gap_stats(g)
    w = walls(st)
    print(f"  N={N}: n={st['n']} m={st['m']} S={st['S']} W={st['W']} "
          f"wallU={w['wallU']:.1f} wallL={w['wallL']:.1f} "
          f"failU={5*st['m']>2*st['n']} failL={5*st['m']<st['n']}")
