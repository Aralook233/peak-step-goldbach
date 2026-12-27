"""Verify the exact combinatorial reductions of the two one-round inequalities
   of L-goldbach-hpe18v-peaks, on (i) random gap sequences, (ii) real G(N).

Notation: S = {x_1<...<x_n}, gaps g_1..g_{n-1} (0-based g[0..L-1], L=n-1).
Interior gap positions p in [1, L-2] (0-based).  Peak at p iff
g[p-1] < g[p] > g[p+1] (strict).  m = #peaks.

Components: peaks linked when their positions differ by exactly 2.
  c = #components, i = #size-1 (isolated), r = #size>=2, sizes s_j,
  b = sum(s_j - 1) = # pairs of peaks at distance 2 = # alternating 5-gap windows.

Non-peak runs: maximal runs of consecutive p in [1,L-2] with no peak.
  R = #runs, lengths ell_k, E = sum max(ell-3,0), lam = sum_{ell<=2}(3-ell).

Identities to verify (pure combinatorics):
  (I1) m = c + b
  (I2) i + sum(2*s_j + 1) <= L          [zigzag gap-intervals disjoint]
  (I3) c <= (L-3)//3 + 1
  (I4) 5m > 2n  <=>  b > 2n/5 - c       [exact]
  (I5) b <= n//15  ==>  5m <= 2n        [sufficient, exact]
  (I6) n - 3 - m = 3R + E - lam         [exact; n-3 interior peak positions]
  (I7) E >= n - 4m - 6                  [exact consequence]
  (I8) 5m < n  <=>  3R + E - lam > 4n/5 - 3   [exact]
  (I9) 5m < n  ==>  E >= n/5 - 5.2      [sharp necessary form]
  (I9b) E <= n/5 - 6  ==>  5m >= n      [clean sufficient, exact]
  (I10) CorU: 5m > 2n ==> b >= 1
  (I11) CorL: n >= 30 and 5m < n ==> max run >= 4

Model (Eulerian/exchangeable) predictions to confirm by Monte Carlo:
  E[m] = (L-2)/3 ;  E[b] ~ (n-5)/10 ;  E[E] ~ 0.59 n
"""
import numpy as np
import time

rng = np.random.default_rng(20261220)


def analyze(elems):
    g = np.diff(np.asarray(elems, dtype=np.int64))
    L = len(g)
    n = len(elems)
    if L < 3:
        return dict(n=n, m=0, c=0, i=0, r=0, b=0, R=0, E=0, lam=0, maxrun=0,
                    span_check=0, L=L)
    pk = (g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])          # positions 1..L-2
    pos = np.nonzero(pk)[0] + 1
    m = len(pos)
    c, i, r, b = 0, 0, 0, 0
    span_check = 0
    j = 0
    while j < m:
        k = j
        while k + 1 < m and pos[k + 1] == pos[k] + 2:
            k += 1
        s = k - j + 1
        c += 1
        if s == 1:
            i += 1
            span_check += 1
        else:
            r += 1
            b += s - 1
            span_check += 2 * s + 1
        j = k + 1
    # non-peak runs over positions 1..L-2
    R, E, lam, maxrun = 0, 0, 0, 0
    p = 1
    while p <= L - 2:
        if pk[p - 1]:
            p += 1
            continue
        q = p
        while q <= L - 2 and not pk[q - 1]:
            q += 1
        ell = q - p
        R += 1
        maxrun = max(maxrun, ell)
        if ell > 3:
            E += ell - 3
        else:
            lam += 3 - ell
        p = q
    return dict(n=n, m=m, c=c, i=i, r=r, b=b, R=R, E=E, lam=lam,
                maxrun=maxrun, span_check=span_check, L=L)


def check(res, stats):
    n, m, c, i, r, b, R, E, lam, L = (res[k] for k in
                                      "n m c i r b R E lam L".split())
    stats["instances"] += 1
    if m != c + b:
        stats["I1_viol"] += 1
    if res["span_check"] > L:
        stats["I2_viol"] += 1
    if c > (L - 3) // 3 + 1:
        stats["I3_viol"] += 1
    if (5 * m > 2 * n) != (b > 2 * n / 5 - c):
        stats["I4_viol"] += 1
    if b <= n // 15 and 5 * m > 2 * n:
        stats["I5_viol"] += 1
    if n - 3 - m != 3 * R + E - lam:
        stats["I6_viol"] += 1
    if E < n - 4 * m - 6:
        stats["I7_viol"] += 1
    if (5 * m < n) != (3 * R + E - lam > 4 * n / 5 - 3):
        stats["I8_viol"] += 1
    if 5 * m < n and E < n / 5 - 5.2:
        stats["I9_viol"] += 1
    if E <= n / 5 - 6 and 5 * m < n:
        stats["I9b_viol"] += 1
    if 5 * m > 2 * n and b < 1:
        stats["I10_viol"] += 1
    if n >= 30 and 5 * m < n and res["maxrun"] < 4:
        stats["I11_viol"] += 1


def fresh():
    return {k: 0 for k in
            "instances I1_viol I2_viol I3_viol I4_viol I5_viol I6_viol "
            "I7_viol I8_viol I9_viol I9b_viol I10_viol I11_viol".split()}


# ---------- Part 1: random exchangeable gaps ----------
stats = fresh()
for trial in range(200000):
    n = int(rng.integers(5, 300))
    elems = np.concatenate([[0], np.cumsum(rng.integers(1, 50, size=n - 1)
                                            .astype(np.int64))])
    check(analyze(elems), stats)
print("random exchangeable:", stats)

mm, bb, EE = [], [], []
for trial in range(20000):
    n = 400
    elems = np.concatenate([[0], np.cumsum(rng.integers(1, 50, size=n - 1)
                                            .astype(np.int64))])
    r = analyze(elems)
    mm.append(r["m"]); bb.append(r["b"]); EE.append(r["E"])
mm = np.array(mm); bb = np.array(bb); EE = np.array(EE)
print(f"model n=400: E[m]/n = {mm.mean()/400:.4f} (lit (n-3)/3 = {(400-3)/3/400:.4f})")
print(f"model n=400: E[b]/n = {bb.mean()/400:.4f}  (claimed 1/10)")
print(f"model n=400: E[E]/n = {EE.mean()/400:.4f}  (claimed ~0.59)")

# ---------- Part 2: real G(N), t=0, via prime-pair enumeration ----------
X = 120000
t0 = time.time()
P = np.ones(X + 1, dtype=bool)
P[:2] = False
for i in range(2, int(X ** 0.5) + 1):
    if P[i]:
        P[i * i::i] = False
primes = np.nonzero(P)[0]
half = primes[primes <= X // 2 + 1]
Ns_list, ps_list = [], []
for p in half:
    qs = primes[(primes >= p) & (primes <= X - p)]
    if len(qs):
        Ns_list.append(p + qs)
        ps_list.append(np.full(len(qs), p, dtype=np.int32))
Ns = np.concatenate(Ns_list).astype(np.int32)
ps = np.concatenate(ps_list)
order = np.argsort(Ns, kind="stable")
Ns = Ns[order]
ps = ps[order]
print(f"pairs built: {len(Ns)}, {time.time()-t0:.1f}s")

stats = fresh()
worst = dict(ratio=-1.0)
lower_fail = upper_fail = 0
lower_fail_N, upper_fail_N = [], []
b_vals, E_vals, T_vals, c_vals, n_vals = [], [], [], [], []
split_viol = 0
H = 400
# loop over even N: locate ps with Ns == N via searchsorted
allN = np.arange(64, X + 1, 2)
locs = np.searchsorted(Ns, allN)
for t, N in enumerate(allN):
    lo = locs[t]
    hi = locs[t + 1] if t + 1 < len(locs) else len(Ns)
    S = ps[lo:hi]
    if len(S) < 1:
        continue
    r = analyze(S)
    check(r, stats)
    n, m = r["n"], r["m"]
    g = np.diff(S)
    L = len(g)
    if n >= 100:
        rat = 5 * m / (2 * n)
        if rat > worst["ratio"]:
            worst = dict(ratio=rat, N=int(N), n=n, m=m, b=r["b"], c=r["c"])
        T_vals.append(int((g[:-1] == g[1:]).sum()) / n)
        b_vals.append(r["b"] / n)
        E_vals.append(r["E"] / n)
        c_vals.append(r["c"] / n)
        n_vals.append(n)
    if n >= 30:
        if 5 * m < n:
            lower_fail += 1
            lower_fail_N.append(int(N))
        if 5 * m > 2 * n:
            upper_fail += 1
            upper_fail_N.append(int(N))
    # split inequality for windows with span > H
    if L >= 5:
        pk = (g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])
        pos = np.nonzero(pk)[0] + 1
        pset = set(int(x) for x in pos)
        w_gt = 0
        for p in pos:
            if int(p) + 2 in pset:
                span = int(g[p - 1:p + 3].sum())
                if span > H:
                    w_gt += 1
        big_gaps = int((g > H / 5).sum())
        if w_gt > 5 * big_gaps:
            split_viol += 1
print(f"real G(N) t=0 (N<={X}):", stats)
print(f"lower failures: {lower_fail}, upper failures: {upper_fail}")
print(f"lower-fail N: {lower_fail_N}")
print(f"upper-fail N: {upper_fail_N}")
print("worst upper ratio (n>=100):", worst)
print(f"mean b/n = {np.mean(b_vals):.4f}, mean E/n = {np.mean(E_vals):.4f}, "
      f"mean T/n = {np.mean(T_vals):.5f}, mean c/n = {np.mean(c_vals):.4f}")
print(f"split inequality b_{{>H}} <= 5*#{{gaps>H/5}} (H={H}) violations: {split_viol}")
print(f"total time {time.time()-t0:.1f}s")
print("ALL DONE")
