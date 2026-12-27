# -*- coding: utf-8 -*-
"""
sweep.py -- Phase 1 feasibility sweep (plan 4, falsification side).

Q1: How far outside the S-walls can constrained palindrome even-gap templates go?
    (constraints: palindrome, even positive, C1-C6, identities, TV laws)
Q2: Local (CRT) status of the extreme families:
    - strict alternation cap (upper wall attack)
    - Lambda/V/flat families (lower wall attack)
    - max m/n among LOCALLY ADMISSIBLE palindromes (falsification frontier)
Outputs: sweep.out (text), frontier.json (data)
"""
import json
from itertools import product
from core import (stats_from_gaps, wall_verdicts, constraint_report,
                  local_analysis, offsets_from_gaps, primes_upto, search_embed)

OUT = []

def log(*a):
    OUT.append(' '.join(str(x) for x in a))
    print(*a)

# ---------------------------------------------------------------- Q1: extremes

def palindromes(n, alpha):
    """All palindromic gap vectors of length n-1 over alphabet alpha."""
    L = n - 1
    h = (L + 1) // 2
    for half in product(alpha, repeat=h):
        g = list(half) + list(half[:L - h][::-1])
        yield g

def sweep_extremes(nmax=16, alpha=tuple(range(2, 12, 2))):
    log('== Q1: extremes over ALL palindromic even-gap templates (alphabet %s) ==' % (alpha,))
    log(' n | Smin  | Smax  | mmin | mmax | maxUpMarg | maxLoMarg | tpls')
    rows = []
    for n in range(4, nmax + 1):
        L = n - 1
        h = (L + 1) // 2
        tot = len(alpha) ** h
        Smin, Smax = 10 ** 9, -10 ** 9
        mmin, mmax = 10 ** 9, -10 ** 9
        up_best = -1e9
        lo_best = -1e9
        g_up = g_lo = None
        cnt = 0
        for half in product(alpha, repeat=h):
            g = tuple(list(half) + list(half[:L - h][::-1]))
            st = stats_from_gaps(g)
            wv = wall_verdicts(st)
            cnt += 1
            S, m = st['S'], st['m']
            if S < Smin:
                Smin = S
            if S > Smax:
                Smax = S
            if m < mmin:
                mmin = m
            if m > mmax:
                mmax = m
            if wv['up_margin'] > up_best:
                up_best = wv['up_margin']
                g_up = g
            if wv['lo_margin'] > lo_best:
                lo_best = wv['lo_margin']
                g_lo = g
        rows.append(dict(n=n, Smin=Smin, Smax=Smax, mmin=mmin, mmax=mmax,
                         up_best=up_best, lo_best=lo_best,
                         g_up=list(g_up), g_lo=list(g_lo), tpls=cnt))
        log(' %2d | %4d | %4d | %3d | %3d | %9.2f | %9.2f | %d'
            % (n, Smin, Smax, mmin, mmax, up_best, lo_best, cnt))
    return rows

def verify_extreme_templates(rows):
    """Constraint check on the S-extremal templates found above."""
    log()
    log('== constraint check on extreme templates (C1-C6, identities, TV) ==')
    allok = True
    for r in rows:
        for tag, g in (('up', r['g_up']), ('lo', r['g_lo'])):
            st, chk = constraint_report(g)
            bad = [k for k, v in chk.items() if v is False]
            if bad:
                allok = False
                log('  n=%d %s template: FAILED %s' % (r['n'], tag, bad))
            else:
                log('  n=%d %s template: all constraints OK (n=%d m=%d S=%d W=%d TV=%d)'
                    % (r['n'], tag, st['n'], st['m'], st['S'], st['W'], st['TV']))
    return allok

# ---------------------------------------------------------------- Q2a: alternation cap

def alternation_cap(nmax=16, amax=200, Q=47):
    log()
    log('== Q2a: strict alternation cap: palindromic (a,b,a,b,...,a), n = 2k+2 ==')
    log('  verdicts over a,b in {2,4,...,%d} (Q=%d):' % (amax, Q))
    for n in range(6, nmax + 1, 2):
        L = n - 1
        k = L // 2
        assert L % 2 == 1
        counts = {'IMPOSSIBLE': 0, 'ADMISSIBLE': 0, 'PINNED': 0}
        examples = {'ADMISSIBLE': None, 'PINNED': None, 'IMPOSSIBLE': None}
        for a in range(2, amax + 1, 2):
            for b in range(2, amax + 1, 2):
                if a == b:
                    continue
                g = [a, b] * k + [a]
                s = offsets_from_gaps(g)
                an = local_analysis(s, Q)
                counts[an['verdict']] += 1
                if examples[an['verdict']] is None:
                    examples[an['verdict']] = (a, b, an)
        log('  n=%2d (k=%d): IMPOSSIBLE=%d ADMISSIBLE=%d PINNED=%d   e.g. %s'
            % (n, k, counts['IMPOSSIBLE'], counts['ADMISSIBLE'], counts['PINNED'],
               {k2: (v2[0], v2[1]) for k2, v2 in examples.items() if v2}))
    return counts

def alternation_examples():
    """Explicit realizations of the n=10,12 alternation survivors."""
    log()
    log('== alternation survivors: explicit embedding search (sieve to 2e7) ==')
    for tag, g, Q in [
        ('n=10 (2,28)', [2, 28, 2, 28, 2, 28, 2, 28, 2], 47),
        ('n=12 (42,18)', [42, 18] * 5 + [42], 47),
        ('n=12 (66,84)', [66, 84] * 5 + [66], 47),
        ('n=12 (6,24)', [6, 24] * 5 + [6], 47),
        ('n=8 (2,4)', [2, 4, 2, 4, 2, 4, 2], 47),
        ('n=14 (10,200)', [10, 200] * 6 + [10], 47),
        ('n=14 (42,18)', [42, 18] * 6 + [42], 47),
        ('n=14 (6,24)', [6, 24] * 6 + [6], 47),
        ('n=16 (20,190)', [20, 190] * 7 + [20], 47),
    ]:
        s = offsets_from_gaps(g)
        an = local_analysis(s, Q)
        st = stats_from_gaps(g)
        wv = wall_verdicts(st)
        hits = []
        if an['verdict'] != 'IMPOSSIBLE':
            hits, _ = search_embed(s, B=20000000, Q=Q)
        log('  %s: verdict=%s  n=%d m=%d ratio=%.4f up_margin=%.2f  hits=%s'
            % (tag, an['verdict'], st['n'], st['m'], wv['ratio'], wv['up_margin'],
               hits[:3] if hits else []))
        if an['verdict'] == 'PINNED':
            log('      pins: %s' % (an['pins'],))
        if an['verdict'] == 'IMPOSSIBLE':
            log('      cert: witness q=%s' % (an['cert'][0],))

def deep_search(g, B=1000000000, Qs=13):
    """Targeted deep search over allowed classes mod primorial(Qs) with MR."""
    from core import crt_classes, primes_upto, is_prime_mr
    s = offsets_from_gaps(g)
    an = local_analysis(s, 47)
    if an['verdict'] != 'ADMISSIBLE':
        return [], an
    res_list, Ps = crt_classes(an['Fq'], Qs)
    small = primes_upto(1000)
    hits = []
    for r0 in res_list:
        r = r0 if r0 >= 3 else r0 + Ps
        if r % 2 == 0:
            r += Ps
        while r <= B:
            good = True
            for s_ in s:
                v = r + s_
                for p in small:
                    if v % p == 0:
                        good = False
                        break
                if not good:
                    break
            if good and all(is_prime_mr(r + s_) for s_ in s):
                hits.append((r, 2 * r + s[-1]))
                if len(hits) >= 3:
                    return hits, an
            r += Ps
    return hits, an

# ---------------------------------------------------------------- Q2b: Lambda/V/flat

def lower_families(Q=47):
    log()
    log('== Q2b: lower-wall families (Lambda / V / flat), n = 2s+1 or 2s+2 ==')
    # Lambda(s): gaps g1<...<gs, gs,...,g1  -> n = 2s+1 (central tie)
    # V(s):      gaps g1>...>gs, gs,...,g1  -> n = 2s+1
    # flat(h):   n-1 copies of h           -> any n
    for s in (2, 3, 4, 5):
        for kind, gs in (('Lambda', [2 * j for j in range(2, 2 + s)]),
                         ('Lambda6', [6 * j for j in range(1, 1 + s)]),
                         ('V', list(reversed([2 * j for j in range(2, 2 + s)]))),
                         ('V6', list(reversed([6 * j for j in range(1, 1 + s)])))):
            g = gs + list(reversed(gs))
            s_ = offsets_from_gaps(g)
            an = local_analysis(s_, Q)
            st = stats_from_gaps(g)
            wv = wall_verdicts(st)
            log('  %s s=%d gaps=%s: n=%d m=%d ratio=%.4f lo_margin=%.2f verdict=%s%s'
                % (kind, s, gs, st['n'], st['m'], wv['ratio'], wv['lo_margin'],
                   an['verdict'], ' pins=%s' % an['pins'] if an['verdict'] == 'PINNED' else ''))
    for h in (2, 6, 30, 210, 2310):
        for n in (5, 9, 17):
            g = [h] * (n - 1)
            s_ = offsets_from_gaps(g)
            an = local_analysis(s_, Q)
            st = stats_from_gaps(g)
            wv = wall_verdicts(st)
            hits = []
            if an['verdict'] != 'IMPOSSIBLE':
                hits, _ = search_embed(s_, B=20000000, Q=Q)
            log('  flat h=%d n=%d: m=%d ratio=%.4f lo_margin=%.2f verdict=%s hits=%s'
                % (h, n, st['m'], wv['ratio'], wv['lo_margin'], an['verdict'], hits[:3]))

# ---------------------------------------------------------------- Q2c: admissible frontier

def admissible_frontier(nmax=16, alpha=tuple(range(2, 12, 2)), Q=47, thresh=0.30):
    log()
    log('== Q2c: falsification frontier: extreme wall margins among LOCALLY ADMISSIBLE ==')
    log('       palindromes (alphabet %s, Q=%d); threshold m/n >= %.2f for local test'
        % (alpha, Q, thresh))
    log(' n | mmax | mmaxAdm | maxUpMargAdm | maxLoMargAdm | bestUpTpl | bestLoTpl')
    rows = []
    for n in range(6, nmax + 1):
        L = n - 1
        h = (L + 1) // 2
        mmax = 0
        up_best = -1e9
        lo_best = -1e9
        g_up = g_lo = None
        mmaxAdm = -1
        for half in product(alpha, repeat=h):
            g = tuple(list(half) + list(half[:L - h][::-1]))
            st = stats_from_gaps(g)
            wv = wall_verdicts(st)
            if st['m'] > mmax:
                mmax = st['m']
            if wv['ratio'] < thresh and wv['up_margin'] <= 0 and wv['lo_margin'] <= 0:
                continue
            s_ = offsets_from_gaps(g)
            an = local_analysis(s_, Q)
            if an['verdict'] == 'IMPOSSIBLE':
                continue
            if st['m'] > mmaxAdm:
                mmaxAdm = st['m']
            if wv['up_margin'] > up_best:
                up_best = wv['up_margin']
                g_up = g
            if wv['lo_margin'] > lo_best:
                lo_best = wv['lo_margin']
                g_lo = g
        rows.append(dict(n=n, mmax=mmax, mmaxAdm=mmaxAdm, up_best=up_best,
                         lo_best=lo_best, g_up=list(g_up) if g_up else None,
                         g_lo=list(g_lo) if g_lo else None))
        log(' %2d | %4d | %6d | %11.2f | %11.2f | %s | %s'
            % (n, mmax, mmaxAdm, up_best, lo_best, g_up, g_lo))
    return rows

def main():
    rows = sweep_extremes(16, tuple(range(2, 12, 2)))
    verify_extreme_templates(rows)
    alternation_cap(16, 200, 47)
    alternation_examples()
    log()
    log('== deep search: n=10 (2,28) up to r=1e9 ==')
    hits, an = deep_search([2, 28, 2, 28, 2, 28, 2, 28, 2], 1000000000)
    log('  hits=%s' % (hits[:3],))
    lower_families(47)
    frontier = admissible_frontier(16, tuple(range(2, 12, 2)), 47, 0.30)
    with open('sweep.out', 'w') as f:
        f.write('\n'.join(OUT) + '\n')
    with open('frontier.json', 'w') as f:
        json.dump(dict(extremes=rows, frontier=frontier), f, indent=1, default=str)

if __name__ == '__main__':
    main()
