"""C9 margins: compute anchor quantities for N = 2^k, k=16..27, full set."""
import math, time
from core import sieve, analyze_sorted

def full_set_from_small(small, N):
    full = small + [N - p for p in small]
    full.sort()
    return full

def compute(N):
    ip = sieve(N)
    half = N // 2
    small = []
    for p in range(3, half, 2):
        if ip[p] and ip[N - p]:
            small.append(p)
    s = full_set_from_small(small, N)
    r = analyze_sorted(s)
    g = r['g']; d = r['d']
    TV = sum(abs(x) for x in d)
    maxgap = max(g)
    r['TV'] = TV
    r['maxgap'] = maxgap
    r['T'] = sum(1 for x in d if x == 0)  # total ties
    return r

if __name__ == "__main__":
    for k in range(16, 28):
        N = 1 << k
        t0 = time.time()
        r = compute(N)
        n = r['n']; m = r['m']; S = r['S']; E = r['E']
        lnN = math.log(N); lnln = math.log(lnN)
        lnlnn2 = (lnN * lnln) ** 2
        print(f"2^{k}: n={n} m={m} S={S} E={E:.2f} E/n={E/n:.5f} "
              f"S/n={S/n:.5f} TV={r['TV']} TV/n={r['TV']/n:.4f} "
              f"maxgap={r['maxgap']} T={r['T']} "
              f"(lnN lnlnN)^2={lnlnn2:.0f} "
              f"maxgap/(lnN lnlnN)^2={r['maxgap']/lnlnn2:.3f} "
              f"[{time.time()-t0:.1f}s]")
