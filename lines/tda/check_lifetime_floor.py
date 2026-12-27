"""Scan min positive 0-dim bar lifetime over even N — does lifetime 2 or 4 ever occur?"""
import numpy as np

def sieve(n):
    a = np.ones(n+1, dtype=bool); a[:2] = False
    for i in range(2, int(n**0.5)+1):
        if a[i]: a[i*i::i] = False
    return a

def pos_lifetimes(f):
    f = np.asarray(f, dtype=np.int64); L = len(f)
    if L == 0: return []
    order = sorted(range(L), key=lambda i: (int(f[i]), i))
    parent = list(range(L)); birth = [int(x) for x in f]; alive=[False]*L
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    bars=[]
    for i in order:
        alive[i]=True
        for j in (i-1,i+1):
            if 0<=j<L and alive[j]:
                ri,rj=find(i),find(j)
                if ri!=rj:
                    if birth[ri]<birth[rj]:
                        d=int(f[i]); b=birth[rj]
                        if d>b: bars.append(d-b)
                        parent[rj]=ri
                    else:
                        d=int(f[i]); b=birth[ri]
                        if d>b: bars.append(d-b)
                        parent[ri]=rj
    return bars

isp = None
def gN(N):
    global isp
    return [p for p in range(3, N-2, 2) if isp[p] and isp[N-p]]

X = 4000
isp = sieve(X)
min_life_global = 10**9
argmin = None
hist = {}
found_small = []
for N in range(34, X+1, 2):
    S = gN(N)
    if len(S) < 4: continue
    g = np.array(S[1:]) - np.array(S[:-1])
    bars = pos_lifetimes(g)
    if bars:
        mn = min(bars)
        if mn < min_life_global:
            min_life_global = mn; argmin = N
        for b in bars:
            hist[b] = hist.get(b,0)+1
        if mn <= 4:
            found_small.append((N, mn, len(S)))

print("min positive lifetime over even N in [34,4000]:", min_life_global, "at N =", argmin)
print("N with min lifetime <= 4:", found_small[:30], "... total", len(found_small))
print("lifetime histogram (lifetime:count), sorted, first 15:", sorted(hist.items())[:15])
print("total positive bars:", sum(hist.values()))
