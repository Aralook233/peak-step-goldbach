# -*- coding: utf-8 -*-
"""
hook_lattice.py -- exact rational NULL SPACE of the evaluation matrix:
the COMPLETE linear invariant lattice of palindromic even-gap words.

For each n, deduplicate stat-vectors and compute the exact null space (sympy).
Prints every null-space basis vector with column names (nonzero coeffs only),
then extracts the UNIVERSAL identities (valid at every n).
"""
import itertools, time
from collections import defaultdict
from hook_search import (palindromic_words, compute_stats,
                         ORDER_STATS, VALUE_STATS, CONST_STATS, ALL_COLS)
import sympy as sp

def nullspace_vectors(rows, cols):
    """rows: list of dicts; cols: list of names. Return list of (dict) null vectors."""
    M = sp.Matrix([[r[c] for c in cols] for r in rows])
    ns = M.nullspace()
    vecs = []
    for v in ns:
        vv = sp.nsimplify(v)
        # clear denominators -> integer vector
        d = 1
        for x in vv:
            d = sp.ilcm(d, sp.factor(sp.denom(sp.cancel(x)))) if x != 0 else d
        intv = [sp.simplify(d * x) for x in vv]
        g = 0
        for x in intv:
            g = sp.gcd(g, x) if x != 0 else g
        if g != 0:
            intv = [sp.simplify(x / g) for x in intv]
        # sign-normalize: first nonzero positive
        for x in intv:
            if x != 0:
                if x < 0:
                    intv = [-y for y in intv]
                break
        vecs.append(dict(zip(cols, [int(x) for x in intv])))
    return vecs

def fmt(v):
    terms = []
    for c in ALL_COLS:
        x = v.get(c, 0)
        if x != 0:
            terms.append('%+d*%s' % (x, c))
    return '0 = ' + ' '.join(terms) if terms else '0 = 0'

def main():
    t0 = time.time()
    per_n = {}
    for k in range(2, 8):
        n = 2 * k
        seen = set()
        rows = []
        for w in palindromic_words(k):
            st = compute_stats(w)
            key = tuple(st[c] for c in ALL_COLS)
            if key not in seen:
                seen.add(key)
                rows.append(st)
        print('\n=== n=%d : words (distinct stat-vectors) = %d ===' % (n, len(rows)),
              flush=True)
        vecs = nullspace_vectors(rows, ALL_COLS)
        print('nullity = %d' % len(vecs))
        for v in vecs:
            print('  ' + fmt(v))
        per_n[n] = vecs

    # ---- universal identities: those appearing (up to the same coefficient
    # pattern on the "content" columns) at every n>=8 ----
    print('\n\n=== UNIVERSAL identities (valid at every n >= 8) ===')
    # collect canonical coefficient tuples (over all non-const columns + n, ignoring 'one')
    content_cols = [c for c in ALL_COLS if c != 'one']
    from collections import Counter
    sigs = Counter()
    for n in range(8, 15, 2):
        for v in per_n[n]:
            # tuple of coeffs on content cols, scaled so gcd=1 and first-nonzero=1
            t = tuple(v.get(c, 0) for c in content_cols)
            if all(x == 0 for x in t):
                continue
            g = 0
            for x in t:
                g = abs(x) if (x != 0 and g == 0) else g
            # normalize by first nonzero sign
            sgn = 1
            for x in t:
                if x != 0:
                    sgn = 1 if x > 0 else -1
                    break
            t = tuple(sgn * x for x in t)
            sigs[t] += 1
    print('distinct coefficient-patterns found (n=8..14):')
    for t, cnt in sigs.most_common():
        universal = cnt == 4  # appears at n=8,10,12,14
        tag = 'UNIVERSAL' if universal else ('appears %d/4 times' % cnt)
        terms = []
        for c, x in zip(content_cols, t):
            if x != 0:
                terms.append('%+d*%s' % (x, c))
        print('  [%s] 0 = %s' % (tag, ' '.join(terms)))

    print('done in %.1fs' % (time.time() - t0))

if __name__ == '__main__':
    main()
