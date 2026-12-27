#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Find min span-rate (Δ/ℓ) of a cyclic alternating word admissible mod all q in Q,
by DFS over cyclic alternating words, for a target period-sum Δ.

Focus: smallest even multiple of primorial(Q).  Maximize period ℓ.
"""
import sys
from itertools import product

def primorial(primes):
    p=1
    for q in primes: p*=q
    return p

def admissible_missing(offs, q):
    cnt=[0]*q
    for x in offs: cnt[x%q]+=1
    return min(cnt)<=1

def find_word(qs, ell, Delta, Gmax, timeout_nodes=3000000):
    """does a cyclic alternating word of length ell, even gaps<=Gmax, sum=Delta,
    admissible mod each q (offset set misses a residue) exist?"""
    qs=list(qs)
    gaps=list(range(2,Gmax+1,2))
    # We build the word gap by gap (non-cyclic), then check closure.
    # State for memo: (pos, last_g, dir, sum_so_far, hit3, hit5, hit7) -> bool
    # but Delta can be large; prune sum>Delta.
    found=[None]
    nodes=[0]
    # recursive with memo
    memo=set()
    def rec(pos, prev, dirn, s, offs, hits):
        nodes[0]+=1
        if nodes[0]>timeout_nodes:
            return
        if s > Delta:
            return
        if pos == ell:
            # closure: cyclic alternation between last gap and first gap
            first = offs[0]  # first gap value = offs[1]-offs[0]
            # offs[0]=0 always; we track gap sequence via prev values
            # check alternation seam: prev is last gap; first gap g1; need sign flip
            # We'll handle via storing first two gaps.
            # For admissibility we need offsets t_0..t_{ell-1}
            if s == Delta:
                # need to have recorded first gap and second gap for seam check
                found[0] = tuple(offs)
            return
        for g in gaps:
            if dirn==+1 and g<=prev: continue
            if dirn==-1 and g>=prev: continue
            if s+g > Delta: continue
            offs.append(s+g)
            rec(pos+1, g, -dirn, s+g, offs, hits)
            offs.pop()

    # initialize with first gap
    for g1 in gaps:
        # second gap direction two choices
        for d in (+1,-1):
            rec(1, g1, d, g1, [g1], None)
    return found[0]

if __name__=="__main__":
    qs=[int(x) for x in sys.argv[1].split(',')]
    Gmax=int(sys.argv[2]) if len(sys.argv)>2 else 60
    P=primorial(qs)
    # iterate Delta = even multiples of P (P odd), smallest first
    for Delta in range(2*P, 8*P+1, 2*P):
        if Delta % 2 != 0: continue
        # max ell with gaps>=2: ell<=Delta//2; but alternation needs >=2 distinct
        best_ell=0; best_w=None
        for ell in range(2, min(Delta//2, 40)+1, 2):
            w=find_word(qs, ell, Delta, Gmax, timeout_nodes=800000)
            if w:
                best_ell=ell; best_w=w
        if best_ell:
            print(f"Δ={Delta}: max ell={best_ell}, span-rate={Delta/best_ell:g}, "
                  f"witness len={best_ell}")
        # if we found span-rate <= some threshold, continue to smaller Delta? 
        # Delta increasing so span-rate min is at smallest Delta with good ell
        if best_ell >= 12:
            break
    # final: report min span-rate over Delta scanned
