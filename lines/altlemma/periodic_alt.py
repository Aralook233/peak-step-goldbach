#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Periodic ALTERNATING words: find those admissible (free-c, per q) mod all q in Q
up to length nmax, and their min span-rate.  Also joint-fixed-c admissibility.
"""
import sys
from itertools import product
from math import gcd

def is_alternating_cyclic(w):
    L=len(w)
    for i in range(L):
        a=w[(i-1)%L]; b=w[i]; c=w[(i+1)%L]
        if (b-a)*(c-b)>=0:  # need strict alternation: signs opposite and nonzero
            return False
    return True

def offsets_prefix(w, n):
    t=[0]; s=0
    for i in range(1,n):
        s+=w[(i-1)%len(w)]; t.append(s)
    return t

def admissible_free(t, q):
    cnt=[0]*q
    for x in t: cnt[x%q]+=1
    return min(cnt)<=1

def admissible_joint(t, qs):
    """exists single integer c with #hits of c mod q <=1 for every q."""
    # c mod P; try all c in 0..P-1
    P=1
    for q in qs: P*=q
    for c in range(P):
        ok=True
        for q in qs:
            cnt=sum(1 for x in t if x%q==c%q)
            if cnt>1: ok=False; break
        if ok: return True
    return False

def max_adm_len(w, qs, nmax):
    best=0
    for n in range(1, nmax+1):
        t=offsets_prefix(w,n)
        if all(admissible_free(t,q) for q in qs):
            best=n
        else:
            break
    return best

def search(qs, nmax, Gmax, maxL):
    qs=list(qs)
    gaps=list(range(2,Gmax+1,2))
    found=[]
    for L in range(2, maxL+1):
        if L%2!=0: continue  # cyclic alternation needs even period
        for w in product(gaps, repeat=L):
            if not is_alternating_cyclic(w): continue
            if max_adm_len(w,qs,nmax)==nmax:
                found.append((w, sum(w), sum(w)/L))
    found.sort(key=lambda r: r[2])
    print(f"Q={qs} nmax={nmax} Gmax={Gmax} periods<={maxL}: {len(found)} admissible-unbounded")
    for w,D,sr in found[:15]:
        # joint check at length nmax
        t=offsets_prefix(w,nmax)
        j=admissible_joint(t,qs)
        print(f"  w={w}  Δ={D}  span-rate={sr:g}  joint@{nmax}={j}")
    return found

if __name__=="__main__":
    qs=[int(x) for x in sys.argv[1].split(',')]
    nmax=int(sys.argv[2]) if len(sys.argv)>2 else 60
    Gmax=int(sys.argv[3]) if len(sys.argv)>3 else 14
    maxL=int(sys.argv[4]) if len(sys.argv)>4 else 8
    search(qs,nmax,Gmax,maxL)
