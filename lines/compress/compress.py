#!/usr/bin/env python3
# compress.py -- cheap diagnostic: is the Goldbach gap-sign chain compressible?
# Desk convention: G(N) = {p in [3,N-3] : p, N-p prime} (full antipodal set); n=|G|.
#   g_i = G[i+1]-G[i]; d_i = g_i - g_{i-1}; A_i = sgn(d_i) in {-1,0,+1}.
import numpy as np, zlib, json, math, sys, time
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
    mask = s[N - p] == 1
    return p[mask]

def factor_complexity(word, Lmax):
    n = len(word)
    res = []
    for L in range(1, Lmax + 1):
        if L > n:
            res.append(0); continue
        pw = 3 ** (L - 1)
        val = 0
        for i in range(L):
            val = val * 3 + word[i]
        seen = {val}
        for i in range(L, n):
            val = (val - word[i - L] * pw) * 3 + word[i]
            seen.add(val)
        res.append(len(seen))
    return res

def repair(seq, cap=None):
    if cap is not None and len(seq) > cap:
        seq = seq[:cap]
    seq = list(seq)
    rules = []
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
        out = []
        i = 0; L = len(seq)
        while i < L:
            if i + 1 < L and seq[i] == a and seq[i+1] == b:
                out.append(new); i += 2
            else:
                out.append(seq[i]); i += 1
        seq = out
    return seq, rules

def zlib_ratio(data):
    return (len(zlib.compress(data, 9)) / len(data)) if data else 1.0

def shannon_entropy(counter, total):
    e = 0.0
    for v in counter.values():
        if v:
            p = v / total
            e -= p * math.log2(p)
    return e

def main():
    Ns = [2**16, 2**18, 2**20, 2**22,
          10_000_000, 50_000_000, 200_000_000, 1_000_000_000]
    Lmax = 20
    REPAIR_CAP = 200_000      # bounded prefix for RePair (O(n^2) otherwise)
    report = []
    anchor = None

    for N in Ns:
        t0 = time.time()
        s = sieve_upto(N)
        G = goldbach(s, N)
        n = len(G)
        g = np.diff(G)
        d = np.diff(g)
        A = np.sign(d).astype(np.int8)
        del s
        sym = (A + 1).astype(np.int8)     # -1->0, 0->1, +1->2
        tbuild = time.time() - t0

        D = int(np.abs(d).max()) if len(d) else 0
        q = 2 * D + 1
        maxgap = int(g.max()) if len(g) else 0
        S = int((A[:-1] * A[1:]).sum()) if len(A) > 1 else 0
        ties = int((A == 0).sum())

        cnt = Counter(sym.tolist())
        ent0 = shannon_entropy(cnt, len(sym))

        t1 = time.time()
        pL = factor_complexity(sym.tolist(), Lmax)
        tfac = time.time() - t1

        # entropy slope: h_L = log p(L) / L ; log3-normalized slope
        hs = []
        for i, p in enumerate(pL):
            L = i + 1
            if p > 0:
                hs.append((L, p, round(math.log(p)/math.log(3)/L, 5)))  # log3 p(L)/L
        ent_curve = hs

        # RePair (bounded prefix) on sign word
        t2 = time.time()
        seq_r, rules_r = repair(sym.tolist(), REPAIR_CAP)
        trep_sign = time.time() - t2
        k = min(len(sym), REPAIR_CAP)
        gram_sign = len(seq_r) + len(rules_r)
        ratio_sign_repair = gram_sign / k if k else 1.0

        sign_bytes = bytes(sym.tolist())
        ratio_sign_zlib = zlib_ratio(sign_bytes)

        # gap word
        half_gaps = (g // 2).tolist()
        seq_g, rules_g = repair(half_gaps, REPAIR_CAP)
        kg = min(len(half_gaps), REPAIR_CAP)
        gram_gap = len(seq_g) + len(rules_g)
        ratio_gap_repair = gram_gap / kg if kg else 1.0
        import struct
        gap_bytes_full = struct.pack('<%dI' % len(g), *g.tolist())
        ratio_gap_zlib = zlib_ratio(gap_bytes_full)
        # gap entropy (value distribution, order-0)
        gc = Counter(half_gaps)
        ent_gap = shannon_entropy(gc, len(half_gaps))

        row = dict(
            N=N, n=n, gaps=int(len(g)), signlen=int(len(sym)), D=D, q=q, maxgap=int(maxgap),
            S=S, ties=ties,
            p_plus=int((sym == 2).sum()), p_minus=int((sym == 0).sum()), p_zero=int((sym == 1).sum()),
            ent0=round(ent0, 5), ent_gap=round(ent_gap, 5),
            pL=pL, ent_curve=ent_curve,
            repair_cap=REPAIR_CAP,
            ratio_sign_repair=round(ratio_sign_repair, 5), ratio_sign_zlib=round(ratio_sign_zlib, 5),
            gram_sign=gram_sign, nrules_sign=len(rules_r),
            ratio_gap_repair=round(ratio_gap_repair, 5), ratio_gap_zlib=round(ratio_gap_zlib, 5),
            gram_gap=gram_gap, nrules_gap=len(rules_g),
            t_build=round(tbuild, 2), t_fac=round(tfac, 2), t_repair=round(trep_sign, 2),
        )
        report.append(row)
        if N == 2**20:
            anchor = dict(n=int(n), S=S, D=D, q=q, maxgap=int(maxgap), signlen=int(len(sym)))

        hL20 = ent_curve[-1][2] if ent_curve else 0.0
        print(f"N={N:>11d} n={n:>9d} D={D:>5d} q={q:>7d} S={S:>7d} ties={ties} "
              f"ent0={ent0:.4f} ent_gap={ent_gap:.3f} log3p(L)/L@20={hL20:.4f} "
              f"rep_sign={ratio_sign_repair:.3f} z_sign={ratio_sign_zlib:.3f} "
              f"rep_gap={ratio_gap_repair:.3f} z_gap={ratio_gap_zlib:.3f} "
              f"[build {tbuild:.1f}s fac {tfac:.1f}s]", flush=True)

    with open('compress.json', 'w') as f:
        json.dump(dict(anchor=anchor, Ns=report), f, indent=2)
    print("\nANCHOR 2^20 (expect n=8478 S=-2931 D=930 q=1861):", anchor, flush=True)

if __name__ == '__main__':
    main()
