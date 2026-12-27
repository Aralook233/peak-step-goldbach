# -*- coding: utf-8 -*-
"""
hook_detail.py -- extract & fully display the sharpest witness pairs, and
verify the new identity M1 = M1p plus the SDD/X decomposition on REAL G(N).
"""
import itertools, json
from collections import defaultdict
from hook_search import (palindromic_words, compute_stats, GAPS,
                         ORDER_STATS, VALUE_STATS, ALL_COLS)

def sig_val(st, cols):
    return tuple(st[c] for c in cols)

def full_report(n, k, value_cols, mode='full'):
    groups = defaultdict(list)
    for w in palindromic_words(k):
        st = compute_stats(w)
        groups[sig_val(st, value_cols)].append((w, st))
    best = None
    for sig, lst in groups.items():
        if len(lst) < 2:
            continue
        lo = min(lst, key=lambda t: t[1]['S'])
        hi = max(lst, key=lambda t: t[1]['S'])
        if hi[1]['S'] != lo[1]['S']:
            dS = hi[1]['S'] - lo[1]['S']
            if best is None or dS > best[0]:
                best = (dS, lo, hi, sig)
    return best

def show_pair(tag, dS, lo, hi, sig, value_cols):
    w1, st1 = lo
    w2, st2 = hi
    print('=== %s ===' % tag)
    print('  dS = %d' % dS)
    print('  w1 = %s' % (w1,))
    print('  w2 = %s' % (w2,))
    print('  S1 = %d   S2 = %d' % (st1['S'], st2['S']))
    print('  value invariants (should be IDENTICAL):')
    for c in value_cols:
        print('    %-8s %d vs %d  %s' % (c, st1[c], st2[c], 'OK' if st1[c]==st2[c] else 'DIFF'))
    print('  order stats (differ):')
    for c in ORDER_STATS:
        if st1[c] != st2[c]:
            print('    %-8s %d vs %d' % (c, st1[c], st2[c]))

def main():
    # n=6 core witness
    core = ['span', 'TV', 'd2', 'D0', 'W']
    b = full_report(6, 3, core)
    if b:
        dS, lo, hi, sig = b
        show_pair('n=6 CORE witness (span,TV,d2,D0,W)', dS, lo, hi, sig, core)
        # which full value stats differ?
        w1, st1 = lo; w2, st2 = hi
        diff = [c for c in VALUE_STATS if st1[c] != st2[c]]
        print('  value stats that DIFFER between the two n=6 words: %s' % diff)
        print()
    # n=8 full witness
    b = full_report(8, 4, VALUE_STATS)
    if b:
        dS, lo, hi, sig = b
        show_pair('n=8 FULL value-set witness', dS, lo, hi, sig, VALUE_STATS)
        print()
    # n=14 full witness (max dS)
    b = full_report(14, 7, VALUE_STATS)
    if b:
        dS, lo, hi, sig = b
        show_pair('n=14 FULL value-set witness (largest dS)', dS, lo, hi, sig, VALUE_STATS)
        print()

    # ---- verify M1 = M1p and S = 4SDD + X on real G(N) ----
    print('=== real G(N) verification (full antipodal set) ===')
    import numpy as np
    def sieve(lim):
        s = np.ones(lim+1, bool); s[:2] = False
        for i in range(2, int(lim**0.5)+1):
            if s[i]: s[i*i::i] = False
        return np.nonzero(s)[0]
    def goldbach_full(N, primes):
        isp = np.zeros(N+1, bool); isp[primes[primes<=N]] = True
        p = primes[(primes>=3)&(primes<=N-3)]
        return p[isp[N-p]]
    for N in (2**16, 2**18, 2**20):
        pr = sieve(N)
        x = goldbach_full(N, pr)
        g = list(map(int, x[1:]-x[:-1]))
        st = compute_stats(g)
        # M1 = sum d_i A_{i+1}, M1p = sum A_i d_{i+1}  (recompute from g)
        d = [g[i]-g[i-1] for i in range(1, len(g))]
        A = [1 if v>0 else (-1 if v<0 else 0) for v in d]
        na = len(A)
        M1 = sum(d[i]*A[i+1] for i in range(na-1))
        M1p = sum(A[i]*d[i+1] for i in range(na-1))
        dd = sum(d[i]*d[i+1] for i in range(len(d)-1))
        S = sum(A[i]*A[i+1] for i in range(na-1))
        print('N=%d n=%d  M1=%d M1p=%d (equal=%s)  S=%d' %
              (N, st['n'], M1, M1p, M1==M1p, S))
        # S = 4SDD + (2/q)(M1+M1p) - (4/q^2) dd   with D_q closed form, any q
        for q in (7, 101):
            def D(x): return (0.5 if x>0 else (-0.5 if x<0 else 0)) - x/q
            SDD = sum(D(d[i])*D(d[i+1]) for i in range(na-1))
            rhs = 4*SDD + (2/q)*(M1+M1p) - (4/(q*q))*dd
            print('   q=%d: 4SDD=%.6f  S-rhs diff=%.3e' % (q, 4*SDD, S-rhs))

if __name__ == '__main__':
    main()
