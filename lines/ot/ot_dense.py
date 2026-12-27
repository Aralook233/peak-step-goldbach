"""
hpe-ot follow-up: densify the large-N region to resolve plateau vs 1/sqrt(n).
Also: large-n-only exponent fit, and tie-free peak fraction (m over non-tie pairs).
"""
import numpy as np, math, json
from itertools import permutations
from scipy.optimize import linprog
from ot_analysis import (sieve, sign_word, m_S, pattern_hist, eulerian_dist,
                         w1, _CACHE)

def main():
    Nmax = 1 << 27
    isprime = sieve(Nmax)
    primes = np.nonzero(isprime[3::2])[0] * 2 + 3
    P_E = {k: eulerian_dist(k, 2) for k in (2, 3, 4, 5)}

    # dense N sweep: powers of 2 and midpoints, from 2^21 to 2^27
    Ns = []
    for j in range(21, 27):
        base = 1 << j
        Ns += [base, base + (base >> 1), base + (base >> 2),
               base + (base >> 1) + (base >> 2)]
    Ns.append(1 << 27)
    Ns = sorted(set(Ns))

    print("N, n, m/n, E_N/n, ties%, W1k2, W1k3, W1k4, W1k5, W1k2*sqrt(n), W1k3*sqrt(n)")
    rows = []
    for N in Ns:
        n, g, d, A = sign_word(N, primes, isprime)
        m, S = m_S(A, n)
        E = S + (n - 3) / 3.0
        ties = int(np.sum(A == 0))
        ws = {}
        for k in (2, 3, 4, 5):
            mu, L = pattern_hist(A, k, 2)
            ws[k] = w1(mu, P_E[k], 2, k)
        rows.append((N, n, m/n, E/n, ties, ws))
        print(f"{N}  {n}  {m/n:.5f}  {E/n:+.5f}  {100*ties/(n-2):.2f}  "
              f"{ws[2]:.5f}  {ws[3]:.5f}  {ws[4]:.5f}  {ws[5]:.5f}  "
              f"{ws[2]*math.sqrt(n):.3f}  {ws[3]*math.sqrt(n):.3f}", flush=True)

    # large-n-only fit (n >= 27000, i.e. N >= 2^22)
    big = [r for r in rows if r[1] >= 27000]
    print(f"\nlarge-n-only fit (n>={big[0][1]}, {len(big)} points):")
    lnn = np.array([math.log(r[1]) for r in big])
    for k in (2, 3, 4, 5):
        y = np.array([math.log(r[5][k]) for r in big])
        a, b = np.polyfit(lnn, y, 1)
        r2 = 1 - np.sum((y - (a*lnn+b))**2)/np.sum((y-y.mean())**2)
        print(f"  k={k}: alpha={-a:.3f}  R^2={r2:.4f}")

    # m/n mean over the large-n plateau and its std error
    mn = np.array([r[2] for r in big])
    print(f"\nlarge-n m/n: mean={mn.mean():.5f}  std={mn.std(ddof=1):.5f}  "
          f"n={len(big)}  -> deviation from 1/3 = {mn.mean()-1/3:+.5f} "
          f"(= {(mn.mean()-1/3)/(mn.std(ddof=1)/math.sqrt(len(big))):.1f} sigma)")

    # tie-free peak fraction: peaks among NON-tie adjacent pairs
    #   (the exchangeable model predicts 1/3 here; m/n includes tie dilution)
    print("\nN, m, n_non_tie_pairs, m/(non-tie pairs) [peak fraction, tie-free]:")
    for N in [1<<16, 1<<20, 1<<24, 1<<27]:
        n, g, d, A = sign_word(N, primes, isprime)
        m, S = m_S(A, n)
        # adjacent pairs (A_i, A_{i+1}) with NEITHER tie -> can be peaks
        pair_ok = (A[:-1] != 0) & (A[1:] != 0)
        n_non_tie = int(np.sum(pair_ok))
        # peaks among non-tie pairs
        m_nontie = int(np.sum((A[:-1] == 1) & (A[1:] == -1) & pair_ok))
        print(f"  N=2^{int(math.log2(N))}: m={m}  non_tie_pairs={n_non_tie}  "
              f"m/n={m/n:.5f}  m/(non-tie)={m_nontie/n_non_tie:.5f}")

if __name__ == '__main__':
    main()
