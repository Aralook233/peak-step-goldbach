# -*- coding: utf-8 -*-
"""counterexample.py -- level-1 flat but level-3 (S) maximal."""
import numpy as np, random
rng = random.Random(777)

def build(q, m, M):
    # m random twin pairs {u, u+2}, u odd, antipodal reflection
    us = set()
    while len(us) < m:
        u = rng.randrange(1, M, 2)
        if u + 2 < M:
            us.add(u)
    us = sorted(us)
    pos = []
    for u in us:
        pos += [u, u + 2]
    pos = np.array(pos, dtype=np.int64)
    V = np.concatenate([pos, -pos[::-1]])
    return V

for (q, m, M, npts) in [(1009, 100, 4000, 400)]:
    V = build(q, m, M)
    n = len(V)
    g = np.diff(V).astype(np.int64)
    d = np.diff(g); A = np.sign(d)
    S = int((A[:-1]*A[1:]).sum())
    z = np.exp(2j*np.pi/q)
    fv = [abs(sum(z**(int(t)*int(x)) for x in V)) for t in range(1, q)]
    print('n=%d S=%d Eulerian=-n/3=%.1f  max_{t!=0}|F_V|/n=%.4f  mean|F_V|/n=%.4f'
          % (n, S, -n/3, max(fv)/n, (sum(fv)/(q-1))/n))
    # show the gap alternation
    print('  first 12 gaps:', g[:12].tolist())
    print('  first 10 A_i:', A[:10].tolist())
