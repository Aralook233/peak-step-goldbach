"""
(E) padic x census3 — 2-adic layer decomposition of the 3271 failing chains' d-values.
For each failing (N, t) in failures_full_census.txt, build the chain to round t,
extract S_t (the set at the failing round), compute its gap second-differences d_i,
and decompose by (a) 2-adic valuation v2(d_i), (b) MSB level floor(log2|d_i|).
Question: do failures concentrate in a bit layer?
"""
import sys, math
sys.setrecursionlimit(100000)

def sieve(n):
    b = bytearray(b'\x01') * (n + 1)
    b[0] = b[1] = 0
    i = 2
    while i * i <= n:
        if b[i]:
            b[i*i::i] = b'\x00' * (((n - i*i)//i) + 1)
        i += 1
    return b

def G_of(N, ip):
    half = N // 2
    small = [p for p in range(3, half, 2) if ip[p] and ip[N - p]]
    mid = [half] if (half & 1) and half >= 3 and ip[half] else []
    return small + mid + [N - p for p in reversed(small)]

def peaks_of(s):
    n = len(s)
    if n < 4:
        return []
    out = []
    g_prev = s[1] - s[0]
    for i in range(1, n - 2):
        g_cur = s[i + 1] - s[i]
        g_next = s[i + 2] - s[i + 1]
        if g_cur > g_prev and g_next < g_cur:
            out.append(s[i])
        g_prev = g_cur
    return out

def d_values(s):
    n = len(s)
    if n < 2:
        return []
    g = [s[i+1] - s[i] for i in range(n-1)]
    return [g[i] - g[i-1] for i in range(1, n-1)]

def v2(x):
    x = abs(x)
    if x == 0:
        return None
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c

def main():
    fails = []
    maxN = 0
    with open(r'F:\GoldBach\hpe_work\census3\failures_full_census.txt') as f:
        for line in f:
            parts = line.split()
            N = int(parts[0]); t = int(parts[1]); chain = list(map(int, parts[2:]))
            fails.append((N, t, chain))
            maxN = max(maxN, N)
    ip = sieve(maxN + 2)
    # aggregate 2-adic valuation and MSB-level histograms over all failing chains' d-values
    v2_hist = {}
    msb_hist = {}
    sign_hist = {}
    n_chains = 0
    n_d = 0
    for (N, t, chain) in fails:
        s = G_of(N, ip)
        # step t times
        for _ in range(t):
            s = peaks_of(s)
        d = d_values(s)
        n_chains += 1
        for di in d:
            if di == 0:
                continue
            n_d += 1
            v = v2(di)
            msb = di.bit_length() - 1  # floor(log2|di|)
            v2_hist[v] = v2_hist.get(v, 0) + 1
            msb_hist[msb] = msb_hist.get(msb, 0) + 1
            sg = 1 if di > 0 else -1
            sign_hist[sg] = sign_hist.get(sg, 0) + 1
    print(f"failing chains: {n_chains}, total nonzero d-values at failing rounds: {n_d}")
    print()
    print("2-adic valuation histogram (v2(d_i)):")
    for v in sorted(v2_hist):
        c = v2_hist[v]
        print(f"  v2={v}: {c}  ({c/n_d*100:.2f}%)")
    print()
    print("MSB level histogram (floor(log2|d_i|)):")
    for msb in sorted(msb_hist):
        c = msb_hist[msb]
        print(f"  msb={msb} (|d| in [{2**msb},{2**(msb+1)})): {c}  ({c/n_d*100:.2f}%)")
    print()
    print(f"sign histogram: +={sign_hist.get(1,0)} ({sign_hist.get(1,0)/n_d*100:.2f}%), "
          f"-={sign_hist.get(-1,0)} ({sign_hist.get(-1,0)/n_d*100:.2f}%)")
    print()
    # per-round breakdown of v2 concentration
    print("v2 concentration by failure round:")
    by_round = {}
    for (N, t, chain) in fails:
        s = G_of(N, ip)
        for _ in range(t):
            s = peaks_of(s)
        d = [x for x in d_values(s) if x != 0]
        vals = [v2(x) for x in d]
        if not vals:
            continue
        by_round.setdefault(t, []).extend(vals)
    for t in sorted(by_round):
        vals = by_round[t]
        from collections import Counter
        cnt = Counter(vals)
        top = cnt.most_common(3)
        frac = {k: c/len(vals) for k, c in cnt.items()}
        print(f"  t={t}: n_d={len(vals)}, top v2={top}, max_frac={max(frac.values()):.3f}")

if __name__ == '__main__':
    main()
