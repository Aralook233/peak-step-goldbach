"""Structural verification on real G(N) data, N<=50000, all rounds (v2).

Checks:
 1. tie-break identity: M = m + W (M = strict peaks + weak-max tie-runs),
    m <= M <= m + T, W <= T.
 2. worst M/n for n>=100 (upper-transfer headroom at large n).
 3. Corollary L: n>=30 and 5m<n  =>  peak-free run of >=4 consecutive
    interior gaps.
 4. Corollary U: 5m>2n  =>  adjacent peaks at distance 2.
 5. Descent check with LOCAL baseline: for failing N, peak gap heights h at
    the failing round; compare P(N-h or N+h fails) vs random even N' in the
    local window [N-2h, N+2h].
"""
import numpy as np
import json

X = 50000
P = np.ones(X + 1, dtype=bool)
P[:2] = False
for i in range(2, int(X ** 0.5) + 1):
    if P[i]:
        P[i * i::i] = False

with open(r"F:\GoldBach\hpe_work\compute\failures_1e6.json", "r", encoding="utf-8") as f:
    raw = json.load(f)
fail_N = {int(r["N"]) for r in raw if isinstance(r, dict) and "N" in r}
print(f"#failing N loaded: {len(fail_N)}")

def analyze_round(elems):
    e = np.asarray(elems, dtype=np.int64)
    g = np.diff(e)
    L = len(g)
    if L < 3:
        return dict(n=len(e), m=0, T=0, W=0, M=0, R=0, adj=False)
    pk = (g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])
    m = int(pk.sum())
    T = int((g[:-1] == g[1:]).sum())
    W = 0
    i = 0
    while i < L:
        j = i
        while j + 1 < L and g[j + 1] == g[i]:
            j += 1
        if j > i:  # tie-run of length >=2
            left_ok = (i == 0) or (g[i - 1] < g[i])
            right_ok = (j == L - 1) or (g[j + 1] < g[j])
            if left_ok and right_ok:
                W += 1
        i = j + 1
    M = m + W
    R = 0
    run = 0
    for j in range(1, L - 1):
        if not pk[j - 1]:
            run += 1
            R = max(R, run)
        else:
            run = 0
    adj = False
    for j in range(1, L - 3):
        if pk[j - 1] and pk[j + 1]:
            adj = True
            break
    return dict(n=len(e), m=m, T=T, W=W, M=M, R=R, adj=adj)

bad_identity = 0
corL_viol = 0
corU_viol = 0
instances = 0
worstM = {}
lower_fail_inst = []
upper_fail_inst = []
for N in range(32, X + 1, 2):
    idx = np.arange(3, N - 2, dtype=np.int64)
    S = idx[P[idx] & P[N - idx]]
    Tmax = (1 + N.bit_length()) // 5
    for t in range(Tmax):
        if len(S) == 0:
            break
        r = analyze_round(S)
        instances += 1
        n, m = r["n"], r["m"]
        if not (r["M"] == r["m"] + r["W"] and r["m"] <= r["M"] <= r["m"] + r["T"] and r["W"] <= r["T"]):
            bad_identity += 1
        if n >= 100 and (r["M"] / n > worstM.get("ratio", 0.0)):
            worstM = dict(ratio=r["M"] / n, N=N, t=t, n=n, m=m, W=r["W"])
        if n >= 30 and 5 * m < n:
            lower_fail_inst.append((N, t, n, m, r["R"], r["T"]))
            if r["R"] < 4:
                corL_viol += 1
        if 5 * m > 2 * n:
            upper_fail_inst.append((N, t, n, m, r["R"], r["adj"]))
            if not r["adj"]:
                corU_viol += 1
        g = np.diff(S).astype(np.int64)
        if len(g) < 3:
            break
        pk = (g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])
        S = S[1:-2][pk]

print(f"round-instances: {instances}, identity violations: {bad_identity}")
print(f"CorL violations: {corL_viol}; CorU violations: {corU_viol}")
print(f"worst M/n for n>=100: {worstM}")
print(f"#lower-fail: {len(lower_fail_inst)}, #upper-fail: {len(upper_fail_inst)}")
if lower_fail_inst:
    Rs = [x[4] for x in lower_fail_inst]
    print(f"lower-fail longest peak-free run: min={min(Rs)}, max={max(Rs)}")

# ---- descent check with local baseline ----
rng = np.random.default_rng(7)
hits = 0
base_hits = 0
tries = 0
for N in sorted(fail_N):
    idx = np.arange(3, N - 2, dtype=np.int64)
    S = idx[P[idx] & P[N - idx]]
    Tmax = (1 + N.bit_length()) // 5
    failed = None
    for t in range(Tmax):
        if len(S) < 4:
            break
        r = analyze_round(S)
        n, m = r["n"], r["m"]
        if 5 * m < n or 5 * m > 2 * n:
            failed = t
            break
        g = np.diff(S).astype(np.int64)
        if len(g) < 3:
            break
        pk = (g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])
        S = S[1:-2][pk]
    if failed is None:
        continue
    g = np.diff(S).astype(np.int64)
    if len(g) >= 3:
        pk = (g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])
        heights = set(int(h) for h in g[1:-1][pk])
    else:
        heights = set(int(h) for h in g)
    for h in heights:
        if h <= 0:
            continue
        for sgn in (-1, +1):
            NN = N + sgn * h
            tries += 1
            if NN in fail_N and NN != N:
                hits += 1
            # local baseline: random even N' in [max(32, N-2h), min(50000, N+2h)]
            lo = max(32, N - 2 * h)
            hi = min(X, N + 2 * h)
            cand = [e for e in range(lo, hi + 1, 2) if e != N]
            Np = int(rng.choice(cand)) if cand else N
            if Np in fail_N:
                base_hits += 1
print(f"descent: {hits}/{tries} hits (N±h fails), local baseline: {base_hits}/{tries}")
