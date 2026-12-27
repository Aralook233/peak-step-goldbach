"""Compute the desk-claim failure list for even N in [32, X] under the LEAN
(frozen hpeStatement) convention, and compare with census3's ceil convention.

Lean convention (frozen, verbatim from HpeGlue.hpeStatement):
  G(N) = {p : 3 <= p <= N-3, Nat.Prime p and Nat.Prime (N-p)}   (full set, sorted)
  step(S) = left endpoints of strict interior peaks of the gap sequence
  rounds  = floor((1 + floor(log2 N)) / 5)    (t in 0..rounds-1)
  round-t ok iff  0 < |S_t| and |S_t| <= 5|S_{t+1}| and 5|S_{t+1}| <= 2|S_t|
census3 convention:  rounds = ceil((1 + log2 N) / 5)   (real log2, ceil).
"""
import math, sys

def sieve(n):
    b = bytearray(b'\x01') * (n + 1)
    b[0] = b[1] = 0
    i = 2
    while i * i <= n:
        if b[i]:
            b[i*i::i] = b'\x00' * (((n - i*i)//i) + 1)
        i += 1
    return b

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

def chain_sizes(N, isprime):
    # G(N) full symmetric set (sorted ascending)
    lower = [p for p in range(3, N // 2) if isprime[p] and isprime[N - p]]
    half = N // 2
    mid = [half] if (half & 1) and half >= 3 and isprime[half] else []
    full = lower + mid + [N - p for p in reversed(lower)]
    S = full
    sizes = []
    # Lean rounds = floor((1 + floor(log2 N)) / 5)
    k = 1 + (N.bit_length() - 1)          # floor(log2 N) + 1
    rounds = k // 5
    for t in range(rounds):
        n = len(S)
        S2 = peaks_of(S)
        m = len(S2)
        if not (n > 0 and n <= 5 * m and 5 * m <= 2 * n):
            return sizes + [n, m], t
        sizes.append(n)
        S = S2
    return sizes, None

def chain_sizes_ceil(N, isprime):
    lower = [p for p in range(3, N // 2) if isprime[p] and isprime[N - p]]
    half = N // 2
    mid = [half] if (half & 1) and half >= 3 and isprime[half] else []
    full = lower + mid + [N - p for p in reversed(lower)]
    S = full
    sizes = []
    T = math.ceil((1.0 + math.log2(N)) / 5.0) - 1
    for t in range(T + 1):
        n = len(S)
        S2 = peaks_of(S)
        m = len(S2)
        if not (n > 0 and n <= 5 * m and 5 * m <= 2 * n):
            return sizes + [n, m], t
        sizes.append(n)
        S = S2
    return sizes, None

def main():
    X = int(sys.argv[1]) if len(sys.argv) > 1 else (1 << 17)
    isprime = sieve(X)
    lean_fails = []
    ceil_fails = []
    for N in range(32, X + 1, 2):
        sz, t = chain_sizes(N, isprime)
        if t is not None:
            lean_fails.append((N, t, sz))
        sz2, t2 = chain_sizes_ceil(N, isprime)
        if t2 is not None:
            ceil_fails.append((N, t2, sz2))
    print(f"X={X}  LEAN-convention failures = {len(lean_fails)}  ceil-convention failures = {len(ceil_fails)}")
    # largest failure
    if lean_fails:
        print("LEAN largest failure N =", max(f[0] for f in lean_fails))
    if ceil_fails:
        print("ceil largest failure N =", max(f[0] for f in ceil_fails))
    # disagreements
    lean_set = {f[0] for f in lean_fails}
    ceil_set = {f[0] for f in ceil_fails}
    only_lean = sorted(lean_set - ceil_set)
    only_ceil = sorted(ceil_set - lean_set)
    print("only in LEAN:", only_lean)
    print("only in ceil:", only_ceil)
    # per-round counts (lean)
    from collections import Counter
    c = Counter(f[1] for f in lean_fails)
    print("LEAN per-round:", dict(sorted(c.items())))
    # output the sorted failure N list (lean)
    ns = sorted(lean_set)
    with open("F:/GoldBach/hpe_work/ladder/failures_lean.txt", "w") as fp:
        for f in lean_fails:
            fp.write(" ".join(map(str, [f[0], f[1]] + f[2])) + "\n")
    print("wrote failures_lean.txt; first 40 N:", ns[:40])
    print("count <= 2^17:", len(ns))

if __name__ == "__main__":
    main()
