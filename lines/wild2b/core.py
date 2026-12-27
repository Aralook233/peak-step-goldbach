# -*- coding: utf-8 -*-
"""core.py -- shared machinery for the wild2b assault on H2.3.
Desk convention (FINAL_STATUS): FULL set G(N) = {p in [3,N-3]: p, N-p prime},
gap sequence is a palindrome, n = r(N).  All stats match dfpeak.py / padic.
"""
import numpy as np


def sieve_upto(lim):
    if lim < 2:
        return np.array([], dtype=np.int64)
    s = np.ones(lim + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


def goldbach_full(N, primes):
    isp = np.zeros(N + 1, dtype=bool)
    isp[primes[primes <= N]] = True
    p = primes[(primes >= 3) & (primes <= N - 3)]
    return p[isp[N - p]]


def gap_stats(g):
    """g: array of positive even gaps. Returns all sign-algebra stats (dfpeak.py)."""
    n = len(g) + 1
    L = len(g)
    A = np.zeros(L - 1, dtype=np.int64)
    d = np.zeros(L - 1, dtype=np.int64)
    for i in range(1, L):
        dd = g[i] - g[i - 1]
        d[i - 1] = dd
        A[i - 1] = 1 if dd > 0 else (-1 if dd < 0 else 0)
    m = 0; mv = 0
    for i in range(len(A) - 1):
        if A[i] == 1 and A[i + 1] == -1:
            m += 1
        if A[i] == -1 and A[i + 1] == 1:
            mv += 1
    C = m + mv
    B = A[0] - A[-1]
    D0 = 0; T1 = 0; T0 = 0
    for i in range(len(A) - 1):
        a, b = A[i], A[i + 1]
        if a == 0 or b == 0:
            D0 += 1
        if (a == 1 and b == 0) or (a == 0 and b == -1):
            T1 += 1
        if a == 0 and b == 0:
            T0 += 1
    S = int((A[:-1] * A[1:]).sum())
    ties = int((A == 0).sum())
    b = 0
    for i in range(len(A) - 3):
        if A[i] == 1 and A[i + 1] == -1 and A[i + 2] == 1 and A[i + 3] == -1:
            b += 1
    npeaks = np.zeros(len(A) - 1, dtype=bool)
    for i in range(len(A) - 1):
        npeaks[i] = (A[i] == 1 and A[i + 1] == -1)
    E = 0; run = 0
    for i in range(len(npeaks)):
        if npeaks[i]:
            E += max(0, run - 3)
            run = 0
        else:
            run += 1
    E += max(0, run - 3)
    W = 3 - B + 2 * T1 + T0
    EN = S + (n - 3) / 3.0
    # third differences e_i = d_{i+1} - d_i = g[i+1] - 2g[i] + g[i-1]
    e = np.zeros(L - 2, dtype=np.int64)
    for i in range(1, L - 1):
        e[i - 1] = g[i + 1] - 2 * g[i] + g[i - 1]
    TV = int(np.abs(d).sum())
    sum_abs_e = int(np.abs(e).sum())
    span = int(g.sum())
    return dict(n=n, m=m, mv=mv, C=C, B=B, D0=D0, T1=T1, T0=T0, S=S, ties=ties,
                A=A, d=d, e=e, b=b, E=E, W=W, EN=EN, TV=TV, sum_abs_e=sum_abs_e,
                span=span, maxgap=int(g.max()) if L else 0, energy=int((g * g).sum()))


def step_positions(x):
    """One step of the CA: keep left endpoints of strict interior gap maxima."""
    if len(x) < 3:
        return x[:0]
    g = np.diff(x)
    L = len(g)
    peaks = [i for i in range(1, L - 1) if g[i - 1] < g[i] and g[i] > g[i + 1]]
    return x[np.array(peaks, dtype=np.int64)] if peaks else x[:0]


def rounds_stats(N, primes, max_rounds=7):
    """Iterate the CA and return per-round gap_stats plus the position sizes."""
    x = goldbach_full(N, primes)
    out = []
    for t in range(max_rounds):
        g = np.diff(x)
        if len(g) < 1:
            out.append(None)
            break
        st = gap_stats(g)
        st['n'] = len(x)
        out.append(st)
        x = step_positions(x)
        if len(x) < 3:
            break
    return out
