# -*- coding: utf-8 -*-
"""propdense: admissible counterexample search for the density gate.

Gate under test: round-0 S-valid (n/5<=m<=2n/5) AND n >= 10*log2(span)
                   => round-1 S-valid (m/5<=m'<=2m/5)?

We search (a) flat-merged block families [2,h,2]^k (m'=0 => S-lower' fails
automatically), (b) structured block builders, (c) random palindromes.
Admissibility via template/core.py local_analysis with Q = max(47, n+2).
"""
import sys, itertools, random
from math import log2
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from attack import step_analysis, conds
import core
from core import local_analysis, offsets_from_gaps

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

def gate_ok(n, span):
    return n >= 10 * log2(span)

print("=== (a) flat-merged [2,h,2]^k : round-0-S-valid, round-1 S-lower fails (m'=0) ===")
print("looking for ADMISSIBLE ones and whether any satisfy the gate")
found = []
for h in range(4, 42, 2):
    for k in range(2, 60):
        g = [2, h, 2] * k
        st, c0, st1, c1, span = full(g)
        # round-0 S valid? (block builder => always for k>=1)
        if not (svalid(c0)):
            continue
        # round-1 S fail?
        if svalid(c1):
            continue
        v, an = admissible(g)
        if v == 'ADMISSIBLE':
            gk = gate_ok(st['n'], span)
            found.append((h, k, st['n'], st['m'], span, round(log2(span),2), gk))
            if gk:
                print("GATE VIOLATOR (admissible): h=%d k=%d n=%d m=%d span=%d log2=%.1f" %
                      (h, k, st['n'], st['m'], span, log2(span)))
print("admissible flat-merged (h in 4..40, k in 2..59): %d found" % len(found))
for f in found[:40]:
    print("  h=%d k=%d n=%d span=%d log2=%.1f gate=%s" % (f[0], f[1], f[2], f[4], f[5], f[6]))

# minimal covering prime for [2,4,2]^k
print()
print("=== cover primes of [2,4,2]^k and [2,6,2]^k, [2,8,2]^k ===")
for h in (4, 6, 8, 10, 12):
    for k in (10, 30, 50):
        g = [2, h, 2] * k
        v, an = admissible(g)
        cert = an['cert']
        q = cert[0] if cert else None
        print("h=%d k=%d -> %s (cover q=%s)" % (h, k, v, q))
