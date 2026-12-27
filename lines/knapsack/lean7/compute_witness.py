# -*- coding: utf-8 -*-
"""Compute the witness prime q(a) for every a in [2,20000] for the symmetric
tie-free V, using the EXACT saturated modular cover `coversVmod q (a mod q)`
(matching SymV.lean).  Output: the residual set R2 (no cover prime <= QBOUND),
and the witness table q(a) for a not in R2, plus max witness prime.

The saturated cover is: for a : ZMod q, the four quadratic families
  up:       k(k+1)
  down:     (a+1)(a+2) + d(2a+1-d)
  mirror up:   S - k(k+1)          where S = 4(a+1)^2 - 2
  mirror down: S - [(a+1)(a+2) + d(2a+1-d)]
for k,d in 0..q-1.  Coverage holds iff these residues are all of Z/qZ.
Only `a mod q` matters, so evaluate at am = a % q.
"""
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

def coversVmod(am, q):
    """am = a % q (the residue). Returns True iff the 4 families cover Z/qZ."""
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

def main():
    QBOUND = 887
    A_MAX = 20000
    ps = primes_upto(QBOUND)
    # Precompute C_q = { r in [0,q) : coversVmod(r, q) } for each prime q <= QBOUND
    C = {}
    for q in ps:
        C[q] = {r for r in range(q) if coversVmod(r, q)}
    # witness for each a
    witness = {}
    resid = []
    maxq = 0; maxq_a = None
    for a in range(2, A_MAX + 1):
        qa = None
        for q in ps:
            if (a % q) in C[q]:
                qa = q
                break
        if qa is None:
            resid.append(a)
        else:
            witness[a] = qa
            if qa > maxq:
                maxq = qa; maxq_a = a
    print("residual (no cover prime <= %d) in [2,%d]: %r" % (QBOUND, A_MAX, resid))
    print("count residual:", len(resid))
    print("max witness q =", maxq, "at a =", maxq_a)
    # distribution of witness primes
    from collections import Counter
    cnt = Counter(witness.values())
    print("witness prime histogram (q: count):", dict(sorted(cnt.items())))
    # number of distinct witness primes
    print("distinct witness primes:", sorted(cnt.keys()))
    # report: for each a in [2,20000]\R2, q(a)
    R2 = set(resid)
    # save table
    with open(r'F:\GoldBach\hpe_work\knapsack\lean7\witness_table.txt', 'w') as f:
        f.write("# a q(a)  for a in [2,20000] \\ R2 ; R2 = %s\n" % (sorted(R2),))
        for a in range(2, A_MAX + 1):
            if a not in R2:
                f.write("%d %d\n" % (a, witness[a]))
    print("wrote witness_table.txt with", len(witness), "entries")
    # Also print R2 sorted to compare against the known 19-element set
    print("R2 sorted:", sorted(R2))
    print("R2 == known set? ", sorted(R2) == sorted([598,2035,2838,3960,5740,6253,7495,7990,8470,8970,9438,9585,13645,15400,15673,17440,18445,19078,19140]))

if __name__ == '__main__':
    main()
