# -*- coding: utf-8 -*-
"""Final E_max scan: unimodal vs tie-top V family, exact engine verification."""
import sys, math
sys.path.insert(0, r'F:\GoldBach\hpe_work\knapsack')
import knapsack as K
from knapsack import admissible, stats_from_gaps, E_nonpeak, unimodal_gaps

def tietop_gaps(k):
    """Tie-top V: gaps 2,4,...,2k, 2k, 2k-2,...,2 ; n = 2k+1, span = 2k^2+2k, E = 2k-5."""
    return list(range(2, 2 * k + 1, 2)) + [2 * k] + list(range(2 * k - 2, 1, -2))

print('final E_max table (span budget N-6), unimodal + tie-top V, engine Q=n exact:')
for N in (2**14, 2**16, 2**18, 2**20, 2**22):
    best = (0, None)
    kmax = int(math.isqrt(N // 2)) + 1
    for k in range(2, min(kmax, 4000) + 1):
        # unimodal
        if 2 * k * k <= N - 6:
            g = unimodal_gaps(k)
            if admissible(g, max(2 * k, 2))['verdict'] == 'ADMISSIBLE':
                E = 2 * k - 10
                if E > best[0]:
                    best = (E, ('unimodal', k, 2 * k * k))
        # tie-top V (necessary residues mod 3,5 from the QR-shift analysis)
        if k % 3 == 0 and k % 5 == 4:
            span = 2 * k * k + 2 * k
            if span <= N - 6:
                g = tietop_gaps(k)
                if admissible(g, max(2 * k + 1, 2))['verdict'] == 'ADMISSIBLE':
                    E = 2 * k - 5
                    if E > best[0]:
                        best = (E, ('tietop', k, span))
    E, arg = best
    kind, k, span = arg
    n = 2 * k if kind == 'unimodal' else 2 * k + 1
    print(f"  N=2^{int(math.log2(N))}: E_max={E} ({kind} k={k} n={n} span={span} "
          f"E/n={E/n:.4f} E/sqrt(span)={E/math.sqrt(span):.4f}   sqrt(2N)={math.sqrt(2*N):.1f})")
    print(f"      needed for closure: E <= n/5-6 with real n~N/123.7 => {N/618.3:.0f}; "
          f"template's own n/5-6 = {n/5-6:.1f}")
