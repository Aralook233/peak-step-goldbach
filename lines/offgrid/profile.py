import numpy as np, json, sys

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

def maxima_idx(g):
    return [i for i in range(1, len(g)-1) if g[i-1]<g[i]>g[i+1]]

def step(S):
    if len(S) < 3: return np.array([], dtype=int)
    g = np.diff(S)
    idx = np.where((g[1:-1] > g[:-2]) & (g[1:-1] > g[2:]))[0] + 1
    return S[idx]

def iterate_trace(S, maxrounds=80):
    trace = []
    cur = S
    for t in range(maxrounds+1):
        n = len(cur)
        if n >= 3:
            g = np.diff(cur)
            m = int(np.sum((g[1:-1]>g[:-2]) & (g[1:-1]>g[2:])))
        else:
            m = 0
        trace.append((t, n, m, round(m/n,4) if n else None))
        if n < 3: break
        cur = step(cur)
    return trace

def profile(N, is_p, nbins=40):
    S = goldbach(N, is_p)
    n = len(S)
    g = np.diff(S).astype(np.float64)
    # local max flags: s_i kept iff g[i-1]<g[i]>g[i+1] (1-indexed)
    keep = np.zeros(n, dtype=bool)
    for i in range(1, n-2):
        if g[i-1] < g[i] and g[i+1] < g[i]:
            keep[i] = True
    # bin by normalized position x = S/N in (0,1); use symmetric rank u = (S-3)/(N-3)
    u = (S.astype(np.float64) - 3)/(N-6)
    # profile: transition rate in bins of u (log-spaced near edges maybe linear ok)
    edges = np.linspace(0,1,nbins+1)
    out = []
    for b in range(nbins):
        lo, hi = edges[b], edges[b+1]
        mask = (u >= lo) & (u < hi)
        cnt = mask.sum()
        km = keep[mask].sum()
        gm = g[mask[:-1]].mean() if cnt>1 else float('nan')
        # expected trend gap ~ log(x)*log(N-x)
        if cnt>0:
            xs = S[mask].astype(np.float64)
            trend = np.mean(np.log(xs)*np.log(N-xs))
        else:
            trend = float('nan')
        out.append((round(lo,3), int(cnt), int(km), round(km/cnt,4) if cnt else None, round(gm,1), round(trend,1)))
    return S, n, int(keep.sum()), out, iterate_trace(S)

def main():
    Nmax = int(sys.argv[1])
    is_p = sieve(Nmax)
    for N in [int(x) for x in sys.argv[2:]]:
        S, n, m, prof, tr = profile(N, is_p)
        print(f"\n=== N={N} n={n} m={m} ratio={m/n:.4f} ===")
        print("profile (u_lo, count, keep, rate, meangap, trend):")
        for row in prof:
            print("   ", row)
        print("iteration trace (t,n,m,ratio):")
        print("   ", tr)

if __name__ == "__main__":
    main()
