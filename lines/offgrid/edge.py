import numpy as np, sys

def sieve(n):
    is_p = np.ones(n+1, dtype=bool)
    is_p[0:2] = False
    for i in range(2, int(n**0.5)+1):
        if is_p[i]:
            is_p[i*i::i] = False
    return is_p

def goldbach(N, is_p):
    p = np.nonzero(is_p[:N-2])[0]
    p = p[p>=3]
    return p[is_p[N-p]]

def main():
    N = int(sys.argv[1])
    is_p = sieve(N)
    S = goldbach(N, is_p)
    n = len(S)
    g = np.diff(S).astype(np.int64)
    # 3-gap comparison: for each interior i, which gap is largest?
    g1, g2, g3 = g[:-2], g[1:-1], g[2:]
    mid_max = np.sum((g2 > g1) & (g2 > g3))
    mid_min = np.sum((g2 < g1) & (g2 < g3))
    mid_mid = (n-3) - mid_max - mid_min
    print(f"N={N} n={n} interior={n-3}")
    print(f"P(middle gap is local max) = {mid_max}/{n-3} = {mid_max/(n-3):.5f}")
    print(f"P(middle gap is local min) = {mid_min}/{n-3} = {mid_min/(n-3):.5f}")
    print(f"P(middle gap is neither)  = {mid_mid}/{n-3} = {mid_mid/(n-3):.5f}")
    # log-spaced edge bins: position x = S, look at rate near small x
    print("\nlog-spaced edge bins (x from S):")
    edges = [3, 10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000, 300000, 10**6, 3*10**6]
    keep = np.zeros(n, dtype=bool)
    for i in range(1, n-2):
        if g[i-1] < g[i] and g[i+1] < g[i]:
            keep[i] = True
    for b in range(len(edges)-1):
        lo, hi = edges[b], edges[b+1]
        mask = (S >= lo) & (S < hi) & (S <= N//2)
        cnt = mask.sum()
        if cnt > 0:
            km = keep[mask].sum()
            gm = g[mask[:-1]].mean() if cnt>1 else float('nan')
            print(f"  x in [{lo},{hi}): n={cnt} kept={km} rate={km/cnt:.4f} meangap={gm:.1f}")

if __name__ == "__main__":
    main()
