import numpy as np, sys, time, json

def sieve(n):
    is_p = np.ones(n+1, dtype=bool)
    is_p[0:2] = False
    for i in range(2, int(n**0.5)+1):
        if is_p[i]:
            is_p[i*i::i] = False
    return is_p

def main():
    Nmax = int(sys.argv[1])
    start = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    is_p = sieve(Nmax)
    primes = np.nonzero(is_p)[0]
    max_fail = start
    max_fail_detail = None
    num_fails = 0
    min_ratio = (1.0, None)
    t0 = time.time()
    for N in range(start if start%2==0 else start+1, Nmax+1, 2):
        p = primes[primes <= N-3]
        comp = N - p
        G = p[is_p[comp]]
        n = G.shape[0]
        if n >= 3:
            g = np.diff(G)
            m = int(np.sum((g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])))
        else:
            m = 0
        if n > 5*m:
            num_fails += 1
            if N > max_fail:
                max_fail = N
                max_fail_detail = (int(N), int(n), int(m))
        if n > 0:
            r = m/n
            if r < min_ratio[0]:
                min_ratio = (r, (int(N), int(n), int(m)))
        if N % 200000 == 0:
            print(f"progress N={N} fails={num_fails} max_fail={max_fail} elapsed={time.time()-t0:.1f}s", flush=True)
    t1 = time.time()
    res = dict(Nmax=Nmax, start=start, max_fail=max_fail, max_fail_detail=max_fail_detail,
               num_fails=num_fails, min_ratio=min_ratio, elapsed=t1-t0)
    print("RESULT", json.dumps(res))
    with open(f"scan_result_{Nmax}.json","w") as f:
        json.dump(res, f)

if __name__ == "__main__":
    main()
