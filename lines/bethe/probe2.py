#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hpe-bethe probe2 (fast): exact order-param formula, min-mean cycle, h-crossover, admissibility."""
import numpy as np
import sympy as sp
from fractions import Fraction

def sgn(x): return (x > 0) - (x < 0)

def build_nodes(mmax):
    gaps = list(range(2, 2*mmax+1, 2))
    return gaps, [(a, b) for a in gaps for b in gaps]

def karp_int(mmax):
    """min/max mean of w = A_i A_{i+1} + 1/3 via integer weights 3w in {-2,1,4}."""
    gaps, nodes = build_nodes(mmax)
    idx = {n:i for i,n in enumerate(nodes)}
    N = len(nodes)
    edges = []
    for (a,b) in nodes:
        u=idx[(a,b)]; sb=sgn(b-a)
        for c in gaps:
            w = 3*sb*sgn(c-b)+1
            edges.append((u, idx[(b,c)], w))
    def karp(elist):
        BIG = 10**18
        D = [[BIG]*N for _ in range(N+1)]
        D[0]=[0]*N
        for k in range(1,N+1):
            Dk=D[k]; Dk1=D[k-1]
            for (u,v,w) in elist:
                c=Dk1[u]+w
                if c<Dk[v]: Dk[v]=c
        DN=D[N]; mu=None
        for v in range(N):
            m=None
            for k in range(N):
                val=(DN[v]-D[k][v])/(N-k)
                if m is None or val>m: m=val
            if mu is None or m<mu: mu=m
        return mu
    mn = karp(edges)/3
    mx = -karp([(v,u,-w) for (u,v,w) in edges])/3
    return mn, mx

def lam_and_m(mmax, yval):
    gaps, nodes = build_nodes(mmax)
    idx = {n:i for i,n in enumerate(nodes)}
    N = len(nodes)
    T = np.zeros((N,N))
    for (a,b) in nodes:
        u=idx[(a,b)]; sb=sgn(b-a)
        for c in gaps:
            v=idx[(b,c)]; T[u,v]=yval**(sb*sgn(c-b))
    w,V=np.linalg.eig(T); k=int(np.argmax(np.abs(w))); lam=w[k]
    r=V[:,k]; r=r/r.sum()
    wl,Vl=np.linalg.eig(T.T); kl=int(np.argmin(np.abs(wl-lam))); l=Vl[:,kl]; l=l/(l@r)
    acc=0.0
    for (a,b) in nodes:
        u=idx[(a,b)]; sb=sgn(b-a)
        for c in gaps:
            P=sb*sgn(c-b); v=idx[(b,c)]
            acc+=l[u]*(P*yval**P)*r[v]
    return lam, acc/lam

if __name__ == "__main__":
    import sys
    try: sys.stdout.reconfigure(encoding="utf-8")
    except Exception: pass

    print("="*72)
    print("B. exact order-param (x=1) via sympy charpoly of M=y*T  [mmax=2,3]")
    print("="*72)
    y = sp.symbols('y', positive=True)
    for mmax in [2,3]:
        gaps, nodes = build_nodes(mmax); N=len(nodes)
        M = sp.zeros(N)
        for i,(a,b) in enumerate(nodes):
            sb=sgn(b-a)
            for j,(b2,c) in enumerate(nodes):
                if b2==b:
                    M[i,j]=y**(sb*sgn(c-b)+1)
        z=sp.symbols('z'); char=sp.factor(M.charpoly(z).as_expr())
        Pz=sp.diff(char,z); Py=sp.diff(char,y)
        dlamM=(-Py/Pz).subs({z:mmax,y:1})
        m = sp.simplify(dlamM/mmax - 1)
        print(f"  mmax={mmax}: char = {char}")
        print(f"      dlamM/dy|1 = {sp.simplify(dlamM)}   m = {m}")

    print()
    print("="*72)
    print("C. min/max mean of w (integer Karp)")
    print("="*72)
    for mmax in [2,3,4,6,8,10,12,16]:
        mn,mx = karp_int(mmax)
        print(f"  Gmax={2*mmax:3d}  min-mean={mn}  max-mean={mx}")

    print()
    print("="*72)
    print("D. m(h) crossover, mmax=12  (h>0 favors alternation)")
    print("="*72)
    for h in [0.0,0.05,0.1,0.2,0.3,0.5,0.677,0.8,1.0,1.5,2.0,3.0]:
        lam,m = lam_and_m(12, np.exp(-h))
        print(f"  h={h:6.3f}  m={m:+.6f}   w-mean={m+1/3:+.6f}")
