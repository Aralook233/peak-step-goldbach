"""Large-N spot check: t=0 statistics of G(N) for N = 2^k, and desk bounds."""
import numpy as np
import time

def analyze(elems):
    g = np.diff(np.asarray(elems, dtype=np.int64))
    L = len(g)
    n = len(elems)
    if L < 3:
        return dict(n=n, m=0, c=0, b=0, R=0, E=0, lam=0, maxrun=0)
    pk = (g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])
    pos = np.nonzero(pk)[0] + 1
    m = len(pos)
    c, b = 0, 0
    j = 0
    while j < m:
        k = j
        while k + 1 < m and pos[k + 1] == pos[k] + 2:
            k += 1
        s = k - j + 1
        c += 1
        if s > 1:
            b += s - 1
        j = k + 1
    R, E, lam, maxrun = 0, 0, 0, 0
    p = 1
    while p <= L - 2:
        if pk[p - 1]:
            p += 1
            continue
        q = p
        while q <= L - 2 and not pk[q - 1]:
            q += 1
        ell = q - p
        R += 1
        maxrun = max(maxrun, ell)
        if ell > 3:
            E += ell - 3
        else:
            lam += 3 - ell
        p = q
    return dict(n=n, m=m, c=c, b=b, R=R, E=E, lam=lam, maxrun=maxrun)


for k in (20, 21, 22, 23, 24, 25):
    N = 2 ** k
    t0 = time.time()
    X = N
    P = np.ones(X + 1, dtype=bool)
    P[:2] = False
    for i in range(2, int(X ** 0.5) + 1):
        if P[i]:
            P[i * i::i] = False
    primes = np.nonzero(P)[0]
    half = primes[primes <= N // 2]
    S = half[P[N - half]]
    r = analyze(S)
    n, m = r["n"], r["m"]
    g = np.diff(S)
    T = int((g[:-1] == g[1:]).sum())
    ok = (n < 5 * m <= 2 * n) and m > 0
    print(f"N=2^{k}: n={n}, m={m}, b={r['b']}, c={r['c']}, E={r['E']}, "
          f"T={T}, m/n={m/n:.4f}, b/n={r['b']/n:.4f}, c/n={r['c']/n:.4f}, "
          f"E/n={r['E']/n:.4f}, T/n={T/n:.5f}, maxrun={r['maxrun']}, "
          f"desk(5m<=2n & 5m>=n): {ok}, thresh(2n/5-c)={2*n/5 - r['c']} "
          f"({(2*n/5 - r['c'])/n:.4f}n), {time.time()-t0:.1f}s")
