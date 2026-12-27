# -*- coding: utf-8 -*-
"""
Cq_structure.py -- compute C_q (residues a mod q with the middle tie-free V
offset set covering Z/qZ) and probe its structure vs quadratic residues.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import offsets_from_gaps, primes_upto

def middle_offsets(av):
    left = list(range(2, 2*av+1, 2)) + [2*av+2] + list(range(2*av, 2, -2)) + [2]
    gaps = left + left[:-1][::-1]
    s = 0; vals = [0]
    for g in gaps:
        s += g; vals.append(s)
    return vals

def covers(offs, q):
    return len(set(s % q for s in offs)) == q

def Cq(q, T=80):
    return [r for r in range(q) if all(covers(middle_offsets(r + q*t), q) for t in range(2, T))]

def qr(q):
    return sorted(set((x*x) % q for x in range(q)))

for q in primes_upto(53):
    C = Cq(q)
    R = qr(q)
    # is C related to {a : a(a+2) mod q in R or 0}?  compute a(a+2) mod q for a in C
    aa2 = sorted(set((a*(a+2)) % q for a in C))
    print(f"q={q:2d} |C|={len(C):2d}  C={C}")
    print(f"        a(a+2) mod q over C = {aa2}   (QR+0 = {sorted(set(R+[0]))})")
