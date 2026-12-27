# -*- coding: utf-8 -*-
"""
exp3.py -- verify the sharp bound E <= sqrt(2*span) and pin the additive constant.
- unimodal k=7^t family (the conjectured extremizer)
- single-peak asymmetric scan (confirm balanced is optimal)
- broad admissible-template collection (flat, alternation, random, real G(N))
Compute max (E - sqrt(2*span)) over everything admissible.
"""
import sys, math, random
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps, primes_upto, goldbach_full, sieve_upto

def admissible(g, Q=None):
    offs = offsets_from_gaps(g)
    n = len(offs)
    if Q is None:
        Q = max(n, 2)
    return local_analysis(offs, Q)

def E_nonpeak(g):
    L = len(g)
    peaks = set(p for p in range(2, L) if g[p-2] < g[p-1] > g[p])
    E, cur, runs = 0, 0, []
    for p in range(2, L):
        if p not in peaks:
            cur += 1
        else:
            if cur >= 4:
                E += cur - 3
                runs.append(cur)
            cur = 0
    if cur >= 4:
        E += cur - 3
        runs.append(cur)
    return E, runs

def check(g, label):
    an = admissible(g)
    if an['verdict'] != 'ADMISSIBLE':
        return None
    sp = sum(g)
    E, runs = E_nonpeak(g)
    gap = E - math.sqrt(2 * sp)
    return dict(label=label, n=len(g)+1, span=sp, E=E, runs=runs, gap=gap)

def main():
    global_best = None   # max gap (E - sqrt(2 span)) over all admissible
    def record(r):
        nonlocal global_best
        if r is not None and (global_best is None or r['gap'] > global_best['gap']):
            global_best = r

    print("Unimodal k=7^t (extremizer):")
    for t in range(1, 6):
        k = 7 ** t
        if k > 4000:
            # Q = n = 2k too slow beyond ~8000; skip engine, use analytic
            sp = 2 * k * k
            E = 2 * k - 10
            print(f"  t={t} k={k} (analytic) span={sp} E={E} "
                  f"gap={E - math.sqrt(2*sp):.1f}  [E=sqrt(2span)-10]")
            continue
        g = list(range(2, 2*k+1, 2)) + list(range(2*k-2, 1, -2))
        r = check(g, f"unimodal k={k}")
        record(r)
        if r:
            print(f"  t={t} k={k} n={r['n']} span={r['span']} E={r['E']} "
                  f"gap={r['gap']:.1f} {r['runs']}")
        else:
            print(f"  t={t} k={k} NOT admissible")

    print("\nSingle-peak asymmetric scan (confirm balanced optimal):")
    for k in (30, 60, 120, 240):
        # peak at center, left arm length a, right arm length b, a+b fixed = 2(k-2)?
        # simpler: unimodal with k, but shift more mass to one arm.
        # left arm a gaps (increasing), peak, right arm b gaps (decreasing),
        # a + b = 2k - 2 non-peak gaps, E = (a-3)+(b-3) = 2k-8 (a,b>=4)
        for a, b in [(k-2, k-2), (k-2, k-3), (k-2, k-4), (k-4, k-4), (k-6, k-2)]:
            if a < 4 or b < 4:
                continue
            # left arm: 2,4,...,2a then peak; right arm: 2b,2b-2,...,2
            peak = 2 * max(a, b) + 4
            left = list(range(2, 2*a+1, 2)) + [peak]
            right = list(range(2*b, 1, -2))
            g = left + right
            r = check(g, f"asym a={a} b={b}")
            record(r)
            tag = "ADMISSIBLE" if r else "impossible"
            if r:
                print(f"  k={k} a={a} b={b} span={r['span']} E={r['E']} "
                      f"gap={r['gap']:.1f} {tag}")
            else:
                print(f"  k={k} a={a} b={b} {tag}")

    print("\nFlat runs (O(log N) carriers):")
    for ell in (5, 8, 12, 15):
        h = 1
        for q in primes_upto(ell - 1):
            h *= q
        g = [h] * (ell - 1)
        r = check(g, f"flat ell={ell} h={h}")
        record(r)
        print(f"  ell={ell} h={h} span={sum(g)} E={max(0, ell-5)} "
              f"gap={r['gap'] if r else float('-inf'):.1f} "
              f"{'ADMISSIBLE' if r else 'impossible'}")

    print("\nReal G(N) reference (n ~ N/123.7):")
    for N in (2**16, 2**18):
        G = goldbach_full(N)
        g = [G[i+1] - G[i] for i in range(len(G)-1)]
        sp = sum(g)
        E, runs = E_nonpeak(g)
        print(f"  N={N} n={len(G)} span={sp} E={E} E/sqrt(2span)={E/math.sqrt(2*sp):.4f} "
              f"gap={E - math.sqrt(2*sp):.1f}")

    print()
    print("=" * 70)
    if global_best:
        print(f"MAX (E - sqrt(2 span)) over all admissible = {global_best['gap']:.3f}")
        print(f"  at {global_best['label']}: n={global_best['n']} span={global_best['span']} "
              f"E={global_best['E']} runs={global_best['runs']}")
    print("Conjecture: sup E = sqrt(2*span) - 10  (unimodal k=7^t), so E <= sqrt(2 span).")

if __name__ == '__main__':
    main()
