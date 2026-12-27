# -*- coding: utf-8 -*-
"""
propupper/census_sup1.py -- real G(N) round-1 S-upper failure census.

For every even N up to Nmax: compute G(N), gaps, round-0 and round-1 stats.
Record round-1 S-upper failures 5m' > 2m (= 2n'), together with D0, D1 and
D1 / log^2 N.  This decides whether the D-bound (D <= C log^2 N) can prevent
the failure at larger N.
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
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 2000000
    isp = sieve_upto(Nmax)
    t0 = time.time()
    fails = []        # round-1 S-upper failures (5m' > 2m)
    fails0_ok = []    # ... with round-0 S-upper holding
    for N in range(6, Nmax + 1, 2):
        # G(N) = {p : p and N-p prime}, p in [3, N-3]
        # build via: p in [3, N-3] odd, isp[p] and isp[N-p]
        G = [p for p in range(3, N - 2, 2) if isp[p] and isp[N - p]]
        if len(G) < 5:
            continue
        g = [G[i + 1] - G[i] for i in range(len(G) - 1)]
        st = step_analysis(g)
        st1 = step_analysis(st['new_gaps'])
        n, m = st['n'], st['m']
        n1, m1 = st1['n'], st1['m']
        sup0 = 5 * m <= 2 * n
        sup1 = 5 * m1 <= 2 * n1
        if not sup1:
            d0 = D_of(g)
            d1 = D_of(st['new_gaps'])
            rec = dict(N=N, n=n, m=m, n1=n1, m1=m1, D0=d0, D1=d1,
                       D1log2=round(d1 / (math.log(N) ** 2), 3),
                       D0log2=round(d0 / (math.log(N) ** 2), 3),
                       sup0=sup0)
            fails.append(rec)
            if sup0:
                fails0_ok.append(rec)
    dt = time.time() - t0
    print(f"Nmax={Nmax}  time={dt:.1f}s")
    print(f"round-1 S-upper failures (5m'>2m): {len(fails)}")
    print(f"  of which round-0 S-upper holds: {len(fails0_ok)}")
    print()
    print("All round-1 S-upper failures (N, n, m, m', D0, D1, D1/log2N):")
    for r in fails[:80]:
        print(f"  N={r['N']:>8} n={r['n']:>4} m={r['m']:>4} m'={r['m1']:>3} "
              f"D0={r['D0']:>5} D1={r['D1']:>5} D1/log2={r['D1log2']:>7} "
              f"D0/log2={r['D0log2']:>7} Sup0={int(r['sup0'])}")
    if len(fails) > 80:
        print(f"  ... ({len(fails)-80} more)")
    print()
    # summary of D1/log2 distribution over round-0-valid failures
    if fails0_ok:
        mx = max(r['D1log2'] for r in fails0_ok)
        last = fails0_ok[-1]
        print(f"round-0-valid failures: count={len(fails0_ok)} "
              f"max D1/log2={mx} last={last}")


if __name__ == '__main__':
    main()
