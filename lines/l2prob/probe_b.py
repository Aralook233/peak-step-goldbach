# -*- coding: utf-8 -*-
"""Probe: resolve the precise definition of the level-2 object 'b' (alternation windows)
and its empirical density for real G(N). Several candidate objects are computed."""
import math, sys

def primes_upto(n):
    if n < 2: return []
    sieve = bytearray([1])*(n+1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(n**0.5)+1):
        if sieve[i]:
            sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [i for i in range(2, n+1) if sieve[i]]

def goldbach_set(N):
    ps = primes_upto(N)
    isp = [False]*(N+1)
    for p in ps: isp[p] = True
    S = [p for p in ps if p <= N-3 and isp[N-p]]
    return S  # sorted by construction; both orientations present

def sgn(x):
    return 1 if x>0 else (-1 if x<0 else 0)

def analyze(N):
    S = goldbach_set(N)
    n = len(S)
    g = [S[i+1]-S[i] for i in range(n-1)]
    d = [g[i]-g[i-1] for i in range(1, len(g))]
    a = [sgn(x) for x in d]
    L = len(a)   # = n-2
    m  = sum(1 for j in range(L-1) if a[j]>0 and a[j+1]<0)          # peaks
    mv = sum(1 for j in range(L-1) if a[j]<0 and a[j+1]>0)          # valleys
    # distance-2 peak pairs (peak at j and j+2): + - + -
    b5pp = sum(1 for j in range(L-3) if a[j]>0 and a[j+1]<0 and a[j+2]>0 and a[j+3]<0)
    b5vp = sum(1 for j in range(L-3) if a[j]<0 and a[j+1]>0 and a[j+2]<0 and a[j+3]>0)
    b5 = b5pp + b5vp
    # 4-gap alternation windows (up-down-up OR down-up-down)
    b4ud = sum(1 for j in range(L-2) if a[j]>0 and a[j+1]<0 and a[j+2]>0)
    b4du = sum(1 for j in range(L-2) if a[j]<0 and a[j+1]>0 and a[j+2]<0)
    b4 = b4ud + b4du
    ties = a.count(0)
    # components of peak graph (adjacency: distance-2 peaks) -> verify m = c + b5pp
    peaks = [j for j in range(L-1) if a[j]>0 and a[j+1]<0]
    # union-find on peak positions (gap-index of peak = j+1 in mission coords; use j)
    parent = {j:j for j in peaks}
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for j in peaks:
        if j+2 in parent:  # peak at j and j+2 (distance 2)
            parent[find(j)] = find(j+2)
    comps = len({find(j) for j in peaks})
    return dict(N=N,n=n,m=m,mv=mv,b5pp=b5pp,b5vp=b5vp,b5=b5,b4ud=b4ud,b4du=b4du,b4=b4,
                ties=ties,comps=comps)

Ns = [1000, 10000, 30000, 60000, 100000, 65536, 65538, 100002, 200000, 1048576, 2097152, 4194304]
hdr = f"{'N':>9} {'n':>6} {'m/n':>7} {'b5pp/n':>8} {'b5/n':>8} {'b4ud/n':>8} {'b4/n':>8} {'ties/n':>8} {'m-c':>5} {'c':>5}"
print(hdr)
for N in Ns:
    r = analyze(N)
    nn = r['n']
    print(f"{r['N']:>9} {nn:>6} {r['m']/nn:>7.4f} {r['b5pp']/nn:>8.4f} {r['b5']/nn:>8.4f} "
          f"{r['b4ud']/nn:>8.4f} {r['b4']/nn:>8.4f} {r['ties']/nn:>8.4f} {r['m']-r['comps']:>5} {r['comps']:>5}")
print("note: 'm-c' should equal b5pp if m = c + b5pp holds (components vs distance-2 peak pairs)")
print("n/15 = 0.06667; 2/15 = 0.13333; 5/12 = 0.41667 (random-permutation model values)")
