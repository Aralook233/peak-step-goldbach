# -*- coding: utf-8 -*-
"""reconcile.py — figure out the exact desk convention behind prove_b/hpe_notes counts."""
import sys, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location(
    "dfpeak", r"F:\GoldBach\hpe_work\newtool\dfpeak.py")
dfpeak = importlib.util.module_from_spec(spec)
# import numpy first inside dfpeak's namespace is fine; execute the module
spec.loader.exec_module(dfpeak)

primes = dfpeak.sieve_upto(1 << 20)

# (a) consistency on key N's: full set, dfpeak vs my gap_stats
sys.path.insert(0, r"F:\GoldBach\hpe_work\route1")
from route1_verify import gap_stats, goldbach_full, walls

for N in [64, 66, 4078, 4834, 5188]:
    s = goldbach_full(N, primes)
    g = np.diff(s).astype(np.int64)
    st = gap_stats(g)
    st2 = dfpeak.gap_stats(g)
    print(f"N={N}: full n={st['n']} my m={st['m']} S={st['S']} | "
          f"dfpeak m={st2['m']} S={st2['S']} C={st2['C']} D0={st2['D0']} "
          f"B={st2['B']} T1={st2['T1']} T0={st2['T0']}")
    sH = s[s <= N // 2]
    gH = np.diff(sH).astype(np.int64)
    stH = gap_stats(gH)
    print(f"      half n={len(sH)} m={stH['m']} S={stH['S']} C={stH['C']}")

# (b) half-set sweeps
def half_sweep(X, nmin):
    up = lo = 0
    upN, loN = [], []
    for N in range(64, X, 2):
        s = goldbach_full(N, primes)
        if len(s) == 0:
            continue
        sH = s[s <= N // 2]
        if len(sH) < nmin:
            continue
        gH = np.diff(sH).astype(np.int64)
        stH = gap_stats(gH)
        nH = len(sH)
        if 5 * stH['m'] > 2 * nH:
            up += 1; upN.append(N)
        if 5 * stH['m'] < nH:
            lo += 1; loN.append(N)
    return up, lo, upN, loN

for X in [120000, 200000]:
    for nmin in [3, 30]:
        up, lo, upN, loN = half_sweep(X, nmin)
        print(f"[half-set] N<{X} n>={nmin}: upper={up} {upN[:6]}... lower={lo}")
        if nmin == 30:
            print(f"    lower N's: {loN}")
            print(f"    upper N's: {upN}")

# (c) full-set sweeps with n>=30 and n>=126 filters
def full_sweep(X, nmin):
    up = lo = 0
    upN, loN = [], []
    for N in range(64, X, 2):
        s = goldbach_full(N, primes)
        if len(s) < nmin:
            continue
        g = np.diff(s).astype(np.int64)
        st = gap_stats(g)
        n = len(s)
        if 5 * st['m'] > 2 * n:
            up += 1; upN.append(N)
        if 5 * st['m'] < n:
            lo += 1; loN.append(N)
    return up, lo, upN, loN

for X in [120000, 200000]:
    for nmin in [30]:
        up, lo, upN, loN = full_sweep(X, nmin)
        print(f"[full-set] N<{X} n>={nmin}: upper={up} lower={lo}")
        print(f"    lower N's: {loN}")
