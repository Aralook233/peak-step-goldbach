# -*- coding: utf-8 -*-
"""route1_verify2.py — supplementary certificates for route 1."""
import json
import numpy as np
from itertools import product
import sys
sys.path.insert(0, r"F:\GoldBach\hpe_work\route1")
from route1_verify import (sieve_upto, goldbach_full, gap_stats, walls,
                           alternation_seq, unimodal_seq, dp_palindromic)

LIM = 1 << 20
primes = sieve_upto(LIM)

# ---- census structure
with open(r"F:\GoldBach\hpe_work\compute\failures_1e6.json") as fh:
    census = json.load(fh)
ts = {}
ns = []
Nmaxc = 0
for row in census:
    ts[row['t']] = ts.get(row['t'], 0) + 1
    ns.append(row['n'])
    Nmaxc = max(Nmaxc, row['N'])
print(f"[census] rows={len(census)}, t-dist={ts}, n-max={max(ns)}, N-max={Nmaxc}")
n126 = sum(1 for r in census if r['n'] <= 126)
print(f"[census] rows with n<=126: {n126}/{len(census)}")

# ---- tie-free DP: gaps in {2,...,M}, no ties (all d nonzero)
def dp_tiefree(M, k):
    vals = list(range(2, M + 1, 2))
    best_min = (10 ** 9, None)
    best_max = (-10 ** 9, None)
    tot = 0
    for half in product(vals, repeat=k):
        g = np.array(list(half) + list(half[-2::-1]), dtype=np.int64)
        if np.any(g[1:] == g[:-1]):
            continue  # tie anywhere (incl. middle pair)
        st = gap_stats(g)
        tot += 1
        if st['S'] < best_min[0]:
            best_min = (st['S'], g.copy())
        if st['S'] > best_max[0]:
            best_max = (st['S'], g.copy())
    return best_min, best_max, tot

print("\n[tie-free DP] palindromic, no ties, gaps in [2,M]:")
for M in [4, 6, 8, 10]:
    for k in [6, 8]:
        (mn, mng), (mx, mxg), tot = dp_tiefree(M, k)
        n = 2 * k
        print(f"  M={M:2d} n={n:2d} #seq={tot:7d} minS={mn:4d} maxS={mx:4d} "
              f"L-wall={n/5 - 1:.1f}")
        if M == 8 and k == 8:
            print(f"      tie-free M=8 argmax: {list(mxg)}")
        if M == 6 and k == 8:
            print(f"      tie-free M=6 argmax: {list(mxg)}")

# ---- sawtooth L-violator with maxgap <= 990 (data maxgap at 2^20)
def sawtooth(k, R):
    """triangle-wave half of period 2R, amplitudes up to 2R; full palindrome."""
    half = []
    for j in range(1, k + 1):
        v = j % (2 * R)
        half.append(2 + 2 * min(v, 2 * R - v))
    g = np.array(half + half[-2::-1], dtype=np.int64)
    return g

k20 = 8478 // 2
for R in [400, 494]:
    g = sawtooth(k20, R)
    st = gap_stats(g)
    w = walls(st)
    print(f"\n[sawtooth R={R}] n={st['n']} maxgap={g.max()} S={st['S']} "
          f"C={st['C']} D0={st['D0']}  U={w['U']} L(S<={w['wallL']:.1f})={w['L']}")

# ---- parity corollary S == -1_{d_k != 0} (mod 2) on real data sweep
bad = 0
for N in range(64, 60000, 2):
    s = goldbach_full(N, primes)
    if len(s) == 0:
        continue
    g = np.diff(s).astype(np.int64)
    k = len(s) // 2
    dk = int(g[k] - g[k - 1])
    st = gap_stats(g)
    if (st['S'] % 2) != (0 if dk == 0 else 1):
        bad += 1
print(f"\n[parity] S mod 2 == 1_{{d_k != 0}} violations on [64,60000): {bad}")

# ---- maxgap threshold counts on real data
cnt6 = cnt990 = cnt2 = 0
tot = 0
for N in range(64, 120000, 2):
    s = goldbach_full(N, primes)
    if len(s) == 0:
        continue
    g = np.diff(s).astype(np.int64)
    tot += 1
    if g.max() <= 6: cnt6 += 1
    if g.max() <= 990: cnt990 += 1
    if g.max() <= 2: cnt2 += 1
print(f"[maxgap] N in [64,120000): {tot} with n>=1; maxgap<=2: {cnt2}, "
      f"maxgap<=6: {cnt6}, maxgap<=990: {cnt990}")

# ---- two-statistic condition M11 <= -0.5*V11: data-true but insufficient
def M11V(g):
    n = len(g) + 1
    d = np.zeros(n - 2, dtype=np.int64)
    for i in range(1, n - 1):
        d[i - 1] = g[i] - g[i - 1]
    M = int((d[:-1] * d[1:]).sum())
    V = int((np.abs(d[:-1]) * np.abs(d[1:])).sum())
    return M, V

# data
s20 = goldbach_full(1 << 20, primes)
g20 = np.diff(s20).astype(np.int64)
Md, Vd = M11V(g20)
print(f"\n[M/V] 2^20 data: M11={Md}, V11={Vd}, M/V={Md/Vd:.4f}")

# violator for U: alternation amplitude 2 -> M/V = -1, S = -(n-3)
gA = alternation_seq(8478 // 2)
MA, VA = M11V(gA)
stA = gap_stats(gA)
print(f"[M/V] alternation: M11={MA} V11={VA} M/V={MA/VA:.4f} S={stA['S']} "
      f"U={walls(stA)['U']}  (M<=-0.5V holds, U violated)")

# violator for L: unimodal with mirrored huge opposite-sign pairs (palindromic)
def unimodal_huge(k, a, jpos):
    g = list(range(2, 2 * k + 1, 2)) + list(range(2 * k - 2, 1, -2))
    g = np.array(g, dtype=np.int64)          # length 2k-1, palindromic
    g[jpos] = 2 + a
    g[2 * k - 2 - jpos] = 2 + a              # mirrored injection (index mirror)
    return g

k = 50
a = 10 ** 5
gU = unimodal_huge(k, a, k // 2)
MU, VU = M11V(gU)
stU = gap_stats(gU)
print(f"[M/V] unimodal+huge pairs: M11={MU} V11={VU} M/V={MU/VU:.4f} S={stU['S']} "
      f"n={stU['n']} pal={np.all(gU==gU[::-1])} "
      f"L(S<={walls(stU)['wallL']:.1f})={walls(stU)['L']}  "
      f"(M<=-0.5V holds, L violated)")

# ---- own exhaustive failure sweep: all even N in [64, X] at t=0
print("\n[own failure sweep] all even N, t=0:")
for X in [120000, 200000]:
    up = lo = 0
    up30 = lo30 = 0
    upN, loN, loN30, upN30 = [], [], [], []
    for N in range(64, X, 2):
        s = goldbach_full(N, primes)
        if len(s) == 0:
            continue
        g = np.diff(s).astype(np.int64)
        st = gap_stats(g)
        if 5 * st['m'] > 2 * st['n']:
            up += 1
            upN.append(N)
            if st['n'] >= 30:
                up30 += 1
                upN30.append(N)
        if 5 * st['m'] < st['n']:
            lo += 1
            loN.append(N)
            if st['n'] >= 30:
                lo30 += 1
                loN30.append(N)
    print(f"  N in [64,{X}): upper-fails={up} (n>=30: {up30} {upN30}), "
          f"lower-fails={lo} (n>=30: {lo30})")
    print(f"    lower-fail N's with n>=30: {loN30}")
    print(f"    lower-fail N's (all): {loN}")
# M13/V13, M31/V31 on data
d = np.diff(s20).astype(np.int64)
dd = np.diff(d).astype(np.int64)  # not needed
darr = np.zeros(len(s20) - 2, dtype=np.int64)
for i in range(1, len(s20) - 1):
    darr[i - 1] = d[i] - d[i - 1]
M13 = int((darr[:-1] * darr[1:] ** 3).sum())
V13 = int((np.abs(darr[:-1]) * np.abs(darr[1:]) ** 3).sum())
M31 = int((darr[:-1] ** 3 * darr[1:]).sum())
V31 = int((np.abs(darr[:-1]) ** 3 * np.abs(darr[1:])).sum())
print(f"[M/V] 2^20 data: M13/V13={M13/V13:.4f}, M31/V31={M31/V31:.4f}")

# ---- verify exact formulas S_alt = -(n-3)+D0 and S_uni = n-5-D0+2*1_{d_k=0}
def resignings_check(g):
    n = len(g) + 1
    k = n // 2
    d = np.zeros(n - 2, dtype=np.int64)
    for i in range(1, n - 1):
        d[i - 1] = g[i] - g[i - 1]
    c = np.abs(d).astype(np.int64)
    dalt = np.zeros(n - 2, dtype=np.int64)
    duni = np.zeros(n - 2, dtype=np.int64)
    for j in range(2, n):
        idx = j - 2
        dalt[idx] = c[idx] * (1 if (j % 2 == 0) else -1)
        duni[idx] = c[idx] if j <= k else -c[idx]
    def integrate(dd):
        cum = np.concatenate(([0], np.cumsum(dd)))
        shift = 2 - int(cum.min())
        shift += shift % 2
        return cum + shift
    return integrate(dalt).astype(np.int64), integrate(duni).astype(np.int64)

ok_alt = ok_uni = 0
cnt = 0
for N in range(64, 60000, 2):
    s = goldbach_full(N, primes)
    if len(s) == 0:
        continue
    g = np.diff(s).astype(np.int64)
    st = gap_stats(g)
    k = len(s) // 2
    dk = int(g[k] - g[k - 1])
    gA2, gU2 = resignings_check(g)
    stA2, stU2 = gap_stats(gA2), gap_stats(gU2)
    if stA2['S'] != -(st['n'] - 3) + st['D0']:
        ok_alt += 1
    if stU2['S'] != st['n'] - 5 - st['D0'] + 2 * (1 if dk == 0 else 0):
        ok_uni += 1
    cnt += 1
print(f"\n[resign formulas] checked {cnt} N in [64,60000): "
      f"S_alt formula violations {ok_alt}, S_uni formula violations {ok_uni}")
