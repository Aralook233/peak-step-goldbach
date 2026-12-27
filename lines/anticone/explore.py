# -*- coding: utf-8 -*-
"""Extremal exploration: max TV/(nD) over locally admissible palindromic even gap seqs.
Density measure: rho = n * ln(span)^2 / span  (real G(N) has rho ~ 1.5)."""
import sys, math, itertools
sys.path.insert(0, r"F:\GoldBach\hpe_work\template")
from core import local_analysis, stats_from_gaps, offsets_from_gaps

def tv_nd(g):
    n = len(g) + 1
    if n < 3:
        return 0.0, 0, 0, 0
    TV = sum(abs(g[i]-g[i-1]) for i in range(1, len(g)))
    D = max(abs(g[i]-g[i-1]) for i in range(1, len(g)))
    span = sum(g)
    rho = n * math.log(span)**2 / span if span > 1 else 0.0
    return (TV/(n*D) if D else 0.0), TV, D, span, rho

def admissible(g, Q=None):
    offs = offsets_from_gaps(g)
    n = len(g)+1
    if Q is None:
        Q = n
    an = local_analysis(offs, Q=Q)
    return an['verdict'] != 'IMPOSSIBLE', an['verdict']

def exhaustive(n, alphabet, Q=None):
    """Exhaustive over palindromic even gap seqs of length n-1."""
    half = (n-1)//2 if (n-1)%2==0 else (n-1)//2+1  # careful with palindrome
    best = []
    # palindromic: g[i]=g[n-2-i]; free indices 0..ceil((n-1)/2)-1
    L = n-1
    free = (L+1)//2  # number of free gap values (palindrome)
    seen = set()
    import itertools
    for tup in itertools.product(alphabet, repeat=free):
        g = list(tup)
        # build palindrome
        gfull = []
        for i in range(L):
            j = i if i < free else L-1-i
            gfull.append(g[j])
        if tuple(gfull) in seen:
            continue
        seen.add(tuple(gfull))
        ok, v = admissible(gfull, Q)
        if not ok:
            continue
        r, TV, D, span, rho = tv_nd(gfull)
        best.append((r, TV, D, span, rho, gfull, v))
    best.sort(key=lambda x: -x[0])
    return best[:5]

if __name__ == '__main__':
    import time
    # small-n exhaustive with Q=n
    for n in range(6, 15, 2):
        alph = list(range(2, 14, 2))
        t0 = time.time()
        b = exhaustive(n, alph, Q=n)
        dt = time.time()-t0
        print(f"n={n}: top TV/(nD) over admissible (alphabet 2..12):")
        for r, TV, D, span, rho, g, v in b[:3]:
            print(f"   {r:.4f}  TV={TV} D={D} span={span} rho={rho:.4f} gaps={g}")
        print(f"   (alphabet {alph}, {dt:.1f}s)")
