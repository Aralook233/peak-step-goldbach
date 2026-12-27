# -*- coding: utf-8 -*-
"""Quick sanity: n(N) = |G(N)| (full antipodal set) for a few N, vs
the Hardy-Littlewood heuristic 2*C2*Pi_{p|N,p>2}(p-1)/(p-2) * N/log^2 N,
and reproduction of the report's numbers at N = 2^20."""
import numpy as np, math

def sieve(lim):
    s = np.ones(lim + 1, dtype=bool)
    if lim >= 2:
        s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return s

def g_full(N, isp):
    # half-set p <= N//2 with p, N-p prime; full set = half U (N - half)
    idx = np.arange(3, N // 2 + 1, 2, dtype=np.int64)
    ok = isp[idx] & isp[N - idx]
    half = idx[ok]
    full = np.concatenate([half, N - half[::-1]])
    return full

C2 = 0.66016181584686957
for N in (10_000, 100_000, 1_000_000, 2 ** 20):
    isp = sieve(N)
    g = g_full(N, isp)
    n = len(g)
    # singular-series product over odd primes dividing N
    prod = 1.0
    m = N
    for p in range(3, int(N ** 0.5) + 1, 2):
        if m % p == 0:
            while m % p == 0:
                m //= p
            prod *= (p - 1) / (p - 2)
    if m > 1 and m % 2 == 1:
        prod *= (m - 1) / (m - 2)
    heur = 2 * C2 * prod * N / (math.log(N) ** 2)
    gapp = np.diff(g)
    d = np.diff(gapp)
    D = int(np.abs(d).max()) if len(d) else 0
    A = np.sign(d)
    m_ = int(((A[:-1] == 1) & (A[1:] == -1)).sum())
    print('N=%9d  n=%6d  heuristic=%.1f  ratio=%.3f  maxgap=%4d  D=%4d  m=%6d  m/n=%.4f'
          % (N, n, heur, n / heur, int(gapp.max()), D, m_, m_ / n))
