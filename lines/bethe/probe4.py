#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hpe-bethe probe4 — admissible growth rate (Perron eigenvalue) for Q={3},
and palindromic-word order-parameter check."""
from itertools import product
from fractions import Fraction
import math

def sgn(x): return (x>0)-(x<0)

def admissible(word, primes):
    L=len(word); Delta=sum(word)
    for q in primes:
        if Delta%q!=0: return False
    for q in primes:
        t=[0]; s=0
        for i in range(L): s+=word[i%L]; t.append(s%q)
        cnt=[0]*q
        for x in t[:L]: cnt[x%q]+=1
        if min(cnt)>1: return False
    return True

def count_admissible(mmax, primes, nmax):
    gaps=list(range(2,2*mmax+1,2))
    out=[]
    for n in range(1, nmax+1):
        c=0
        for word in product(gaps, repeat=n):
            if admissible(word, primes): c+=1
        out.append(c)
    return out

def palindromic_order(mmax, n):
    """mean autocorrelation over PALINDROMIC words (g_i = g_{n+1-i}), linear sign sum."""
    gaps=list(range(2,2*mmax+1,2))
    half=(n+1)//2
    tot=0; ssum=0
    for halfword in product(gaps, repeat=half):
        # build full palindromic word
        w=list(halfword) + list(halfword[:n-half][::-1])
        # linear autocorrelation: A_i A_{i+1} for i=1..n-2  (n-2 terms)
        ss=0
        for i in range(n-2):
            ss += sgn(w[i+1]-w[i])*sgn(w[i+2]-w[i+1])
        tot+=1; ssum+=ss
    return Fraction(ssum, tot*(n-2))

if __name__=="__main__":
    import sys
    try: sys.stdout.reconfigure(encoding="utf-8")
    except Exception: pass

    print("="*72)
    print("A. admissible cyclic-word counts (Q={3}) by length n  -> growth rate lambda_adm")
    print("="*72)
    for mmax in [2,3]:
        nmax = 18 if mmax==2 else 12
        counts = count_admissible(mmax, [3], nmax)
        print(f"  mmax={mmax} (gaps 2..{2*mmax}):")
        for n in range(1, nmax+1):
            lam = counts[n-1]**(1/n)
            print(f"    n={n:2d}: adm={counts[n-1]:8d}   lambda~={lam:.4f}")
        # growth rate estimate from last two
        if nmax>=2 and counts[-2]>0:
            r = counts[-1]/counts[-2]
            print(f"    -> lambda_adm ~ {r:.6f}   (unconstrained lambda = {mmax})")

    print()
    print("="*72)
    print("B. palindromic-word order parameter  m = <A_i A_{i+1}>  (linear, h=0 uniform)")
    print("="*72)
    for mmax in [3,4,5,6]:
        for n in [6,8,10]:
            m = palindromic_order(mmax, n)
            print(f"  mmax={mmax} n={n}:  m={float(m):+.5f}")
