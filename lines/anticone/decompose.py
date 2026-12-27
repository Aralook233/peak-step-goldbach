# -*- coding: utf-8 -*-
"""Decomposition TV/(nD) = (TV/span) * (mu/D), plus extremal family frontiers."""
import sys, math
sys.path.insert(0, r"F:\GoldBach\hpe_work\template")
from core import sieve_upto, goldbach_full, local_analysis, offsets_from_gaps

def decompose(N):
    isp = sieve_upto(N)
    G = goldbach_full(N, isp)
    n = len(G)
    g = [G[i+1]-G[i] for i in range(n-1)]
    TV = sum(abs(g[i]-g[i-1]) for i in range(1, n-1))
    D = max(abs(g[i]-g[i-1]) for i in range(1, n-1)) if n >= 3 else 0
    span = N - 6
    mu = span/(n-1) if n > 1 else 0
    TVspan = TV/span if span else 0
    muD = mu/D if D else 0
    Dmu = D/mu if mu else 0
    return dict(N=N, n=n, D=D, mu=mu, TV=TV, TVspan=TVspan, muD=muD, Dmu=Dmu,
                ratio=TV/(n*D) if D else 0)

print("=== real G(N): TV/(nD) = (TV/span)*(mu/D) decomposition ===")
print(f"{'N':>9} {'n':>7} {'TV/span':>8} {'D/mu':>7} {'mu/D':>7} {'TV/(nD)':>8} "
      f"{'D/(mu*ln n)':>11} {'D/(mu*(lnlnN)^2)':>16}")
for k in range(10, 28):
    r = decompose(2**k)
    ln_n = math.log(r['n']); lnln = math.log(math.log(2**k))
    print(f"{r['N']:>9} {r['n']:>7} {r['TVspan']:>8.4f} {r['Dmu']:>7.2f} "
          f"{r['muD']:>7.4f} {r['ratio']:>8.4f} "
          f"{r['Dmu']/ln_n:>11.3f} {r['Dmu']/(lnln**2):>16.3f}")

print()
print("=== identity check: ratio == (TV/span)*(mu/D) ===")
for k in (20, 27):
    r = decompose(2**k)
    print(f"N=2^{k}: ratio={r['ratio']:.5f}, (TV/span)*(mu/D)={r['TVspan']*r['muD']:.5f}")

# ---- extremal families ----
print()
print("=== Lambda-hump family (monotone up-down), gaps 2,4,...,2k,...,2 ===")
print(f"{'k':>6} {'n':>6} {'span':>10} {'TV/(nD)':>8} {'rho=n ln^2/span':>16}")
for k in (3, 7, 15, 31, 63, 127, 255, 511, 1023):
    g = list(range(2, 2*k+1, 2)) + list(range(2*k-2, 0, -2))
    n = len(g)+1; span = sum(g)
    TV = sum(abs(g[i]-g[i-1]) for i in range(1,len(g)))
    D = max(abs(g[i]-g[i-1]) for i in range(1,len(g)))
    rho = n*math.log(span)**2/span
    print(f"{k:>6} {n:>6} {span:>10} {TV/(n*D):>8.4f} {rho:>16.4f}")

print()
print("=== uniform alternation (2,H,2,H,...,2,H), H = primorial(k+1)-2 ===")
def primorial(k):
    # product of primes <= k
    p = 1
    for i in range(2, k+1):
        if all(i % j for j in range(2, int(i**0.5)+1)):
            p *= i
    return p
print(f"{'k':>6} {'n=2k+2':>7} {'H':>10} {'span':>12} {'TV/(nD)':>8} {'rho':>14}")
for k in range(1, 12):
    H = primorial(k+1) - 2   # d = H+2 = primorial(k+1) divisible by primes <= k+1
    if H % 2: H -= 1
    if H < 4: H = 4          # need H > 2 for true alternation
    g = []
    for j in range(k+1):
        g.append(2); g.append(H)
    n = len(g)+1; span = sum(g)
    TV = sum(abs(g[i]-g[i-1]) for i in range(1,len(g)))
    D = max(abs(g[i]-g[i-1]) for i in range(1,len(g)))
    if D == 0:
        print(f"{k:>6} {n:>7} {H:>10} {span:>12} {'(flat)':>8} {'':>14}")
        continue
    rho = n*math.log(span)**2/span if span > 1 else 0
    print(f"{k:>6} {n:>7} {H:>10} {span:>12} {TV/(n*D):>8.4f} {rho:>14.4f}")
