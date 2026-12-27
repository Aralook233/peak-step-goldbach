"""Quick check: does union-find 0-dim sublevel persistence give #positive bars == m?"""
import numpy as np

def sieve(n):
    a = np.ones(n+1, dtype=bool); a[:2] = False
    for i in range(2, int(n**0.5)+1):
        if a[i]: a[i*i::i] = False
    return a

def goldbach_set(N):
    isp = sieve(N)
    return [p for p in range(3, N-2, 2) if isp[p] and isp[N-p]]

def strict_m(g):
    g = np.asarray(g, dtype=np.int64)
    n = len(g)+1
    if n < 4: return 0
    dd = g[1:] - g[:-1]
    A = np.sign(dd)
    return int(np.sum((A[:-1]==1) & (A[1:]==-1)))

def sublevel_pos_bars(f):
    """Union-find 0-dim sublevel persistence. Return list of (birth,death) for
    bars with death>birth (positive persistence)."""
    f = np.asarray(f, dtype=np.int64)
    L = len(f)
    if L == 0: return 0
    order = sorted(range(L), key=lambda i: (int(f[i]), i))
    parent = list(range(L))
    birth = [int(x) for x in f]
    alive = [False]*L
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    pos = 0
    for i in order:
        alive[i] = True
        for j in (i-1, i+1):
            if 0 <= j < L and alive[j]:
                ri, rj = find(i), find(j)
                if ri != rj:
                    # younger (higher birth) dies at f[i]
                    if birth[ri] < birth[rj]:
                        d = int(f[i]); b = birth[rj]
                        if d > b: pos += 1
                        parent[rj] = ri
                    else:
                        d = int(f[i]); b = birth[ri]
                        if d > b: pos += 1
                        parent[ri] = rj
    return pos

for N in [100, 1000, 10000, 100000, 1000000, 1048576, 2097152]:
    S = goldbach_set(N)
    g = (np.array(S[1:]) - np.array(S[:-1]))
    m = strict_m(g)
    pb = sublevel_pos_bars(g)
    print(f"N={N:>8}: n={len(S):>6}  m={m:>6}  pos_bars={pb:>6}  match={m==pb}")
