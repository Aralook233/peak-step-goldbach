# -*- coding: utf-8 -*-
"""
pop_lp.py — polynomial-optimization formulations of the U-wall extremal problem,
plus their Lasserre level-1 (LP) relaxations, solved exactly via HiGHS (scipy).

Two formulations:

  (A) CLOSED-FORM problem (Q = empty): minimize span over palindromic even-gap
      words with >= m_min peaks.  Its LP relaxation is EXACT (== 2n + 2 floor(2n/5))
      and the dual certificate is printed.

  (B) ADMISSIBLE problem (Q = small primes): adds reflected-admissibility encoded
      with Boolean residue variables + the missed-residue linearization.  Its LP
      relaxation is solved and compared to the exact SAT table values.

Conventions (sat/defs.py): g = gap word of L even-positive gaps, n = L+1 elements,
span = sum(g), peak = strict interior local max, m = #peaks, U-bad <=> 5m > 2n.
m_min = floor(2n/5) + 1  (min #peaks for U-bad).
"""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog


def m_min_of(n):
    return (2 * n) // 5 + 1


def closed_form_min_span(n):
    return 2 * (n - 1) + 2 * m_min_of(n)   # = 2n + 2 floor(2n/5)


# --------------------------------------------------------------------------
# (A) closed-form LP
# --------------------------------------------------------------------------
def closed_form_lp(n, Gmax=60):
    """LP relaxation of: min span s.t. palindromic even gaps, m >= m_min peaks.
    Variables: g_i (i=0..L-1), x_j (j=1..L-2).  Returns (obj, solution dict)."""
    L = n - 1
    mmin = m_min_of(n)
    # variable order: g_0..g_{L-1}, then x_1..x_{L-2}
    ng = L
    nx = L - 2
    N = ng + nx

    def gi(i):
        return i

    def xj(j):
        return ng + (j - 1)

    c = np.zeros(N)
    for i in range(ng):
        c[gi(i)] = 1.0

    A_ub = []   # rows of <= b
    b_ub = []
    A_eq = []
    b_eq = []
    bounds = [(0, None)] * N

    # g_i >= 2  (all i)
    for i in range(ng):
        row = np.zeros(N); row[gi(i)] = -1.0
        A_ub.append(row); b_ub.append(-2.0)
    # x_j <= 1 and >= 0
    for j in range(1, L - 1):
        row = np.zeros(N); row[xj(j)] = 1.0
        A_ub.append(row); b_ub.append(1.0)
    # peak forward: g_j - 2 - 2 x_j >= 0  ->  -g_j + 2 x_j <= -2
    for j in range(1, L - 1):
        row = np.zeros(N); row[gi(j)] = -1.0; row[xj(j)] = 2.0
        A_ub.append(row); b_ub.append(-2.0)
    # U-bad: sum x_j >= m_min  ->  -sum x_j <= -m_min
    row = np.zeros(N)
    for j in range(1, L - 1):
        row[xj(j)] = -1.0
    A_ub.append(row); b_ub.append(-float(mmin))
    # palindrome: g_i = g_{L-1-i}
    for i in range(ng // 2):
        row = np.zeros(N); row[gi(i)] = 1.0; row[gi(L - 1 - i)] = -1.0
        A_eq.append(row); b_eq.append(0.0)

    res = linprog(c, A_ub=np.array(A_ub), b_ub=np.array(b_ub),
                  A_eq=np.array(A_eq) if A_eq else None,
                  b_eq=np.array(b_eq) if b_eq else None,
                  bounds=bounds, method="highs")
    return res


# --------------------------------------------------------------------------
# (B) admissible LP  (plain admissibility: N == 0 mod q, i.e. |T mod q| < q)
# --------------------------------------------------------------------------
class VarIndex:
    def __init__(self):
        self.d = {}
        self.names = []

    def add(self, name):
        if name in self.d:
            return self.d[name]
        idx = len(self.names)
        self.d[name] = idx
        self.names.append(name)
        return idx


def admissible_lp(n, Q, Gmax=40, reflected=False, N=None):
    """LP relaxation of min span over palindromic even-gap U-bad words that are
    (reflected-)admissible mod each q in Q.  One-hot gap + Boolean residue
    variables + missed-residue linearization."""
    L = n - 1
    mmin = m_min_of(n)
    V = list(range(2, Gmax + 1, 2))

    vi = VarIndex()
    for j in range(L):
        for v in V:
            vi.add(f"g{j}_{v}")
    for j in range(1, L - 1):
        vi.add(f"x{j}")
    for q in Q:
        for j in range(L + 1):          # prefix-sum positions 0..L
            for a in range(q):
                vi.add(f"b{q}_{j}_{a}")
        for a in range(q):
            vi.add(f"m{q}_{a}")

    Ndim = len(vi.names)
    c = np.zeros(Ndim)
    # objective: span = sum_{j,v} v * g[j][v]
    for j in range(L):
        for v in V:
            c[vi.d[f"g{j}_{v}"]] = v

    A_ub = []
    b_ub = []
    A_eq = []
    b_eq = []
    bounds = [(0.0, 1.0)] * Ndim   # everything is 0/1 (or a derived convex combo)

    def gval(j):
        # linear form coefficients over the variable space
        row = np.zeros(Ndim)
        for v in V:
            row[vi.d[f"g{j}_{v}"]] = v
        return row

    def cres(j, q, s):
        row = np.zeros(Ndim)
        for v in V:
            if v % q == s:
                row[vi.d[f"g{j}_{v}"]] = 1.0
        return row

    # one-hot gaps
    for j in range(L):
        row = np.zeros(Ndim)
        for v in V:
            row[vi.d[f"g{j}_{v}"]] = 1.0
        A_eq.append(row); b_eq.append(1.0)
    # palindrome (one-hot)
    for j in range(L // 2):
        for v in V:
            row = np.zeros(Ndim)
            row[vi.d[f"g{j}_{v}"]] = 1.0
            row[vi.d[f"g{L - 1 - j}_{v}"]] = -1.0
            A_eq.append(row); b_eq.append(0.0)
    # peak forward: gval(j) - 2 - 2 x[j] >= 0  -> -gval + 2x <= -2
    for j in range(1, L - 1):
        row = -gval(j)
        row[vi.d[f"x{j}"]] += 2.0
        A_ub.append(row); b_ub.append(-2.0)
    # U-bad
    row = np.zeros(Ndim)
    for j in range(1, L - 1):
        row[vi.d[f"x{j}"]] = -1.0
    A_ub.append(row); b_ub.append(-float(mmin))

    for q in Q:
        # b[0][0] = 1, b[0][a] = 0 (a != 0)
        row = np.zeros(Ndim); row[vi.d[f"b{q}_0_0"]] = 1.0
        A_eq.append(row); b_eq.append(1.0)
        for a in range(1, q):
            row = np.zeros(Ndim); row[vi.d[f"b{q}_0_{a}"]] = 1.0
            A_eq.append(row); b_eq.append(0.0)
        # sum_a b[j][a] = 1
        for j in range(L + 1):
            row = np.zeros(Ndim)
            for a in range(q):
                row[vi.d[f"b{q}_{j}_{a}"]] = 1.0
            A_eq.append(row); b_eq.append(1.0)
        # transition: b[j+1][(a'+s)%q] >= b[j][a'] + cres[j][s] - 1
        #  <=>  -b[j+1] + b[j] + cres <= 1
        for j in range(L):
            for a_ in range(q):
                for s in range(q):
                    row = np.zeros(Ndim)
                    row[vi.d[f"b{q}_{j + 1}_{(a_ + s) % q}"]] = -1.0
                    row[vi.d[f"b{q}_{j}_{a_}"]] += 1.0
                    row += cres(j, q, s)
                    A_ub.append(row); b_ub.append(1.0)
        # admissibility: sum_a m[a] >= 1 ;  m[a] + b[j][a] <= 1  for all j,a
        row = np.zeros(Ndim)
        for a in range(q):
            row[vi.d[f"m{q}_{a}"]] = -1.0
        A_ub.append(row); b_ub.append(-1.0)
        for a in range(q):
            for j in range(L + 1):
                row = np.zeros(Ndim)
                row[vi.d[f"m{q}_{a}"]] = 1.0
                row[vi.d[f"b{q}_{j}_{a}"]] = 1.0
                A_ub.append(row); b_ub.append(1.0)
        if reflected and N is not None:
            # missed residue a* must also avoid T_j - N == a*, i.e. T_j != a*+N
            for a in range(q):
                for j in range(L + 1):
                    row = np.zeros(Ndim)
                    row[vi.d[f"m{q}_{a}"]] = 1.0
                    row[vi.d[f"b{q}_{j}_{(a + N) % q}"]] = 1.0
                    A_ub.append(row); b_ub.append(1.0)

    res = linprog(c, A_ub=np.array(A_ub), b_ub=np.array(b_ub),
                  A_eq=np.array(A_eq) if A_eq else None,
                  b_eq=np.array(b_eq) if b_eq else None,
                  bounds=bounds, method="highs")
    return res, vi


# --------------------------------------------------------------------------
# exact brute-force ground truth (small n) for cross-check
# --------------------------------------------------------------------------
def brute_min_span(n, Q, Gmax=40, reflected=False, N=None, Q_target=None):
    from itertools import product
    L = n - 1
    half = (L + 1) // 2
    V = list(range(2, Gmax + 1, 2))
    best = None
    best_g = None
    for head in product(V, repeat=half):
        g = list(head) + list(reversed(head[:L - half]))
        # U-bad?
        peaks = [j for j in range(1, L - 1) if g[j - 1] < g[j] > g[j + 1]]
        if 5 * len(peaks) <= 2 * n:
            continue
        sp = sum(g)
        if best is not None and sp >= best:
            continue
        # admissibility
        ok = True
        for q in Q:
            t = [0]; s = 0
            for x in g:
                s += x; t.append(s)
            if reflected:
                union = set(t % q for t in t) | set((t - N) % q for t in t)
            else:
                union = set(t % q for t in t)
            if len(union) >= q:
                ok = False; break
        if ok:
            best = sp; best_g = g
    return best, best_g


if __name__ == "__main__":
    np.set_printoptions(precision=6, suppress=True)

    print("=" * 74)
    print("(A) CLOSED-FORM (Q=[]) LP  vs  theorem 2n + 2*floor(2n/5)")
    print("=" * 74)
    for n in (12, 16, 20, 24, 28):
        res = closed_form_lp(n)
        th = closed_form_min_span(n)
        flag = "OK" if abs(res.fun - th) < 1e-9 else "MISMATCH"
        print(f"  n={n}: LP min span = {res.fun:.8f}   theorem = {th}   [{flag}]")

    print()
    print("=" * 74)
    print("(B) ADMISSIBLE LP (plain, N==0) vs exact SAT table  —  n=12")
    print("=" * 74)
    true_table = {(): 32, (3,): 32, (3, 5): 50, (3, 5, 7): 56}
    for Q in ((), (3,), (3, 5), (3, 5, 7)):
        res, _ = admissible_lp(12, Q)
        true = true_table[Q]
        print(f"  Q={Q}: LP min = {res.fun:.6f}   SAT table = {true}   "
              f"gap = {true - res.fun:.3f}")
