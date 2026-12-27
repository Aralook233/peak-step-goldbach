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
    max_fail = 0
    max_fail_detail = None
    num_fails = 0
    min_ratio_big = (1.0, None)  # among N >= 1000
    t0 = time.time()
    for N in range(4, Nmax+1, 2):
        p = primes[primes <= N-3]
        comp = N - p
        ok = is_p[comp]
        G = p[ok]
        n = len(G)
        if n >= 3:
            g = np.diff(G).astype(np.int64)
            m = int(np.sum((g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])))
        else:
            m = 0
        ratio = m/n if n > 0 else 1.0
        if n > 5*m:
            num_fails += 1
            if N > max_fail:
                max_fail = N
                max_fail_detail = (N, n, m, G.tolist(), g.tolist() if n>=3 else None)
        if N >= 1000 and ratio < min_ratio_big[0]:
            min_ratio_big = (ratio, (N, n, m))
    t1 = time.time()
    return dict(Nmax=Nmax, max_fail=max_fail, max_fail_detail=max_fail_detail,
                num_fails=num_fails, min_ratio_Ngeq1000=min_ratio_big, elapsed=t1-t0)

if __name__ == "__main__":
    Nmax = int(sys.argv[1])
    res = analyze(Nmax)
    print(json.dumps(res, default=str))
