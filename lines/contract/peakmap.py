# -*- coding: utf-8 -*-
"""
peakmap.py -- shared exact engine for the hpe-contract study (TV-stability of
the peak map).  Self-contained; conventions verified against
F:\\GoldBach\\hpe_work\\propagation\\attack.py (left-endpoint step operator)
and the desk identities of F:\\GoldBach\\hpe_work\\newtool\\REPORT.md (Thm 4).

Definitions
-----------
Gap list g of length L = n-1 (n elements).  Strict peak at 0-based interior
gap index j (1 <= j <= L-2)  <=>  g[j-1] < g[j] > g[j+1]
                            <=>  d[j] > 0 > d[j+1],  d[j] = g[j]-g[j-1].
Step (one shot): keep left endpoints of peak gaps; new gaps =
sum(g[p_i : p_{i+1}]) between consecutive peak gaps.

Invariants:  n, m = #peaks, b = # peak pairs at distance 2,
E = sum((run_len-3)_+) over maximal runs of non-peak interior gaps,
A = sign(d) (ties -> 0), S = sum_i A_i A_{i+1} over interior d-pairs,
C = m + m_v = # turning points, W = 3 - B + 2*T1 + T0  (B = A[0]-A[-1]).

Thm 4 (desk, verified 0 violations there; re-verified here):
    5m <= 2n  <=>  S >= -3n/5 - W        (S-upper wall)
    5m >= n   <=>  S <=  n/5 - W         (S-lower wall)
Eulerian model: S_model = -(n-3)/3 (rank symmetry of iid gaps), so
    E_N := S + (n-3)/3  >=  -(4n/15 + 1 + W)   (U side)
    E_N                <=   (8n/15 - 1 - W)    (L side)
"""
from fractions import Fraction


def step_gaps(g):
    """One shot of the peak map on a gap list. Returns new gap list."""
    L = len(g)
    peaks = [p for p in range(1, L - 1) if g[p - 1] < g[p] > g[p + 1]]
    return [sum(g[peaks[i]:peaks[i + 1]]) for i in range(len(peaks) - 1)]


def step_elements(S):
    """Element version (kept = left endpoints of strict peak gaps)."""
    if len(S) < 3:
        return S[:0]
    g = [S[i + 1] - S[i] for i in range(len(S) - 1)]
    peaks = [p for p in range(1, len(g) - 1) if g[p - 1] < g[p] > g[p + 1]]
    return [S[p] for p in peaks]


def invariants(g):
    """Full invariant record of a gap list g (length L = n-1)."""
    L = len(g)
    n = L + 1
    if L < 2:
        return dict(n=n, m=0, b=0, E=0, S=0, C=0, W=0, B=0, T1=0, T0=0,
                    D0=0, EN=None, ties=0, peaks=[], new_gaps=[], g=g)
    d = [g[i] - g[i - 1] for i in range(1, L)]
    A = [1 if x > 0 else (-1 if x < 0 else 0) for x in d]
    peaks = [p for p in range(1, L - 1) if g[p - 1] < g[p] > g[p + 1]]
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
    # sign autocorrelation S = sum A_i A_{i+1} over d-indices (0-based in d):
    S = sum(A[i] * A[i + 1] for i in range(len(A) - 1))
    # turning points: C = #(A_i != 0 and A_{i+1} != 0 and A_i A_{i+1} < 0)
    C = sum(1 for i in range(len(A) - 1) if A[i] * A[i + 1] < 0)
    m_v = sum(1 for i in range(len(A) - 1) if A[i] < 0 < A[i + 1])
    # desk tie counts (pair-level, dfpeak.py convention):
    #   D0 = # adjacent A-pairs with at least one zero
    #   T1 = #(A_i=+1,A_{i+1}=0) + #(A_i=0,A_{i+1}=-1)   (asymmetric)
    #   T0 = #(A_i=0,A_{i+1}=0)
    D0 = sum(1 for i in range(len(A) - 1) if A[i] == 0 or A[i + 1] == 0)
    T1 = sum(1 for i in range(len(A) - 1)
             if (A[i] == 1 and A[i + 1] == 0) or (A[i] == 0 and A[i + 1] == -1))
    T0 = sum(1 for i in range(len(A) - 1) if A[i] == 0 and A[i + 1] == 0)
    B = (A[0] - A[-1]) if A else 0
    W = 3 - B + 2 * T1 + T0
    EN = (S + Fraction(n - 3, 3)) if n >= 2 else None
    zero_d = sum(1 for x in d if x == 0)   # # d==0 (NOT the desk D0)
    new_gaps = [sum(g[peaks[i]:peaks[i + 1]]) for i in range(m - 1)]
    return dict(n=n, m=m, b=b, E=E, S=S, C=C, W=W, B=B, T1=T1, T0=T0, D0=D0,
                EN=EN, ties=zero_d, peaks=peaks, new_gaps=new_gaps, g=g, d=d, A=A)


def walls(st):
    """Round conditions on an invariant record (desk + HpeInput forms)."""
    n, m, b, E, S, W = st['n'], st['m'], st['b'], st['E'], st['S'], st['W']
    out = dict(
        npos=(n > 0),
        U=(15 * b <= n),          # HpeInput clause 2
        L=(5 * E + 30 <= n),      # HpeInput clause 3
        Sup=(5 * m <= 2 * n),     # S-upper wall (5m <= 2n)
        Slo=(n <= 5 * m),         # S-lower wall (5m >= n)
        SupS=(S >= -3 * n / 5 - W) if n else False,   # S-form upper
        SloS=(S <= n / 5 - W) if n else False,        # S-form lower
    )
    return out


def all_conds(st):
    c = walls(st)
    return all(c[k] for k in ('npos', 'U', 'L', 'Sup', 'Slo'))


def rounds(g, T):
    """Iterate the peak map T times; return list of invariant records."""
    out = []
    cur = list(g)
    for _ in range(T + 1):
        st = invariants(cur)
        out.append(st)
        cur = st['new_gaps']
        if not cur:
            break
    return out


def self_test():
    # WITNESS from propagation/attack.py
    W = [2, 4, 2, 2, 12, 2, 2, 4, 2, 2, 12, 2, 2, 4, 2, 2, 12, 2,
         2, 4, 2, 2, 4, 2, 2, 4, 2, 2, 4, 2]
    st = invariants(W)
    assert st['n'] == 31 and st['m'] == 10 and st['b'] == 0 and st['E'] == 0, st
    assert st['new_gaps'] == [8, 16, 8, 16, 8, 16, 8, 8, 8], st['new_gaps']
    st1 = invariants(st['new_gaps'])
    assert st1['n'] == 10 and st1['m'] == 3 and st1['b'] == 2 and st1['E'] == 0, st1
    c0, c1 = walls(st), walls(st1)
    assert c0['U'] and c0['L'] and c0['Sup'] and c0['Slo'] and c0['npos']
    assert not c1['U'] and not c1['L'], (c0, c1)
    # G(24) = [2,4,2,4,2]
    g24 = invariants([2, 4, 2, 4, 2])
    c24 = walls(g24)
    assert c24['Sup'] and c24['Slo'] and not walls(invariants(g24['new_gaps']))['Slo']
    # Thm 4 equivalence + I11 on random even gap lists (check battery B)
    import random
    random.seed(20261221)
    for _ in range(20000):
        L = random.randint(4, 40)
        g = [random.choice([2, 4, 6, 8, 10]) for _ in range(L)]
        st = invariants(g)
        n, S, W = st['n'], st['S'], st['W']
        # Thm4: 5m<=2n <=> S >= -3n/5 - W ;  5m>=n <=> S <= n/5 - W
        lhs1 = (5 * st['m'] <= 2 * n)
        rhs1 = (S >= -3 * n / 5 - W)
        lhs2 = (5 * st['m'] >= n)
        rhs2 = (S <= n / 5 - W)
        assert lhs1 == rhs1, (g, st, lhs1, rhs1)
        assert lhs2 == rhs2, (g, st, lhs2, rhs2)
        # I11: 2C = (n-3) - D0 - S
        assert 2 * st['C'] == (n - 3) - st['D0'] - S, (g, st)
        # I4: m = C/2 + (B + D0 - 2T1 - T0)/4
        assert st['m'] == st['C'] / 2 + (st['B'] + st['D0'] - 2 * st['T1'] - st['T0']) / 4, (g, st)
    print('self_test OK (WITNESS, G(24), Thm4/I11 on 20k random lists)')


if __name__ == '__main__':
    self_test()
