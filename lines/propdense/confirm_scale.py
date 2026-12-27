# -*- coding: utf-8 -*-
"""propdense: confirm n/2 primorial-forcing scaling + minimal admissible h + iteration."""
import sys
from math import log2, log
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
    return local_analysis(list(offs), Q)['verdict']

def F4(k, h):
    B = [h+2, h, h-2, h]
    return B * k + [h+2] + list(reversed(B * k))

print("=== F4(k) minimal admissible h: confirm threshold = n/2 ===")
for k in (3, 4, 5, 6):
    n = 8*k + 2
    half = n // 2
    h_half = primorial(half)           # divisible by all primes <= n/2
    # largest prime <= n, and largest prime <= n/2
    ps = primes_upto(n)
    p_half = max(q for q in ps if q <= half)
    p_next = min(q for q in ps if q > half) if any(q > half for q in ps) else None
    v_half = admissible(F4(k, h_half))
    # h missing the largest prime <= n/2  -> should be IMPOSSIBLE (cert = that prime)
    v_miss_half = admissible(F4(k, h_half // p_half))
    # h = primorial(n/2) but additionally divisible by one prime > n/2 (should still be ADMISSIBLE)
    print("k=%d n=%d n/2=%d: h=primorial(%d)=%s -> %s ; h missing %d -> %s" % (
        k, n, half, half, h_half if h_half < 10**7 else 'big', v_half, p_half, v_miss_half))

print()
print("=== exact F4 boundary using MINIMAL admissible h = primorial(n/2) ===")
for k in (4, 5, 6, 8, 10, 12, 16, 20):
    n = 8*k + 2
    h = primorial(n//2)
    g = F4(k, h)
    st, c0, st1, c1, span = full(g)
    print("k=%2d n=%3d h=primorial(%d) span_log2=%.2f n/log2span=%.4f r0S=%s r1Slo'=%s" % (
        k, st['n'], n//2, log2(span), st['n']/log2(span), svalid(c0), c1['Slo']))

print()
print("=== F46 upper-failure minimal admissible h (does S-upper' also need primorial(n/2)?) ===")
def F46(j, k, h):
    B4 = [h+2, h, h-2, h]; B6 = [h+2, h, h, h, h-2, h]
    core = (B4 + B6) * j + B4 * (k - j)
    return core + [h+2] + list(reversed(core))
for (j, k) in ((4, 12), (8, 16)):
    n = 8*k + 12*j + 2
    half = n//2
    v_full = admissible(F46(j, k, primorial(n)))
    v_half = admissible(F46(j, k, primorial(half)))
    print("j=%d k=%d n=%d: h=primorial(n)->%s ; h=primorial(n/2=%d)->%s" % (j, k, n, v_full, half, v_half))

print()
print("=== iteration: n_t shrink vs C*log2(span_t) for F4(k=10) with minimal h ===")
# track the actual round-by-round n_t, m_t, span_t for F4 (flat merged -> m'=0, stops)
k = 10; n0 = 8*k+2; h = primorial(n0//2)
g = F4(k, h)
cur = list(g)
t = 0
while len(cur) >= 3:
    st = step_analysis(cur)
    n_t, m_t = st['n'], st['m']
    span_t = sum(cur)
    print("round %d: n_t=%d m_t=%d span_t(log2=%.1f)  C*log2(span)=%.1f (C=10)  gate(n>=C log)=%s  S-valid=%s" % (
        t, n_t, m_t, log2(span_t), 10*log2(span_t), n_t >= 10*log2(span_t),
        svalid(conds(st))))
    nxt = st['new_gaps']
    if nxt == cur or len(nxt) < 3:
        cur = nxt
        break
    cur = nxt
    t += 1
