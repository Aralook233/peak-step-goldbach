# -*- coding: utf-8 -*-
"""final_data.py — last data values for the REPORT."""
import numpy as np
import sys
sys.path.insert(0, r"F:\GoldBach\hpe_work\route1")
from route1_verify import gap_stats, sieve_upto, goldbach_full, walls

LIM = 1 << 22
primes = sieve_upto(LIM)
for N in [1 << 16, 1 << 18, 1 << 20, 1 << 22]:
    s = goldbach_full(N, primes)
    g = np.diff(s).astype(np.int64)
    st = gap_stats(g)
    w = walls(st)
    k = st['n'] // 2
    dk = int(g[k] - g[k - 1])
    Sh = (st['S'] - (-1 if dk != 0 else 0)) // 2
    print(f"N=2^{int(np.log2(N))}: n={st['n']} m={st['m']} C={st['C']} "
          f"D0={st['D0']} T={st['ties']} B={st['B']} T1={st['T1']} T0={st['T0']} "
          f"W={st['W']} S={st['S']} S_half={Sh} E/n={(st['S']+(st['n']-3)/3)/st['n']:.4f} "
          f"wallU={w['wallU']:.1f} wallL={w['wallL']:.1f} "
          f"mU={(st['S']-w['wallU'])/st['n']:.4f} mL={(w['wallL']-st['S'])/st['n']:.4f}")
