#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Min span-rate (Δ/ℓ) of cyclic alternating words admissible mod all q in Q.
Correct bounded enumeration.  Δ must be even multiple of primorial(Q) (P odd).
"""
import sys
from itertools import product

def primorial(primes):
    p=1
    for q in primes: p*=q
    return p

def is_cyclic_alternating(w):
    L=len(w)
    for i in range(L):
        a=w[(i-1)%L]; b=w[i]; c=w[(i+1)%L]
        if (b-a)*(c-b)>=0: return False
    return True

def offsets_full(w):
    t=[0]; s=0
    for g in w: s+=g; t.append(s)
    return t

def admissible_missing(offs, q):
    cnt=[0]*q
    for x in offs: cnt[x%q]+=1
    return min(cnt)<=1

def admissible_all(offs, qs):
    return all(admissible_missing(offs,q) for q in qs)

def search(qs, maxL, Gmax):
    qs=list(qs); P=primorial(qs)
    gaps=list(range(2,Gmax+1,2))
    best=None; best_w=None
    for ell in range(2, maxL+1, 2):
        for w in product(gaps, repeat=ell):
            if not is_cyclic_alternating(w): continue
            D=sum(w)
            if D % (2*P) != 0: continue   # D even multiple of P
            offs = offsets_full(w)[:-1]   # offsets t_0..t_{ell-1} (one period)
            if admissible_all(offs, qs):
                sr = D/ell
                if best is None or sr<best:
                    best=sr; best_w=w
    return best, best_w

if __name__=="__main__":
    qs=[int(x) for x in sys.argv[1].split(',')]
    maxL=int(sys.argv[2]) if len(sys.argv)>2 else 10
    Gmax=int(sys.argv[3]) if len(sys.argv)>3 else 24
    P=primorial(qs)
    b,w=search(qs,maxL,Gmax)
    print(f"Q={qs} P={P} (2P={2*P}) periods<= {maxL} gaps<= {Gmax}: "
          f"min span-rate={b} witness={w}")
