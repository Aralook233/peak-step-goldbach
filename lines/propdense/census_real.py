# -*- coding: utf-8 -*-
"""propdense: fast real-G(N) census (prime-list) + random admissible search."""
import sys, random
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

def goldbach_fast(N, primes, isp):
    """G(N) via iterating primes <= N/2."""
    out = []
    for p in primes:
        if p * 2 > N:
            break
        if isp[N - p]:
            out.append(p)
    return out

print("=== real-G(N) census (fast), N up to %d ===" % 50000)
Nmax = 50000
isp = sieve_upto(Nmax)
primes = [i for i in range(3, Nmax) if isp[i]]
sup_fail = []; slo_fail = []; gate_viol = []
r0valid = 0; r0valid_r1invalid = 0
for N in range(6, Nmax, 2):
    G = goldbach_fast(N, primes, isp)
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
            if st['n'] >= 10*log2(span):
                gate_viol.append((N, st['n'], span))
print("round-0 S-valid=%d, round-1 S-invalid=%d" % (r0valid, r0valid_r1invalid))
print("  S-upper' failures: %d; largest N=%s" % (len(sup_fail), sup_fail[-1][0] if sup_fail else None))
print("  S-lower' failures: %d; largest N=%s" % (len(slo_fail), slo_fail[-1][0] if slo_fail else None))
print("  gate violators (n>=10log2span): %d %s" % (len(gate_viol), gate_viol[:10]))

print()
print("=== large-N spot checks (n vs log2span, r0S => r1S) ===")
for N in (10**5, 10**6):
    isp2 = sieve_upto(N)
    ps2 = [i for i in range(3, N) if isp2[i]]
    G = goldbach_fast(N, ps2, isp2)
    g = [G[i+1]-G[i] for i in range(len(G)-1)]
    st, c0, st1, c1, span = full(g)
    print("N=%d: n=%d m=%d r0S=%s | n'=%d m'=%d r1S=%s | n/log2span=%.1f | 10log2span=%.0f" % (
        N, st['n'], st['m'], svalid(c0), st1['n'], st1['m'], svalid(c1),
        st['n']/log2(span), 10*log2(span)))

print()
print("=== random admissible search (structured + random) ===")
random.seed(1)
found_adm = []
trials = 400000
for t in range(trials):
    L = random.choice([17, 19, 21, 23, 25, 27, 29, 33, 39, 49, 59, 79])
    hh = (L + 1) // 2
    amax = random.choice([4, 6, 10, 20, 50, 100, 300, 1000])
    halfgaps = [random.choice(range(2, amax + 1, 2)) for _ in range(hh)]
    g = halfgaps + list(reversed(halfgaps[:L - hh]))
    st, c0, st1, c1, span = full(g)
    if not svalid(c0) or svalid(c1):
        continue
    an = local_analysis(list(offsets_from_gaps(g)), max(47, len(g)+3))
    if an['verdict'] == 'ADMISSIBLE':
        found_adm.append((st['n'], span, st['m'], st1['m']))
        print("ADMISSIBLE r0S-valid r1S-invalid: n=%d span=%d m=%d m'=%d gate=%s" % (
            st['n'], span, st['m'], st1['m'], st['n'] >= 10*log2(span)))
        if len(found_adm) >= 15:
            break
print("random admissible r0S-valid r1S-invalid: %d found in %d trials" % (len(found_adm), trials))
