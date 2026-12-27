# -*- coding: utf-8 -*-
"""Verify the lead's reduction X = O(n*TV/(nD)) = O(N/D), and the equivalence
X = o(n)  <=>  D = omega(log^2 N).  Uses xterm identities I1/I3/I5."""
import sys, math
sys.path.insert(0, r"F:\GoldBach\hpe_work\template")
from core import sieve_upto, goldbach_full

for k in (16, 18, 20, 22, 24, 26, 27):
    N = 2**k
    isp = sieve_upto(N)
    G = goldbach_full(N, isp)
    n = len(G)
    g = [G[i+1]-G[i] for i in range(n-1)]
    d = [g[i]-g[i-1] for i in range(1, n-1)]   # d_2..d_{n-1}
    TV = sum(abs(x) for x in d)
    D = max(abs(x) for x in d)
    # P = sum d_p d_{p+1}  (p=2..n-2), M1 = sum d_p sgn(d_{p+1})
    P = sum(d[i]*d[i+1] for i in range(len(d)-1))
    M1 = sum(d[i]*(1 if d[i+1] > 0 else (-1 if d[i+1] < 0 else 0)) for i in range(len(d)-1))
    q = 2*D+1
    X = (4.0/q)*M1 - (4.0/q**2)*P     # xterm: X = (4/q)M1 - (4/q^2)P
    bound_q = (4.0/q)*TV              # X/q-part bound
    bound_p = (4.0/q**2)*D*TV         # P-part: |P| <= sum d^2 <= D*TV
    mu = (N-6)/n
    print(f"2^{k}: n={n:>6} D={D:>5} mu={mu:>6.1f} D/mu={D/mu:>5.2f} "
          f"X={X:>9.1f} X/n={X/n:>7.3f}  "
          f"Xq-bound={bound_q/n:>6.3f}n XP-bound={bound_p/n:>6.3f}n "
          f"N/D={N/D:>8.1f} N/D vs n={N/D/n:>6.3f}")
