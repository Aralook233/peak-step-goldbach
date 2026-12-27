#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BFS search: longest admissible alternating stretch mod q (varying gaps),
and structure of admissible alternating sequences.

State: (residue r, last_gap g, direction d, A0, A1)
  r  = current offset mod q
  g  = last gap (even int)
  d  = required sign of next step: +1 means next gap > g, -1 means next gap < g
  A0 = bitmask of residues with count 0
  A1 = bitmask of residues with count 1
Admissible at level j iff A0|A1 != 0 (some residue appears <=1 time).
"""
import sys

def bfs_max_admissible(q, Gmax, Lmax=40, verbose=False):
    gaps = list(range(2, Gmax+1, 2))
    full = (1 << q) - 1
    # initial: choose g_1, then two directions for g_2
    level = []          # list of (r, g, d, A0, A1) as dict keyed by state
    seen = {}
    for g in gaps:
        r = g % q
        A0 = full ^ (1 << r)
        A1 = (1 << r)
        for d in (+1, -1):
            st = (r, g, d, A0, A1)
            if st not in seen:
                seen[st] = 1
                level.append(st)
    # level 1 reached (one gap placed)
    max_adm = 1
    witness = None
    for j in range(1, Lmax):
        # check admissibility at this level
        adm = [st for st in level if (st[3] | st[4]) != 0]
        if adm:
            max_adm = j
            witness = adm[0]
        else:
            if verbose:
                print(f"  q={q} Gmax={Gmax}: no admissible state at level {j}")
            break
        nxt = {}
        for (r, g, d, A0, A1) in level:
            for gp in gaps:
                if d == +1 and gp <= g: continue
                if d == -1 and gp >= g: continue
                rp = (r + gp) % q
                bit = 1 << rp
                if A0 & bit:
                    A0p = A0 ^ bit; A1p = A1 | bit
                elif A1 & bit:
                    A0p = A0; A1p = A1 ^ bit
                else:
                    A0p = A0; A1p = A1
                st = (rp, gp, -d, A0p, A1p)
                nxt[st] = 1
        level = list(nxt.keys())
    return max_adm, witness

def report(q, Gmax, Lmax=40):
    m, w = bfs_max_admissible(q, Gmax, Lmax, verbose=False)
    print(f"q={q:2d} Gmax={Gmax:3d}: max admissible length = {m} (cap {Lmax})")
    return m

if __name__ == "__main__":
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    Gmax = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    Lmax = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    for qq in [3,5,7,11,13]:
        for g in [12, 24, 60]:
            report(qq, g, Lmax)
