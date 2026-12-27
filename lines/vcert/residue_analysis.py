# -*- coding: utf-8 -*-
"""
residue_analysis.py -- for each prime q, which residue classes a (mod q) make
the middle tie-free V offset set cover Z/qZ (for large a)?
"""
def middle_offsets(av):
    left = list(range(2, 2*av+1, 2)) + [2*av+2] + list(range(2*av, 2, -2)) + [2]
    gaps = left + left[:-1][::-1]
    s = 0
    vals = [0]
    for g in gaps:
        s += g
        vals.append(s)
    return vals

def covers(offsets, q):
    return len(set(s % q for s in offsets)) == q

# For each q, sample a = r + q*t for many t and see if coverage is stable in t.
def stable_cover(r, q, T=60):
    results = set()
    for t in range(2, T):
        av = r + q*t
        results.add(covers(middle_offsets(av), q))
    return results  # should be {True} or {False} if stable

if __name__ == '__main__':
    for q in (3,5,7,11,13,17):
        row = []
        for r in range(q):
            rs = stable_cover(r, q)
            # stable?
            if len(rs) == 1:
                row.append('C' if True in rs else '.')
            else:
                row.append('?')
        print(f"q={q:2d}: residues a mod {q}: {''.join(row)}  (C = covers)")
