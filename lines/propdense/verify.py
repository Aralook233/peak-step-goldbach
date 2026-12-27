# -*- coding: utf-8 -*-
"""propdense: verify the [2,4,2]^k refutation of the UNCONDITIONAL density gate,
and cross-check the engine against the propagation report's known examples."""
import sys
from math import log2
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from attack import step_analysis, conds, WITNESS
import core

def full(g):
    st = step_analysis(g)
    c0 = conds(st)
    st1 = step_analysis(st['new_gaps'])
    c1 = conds(st1)
    span = sum(g)
    return st, c0, st1, c1, span

def s_valid(c):
    return c['Sup'] and c['Slo']

def s0_valid(c):
    return c['npos'] and c['Sup'] and c['Slo']

print("=== self-test (engine vs report) ===")
st, c0, st1, c1, span = full(WITNESS)
assert st['n'] == 31 and st['m'] == 10 and st['b'] == 0 and st['E'] == 0, st
assert st['new_gaps'] == [8,16,8,16,8,16,8,8,8], st['new_gaps']
assert st1['n'] == 10 and st1['m'] == 3 and st1['b'] == 2
print("WITNESS: n=%d m=%d b=%d new=%s | c0=%s c1=%s" % (
    st['n'], st['m'], st['b'], st['new_gaps'],
    {k: v for k, v in c0.items()}, {k: v for k, v in c1.items()}))

g24 = full([2,4,2,4,2])
print("G(24): n=%d m=%d new=%s c0=%s c1=%s" % (
    g24[0]['n'], g24[0]['m'], g24[0]['new_gaps'],
    {k:v for k,v in g24[1].items()}, {k:v for k,v in g24[3].items()}))

print()
print("=== [2,4,2]^k : flat-merged refutation of the unconditional gate ===")
print("k | n=3k+1 | m=k | span=8k | 10*log2(span) | gate(n>=10log2span) | round0 S | round1 m' | round1 S")
for k in (5, 10, 20, 25, 26, 30, 40, 100):
    g = [2,4,2] * k
    st, c0, st1, c1, span = full(g)
    thresh = 10 * log2(span)
    gate = st['n'] >= thresh
    mp = st1['m']
    s1 = s_valid(c1)
    s0 = s_valid(c0)
    print("k=%3d n=%4d m=%4d span=%5d 10log2=%.1f gate=%s | r0S=%s (m'=%d) r1S=%s (allc0=%s)" % (
        k, st['n'], st['m'], span, thresh, gate, s0, mp, s1, all(c0.values())))

# exact first gate-violating k
print()
for k in range(1, 40):
    n = 3*k+1; span = 8*k
    if n >= 10*log2(span):
        print("first gate violator k=%d (n=%d, span=%d, 10log2=%.3f)" % (k, n, span, 10*log2(span)))
        break
