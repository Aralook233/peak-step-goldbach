# -*- coding: utf-8 -*-
"""propdense: CORRECT real-G(N) census (full symmetric set)."""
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

def G_full(N, isp):
    out = []
    for p in range(3, N//2 + 1, 2):
        if isp[p] and isp[N - p]:
            out.append(p)
            out.append(N - p)
    return sorted(set(out))

Nmax = 200000
isp = sieve_upto(Nmax)
sup_fail = []; slo_fail = []; gate_viol = []
r0valid = 0; r0valid_r1invalid = 0
maxratio = 0.0; maxratio_info = None
for N in range(6, Nmax, 2):
    G = G_full(N, isp)
    if len(G) < 3:
        continue
    g = [G[i+1]-G[i] for i in range(len(G)-1)]
    st, c0, st1, c1, span = full(g)
    if svalid(c0):
        r0valid += 1
        if not svalid(c1):
            r0valid_r1invalid += 1
            if not c1['Sup']: sup_fail.append((N, st['n'], st['m'], st1['m']))
            if not c1['Slo']: slo_fail.append((N, st['n'], st['m'], st1['m']))
            ratio = st['n'] / log2(span)
            if ratio > maxratio:
                maxratio = ratio
                maxratio_info = (N, st['n'], span, st['m'], st1['m'], c1['Sup'], c1['Slo'])
            if st['n'] >= 10 * log2(span):
                gate_viol.append((N, st['n'], span, round(ratio,3)))
print("N<=%d: r0 S-valid=%d, r1 S-invalid=%d" % (Nmax, r0valid, r0valid_r1invalid))
print("  S-upper' fails: %d, largest N=%s" % (len(sup_fail), sup_fail[-1][0] if sup_fail else None))
print("  S-lower' fails: %d, largest N=%s" % (len(slo_fail), slo_fail[-1][0] if slo_fail else None))
print("  MAX n/log2(span) among r0-valid r1-invalid: %.3f at %s" % (maxratio, maxratio_info))
print("  gate violators (n>=10log2span): %d %s" % (len(gate_viol), gate_viol[:15]))
