# -*- coding: utf-8 -*-
"""
propupper/census_fast.py -- fast real-G(N) round-1 S-upper failure census.

Uses a prime list with early break; records every N where round-0 S-upper
holds (5m<=2n) and round-1 S-upper fails (5m'>2n'), with D0, D1, D2.
"""
import sys, math, time
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from attack import step_analysis
from core import sieve_upto


def D_of(g):
    if len(g) < 2:
        return 0
    return max(abs(g[i] - g[i - 1]) for i in range(1, len(g)))


def main():
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    isp = sieve_upto(Nmax)
    primes = [i for i in range(3, Nmax) if isp[i]]
    t0 = time.time()
    rows = []
    for N in range(6, Nmax + 1, 2):
        half = N // 2
        G = []
        for p in primes:
            if p > half:
                break
            if isp[N - p]:
                G.append(p)
        # build full symmetric set [3..N-3]
        if not G:
            continue
        full = []
        for p in G:
            full.append(p)
            if N - p != p:
                full.append(N - p)
        full.sort()
        if len(full) < 5:
            continue
        g = [full[i + 1] - full[i] for i in range(len(full) - 1)]
        st = step_analysis(g)
        n, m = st['n'], st['m']
        if 5 * m > 2 * n:          # round-0 S-upper must hold
            continue
        st1 = step_analysis(st['new_gaps'])
        n1, m1 = st1['n'], st1['m']
        if 5 * m1 <= 2 * n1:       # round-1 S-upper holds -> skip
            continue
        d0 = D_of(g)
        d1 = D_of(st['new_gaps'])
        d2 = D_of(st1['new_gaps']) if len(st1['new_gaps']) >= 2 else 0
        rows.append(dict(N=N, n=n, m=m, n1=n1, m1=m1, D0=d0, D1=d1, D2=d2,
                         D1log2=round(d1 / math.log(N) ** 2, 3),
                         D0log2=round(d0 / math.log(N) ** 2, 3)))
    dt = time.time() - t0
    print(f"Nmax={Nmax} time={dt:.1f}s  round-0-S-upper-valid & round-1-S-upper-fail: {len(rows)}")
    for r in rows:
        print(f"  N={r['N']:>7} n={r['n']:>4} m={r['m']:>3} n'={r['n1']:>3} m'={r['m1']:>3} "
              f"D0={r['D0']:>4} D1={r['D1']:>4} D2={r['D2']:>4} "
              f"D1/log2={r['D1log2']:>6} D0/log2={r['D0log2']:>6}  margin={5*r['m1']-2*r['n1']}")


if __name__ == '__main__':
    main()
