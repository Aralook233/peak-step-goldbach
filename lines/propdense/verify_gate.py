# -*- coding: utf-8 -*-
"""propdense: directly verify the real-data gate violators."""
import sys
from math import log2
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from attack import step_analysis, conds
import core
from core import sieve_upto

def svalid(c):
    return c['Sup'] and c['Slo']

def full(g):
    st = step_analysis(g); c0 = conds(st)
    st1 = step_analysis(st['new_gaps']); c1 = conds(st1)
    return st, c0, st1, c1, sum(g)

def G_of(N, isp):
    return [p for p in range(3, N - 2, 2) if isp[p] and isp[N - p]]

for N in (6580, 11200, 15524, 19382):
    isp = sieve_upto(N)
    G = G_of(N, isp)
    g = [G[i+1]-G[i] for i in range(len(G)-1)]
    st, c0, st1, c1, span = full(g)
    print("N=%d: G[0]=%d G[-1]=%d n=%d span=%d (N-2*G[0]=%d)" % (
        N, G[0], G[-1], st['n'], span, N - 2*G[0]))
    print("   m=%d b=%d E=%d | r0: Sup=%s Slo=%s (5m=%d vs 2n=%d, n=%d vs 5m=%d)" % (
        st['m'], st['b'], st['E'], c0['Sup'], c0['Slo'], 5*st['m'], 2*st['n'], st['n'], 5*st['m']))
    print("   n'=%d m'=%d b'=%d E'=%d | r1: Sup'=%s Slo'=%s (5m'=%d vs 2n'=%d, n'=%d vs 5m'=%d)" % (
        st1['n'], st1['m'], st1['b'], st1['E'], c1['Sup'], c1['Slo'],
        5*st1['m'], 2*st1['n'], st1['n'], 5*st1['m']))
    print("   n/log2span = %.3f ; 10*log2span = %.1f ; gate(n>=10log2span)=%s" % (
        st['n']/log2(span), 10*log2(span), st['n'] >= 10*log2(span)))
    print()
