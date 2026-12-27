# -*- coding: utf-8 -*-
"""check.py -- correctness anchor: reproduce 2^20 values from FINAL_STATUS/padic."""
import numpy as np, sys, time
sys.path.insert(0, r"F:\GoldBach\hpe_work\wild2b")
from core import sieve_upto, goldbach_full, gap_stats, step_positions, rounds_stats

def main():
    t0 = time.time()
    N = 1 << 20
    primes = sieve_upto(N)
    x = goldbach_full(N, primes)
    g = np.diff(x)
    st = gap_stats(g)
    n = len(x)
    print("N = 2^20  n =", n)
    for k in ("m", "C", "S", "b", "E", "ties", "D0", "W", "TV"):
        v = st[k]
        print(f"  {k:5s} = {v}   ({k}/n = {v/n:.4f})" if isinstance(v, (int, np.integer)) else f"  {k:5s} = {v}")
    print("  S/n =", round(st['S'] / n, 4), " expected -0.3457")
    print("  m/n =", round(st['m'] / n, 4), " expected 0.3292")
    print("  C/n =", round(st['C'] / n, 4), " expected 0.6531")
    print("  ties/n =", round(st['ties'] / n, 4), " expected 0.0201")
    print("  E_N = S + (n-3)/3 =", round(st['S'] + (n - 3) / 3, 3), " expected -106")
    print("  b/n =", round(st['b'] / n, 4), " expected 0.1366")
    # I0, I3, I11 exact identities
    print("  I0: sum(d) =", int(st['d'].sum()), " (expected 0)")
    print("  I11: 2C - ((n-3)-D0-S) =", 2 * st['C'] - ((n - 3) - st['D0'] - st['S']))
    print("  I3: 2(m-mv) - (B+D0-2T1-T0) =",
          2 * (st['m'] - st['mv']) - (st['B'] + st['D0'] - 2 * st['T1'] - st['T0']))
    # antisymmetry A[n+1-i] = -A_i  (0-based: A[j] = -A[L-1-1-j]?)
    A = st['A']
    L = len(A)
    bad = sum(1 for j in range(L) if A[j] != -A[L - 1 - j])
    print("  antisymmetry violations =", bad, " (expected 0)")
    # rounds
    rs = rounds_stats(N, primes, 6)
    print("rounds:", [(r['n'], r['m'], round(r['m']/r['n'],4)) for r in rs if r])
    print("elapsed %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
