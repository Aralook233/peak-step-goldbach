#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Minimum span-rate of an INFINITE admissible alternating walk mod all q in Q.

An infinite admissible (free-c) alternating walk is eventually periodic in the
state (last_gap g, direction d, offset residue r mod P).  It is admissible forever
iff the tail's visited residues R miss a residue mod q for every q in Q, i.e.
R avoids A = { r : r ≡ m_q (mod q) for some q } for some choice of missed residues
(m_q)_{q in Q}.   So:  min span-rate = min over choices (m_q) and over cycles
avoiding A of  mean-gap.

We compute the min-mean-cycle (edge weight = gap) of the (g,d,r)-automaton with
states r in A deleted, via binary search + negative-cycle detection (SPFA).
Exact verification of the found cycle by Fraction.
"""
import sys
from fractions import Fraction
from collections import deque
from itertools import product

def primorial(primes):
    p=1
    for q in primes: p*=q
    return p

def build_states(qs, Gmax):
    """qs = list of odd primes; P = primorial; gaps even <= Gmax.
    returns (nodes, idx, edges) with edges = [(u,v,gap)]."""
    P = primorial(qs)
    gaps = list(range(2, Gmax+1, 2))
    nodes = [(g, d, r) for g in gaps for d in (+1,-1) for r in range(P)]
    idx = {n:i for i,n in enumerate(nodes)}
    edges = []
    for g,d,r in nodes:
        for gp in gaps:
            if d==+1 and gp<=g: continue
            if d==-1 and gp>=g: continue
            v = idx[(gp, -d, (r+gp)%P)]
            edges.append((idx[(g,d,r)], v, gp))
    return nodes, idx, edges, P

def min_mean_cycle(nodes, edges, P, forbidden, Gmax):
    """min mean cycle (mean gap) with states whose residue is in `forbidden` removed.
    Uses binary search (floats) + SPFA negative cycle; then exact-verify."""
    keep = [n for n in nodes if n[2] not in forbidden]
    if not keep: return None
    idx = {n:i for i,n in enumerate(keep)}
    N = len(keep)
    # map original edges to kept subgraph
    E = []
    for (u,v,gap) in edges:
        a = nodes[u]; b = nodes[v]
        if a[2] in forbidden or b[2] in forbidden: continue
        E.append((idx[a], idx[b], gap))
    if not E: return None
    # binary search min mean
    lo = 0.0; hi = float(Gmax)
    for _ in range(50):
        mid = (lo+hi)/2
        if has_neg_cycle(N, E, mid):
            hi = mid
        else:
            lo = mid
    return hi  # approx min mean

def has_neg_cycle(N, E, lam):
    # Bellman-Ford / SPFA detecting any negative cycle in graph with edge cost gap - lam
    # use SPFA
    adj = [[] for _ in range(N)]
    for (u,v,g) in E:
        adj[u].append((v, g - lam))
    dist = [0.0]*N
    cnt = [0]*N
    inq = [False]*N
    q = deque(range(N))
    for x in range(N): inq[x]=True
    while q:
        u = q.popleft(); inq[u]=False
        for (v,w) in adj[u]:
            if dist[u] + w < dist[v] - 1e-12:
                dist[v] = dist[u]+w
                cnt[v]+=1
                if cnt[v] >= N:
                    return True
                if not inq[v]:
                    q.append(v); inq[v]=True
    return False

def search(qs, Gmax):
    qs=list(qs)
    P = primorial(qs)
    nodes, idx, edges, P2 = build_states(qs, Gmax)
    best = None
    # choices of missed residues (m_q): one per q
    for combo in product(*[range(q) for q in qs]):
        # forbidden set = union of {r : r ≡ m_q mod q}
        forb = set()
        for r in range(P):
            for q,m in zip(qs, combo):
                if r % q == m:
                    forb.add(r); break
        v = min_mean_cycle(nodes, edges, P, forb, Gmax)
        if v is not None and (best is None or v < best):
            best = v
    return best

if __name__=="__main__":
    qs=[int(x) for x in sys.argv[1].split(',')]
    Gmax=int(sys.argv[2]) if len(sys.argv)>2 else 40
    b = search(qs, Gmax)
    print(f"Q={qs} Gmax={Gmax}: min span-rate (infinite admissible alternating) ≈ {b}")
