# -*- coding: utf-8 -*-
"""propdense: final airtight verification of the two refutations."""
import sys
from math import log2
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from attack import step_analysis, conds
import core
from core import sieve_upto, local_analysis, offsets_from_gaps

def svalid(c):
    return c['Sup'] and c['Slo']

def full(g):
    st = step_analysis(g); c0 = conds(st)
    st1 = step_analysis(st['new_gaps']); c1 = conds(st1)
    return st, c0, st1, c1, sum(g)

def G_full(N, isp):
    out = []
    for p in range(3, N//2 + 1, 2):
        if isp[p] and isp[N - p]:
            out.append(p); out.append(N - p)
    return sorted(set(out))

print("############ 1. UNCONDITIONAL refutation: [2,4,2]^k ############")
for k in (10, 26, 40):
    g = [2,4,2]*k
    st, c0, st1, c1, span = full(g)
    print("k=%d: n=%d m=%d b=%d E=%d | r0 all=%s (Sup=%s Slo=%s) | new_gaps=%s (flat) m'=%d | r1 Slo'=%s | span=%d n/log2span=%.3f gate(>=10)=%s" % (
        k, st['n'], st['m'], st['b'], st['E'], all(c0.values()), c0['Sup'], c0['Slo'],
        st['new_gaps'][:4]+['...'] if len(st['new_gaps'])>4 else st['new_gaps'],
        st1['m'], c1['Slo'], span, st['n']/log2(span), st['n']>=10*log2(span)))
# admissibility of [2,4,2]^k (expected IMPOSSIBLE, cover q=3)
an = local_analysis(list(offsets_from_gaps([2,4,2]*26)), 47)
print("[2,4,2]^26 local verdict: %s (cover q=%s)" % (an['verdict'], an['cert'][0] if an['cert'] else None))

print()
print("############ 2. ADMISSIBLE refutation: real G(N) ############")
for N in (5000, 8656):
    isp = sieve_upto(N)
    G = G_full(N, isp)
    g = [G[i+1]-G[i] for i in range(len(G)-1)]
    st, c0, st1, c1, span = full(g)
    # confirm admissibility trivially (realized by primes): check via engine anyway
    an = local_analysis(list(offsets_from_gaps(g)), max(47, st['n']+2))
    print("N=%d: n=%d m=%d b=%d | r0 S-valid=%s (5m=%d vs 2n=%d; n=%d vs 5m=%d)" % (
        N, st['n'], st['m'], st['b'], svalid(c0), 5*st['m'], 2*st['n'], st['n'], 5*st['m']))
    print("      n'=%d m'=%d b'=%d | r1 Sup'=%s Slo'=%s (5m'=%d vs 2n'=%d; n'=%d vs 5m'=%d)" % (
        st1['n'], st1['m'], st1['b'], c1['Sup'], c1['Slo'], 5*st1['m'], 2*st1['n'], st1['n'], 5*st1['m']))
    print("      span=%d n/log2span=%.4f 10log2span=%.1f gate(>=10)=%s | engine verdict=%s" % (
        span, st['n']/log2(span), 10*log2(span), st['n']>=10*log2(span), an['verdict']))
    print()

print("############ 3. F4/F46 boundary (admissible, ratio ~1.4-1.5) ############")
def F4(k, h):
    B = [h+2, h, h-2, h]
    return B * k + [h+2] + list(reversed(B * k))
from core import primes_upto
def primorial(n):
    p=1
    for q in primes_upto(n): p*=q
    return p
for k in (4, 10):
    n=8*k+2; h=primorial(n//2)
    st, c0, st1, c1, span = full(F4(k,h))
    print("F4(k=%d) n=%d span(log2=%.1f) n/log2=%.3f r0S=%s r1Slo'=%s" % (
        k, st['n'], log2(span), st['n']/log2(span), svalid(c0), c1['Slo']))
