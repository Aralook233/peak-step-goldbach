# -*- coding: utf-8 -*-
"""Probe 2: reflection symmetry, long alternating runs, deviation from exchangeable."""
from fractions import Fraction
import math

def primes_upto(n):
    if n < 2: return []
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**0.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(2,n+1) if s[i]]

def gset(N):
    ps=primes_upto(N); isp=[False]*(N+1)
    for p in ps: isp[p]=True
    return [p for p in ps if p<=N-3 and isp[N-p]]

def sgn(x): return 1 if x>0 else (-1 if x<0 else 0)

def analyze(N):
    S=gset(N); n=len(S)
    g=[S[i+1]-S[i] for i in range(n-1)]
    d=[g[i]-g[i-1] for i in range(1,len(g))]
    a=[sgn(x) for x in d]; L=len(a)
    m =sum(1 for j in range(L-1) if a[j]>0 and a[j+1]<0)
    mv=sum(1 for j in range(L-1) if a[j]<0 and a[j+1]>0)
    b5pp=sum(1 for j in range(L-3) if a[j]>0 and a[j+1]<0 and a[j+2]>0 and a[j+3]<0)
    b5vp=sum(1 for j in range(L-3) if a[j]<0 and a[j+1]>0 and a[j+2]<0 and a[j+3]>0)
    # long fully-alternating runs: max length of alternating window, and counts by length
    # count windows of length k gaps fully alternating (both orientations), k=4..10
    alts={}
    for k in range(4,11):
        cnt=0
        for j in range(L-k+1):
            seg=a[j:j+k]
            if all(seg[t]!=0 for t in range(k)) and all(seg[t]!=seg[t+1] for t in range(k-1)):
                cnt+=1
        alts[k]=cnt
    # S = sum a_i a_{i+1}, E_N = S + (n-3)/3
    S=sum(a[i]*a[i+1] for i in range(L-1))
    E=S+(n-3)/3
    ties=a.count(0)
    return dict(n=n,m=m,mv=mv,b5pp=b5pp,b5vp=b5vp,alts=alts,S=S,E=E,ties=ties)

for N in [100000, 1048576, 4194304]:
    r=analyze(N); n=r['n']
    print(f"N={N} n={n}  m-mv={r['m']-r['mv']}  b5pp-b5vp={r['b5pp']-r['b5vp']}  ties={r['ties']}")
    print(f"   m/n={r['m']/n:.4f}  b5pp/n={r['b5pp']/n:.4f} (2/15=0.1333)  b5pp-(2(n-5)/15)={r['b5pp']-2*(n-5)/15:+.1f}")
    print(f"   S/n={r['S']/n:.4f} (-1/3=-0.3333)  E/n={r['E']/n:+.4f}")
    ks=sorted(r['alts'])
    print("   fully-alternating window density by #gaps:", {k: f"{r['alts'][k]/n:.4f}" for k in ks})
