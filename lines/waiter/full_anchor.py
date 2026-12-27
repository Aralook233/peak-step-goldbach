"""Full symmetric set version: G(N) = all odd primes p<N with N-p prime, sorted."""
import sys
sys.path.insert(0, r"F:\GoldBach\hpe_work\waiter")
from core import sieve, analyze_sorted, tie_stats

def goldbach_full(N, isprime=None):
    if isprime is None:
        isprime = sieve(N)
    half = N // 2
    s = []
    for p in range(3, N, 2):
        if isprime[p] and isprime[N - p]:
            s.append(p)
    return s

if __name__ == "__main__":
    N = 1 << 20
    ip = sieve(N)
    s = goldbach_full(N, ip)
    r = analyze_sorted(s)
    ts = tie_stats(r['A'])
    print("N =", N)
    print("n =", r['n'])
    print("m (peaks) =", r['m'])
    print("q (valleys) =", r['q'])
    print("D = m-q =", r['D'])
    print("S =", r['S'])
    print("E_N =", r['E'])
    print("tie stats:", ts)
    # check palindromic gaps
    g = r['g']
    pal = all(g[i] == g[len(g)-1-i] for i in range(len(g)//2))
    print("gaps palindromic:", pal, "num gaps:", len(g))
