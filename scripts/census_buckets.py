"""Bucket-wise census: observed t=0 failures vs exact exchangeable-model
prediction, by n=|G(N)| bucket.  Shows where the model's 1/3-peak law
under-predicts (small n: ties/degeneracy) and that the excess dies out."""
import numpy as np
import json

X = 50000
P = np.ones(X + 1, dtype=bool)
P[:2] = False
for i in range(2, int(X ** 0.5) + 1):
    if P[i]:
        P[i * i::i] = False

def G_of(N):
    idx = np.arange(3, N - 2, dtype=np.int64)
    return idx[P[idx] & P[N - idx]]

def peaks_of(elems):
    g = np.diff(elems).astype(np.int64)
    if len(g) < 3:
        return 0
    return int(((g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])).sum())

# Eulerian law
Lmax = 6000
p = np.zeros((Lmax + 1, Lmax // 2 + 2))
p[1, 0] = 1.0
for m in range(2, Lmax + 1):
    prev = p[m - 1]
    cur = p[m]
    for k in range(0, (m - 1) // 2 + 1):
        v = (2 + 2 * k) * prev[k]
        if k >= 1:
            v += (m - 2 * k) * prev[k - 1]
        cur[k] = v / m

def Q(n):
    L = n - 1
    if L < 3:
        return 1.0
    row = p[L]
    kmax = (L - 1) // 2
    lo = sum(row[k] for k in range(0, min((n + 4) // 5, kmax + 1)))
    hi = sum(row[k] for k in range(2 * n // 5 + 1, kmax + 1))
    return lo + hi

buckets = [(3, 10), (10, 20), (20, 40), (40, 80), (80, 160), (160, 10000)]
pred = {b: 0.0 for b in buckets}
obs = {b: 0 for b in buckets}
count = {b: 0 for b in buckets}
for N in range(32, X + 1, 2):
    elems = G_of(N)
    n = len(elems)
    m = peaks_of(elems)
    for b in buckets:
        if b[0] <= n < b[1]:
            count[b] += 1
            pred[b] += Q(n)
            if n == 0 or 5 * m < n or 5 * m > 2 * n:
                obs[b] += 1
            break
print(f"{'bucket':>10} {'#N':>7} {'pred':>8} {'obs':>5} {'ratio':>7}")
tot_p = tot_o = 0
for b in buckets:
    tot_p += pred[b]; tot_o += obs[b]
    print(f"{str(b):>10} {count[b]:>7} {pred[b]:>8.2f} {obs[b]:>5} {obs[b]/max(pred[b],1e-9):>7.2f}")
print(f"{'TOTAL':>10} {sum(count.values()):>7} {tot_p:>8.2f} {tot_o:>5} {tot_o/tot_p:>7.2f}")
