# -*- coding: utf-8 -*-
"""Cross-check: saturated coversVmod vs actual-offset cover, reconcile 887 vs 1867."""
import math

def primes_upto(Q):
    if Q < 2:
        return []
    s = bytearray(b'\x01') * (Q + 1)
    s[0] = s[1] = 0
    for i in range(2, math.isqrt(Q) + 1):
        if s[i]:
            s[i * i::i] = b'\x00' * (((Q - i * i) // i) + 1)
    return [i for i in range(2, Q + 1) if s[i]]

def middle_offsets(av):
    left = list(range(2, 2*av+1, 2)) + [2*av+2] + list(range(2*av, 2, -2)) + [2]
    gaps = left + left[:-1][::-1]
    s = 0; vals = [0]
    for g in gaps:
        s += g; vals.append(s)
    return vals

def coversVmod(am, q):
    seen = set()
    for k in range(q):
        seen.add((k * (k + 1)) % q)
    for d in range(q):
        seen.add(((am + 1) * (am + 2) + d * (2 * am + 1 - d)) % q)
    S = 4 * (am + 1) * (am + 1) - 2
    for k in range(q):
        seen.add((S - k * (k + 1)) % q)
    for d in range(q):
        seen.add((S - ((am + 1) * (am + 2) + d * (2 * am + 1 - d))) % q)
    return len(seen) == q

def actual_covers(offs, q):
    return len(set(s % q for s in offs)) == q

# Compare coversVmod vs actual for a few (a, q)
for (a, q) in [(2,3),(3,11),(3183,887),(3183,3),(3183,5),(598,3),(598,5)]:
    am = a % q
    offs = middle_offsets(a)
    sv = coversVmod(am, q)
    ac = actual_covers(offs, q)
    print(f"a={a} q={q}: coversVmod={sv} actual={ac}  (am={am})")

# Now the full scan both ways, primes up to different bounds
def scan(method, Qbound):
    ps = primes_upto(Qbound)
    C = {}
    if method == 'saturated':
        for q in ps:
            C[q] = {r for r in range(q) if coversVmod(r, q)}
    def witness(a):
        if method == 'saturated':
            for q in ps:
                if (a % q) in C[q]:
                    return q
            return None
        else:  # actual
            offs = middle_offsets(a)
            for q in ps:
                if actual_covers(offs, q):
                    return q
            return None
    resid = []; maxq = 0; maxq_a = None
    for a in range(2, 20001):
        q = witness(a)
        if q is None:
            resid.append(a)
        elif q > maxq:
            maxq = q; maxq_a = a
    return resid, maxq, maxq_a

for method in ('saturated', 'actual'):
    for Qb in (887, 2000):
        resid, maxq, maxq_a = scan(method, Qb)
        print(f"{method:10s} Qbound={Qb:5d}: |resid|={len(resid)} maxq={maxq} at a={maxq_a}")

# Find max witness for actual offsets with Q = 4a+2 (fast_residual style)
def actual_witness_full(a):
    offs = middle_offsets(a)
    n = len(offs)
    for q in primes_upto(n):
        if actual_covers(offs, q):
            return q
    return None
maxq = 0; maxq_a = None; resid=[]
for a in range(2, 20001):
    q = actual_witness_full(a)
    if q is None:
        resid.append(a)
    elif q > maxq:
        maxq = q; maxq_a = a
print(f"actual offsets, Q=4a+2: |resid|={len(resid)} maxq={maxq} at a={maxq_a}")
print("resid:", resid)
