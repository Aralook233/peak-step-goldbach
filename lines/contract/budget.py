# -*- coding: utf-8 -*-
"""
budget.py -- Part 3: per-round error budget and the sharpest counterexample
families (F4 / F46) for the propagation of the S-window under the peak map.

Gap values in the F4/F46 families are h + c with c in {-2,0,2} and h =
primorial(n); every gap has coefficient 1 on h, so we run the step operator
SYMBOLICALLY on tuples (coef, const) = coef*h + const with lexicographic order.
This yields exact closed forms for n_t, m_t, b_t, E_t, S_t, E_N_t at every
round as linear forms in (j, k).

Also: real G(N) multi-round tables (numpy sieve) confirming that round-0
validity does not imply round-1 validity (N=2270 S-upper', N=672 S-lower').
"""
from fractions import Fraction
import numpy as np
from peakmap import invariants, walls

# ---------------------------------------------------------------- symbolic engine
def ssum(a, b):
    return (a[0] + b[0], a[1] + b[1])


def slt(a, b):   # a < b lexicographic on (coef, const)
    return a[0] < b[0] or (a[0] == b[0] and a[1] < b[1])


def sgt(a, b):
    return a[0] > b[0] or (a[0] == b[0] and a[1] > b[1])


def invariants_sym(g):
    """Same invariants as peakmap.invariants but g = list of (coef, const)."""
    L = len(g)
    n = L + 1
    if L < 2:
        return dict(n=n, m=0, b=0, E=0, S=0, C=0, W=0, B=0, T1=0, T0=0, D0=0,
                    EN=None, peaks=[], new_gaps=[], g=g)
    A = []
    for i in range(1, L):
        if sgt(g[i], g[i - 1]):
            A.append(1)
        elif slt(g[i], g[i - 1]):
            A.append(-1)
        else:
            A.append(0)
    peaks = [p for p in range(1, L - 1) if sgt(g[p], g[p - 1]) and sgt(g[p], g[p + 1])]
    m = len(peaks)
    b = sum(1 for i in range(m - 1) if peaks[i + 1] == peaks[i] + 2)
    is_peak = [False] * L
    for p in peaks:
        is_peak[p] = True
    E = 0
    run = 0
    for i in range(1, L - 1):
        if is_peak[i]:
            if run >= 3:
                E += run - 3
            run = 0
        else:
            run += 1
    if run >= 3:
        E += run - 3
    S = sum(A[i] * A[i + 1] for i in range(len(A) - 1))
    C = sum(1 for i in range(len(A) - 1) if A[i] * A[i + 1] < 0)
    D0 = sum(1 for i in range(len(A) - 1) if A[i] == 0 or A[i + 1] == 0)
    T1 = sum(1 for i in range(len(A) - 1)
             if (A[i] == 1 and A[i + 1] == 0) or (A[i] == 0 and A[i + 1] == -1))
    T0 = sum(1 for i in range(len(A) - 1) if A[i] == 0 and A[i + 1] == 0)
    B = A[0] - A[-1]
    W = 3 - B + 2 * T1 + T0
    EN = S + Fraction(n - 3, 3)
    new_gaps = [tuple(ssum(*x) for x in []) for _ in range(0)]  # placeholder
    new_gaps = []
    for i in range(m - 1):
        acc = (0, 0)
        for k in range(peaks[i], peaks[i + 1]):
            acc = ssum(acc, g[k])
        new_gaps.append(acc)
    return dict(n=n, m=m, b=b, E=E, S=S, C=C, W=W, B=B, T1=T1, T0=T0, D0=D0,
                EN=EN, peaks=peaks, new_gaps=new_gaps, g=g, A=A)


def rounds_sym(g, T):
    out = []
    cur = list(g)
    for _ in range(T + 1):
        st = invariants_sym(cur)
        out.append(st)
        cur = st['new_gaps']
        if not cur:
            break
    return out


# ---------------------------------------------------------------- families
def blocks_sym(seq):
    """seq = list of 4/6; gap values (coef, const) = (1, c) with c in {-2,0,2}."""
    g = []
    for s in seq:
        if s == 4:
            g += [(1, 2), (1, 0), (1, -2), (1, 0)]   # h+2, h, h-2, h
        else:
            g += [(1, 2), (1, 0), (1, 0), (1, 0), (1, -2), (1, 0)]  # h+2,h,h,h,h-2,h
    return g


def F46_sym(j, k):
    half = blocks_sym([4, 6] * j + [4] * (k - j))
    return half + [(1, 2)] + list(reversed(half))


def F4_sym(k):
    half = blocks_sym([4] * k)
    return half + [(1, 2)] + list(reversed(half))


# ---------------------------------------------------------------- real G(N)
def sieve_upto(lim):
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


def gap_list(S):
    return [int(S[i + 1] - S[i]) for i in range(len(S) - 1)]


def rounds_int(g, T):
    out = []
    cur = list(g)
    for _ in range(T + 1):
        st = invariants(cur)
        out.append(st)
        cur = st['new_gaps']
        if not cur:
            break
    return out


def all_cond(c):
    return all(c[k] for k in ('npos', 'U', 'L', 'Sup', 'Slo'))


if __name__ == '__main__':
    print('=== F46(j, k=j+8): exact symbolic rounds (closed forms in j) ===')
    print('  n = 8k+12j+2 = 20j+66;  m = 4j+15;  E = 4j')
    for j in (4, 20, 21, 25):
        k = j + 8
        r = rounds_sym(F46_sym(j, k), 3)
        row0 = r[0]
        row1 = r[1]
        print(f'  j={j} (n={row0["n"]}, m={row0["m"]}, b={row0["b"]}, E={row0["E"]}, S0={row0["S"]}, W0={row0["W"]})')
        print(f'      round0 walls: Sup={5*row0["m"] <= 2*row0["n"]} Slo={row0["n"] <= 5*row0["m"]} '
              f'U={15*row0["b"] <= row0["n"]} L={5*row0["E"]+30 <= row0["n"]}')
        print(f'      round1: n={row1["n"]} m={row1["m"]} b={row1["b"]} E={row1["E"]} S1={row1["S"]} W1={row1["W"]} '
              f'EN1={float(row1["EN"])}')
        dU = 15 * row1["b"] - row1["n"]
        dSup = 5 * row1["m"] - 2 * row1["n"]
        dL = 5 * row1["E"] + 30 - row1["n"]
        dSlo = row1["n"] - 5 * row1["m"]
        print(f'      round1 deficits: U={dU}  S-upper={dSup}  L={dL}  S-lower={dSlo}')
        for t in (2, 3):
            if t < len(r):
                st = r[t]
                print(f'      round{t}: n={st["n"]} m={st["m"]} b={st["b"]} E={st["E"]} '
                      f'Slo={st["n"] <= 5*st["m"]} Sup={5*st["m"] <= 2*st["n"]}')
    # closed-form checks
    print('  closed-form deficits: U\'=26j-75, S-upper\'=2j-40, L\'=80-4j, S-lower\'=25-6j')
    for j in (4, 20, 21, 25):
        print(f'    j={j}: U\'={26*j-75} S-upper\'={2*j-40} L\'={80-4*j} S-lower\'={25-6*j}')

    print()
    print('=== real G(N): round-0 validity vs round-1 (walls) ===')
    primes = sieve_upto(2 ** 20)
    for N in (672, 1560, 2270, 4834, 2 ** 16, 2 ** 18, 2 ** 20):
        S = goldbach_full(N, primes)
        g = gap_list(S)
        r = rounds_int(g, 6)
        r0, r1 = r[0], r[1]
        c0 = walls(r0)
        c1 = walls(r1)
        en0 = float(r0['EN']) if r0['EN'] is not None else float('nan')
        print(f'  N={N}: n0={r0["n"]} m0={r0["m"]} S0={r0["S"]} E_N0/n={en0/r0["n"]:.3f} '
              f'round0 all={all_cond(c0)}')
        print(f'      round1 n={r1["n"]} m={r1["m"]} Sup={c1["Sup"]} Slo={c1["Slo"]} '
              f'U={c1["U"]} L={c1["L"]}')
        # ratio per round
        ratios = [st['m'] / st['n'] if st['n'] else float('nan') for st in r]
        print(f'      m_t/n_t rounds = ' + ' '.join(f'{x:.2f}' for x in ratios[:6]))
