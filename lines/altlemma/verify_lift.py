#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify lifting construction + greedy DFS for Q={3,5,7} min span-rate witness."""
import sys

def admissible_all(offs, qs):
    for q in qs:
        cnt=[0]*q
        for x in offs: cnt[x%q]+=1
        if min(cnt)>1: return False
    return True

def offsets_cyclic(w):
    t=[0]; s=0
    for g in w: s+=g; t.append(s)
    return t[:-1]  # offsets t_0..t_{ell-1} of one period

def check(w, qs):
    offs=offsets_cyclic(w)
    D=sum(w)
    print(f"  w={w}  D={D}  len={len(w)}  span-rate={D/len(w):g}  "
          f"adm={admissible_all(offs,qs)}  (offs mod3={[x%3 for x in offs]}, "
          f"mod5={[x%5 for x in offs]}, mod7={[x%7 for x in offs]})")

def is_cyclic_alt(w):
    L=len(w)
    return all((w[(i-1)%L]-w[(i-2)%L])*(w[i]-w[(i-1)%L])<0 for i in range(L))

if __name__=="__main__":
    qs=[3,5,7]
    print("Lifting witnesses:")
    check((14,28,14,70,14,70), qs)
    check((14,28,14,28,14,28,14,70), qs)
    print("Base (unscaled):")
    check((2,4,2,10,2,10), [3,5])
    check((2,4,2,4,2,4,2,10), [3,5])
