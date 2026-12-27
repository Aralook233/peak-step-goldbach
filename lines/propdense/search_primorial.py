# -*- coding: utf-8 -*-
"""propdense: primorial-forcing test + F4/F46 boundary.

For the block structure of F4 ([h+2,h,h-2,h]^k + [h+2] + mirror) and F46,
search over h (even, composite) for the minimal admissible h. This tests
whether round-0-valid + round-1-fail forces primorial-scale h.
"""
import sys, itertools
from math import log2
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from attack import step_analysis, conds
import core
from core import local_analysis, offsets_from_gaps, primes_upto

def primorial(n):
    p = 1
    for q in primes_upto(n):
        p *= q
    return p

def svalid(c):
    return c['Sup'] and c['Slo']

def full(g):
    st = step_analysis(g)
    c0 = conds(st)
    st1 = step_analysis(st['new_gaps'])
    c1 = conds(st1)
    return st, c0, st1, c1, sum(g)

def admissible(g, Q=None):
    offs = offsets_from_gaps(list(g))
    if Q is None:
        Q = max(47, len(offs) + 2)
    an = local_analysis(list(offs), Q)
    return an['verdict'], an

def F4(k, h):
    B = [h+2, h, h-2, h]
    g = B * k + [h+2] + list(reversed(B * k))
    return g

def F46(j, k, h):
    B4 = [h+2, h, h-2, h]
    B6 = [h+2, h, h, h, h-2, h]
    g = (B4 + B6) * j + B4 * (k - j) + [h+2] + list(reversed((B4 + B6) * j + B4 * (k - j)))
    return g

print("=== F4(k): minimal admissible h (search h up to primorial(n) where feasible) ===")
# F4: n = 8k+2, m = 2k-1, b=0, E=0. Round-0 valid for k>=4. Round-1 flat m'=0.
for k in (2, 3, 4, 5, 6, 8):
    n = 8*k + 2
    P = primorial(n)
    # search even h >= 2 up to P (huge for large n) -- cap search
    cap = min(P, 2_000_000)
    best = None
    for h in range(2, cap, 2):
        g = F4(k, h)
        v, an = admissible(g)
        if v == 'ADMISSIBLE':
            best = h
            break
    print("k=%d n=%d primorial(n)=%s -> minimal admissible h=%s" % (k, n, P if P < 10**9 else 'huge', best))

print()
print("=== F46(j,k): verify the two S-failure instances, admissibility, gate ===")
for (j, k) in ((4, 12), (20, 28), (21, 29)):
    n = 8*k + 12*j + 2
    h = primorial(n)
    g = F46(j, k, h)
    st, c0, st1, c1, span = full(g)
    v, an = admissible(g)
    print("j=%d k=%d n=%d m=%d -> r0S=%s r1: n'=%d m'=%d b'=%d Sup'=%s Slo'=%s | admiss=%s | log2span=%.2f n/log2=%.2f" % (
        j, k, st['n'], st['m'], svalid(c0), st1['n'], st1['m'], st1['b'],
        c1['Sup'], c1['Slo'], v, log2(span), st['n']/log2(span)))

print()
print("=== F4(k): exact boundary n vs log2(span), for k up to 12 ===")
for k in (4, 5, 6, 8, 10, 12):
    n = 8*k + 2
    h = primorial(n)
    g = F4(k, h)
    st, c0, st1, c1, span = full(g)
    print("k=%d n=%d span=%d log2span=%.2f n/log2=%.3f r0S=%s r1Slo'=%s" % (
        k, st['n'], span, log2(span), st['n']/log2(span), svalid(c0), c1['Slo']))
