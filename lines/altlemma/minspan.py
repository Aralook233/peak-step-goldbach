#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Min-span admissible alternating stretch, with witness.  Branch-and-bound."""
import sys

def primorial(primes):
    p=1
    for q in primes: p*=q
    return p

def min_span(Q, L, Gmax):
    qs=list(Q); P=primorial(qs)
    gaps=list(range(2,Gmax+1,2))
    best=[None]; wit=[None]

    def rec(idx, r, last_g, d, cnts, span, seq):
        if idx==L:
            if all(min(c)<=1 for c in cnts):
                if best[0] is None or span<best[0]:
                    best[0]=span; wit[0]=tuple(seq)
            return
        if best[0] is not None and span>=best[0]:
            return
        for gp in gaps:
            if d==+1 and gp<=last_g: continue
            if d==-1 and gp>=last_g: continue
            rp=(r+gp)%P
            for qi,q in enumerate(qs): cnts[qi][rp%q]+=1
            seq.append(gp)
            rec(idx+1, rp, gp, -d, cnts, span+gp, seq)
            seq.pop()
            for qi,q in enumerate(qs): cnts[qi][rp%q]-=1

    for g1 in gaps:
        cnts=[[0]*q for q in qs]
        for qi,q in enumerate(qs):
            cnts[qi][0]+=1        # t0 = 0
            cnts[qi][g1%q]+=1     # t1 = g1
        for d in (+1,-1):
            rec(1, g1%P, g1, d, cnts, g1, [g1])
    return best[0], wit[0]

if __name__=="__main__":
    Q=[int(x) for x in sys.argv[1].split(',')]
    L=int(sys.argv[2]); Gmax=int(sys.argv[3])
    P=primorial(Q)
    b,w=min_span(Q,L,Gmax)
    print(f"Q={Q} P={P} L={L} Gmax={Gmax}: min span={b}  witness={w}  "
          f"span-rate={b/ L if b else None:.3f}  balanced~={(L//2)*2*P}")
