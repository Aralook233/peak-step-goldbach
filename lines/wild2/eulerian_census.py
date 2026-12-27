"""Exact exchangeable-model prediction of the t=0 failure census for G(N).

Law of the peak count: for L gaps whose ranks form a uniform random
permutation of [L], P(m=k) = p(L,k) with
  p(m,k) = [(2+2k) p(m-1,k) + (m-2k) p(m-1,k-1)] / m,  p(1,0)=1.
(Classical Eulerian-number recurrence for peaks of permutations;
verified by exhaustive enumeration for L=2..9.)

For each even N we know n=|G(N)| and L=n-1; predicted failure prob is
  Q(N) = sum_{k < n/5} p(L,k) + sum_{k > 2n/5} p(L,k).
Compare sum Q(N) against the observed t=0 failures in [32,50000].
"""
import numpy as np
import json

X = 50000
P = np.ones(X + 1, dtype=bool)
P[:2] = False
for i in range(2, int(X ** 0.5) + 1):
    if P[i]:
        P[i * i::i] = False
primes = np.nonzero(P)[0]

def G_of(N):
    # p in [3, N-3], p and N-p prime
    idx = np.arange(3, N - 2, dtype=np.int64)
    mask = P[idx] & P[N - idx]
    return idx[mask]

def gaps_and_peaks(elems):
    g = np.diff(elems).astype(np.int64)
    if len(g) < 3:
        return g, 0
    pk = (g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])
    return g, int(pk.sum())

# collect (N, n)
Ns = []
maxL = 0
for N in range(32, X + 1, 2):
    elems = G_of(N)
    n = len(elems)
    maxL = max(maxL, n - 1)
    Ns.append((N, n))

# Eulerian peak law table
Lmax = maxL
p = np.zeros((Lmax + 1, Lmax // 2 + 2))
p[1, 0] = 1.0
for m in range(2, Lmax + 1):
    prev = p[m - 1]
    cur = p[m]
    kmax = (m - 1) // 2
    for k in range(0, kmax + 1):
        v = (2 + 2 * k) * prev[k]  # prev[k] is 0 beyond row m-1's range
        if k >= 1:
            v += (m - 2 * k) * prev[k - 1]
        cur[k] = v / m

def Q(n):
    L = n - 1
    if L < 3:
        return 1.0  # <3 gaps: no interior peak possible -> lower bound fails
    row = p[L]
    kmax = (L - 1) // 2
    lo = sum(row[k] for k in range(0, min((n + 4) // 5, kmax + 1)))        # k < n/5
    hi = sum(row[k] for k in range(2 * n // 5 + 1, kmax + 1))               # k > 2n/5
    return lo + hi

pred = 0.0
worst = []
obs = 0
t0_fail_N = []
for (N, n) in Ns:
    q = Q(n)
    pred += q
    worst.append((q, N, n))
    elems = G_of(N)
    g, m = gaps_and_peaks(elems)
    if n == 0 or 5 * m < n or 5 * m > 2 * n:
        obs += 1
        t0_fail_N.append(N)

worst.sort(reverse=True)
print(f"X={X}: predicted t=0 failures (exchangeable model) = {pred:.3f}")
print(f"observed t=0 failures = {obs}")
print(f"ratio observed/predicted = {obs/pred:.3f}")
print("top 12 highest-Q N:", [(round(q, 4), N, n) for (q, N, n) in worst[:12]])

# cross-check with compute agent's failure list
with open(r"F:\GoldBach\hpe_work\compute\failures_1e6.json", "r", encoding="utf-8") as f:
    data = json.load(f)
print("failures_1e6.json type:", type(data), "keys:", list(data.keys())[:6] if isinstance(data, dict) else len(data))
