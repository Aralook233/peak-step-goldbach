#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hpe-bethe probe3 — admissibility (cover-fact) effect on the order parameter.
Enumerate cyclic even-gap words (small n, mmax), test Q-admissibility, compute
mean autocorrelation m = <A_i A_{i+1}> over ALL vs ADMISSIBLE words, and the
admissible min-mean of w = A_i A_{i+1}+1/3."""
from itertools import product
from fractions import Fraction

def sgn(x): return (x>0)-(x<0)

def autocorr(word):
    n=len(word); s=0
    for i in range(n):
        a=word[(i-1)%n]; b=word[i]; c=word[(i+1)%n]
        s += sgn(b-a)*sgn(c-b)
    return Fraction(s, n)

def wmean(word):
    n=len(word); s=0
    for i in range(n):
        a=word[(i-1)%n]; b=word[i]; c=word[(i+1)%n]
        s += Fraction(3*sgn(b-a)*sgn(c-b)+1, 3)
    return s/n

def admissible(word, primes):
    """report's cover_fact_admissible_cycle (cyclic)."""
    L=len(word); Delta=sum(word)
    for q in primes:
        if Delta % q != 0: return False
    for q in primes:
        t=[0]; s=0
        for i in range(L): s+=word[i%L]; t.append(s%q)
        cnt=[0]*q
        for x in t[:L]: cnt[x%q]+=1
        if min(cnt)>1: return False
    return True

def scan(mmax, n, primes):
    gaps=list(range(2,2*mmax+1,2))
    tot=0; adm=0
    m_all=Fraction(0); m_adm=Fraction(0)
    min_w=None; argmin=None
    for word in product(gaps, repeat=n):
        tot+=1
        m_all += autocorr(word)
        if admissible(word, primes):
            adm+=1
            m_adm += autocorr(word)
            wm=wmean(word)
            if min_w is None or wm<min_w:
                min_w=wm; argmin=word
    return tot, adm, m_all/tot, (m_adm/adm if adm else None), min_w, argmin

if __name__=="__main__":
    import sys
    try: sys.stdout.reconfigure(encoding="utf-8")
    except Exception: pass
    for (primes, label) in [([3],"Q={3}"), ([3,5],"Q={3,5}")]:
        print("="*72); print(f"admissibility {label}"); print("="*72)
        for (mmax, n) in [(2,6),(3,6),(4,6),(4,8),(5,8),(3,8),(4,6)]:
            tot, adm, ma, madm, minw, arg = scan(mmax, n, primes)
            if adm==0:
                print(f"  mmax={mmax} n={n}: tot={tot} adm=0  m_all={float(ma):+.4f}  (no admissible)")
            else:
                print(f"  mmax={mmax} n={n}: tot={tot:6d} adm={adm:5d} ({adm/tot:.4f})  "
                      f"m_all={float(ma):+.5f}  m_adm={float(madm):+.5f}  min_w={minw}  arg={arg}")
