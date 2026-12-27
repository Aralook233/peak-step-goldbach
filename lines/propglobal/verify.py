# -*- coding: utf-8 -*-
"""
propglobal/verify.py -- final clean verification tables for the report.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from attack import step_analysis, conds, admissible_offsets
from core import primes_upto, offsets_from_gaps


def D_of(g):
    if len(g) < 2:
        return 0
    return max(abs(g[i] - g[i - 1]) for i in range(1, len(g)))


def primorial(n):
    p = 1
    for q in primes_upto(n):
        p *= q
    return p


def blocks(h, seq):
    g = []
    for s in seq:
        g += ([h + 2, h, h - 2, h] if s == 4 else [h + 2, h, h, h, h - 2, h])
    return g


def F4(h, k):
    half = blocks(h, [4] * k)
    return half + [h + 2] + list(reversed(half))


def F46(h, j, k):
    half = blocks(h, [4, 6] * j + [4] * (k - j))
    return half + [h + 2] + list(reversed(half))


def full_row(g, tag):
    st = step_analysis(list(g))
    st1 = step_analysis(st['new_gaps'])
    an = admissible_offsets(offsets_from_gaps(list(g)))
    d0, d1 = D_of(g), D_of(st['new_gaps'])
    return dict(tag=tag, n=st['n'], m=st['m'], b=st['b'], E=st['E'], D0=d0, D1=d1,
                n1=st1['n'], m1=st1['m'], b1=st1['b'], E1=st1['E'],
                Sup0=5*st['m'] <= 2*st['n'], Slo0=st['n'] <= 5*st['m'],
                Sup1=5*st1['m'] <= 2*st1['n'], Slo1=st1['n'] <= 5*st1['m'],
                verdict=an['verdict'], span=sum(g), merged=st['new_gaps'][:5])


rows = []
# F4 family (k=4..7) and F4-min (k=4)
for k in (4, 5, 6, 7):
    n = 8 * k + 2
    rows.append(full_row(F4(primorial(n), k), f'F4(k={k}) n={n}'))
# F46
for (j, k) in ((4, 12), (20, 28), (21, 29)):
    n = 8 * k + 12 * j + 2
    rows.append(full_row(F46(primorial(n), j, k), f'F46(j={j},k={k}) n={n}'))
# minimal examples
rows.append(full_row([2, 4, 2], '[2,4,2]'))
rows.append(full_row([2, 4, 2, 4, 2], '[2,4,2,4,2]'))
# hint-refuting example (D=2 but merged gap spans 7 gaps)
hint = [2, 4, 6, 8, 6, 4, 2, 4, 6, 8, 6, 4, 2]
rows.append(full_row(hint, 'hint-refute [2,4,6,8,6,4,2,4,6,8,6,4,2]'))

hdr = (f"{'tag':>24} {'n':>4} {'m':>4} {'b':>3} {'E':>3} {'D0':>2} {'D1':>2} "
       f"{'Sup0':>4} {'Slo0':>4} {'n1':>4} {'m1':>4} {'b1':>3} {'Sup1':>4} {'Slo1':>4} {'verdict'}")
print(hdr)
print('-' * len(hdr))
for r in rows:
    print(f"{r['tag']:>24} {r['n']:>4} {r['m']:>4} {r['b']:>3} {r['E']:>3} {r['D0']:>2} {r['D1']:>2} "
          f"{str(int(r['Sup0'])):>4} {str(int(r['Slo0'])):>4} {r['n1']:>4} {r['m1']:>4} {r['b1']:>3} "
          f"{str(int(r['Sup1'])):>4} {str(int(r['Slo1'])):>4} {r['verdict']}")

print()
print('hint-refute: merged gap =', rows[-1]['merged'], '; spans',
      len([1]) if False else None)
# recompute the span (number of original gaps in each merged gap)
st = step_analysis(list(hint))
peaks = [p for p in range(1, len(hint) - 1)
         if hint[p - 1] < hint[p] and hint[p + 1] < hint[p]]
print('hint-refute peaks (0-based):', peaks)
if len(peaks) >= 2:
    print('merged gap 1 spans', peaks[1] - peaks[0], 'original gaps; D/2+2 =',
          D_of(hint)//2 + 2)
