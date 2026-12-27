# -*- coding: utf-8 -*-
"""
frontier2.py -- (i) extended falsification frontier n = 18, 20, 22;
                (ii) verification of the alternation q-regime theorem:
  For palindromic strict alternation (a,b,a,b,...,a), n = 2k+2, d = a+b:
    q <= k+1      : admissible  ==>  q | a  or  q | d     (else >=2 multiples of q at every shift)
    k+2 <= q <= 2k+2 : admissible  ==>  q | a  or  q | d  or  a/d = +-m (mod q), 1 <= m <= q-k-2
    q >= 2k+3     : always admissible (pigeonhole on the two APs)
  Checked as implications over the (a,b) grid and by a direct brute-force
  comparison with the exact local analysis.
"""
import json
from itertools import product
from core import stats_from_gaps, wall_verdicts, local_analysis, offsets_from_gaps, primes_upto

OUT = []

def log(*a):
    OUT.append(' '.join(str(x) for x in a))
    print(*a)

# ---------------------------------------------------------------- frontier n=18..22

def frontier_upper(n, alpha, Q=47):
    L = n - 1
    h = (L + 1) // 2
    best = -1e9
    g_best = None
    mmax = 0
    ntest = 0
    for half in product(alpha, repeat=h):
        g = tuple(list(half) + list(half[:L - h][::-1]))
        st = stats_from_gaps(g)
        if st['m'] > mmax:
            mmax = st['m']
        wv = wall_verdicts(st)
        if wv['up_margin'] <= 0:
            continue
        ntest += 1
        an = local_analysis(offsets_from_gaps(g), Q)
        if an['verdict'] == 'IMPOSSIBLE':
            continue
        if wv['up_margin'] > best:
            best = wv['up_margin']
            g_best = g
    log('  n=%2d: mmax=%d  upper-violators=%d  best admissible up_margin=%.2f  tpl=%s'
        % (n, mmax, ntest, best, g_best))
    return dict(n=n, mmax=mmax, best=best, g_best=list(g_best) if g_best else None)

# ---------------------------------------------------------------- alternation theorem check

def alt_regime_check(n, a, b):
    """Predict admissibility from the q-regime theorem.  Returns predicted verdict + reasons."""
    k = (n - 2) // 2
    d = a + b
    for q in primes_upto(k + 1):
        if a % q and d % q:
            return 'IMPOSSIBLE', ('q_le_k1', q)
    for q in primes_upto(2 * k + 2):
        if q <= k + 1:
            continue
        if a % q == 0 or d % q == 0:
            continue
        # need a/d = +-m mod q, 1 <= m <= q-k-2
        inv = pow(d % q, -1, q)
        t = (a % q) * inv % q
        ok = False
        for m in range(1, q - k - 1):
            if t == m % q or t == (-m) % q:
                ok = True
                break
        if not ok:
            return 'IMPOSSIBLE', ('mid_q', q, t)
    return 'ADMISSIBLE', None

def alt_theorem_verify(nmax=20, amax=300, Q=47):
    log()
    log('== alternation q-regime theorem vs exact local analysis (a,b <= %d) ==' % amax)
    allok = True
    for n in range(8, nmax + 1, 2):
        k = (n - 2) // 2
        mism = 0
        tot = 0
        adm = 0
        minspan = 10 ** 18
        argmin = None
        for a in range(2, amax + 1, 2):
            for b in range(2, amax + 1, 2):
                if a == b:
                    continue
                g = [a, b] * k + [a]
                s = offsets_from_gaps(g)
                an = local_analysis(s, Q)
                pred, reason = alt_regime_check(n, a, b)
                tot += 1
                if an['verdict'] == 'ADMISSIBLE':
                    adm += 1
                    span = s[-1]
                    if span < minspan:
                        minspan = span
                        argmin = (a, b)
                agree = (an['verdict'] == pred)
                # PINNED counts as agreeing with IMPOSSIBLE-free-residue (both have sizeF=0);
                # treat PINNED as agreeing when pred in ('IMPOSSIBLE',) or (pred=='ADMISSIBLE' and False)
                if an['verdict'] == 'PINNED':
                    agree = (pred != 'ADMISSIBLE')
                if not agree:
                    mism += 1
                    if mism <= 3:
                        log('   MISMATCH n=%d a=%d b=%d: exact=%s pred=%s reason=%s'
                            % (n, a, b, an['verdict'], pred, reason))
        log('  n=%2d (k=%d): %d/%d admissible, min span=%d (a,b)=%s, mismatches=%d'
            % (n, k, adm, tot, minspan, argmin, mism))
        allok = allok and (mism == 0)
    log('  theorem vs exact analysis: %s' % ('ALL AGREE' if allok else 'MISMATCHES FOUND'))

def main():
    alpha = tuple(range(2, 12, 2))
    log('== extended falsification frontier (upper side), alphabet %s ==' % (alpha,))
    rows = []
    for n in (18, 20, 22):
        rows.append(frontier_upper(n, alpha, 47))
    alt_theorem_verify(20, 300, 47)
    with open('frontier2.out', 'w') as f:
        f.write('\n'.join(OUT) + '\n')
    with open('frontier2.json', 'w') as f:
        json.dump(rows, f, indent=1)

if __name__ == '__main__':
    main()
