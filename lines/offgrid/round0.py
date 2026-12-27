import numpy as np, time, json, sys

def sieve(n):
    is_p = np.ones(n+1, dtype=bool)
    is_p[0:2] = False
    for i in range(2, int(n**0.5)+1):
        if is_p[i]:
            is_p[i*i::i] = False
    return is_p

def analyze(Nmax):
    is_p = sieve(Nmax)
    primes = np.nonzero(is_p)[0]
    # For each even N, G = primes p in [3,N-3] with N-p prime
    min_ratio = (1.0, None, None)  # ratio m/n, N, details
    fails = []  # N where n > 5m
    all_ratios = []
    worst = []
    t0 = time.time()
    for N in range(4, Nmax+1, 2):
        pmax = N - 3
        p = primes[primes <= pmax]
        # valid: p and N-p both prime; N-p >= 3 => p <= N-3
        comp = N - p
        comp = comp[comp >= 3]
        valid_p = p[p <= N-3]
        comp = N - valid_p
        ok = is_p[comp]
        G = valid_p[ok]
        n = len(G)
        if n < 3:
            # no interior gaps -> m=0 ; if n>=1 then n<=5m fails
            if n >= 1:
                fails.append((N, n, 0))
                worst.append((0.0, N, n, list(G)))
            continue
        g = np.diff(G).astype(np.int64)
        # strict local maxima
        m = int(np.sum((g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])))
        ratio = m / n
        all_ratios.append((ratio, N, n, m))
        if n > 5*m:
            fails.append((N, n, m))
        if ratio < min_ratio[0]:
            min_ratio = (ratio, N, (n, m, G.tolist(), g.tolist()))
        if len(worst) < 20 or ratio < worst[-1][0]:
            worst.append((ratio, N, n, m))
            worst.sort()
            worst = worst[:20]
    t1 = time.time()
    return dict(Nmax=Nmax, min_ratio=min_ratio[0], argmin_N=min_ratio[1],
                argmin_detail=min_ratio[2], num_fails=len(fails),
                fails_sample=fails[:30], worst=worst, elapsed=t1-t0)

if __name__ == "__main__":
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    res = analyze(Nmax)
    print(json.dumps(res, default=str)[:4000])
