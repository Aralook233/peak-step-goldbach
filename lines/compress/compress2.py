#!/usr/bin/env python3
# compress2.py -- lean diagnostic: p(L) vs 3^L, entropy rate, compression.
# No O(n^2) RePair on the gap word. Incremental JSON so partial results survive.
import numpy as np, zlib, json, math, time
from math import isqrt
from collections import Counter

def sieve_upto(N):
    s = np.ones(N + 1, dtype=np.uint8)
    s[0] = s[1] = 0
    for i in range(2, isqrt(N) + 1):
        if s[i]:
            s[i*i::i] = 0
    return s

def goldbach(s, N):
    p = np.nonzero(s[3:N-2])[0] + 3
    return p[s[N - p] == 1]

def factor_complexity(w, Lmax):
    n = len(w); res = []
    for L in range(1, Lmax + 1):
        if L > n:
            res.append(0); continue
        pw = 3 ** (L - 1); val = 0
        for i in range(L):
            val = val * 3 + w[i]
        seen = {val}
        for i in range(L, n):
            val = (val - w[i - L] * pw) * 3 + w[i]
            seen.add(val)
        res.append(len(seen))
    return res

def repair(seq, cap):
    if len(seq) > cap:
        seq = seq[:cap]
    seq = list(seq); rules = []
    nxt = max(seq) + 1 if seq else 1
    while True:
        pairs = Counter(zip(seq, seq[1:]))
        if not pairs:
            break
        (a, b), cnt = pairs.most_common(1)[0]
        if cnt < 2:
            break
        new = nxt; nxt += 1
        rules.append((new, a, b))
        out = []; i = 0; L = len(seq)
        while i < L:
            if i + 1 < L and seq[i] == a and seq[i+1] == b:
                out.append(new); i += 2
            else:
                out.append(seq[i]); i += 1
        seq = out
    return seq, rules

def zlib_ratio(data):
    return (len(zlib.compress(data, 9)) / len(data)) if data else 1.0

def cond_entropy(w, order=1):
    # H(X_t | X_{t-order..t-1}) from empirical counts
    from collections import defaultdict
    ctx = defaultdict(Counter)
    for i in range(order, len(w)):
        ctx[tuple(w[i-order:i])][w[i]] += 1
    tot = 0.0; N = len(w) - order
    for c in ctx.values():
        s = sum(c.values())
        for v in c.values():
            if v:
                tot += v * math.log2(s / v)
    return tot / N

def main():
    Ns = [2**16, 2**18, 2**20, 2**22, 10_000_000, 50_000_000, 100_000_000, 500_000_000, 1_000_000_000]
    Lmax = 16
    out = []
    for N in Ns:
        t0 = time.time()
        s = sieve_upto(N)
        G = goldbach(s, N); n = len(G)
        g = np.diff(G); d = np.diff(g)
        A = np.sign(d).astype(np.int8); del s, G
        sym = (A + 1).tolist()   # -1->0, 0->1, +1->2  (as python list of ints)
        w = sym
        tbuild = time.time() - t0

        D = int(np.abs(d).max()) if len(d) else 0
        S = int((A[:-1] * A[1:]).sum()) if len(A) > 1 else 0

        t1 = time.time()
        pL = factor_complexity(w, Lmax)
        tfac = time.time() - t1

        # entropy rate
        cnt = Counter(w); tot = len(w)
        H0 = -sum((v/tot)*math.log2(v/tot) for v in cnt.values())
        H1 = cond_entropy(w, 1)
        H2 = cond_entropy(w, 2)

        # zlib on sign word (8-bit baseline) -> normalize vs H0
        zr = zlib_ratio(bytes(w))
        # RePair bounded on sign word
        seq_r, rules_r = repair(w, 50000)
        k = min(len(w), 50000)
        rp = (len(seq_r) + len(rules_r)) / k

        # gap word: zlib + H0
        gap_bytes = g.astype(np.uint32).tobytes()
        zg = zlib_ratio(gap_bytes)
        hg = (g // 2).tolist()
        gc = Counter(hg); tg = len(hg)
        Hg = -sum((v/tg)*math.log2(v/tg) for v in gc.values())

        row = dict(N=N, n=n, signlen=len(w), D=D, q=2*D+1, S=S,
                   ties=int((A == 0).sum()),
                   p_plus=int((A > 0).sum()), p_minus=int((A < 0).sum()),
                   H0=round(H0,5), H1=round(H1,5), H2=round(H2,5),
                   Hgap=round(Hg,4),
                   pL=pL, three_pow_L=[3**L for L in range(1, Lmax+1)],
                   zlib_sign=round(zr,5), zlib_sign_over_H0=round(zr/(H0/8.0),5),
                   repair_sign=round(rp,5),
                   zlib_gap=round(zg,5), zlib_gap_over_Hgap=round(zg/(Hg/8.0),5),
                   t_build=round(tbuild,2), t_fac=round(tfac,2))
        out.append(row)
        with open('compress2.json', 'w') as f:
            json.dump(out, f, indent=2)
        # print p(L) vs 3^L for this N
        print(f"N={N:>11d} n={n:>9d} D={D} S={S} H0={H0:.4f} H1={H1:.4f} H2={H2:.4f} "
              f"z_sign={zr:.4f} z_sign/H0={zr/(H0/8.0):.3f} rep_sign={rp:.3f} "
              f"z_gap={zg:.4f} z_gap/Hgap={zg/(Hg/8.0):.3f} [b{tbuild}s f{tfac}s]", flush=True)
        print("  p(L):      " + " ".join(f"{p:>7d}" for p in pL))
        print("  3^L:       " + " ".join(f"{3**L:>7d}" for L in range(1, Lmax+1)))
        print("  p(L)/3^L:  " + " ".join(f"{p/(3**L):>7.3f}" for L, p in enumerate(pL, 1)))

if __name__ == '__main__':
    main()
