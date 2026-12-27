"""
Spectral-Weil transfer — numerical sanity experiment (task 4).

Object: the binary Goldbach weight 1_G(v) = 1_P(N/2+v) * 1_P(N/2-v)
(the indicator of v such that both N/2+v and N/2-v are prime, i.e. the
reflected point set G(N) in balanced coordinates).

R_k(delta;N) = # { v : N/2+v+d_i and N/2-v-d_i all prime, i=0..k-1 }
            = sum_v prod_i 1_G(v + d_i)   (k-fold shifted convolution of 1_G).

We compute, for small even N:
  (a) R_k exactly (brute force),
  (b) the reflected singular series  S_k(delta;N) = prod_p (1-nu(p)/p)(1-1/p)^(-2k),
      nu(p) = |{delta_i mod p} U {N-delta_i mod p}|,
  (c) the diagonal/main term  S_k * N / log^(2k) N,
  (d) the off-diagonal mass  |R_k - main| and the ratio off/main ~ N^{-delta_eff}.

This checks whether the "spectral main term" (the product of expected
densities, i.e. the diagonal) matches S_k, and measures the effective
power-saving exponent delta_eff.
"""
import sympy as sp
from math import log
from fractions import Fraction

def sieve(n):
    s = [True]*(n+1)
    s[0]=s[1]=False
    for i in range(2, int(n**0.5)+1):
        if s[i]:
            for j in range(i*i, n+1, i):
                s[j]=False
    return s

def primes_upto(n):
    s = sieve(n)
    return [i for i in range(n+1) if s[i]]

def G_set(N):
    s = sieve(N)
    ps = set(i for i in range(N+1) if s[i])
    return sorted(p for p in ps if (N-p) in ps), ps

def R_k(N, delta, ps):
    """count v with N/2+v+d_i and N/2-v-d_i prime for all i."""
    half = N//2
    k = len(delta)
    lo = max(2 - half - max(delta), 2 - half + min(delta), -half)  # keep in prime range
    hi = min((N-2) - half - min(delta), (N-2) - half + max(delta), half)
    cnt = 0
    for v in range(lo, hi+1):
        ok = True
        for d in delta:
            a = half + v + d
            b = half - v - d
            if a not in ps or b not in ps:
                ok = False
                break
        if ok:
            cnt += 1
    return cnt

def singular_series(N, delta, Pmax):
    """reflected singular series, product over primes <= Pmax."""
    k = len(delta)
    ps = list(sp.primerange(2, Pmax+1))
    S = 1.0
    for p in ps:
        res = set()
        for d in delta:
            res.add(d % p)
            res.add((N - d) % p)
        nu = len(res)
        factor = (1.0 - nu/p) * (1.0 - 1.0/p)**(-2*k)
        S *= factor
    return S, ps[-1]

def admissible(N, delta, Pmax=1000):
    ps = list(sp.primerange(2, Pmax+1))
    bad = []
    for p in ps:
        res = set()
        for d in delta:
            res.add(d % p); res.add((N-d) % p)
        if len(res) == p:
            bad.append(p)
    return (len(bad)==0), bad

def main():
    print("="*88)
    print("Binary weight 1_G(v) = 1_P(N/2+v)1_P(N/2-v): R_k as k-fold shifted conv.")
    print("="*88)

    Ns = [120, 240, 500, 1000, 2000, 4000]
    hs = [2, 4, 6, 10, 30]

    # ---- k = 2 : R_2((0,h);N) vs S_2 * N/log^4 N ----
    print("\n[K=2] reflected 2-tuple (4 primes): R_2((0,h);N) vs S_2*N/log^4 N")
    print(f"{'N':>6} {'h':>4} {'adm':>4} {'R_2':>6} {'S_2':>10} {'main':>12} {'ratio':>8} {'off/main':>9}")
    for N in Ns:
        G, ps = G_set(N)
        for h in hs:
            if h >= N//2:
                continue
            adm, bad = admissible(N, (0,h))
            R = R_k(N, (0,h), ps)
            S, _ = singular_series(N, (0,h), 20000)
            if S == 0.0:
                print(f"{N:>6} {h:>4} {str(adm):>4} {R:>6} {S:>10.6f} {'(S=0 inadm)':>12} {'-':>8} {'-':>9}  blocked@={bad}")
                continue
            main = S * N / log(N)**4
            ratio = R/main
            off = abs(R-main)/main
            print(f"{N:>6} {h:>4} {str(adm):>4} {R:>6} {S:>10.6f} {main:>12.2f} {ratio:>8.3f} {off:>9.4f}")

    # ---- k = 3 : a reflected-admissible triple ----
    print("\n[K=3] reflected 3-tuple (6 primes): delta=(0,2,6)")
    print(f"{'N':>6} {'adm':>4} {'R_3':>6} {'S_3':>10} {'main':>12} {'ratio':>8} {'off/main':>9}")
    for N in Ns:
        G, ps = G_set(N)
        delta = (0,2,6)
        adm, bad = admissible(N, delta)
        R = R_k(N, delta, ps)
        S, _ = singular_series(N, delta, 20000)
        if S == 0.0:
            print(f"{N:>6} {str(adm):>4} {R:>6} {S:>10.6f} {'(S=0 inadm)':>12} {'-':>8} {'-':>9}  blocked@={bad}")
            continue
        main = S * N / log(N)**6
        ratio = R/main
        off = abs(R-main)/main
        print(f"{N:>6} {str(adm):>4} {R:>6} {S:>10.6f} {main:>12.2f} {ratio:>8.3f} {off:>9.4f}  bad={bad if bad else ''}")

    # ---- effective exponent delta_eff: off/main ~ N^{-delta_eff} ----
    print("\n[DELTA_EFF] fit  off/main = C * N^{-delta_eff}   (k=2, admissible only)")
    for h in [2, 6, 30]:
        xs, ys = [], []
        for N in Ns:
            G, ps = G_set(N)
            if h >= N//2: continue
            R = R_k(N, (0,h), ps)
            S, _ = singular_series(N, (0,h), 20000)
            if S == 0.0:
                continue
            main = S*N/log(N)**4
            off = abs(R-main)/main
            if off > 0:
                xs.append(log(N)); ys.append(log(off))
        if len(xs) >= 3:
            # least squares slope
            n = len(xs)
            mx = sum(xs)/n; my = sum(ys)/n
            num = sum((x-mx)*(y-my) for x,y in zip(xs,ys))
            den = sum((x-mx)**2 for x in xs)
            slope = num/den
            print(f"  h={h:>2}: Ns used={[round(__import__('math').exp(x)) for x in xs]},  delta_eff ~ {-slope:.3f}  (slope={slope:.3f})")

    # ---- reflection evenness check: 1_G(v)=1_G(-v), R_k(delta)=R_k(-delta) ----
    print("\n[SYMMETRY] 1_G even in v; R_k symmetric in delta -> -delta")
    N = 1000
    G, ps = G_set(N)
    for delta in [(0,2),(0,4,8)]:
        a = R_k(N, delta, ps)
        b = R_k(N, tuple(-d for d in delta), ps)
        print(f"  delta={delta}: R={a}, R(-delta)={b}, equal={a==b}")

    # ---- k=4 sanity: consecutive-window L3 telescoping object ----
    print("\n[K=4] reflected 4-tuple (8 primes): delta=(0,2,4,6)  (admissible check)")
    N = 1000
    G, ps = G_set(N)
    delta=(0,2,4,6)
    adm,bad = admissible(N,delta)
    R = R_k(N, delta, ps)
    S,_ = singular_series(N, delta, 20000)
    main = S*N/log(N)**8
    print(f"  adm={adm} bad={bad}  R_4={R}  main={main:.3f}  ratio={R/main:.3f}  off/main={abs(R-main)/main:.4f}")

    print("\ndone.")

if __name__ == "__main__":
    main()
