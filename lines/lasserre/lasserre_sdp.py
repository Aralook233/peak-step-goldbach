# -*- coding: utf-8 -*-
"""
lasserre_sdp.py — proper Lasserre level-1 (Shor + 0/1) SDP relaxation of the
U-wall admissible extremal problem, via cvxpy/Clarabel.

Level-1 moment matrix M = [[1, y^T],[y, Y]] (indexed by {1} U {x_i}),
with the 0/1 constraint Y_ii = y_i.  Linear problem constraints are imposed on
first moments; the quadratic walk-transition is imposed exactly on the second
moment (Y), which is the honest level-1 statement (stronger than the crude LP
linearization in pop_lp.py).

The transition    b[j+1][(a'+s)%q]  >=  b[j][a'] * cres[j][s]
linearizes at level 1 to
    y[ b[j+1][(a'+s)%q] ]  >=  sum_{v: v%q==s}  Y[ b[j][a'] , g[j][v] ].
"""
import cvxpy as cp
import numpy as np
from pop_lp import VarIndex, m_min_of


def admissible_lasserre1(n, Q, Gmax=12):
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
        for j in range(L + 1):
            for a in range(q):
                vi.add(f"b{q}_{j}_{a}")
        for a in range(q):
            vi.add(f"m{q}_{a}")

    Ndim = len(vi.names)
    y = cp.Variable(Ndim)
    Y = cp.Variable((Ndim, Ndim), symmetric=True)

    cons = []
    # moment matrix PSD + 0/1
    M = cp.bmat([[np.array([[1.0]]), cp.reshape(y, (1, Ndim))],
                 [cp.reshape(y, (Ndim, 1)), Y]])
    cons.append(M >> 0)
    cons.append(cp.diag(Y) == y)          # x_i^2 = x_i
    cons.append(y >= 0)
    cons.append(y <= 1)

    def yg(j, v):
        return y[vi.d[f"g{j}_{v}"]]
    def yb(q, j, a):
        return y[vi.d[f"b{q}_{j}_{a}"]]
    def ym(q, a):
        return y[vi.d[f"m{q}_{a}"]]
    def yx(j):
        return y[vi.d[f"x{j}"]]

    # one-hot gaps
    for j in range(L):
        cons.append(cp.sum([yg(j, v) for v in V]) == 1.0)
    # palindrome
    for j in range(L // 2):
        for v in V:
            cons.append(yg(j, v) == yg(L - 1 - j, v))
    # peak forward: sum_v v*g[j][v] - 2 - 2 x[j] >= 0
    for j in range(1, L - 1):
        gval = cp.sum([v * yg(j, v) for v in V])
        cons.append(gval - 2.0 - 2.0 * yx(j) >= 0)
    # U-bad
    cons.append(cp.sum([yx(j) for j in range(1, L - 1)]) >= float(mmin))

    for q in Q:
        # b[0] init
        cons.append(yb(q, 0, 0) == 1.0)
        for a in range(1, q):
            cons.append(yb(q, 0, a) == 0.0)
        # sum_a b[j][a] = 1
        for j in range(L + 1):
            cons.append(cp.sum([yb(q, j, a) for a in range(q)]) == 1.0)
        # walk transition (level-1 exact, via second moments)
        for j in range(L):
            for a_ in range(q):
                for s in range(q):
                    tgt = yb(q, j + 1, (a_ + s) % q)
                    rhs = cp.sum([Y[vi.d[f"b{q}_{j}_{a_}"], vi.d[f"g{j}_{v}"]]
                                  for v in V if v % q == s])
                    cons.append(tgt >= rhs)
        # admissibility: sum_a m[a] >= 1 ;  m[a] + b[j][a] <= 1
        cons.append(cp.sum([ym(q, a) for a in range(q)]) >= 1.0)
        for a in range(q):
            for j in range(L + 1):
                cons.append(ym(q, a) + yb(q, j, a) <= 1.0)

    obj = cp.Minimize(cp.sum([v * yg(j, v) for j in range(L) for v in V]))
    prob = cp.Problem(obj, cons)
    prob.solve(solver=cp.SCS, verbose=False, eps=1e-7, max_iters=200000)
    return prob.value, prob.status, y, Ndim


if __name__ == "__main__":
    true_table = {(): 32, (3,): 32, (3, 5): 50, (3, 5, 7): 56}
    print("Lasserre level-1 SDP (exact quadratic transition), n=12, plain admissibility")
    for Q in ((), (3,), (3, 5), (3, 5, 7)):
        val, st, y, N = admissible_lasserre1(12, Q)
        print(f"  Q={Q}: level-1 SDP bound = {val:.6f}   SAT table = {true_table[Q]}"
              f"   gap = {true_table[Q] - val:.3f}   [{st}, {N} vars]")
