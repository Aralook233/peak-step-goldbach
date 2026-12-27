# -*- coding: utf-8 -*-
"""hpe-crack part 2: wall-b (b5pp) ratio, mod-6 support of rho_N, and the B(X) denominator
(sum of r(N) over even N <= X = total prime pairs p+q<=X)."""
import numpy as np, math
from collections import Counter

def primes_list(n):
    if n < 2: return []
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**0.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(2,n+1) if s[i]]

def gset(N, isprime):
    out=[]
    for a in range(3, N-2):
        if isprime[a] and isprime[N-a]:
            out.append(a)
    return out

def analyze(N):
    isprime=bytearray([1])*(N+1); isprime[0]=isprime[1]=0
    for i in range(2,int(N**0.5)+1):
        if isprime[i]: isprime[i*i::i]=bytearray(len(isprime[i*i::i]))
    G=gset(N,isprime); n=len(G)
    g=[G[i+1]-G[i] for i in range(n-1)]
    d=[g[i]-g[i-1] for i in range(1,len(g))]
    a=[1 if x>0 else (-1 if x<0 else 0) for x in d]
    L=len(a)
    b5pp=sum(1 for j in range(L-3) if a[j]>0 and a[j+1]<0 and a[j+2]>0 and a[j+3]<0)
    b5vp=sum(1 for j in range(L-3) if a[j]<0 and a[j+1]>0 and a[j+2]<0 and a[j+3]>0)
    m=sum(1 for j in range(L-1) if a[j]>0 and a[j+1]<0)
    # rho via pair differences (exact, from sorted G) -- use Counter over consecutive too
    # mod-6 support of consecutive gaps
    gm6=Counter(x%6 for x in g)
    # rho_N(d) support mod 6 via all pair differences sampled? do full pair diff with FFT-free trick:
    # use boolean + numpy autocorr is heavy to re-import; instead sample all pairs for N<=2^18, skip for bigger
    return dict(N=N,n=n,b5pp=b5pp,b5vp=b5vp,b5=b5pp+b5vp,m=m,gm6=gm6,g=g)

Ns=[2**16,2**17,2**18,2**19,2**20]
print("wall-b = b5pp (one orientation, the peak-graph edge count)  |  total both orientations b5")
print(f"{'N':>9} {'n':>6} {'b5pp':>6} {'b5pp/n':>8} {'2n/15':>8} {'n/15':>8} {'b5pp/(2n/15)':>11} {'b5vp':>6} {'b5':>6} {'m':>5} {'m/n':>7}")
for N in Ns:
    r=analyze(N); n=r['n']
    print(f"{N:>9} {n:>6} {r['b5pp']:>6} {r['b5pp']/n:>8.4f} {2*n/15:>8.2f} {n/15:>8.2f} "
          f"{r['b5pp']/(2*n/15):>11.4f} {r['b5vp']:>6} {r['b5']:>6} {r['m']:>5} {r['m']/n:>7.4f}")
    print(f"        consecutive-gap mod6 histogram: {dict(r['gm6'])}  (n-1={n-1})")

# B(X) denominator: total prime pairs p+q <= X (ordered), X=2^20
X=2**20
ps=primes_list(X)
# count ordered pairs (p,q) with p+q<=X  == sum_{even N<=X} r(N)
# for each prime p, count primes q<=X-p
cnt=0
for i,p in enumerate(ps):
    # q ranges over primes <= X-p; use binary search in ps
    import bisect
    cnt += bisect.bisect_right(ps, X-p)
print("\nB(X) denominator: sum_{even N<=X} r(N) = #(p,q prime, p+q<=X ordered) = " + str(cnt))
print(f"  X=2^20={X}, heuristic X^2/(2 log^2 X) = {X*X/(2*math.log(X)**2):.4e}")
print(f"  ratio actual/heuristic = {cnt/(X*X/(2*math.log(X)**2)):.4f}")
# also unordered (p<=q)
cntu=0
for i,p in enumerate(ps):
    import bisect
    # q from p to X-p
    lo=bisect.bisect_left(ps,p); hi=bisect.bisect_right(ps,X-p)
    if hi>lo: cntu += hi-lo
print(f"  unordered pairs (p<=q) = {cntu}")
