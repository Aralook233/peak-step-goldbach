import numpy as np, sys, time

def sieve(n):
    is_p = np.ones(n+1, dtype=bool)
    is_p[0:2] = False
    for i in range(2, int(n**0.5)+1):
        if is_p[i]:
            is_p[i*i::i] = False
    return is_p

def main():
    Nmax = int(sys.argv[1])
    is_p = sieve(Nmax)
    primes = np.nonzero(is_p)[0]
    # sample N: dense-ish grid plus a few random points
    Ns = list(range(10**6, Nmax+1, 10**4))  # every 10^4 -> ~10^4 samples for 1e8
    rng = np.random.default_rng(0)
    Ns += [int(x) for x in rng.integers(10**6, Nmax+1, 2000)]
    Ns = sorted(set(Ns))
    min_ratio = (1.0, None)
    min_n = 10**18
    t0 = time.time()
    for N in Ns:
        if N % 2: N -= 1
        p = primes[primes <= N-3]
        comp = N - p
        G = p[is_p[comp]]
        n = G.shape[0]
        if n >= 3:
            g = np.diff(G)
            m = int(np.sum((g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])))
        else:
            m = 0
        r = m/n if n else 1.0
        if r < min_ratio[0]:
            min_ratio = (r, (int(N), int(n), int(m)))
    print(f"Nmax={Nmax} samples={len(Ns)} min_ratio={min_ratio} elapsed={time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
