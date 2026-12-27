# -*- coding: utf-8 -*-
"""
Check whether the real counterexample gap sequences (G(2270), G(2398)) are
REFLECTED-locally-admissible at LARGE N.  If yes, then by the k-tuple heuristic
the same round-1 S-upper failure (with fixed D1=126/174 = O(1)) is realizable
for arbitrarily large N, where log^2 N -> inf, so the D-bound is vacuous and
the propagation claim fails asymptotically.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
sys.path.insert(0, r'F:\GoldBach\hpe_work\u24')
from core import goldbach_full
from verify_runcost import locally_admissible_reflected, primes_upto


def gaps_of(N):
    G = goldbach_full(N)
    return [G[i + 1] - G[i] for i in range(len(G) - 1)]


pl = primes_upto(100000)
for Nsrc in (2270, 2398):
    gaps = gaps_of(Nsrc)
    n = len(gaps) + 1
    print(f"\nsource G({Nsrc}): n={n}, span={sum(gaps)}")
    print("  reflected-admissible at N = ?")
    for Ntgt in (Nsrc, 10**4, 10**5, 10**6, 10**7, 2**20, 2**24):
        ok, q = locally_admissible_reflected(Ntgt, gaps, pl)
        print(f"    N={Ntgt:>9}: {'YES' if ok else 'NO (fails q=%s)' % q}")
