# -*- coding: utf-8 -*-
"""
Find ALL round-1 S-upper failures (5m'>2n') up to Nmax, regardless of round-0
S-upper, to confirm whether the phenomenon is confined to small N.
"""
import sys, math, time
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from attack import step_analysis
from core import sieve_upto


def main():
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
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
        st1 = step_analysis(st['new_gaps'])
        if 5 * st1['m'] <= 2 * st1['n']:
            continue
        sup0 = 5 * st['m'] <= 2 * st['n']
        rows.append((N, len(full), st['m'], st1['n'], st1['m'], sup0,
                     5 * st1['m'] - 2 * st1['n']))
    dt = time.time() - t0
    print(f"Nmax={Nmax} time={dt:.1f}s  ALL round-1 S-upper failures: {len(rows)}")
    print(f"largest N: {max(r[0] for r in rows) if rows else None}")
    for r in rows:
        print(f"  N={r[0]:>7} n={r[1]:>4} m={r[2]:>3} n'={r[3]:>3} m'={r[4]:>3} "
              f"Sup0={int(r[5])} margin={r[6]}")


if __name__ == '__main__':
    main()
