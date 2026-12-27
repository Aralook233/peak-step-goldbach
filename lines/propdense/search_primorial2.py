# -*- coding: utf-8 -*-
"""propdense: efficient primorial-forcing verification + F4/F46 boundary."""
import sys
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
    st = step_analysis(g); c0 = conds(st)
    st1 = step_analysis(st['new_gaps']); c1 = conds(st1)
    return st, c0, st1, c1, sum(g)

def admissible(g, Q=None):
    offs = offsets_from_gaps(list(g))
    if Q is None:
        Q = max(47, len(offs) + 2)
    return local_analysis(list(offs), Q)

def F4(k, h):
    B = [h+2, h, h-2, h]
    return B * k + [h+2] + list(reversed(B * k))

def F46(j, k, h):
    B4 = [h+2, h, h-2, h]; B6 = [h+2, h, h, h, h-2, h]
    core = (B4 + B6) * j + B4 * (k - j)
    return core + [h+2] + list(reversed(core))

print("=== primorial-forcing: F4(3, h), n=26. h must be div by every odd prime <=26 ===")
k = 3; n = 8*k+2
P = primorial(n)
print("n=%d primorial(26)=%d" % (n, P))
# h missing exactly one prime p: check IMPOSSIBLE with cert q=p
for p in primes_upto(n):
    if p == 2:
        continue
    h = P // p
    g = F4(k, h)
    an = admissible(g)
    q = an['cert'][0] if an['cert'] else None
    print("  h=primorial/%-2d -> %-10s cert q=%s" % (p, an['verdict'], q))
# full primorial
an = admissible(F4(k, P))
print("  h=primorial(26) -> %s" % an['verdict'])

print()
print("=== F46 S-failure instances (h=primorial(n)), boundary ===")
for (j, k) in ((20, 28), (21, 29)):
    n = 8*k + 12*j + 2
    h = primorial(n)
    g = F46(j, k, h)
    st, c0, st1, c1, span = full(g)
    an = admissible(g)
    print("j=%d k=%d n=%d m=%d | r0S=%s | r1 n'=%d m'=%d b'=%d Sup'=%s Slo'=%s | admiss=%s | log2span=%.2f n/log2=%.3f" % (
        j, k, st['n'], st['m'], svalid(c0), st1['n'], st1['m'], st1['b'],
        c1['Sup'], c1['Slo'], an['verdict'], log2(span), st['n']/log2(span)))

print()
print("=== F4(k) boundary table ===")
for k in (4, 5, 6, 8, 10, 12):
    n = 8*k + 2
    h = primorial(n)
    g = F4(k, h)
    st, c0, st1, c1, span = full(g)
    print("k=%2d n=%3d span(log2=%.1f) n/log2=%.3f r0S=%s r1 Slo'=%s" % (
        k, st['n'], log2(span), st['n']/log2(span), svalid(c0), c1['Slo']))
