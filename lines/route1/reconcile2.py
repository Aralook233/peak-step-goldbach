# -*- coding: utf-8 -*-
"""reconcile2.py — fast failure-census reconciliation by pair enumeration."""
import numpy as np
import sys
sys.path.insert(0, r"F:\GoldBach\hpe_work\route1")
from route1_verify import gap_stats, sieve_upto, walls

X = 200000
primes = sieve_upto(X)
isp = np.zeros(X + 1, dtype=bool)
isp[primes] = True

# vectorized pair enumeration grouped by N
GN = {N: [] for N in range(64, X + 1, 2)}
ps = primes[(primes >= 3) & (primes <= X - 3)]
for p in ps:
    qs = ps[ps <= X - p]
    if len(qs) == 0:
        continue
    Ns = p + qs
    for N in Ns:
        if 64 <= N <= X:
            GN[N].append(int(p))

def desk(Ns, half, nmin):
    up = lo = 0
    upN, loN = [], []
    for N in Ns:
        arr = sorted(GN[N])
        if not arr:
            continue
        if half:
            arr = [x for x in arr if x <= N // 2]
        n = len(arr)
        if n < nmin:
            continue
        g = np.diff(np.array(arr, dtype=np.int64))
        st = gap_stats(g)
        if 5 * st['m'] > 2 * n:
            up += 1; upN.append(N)
        if 5 * st['m'] < n:
            lo += 1; loN.append(N)
    return up, lo, upN, loN

Nlist = sorted(GN.keys())
for half, tag in [(False, 'full'), (True, 'half')]:
    for nmin in [3, 30]:
        up, lo, upN, loN = desk(Nlist, half, nmin)
        print(f"[{tag}-set] N in [64,{X}] n>={nmin}: upper={up} lower={lo}")
        if nmin == 30:
            print(f"   upper N's: {upN}")
            print(f"   lower N's: {loN}")
