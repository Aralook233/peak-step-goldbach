# -*- coding: utf-8 -*-
"""
middle_tiefree_V.py -- the "middle run tie-free V bounded by two peaks" family.
g(a) = [2,4,...,2a, 2a+2, 2a,2a-2,...,4, 2] mirrored -> full palindrome,
with a tie-free V [2(a+1),...,4,2,4,...,2(a+1)]?  Let us test witnesses.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps, primes_upto

def witness(offsets, Q):
    for q in primes_upto(Q):
        if len(set(s % q for s in offsets)) == q:
            return q
    return None

def middle_tiefree(a):
    # left half: up(2..2a) + peak(2a+2) + down(2a..4) + min(2)
    left = list(range(2, 2*a+1, 2)) + [2*a+2] + list(range(2*a, 2, -2)) + [2]
    # down part: 2a, 2a-2, ..., 4  (exclude 2)
    return left + left[:-1][::-1]

def analyze(a):
    g = middle_tiefree(a)
    offs = offsets_from_gaps(g)
    n = len(offs)
    an = local_analysis(offs, n)
    q = witness(offs, n)
    print(f"a={a}: gaps={g}")
    print(f"   offsets={offs}")
    print(f"   n={n} span={sum(g)} verdict={an['verdict']} witness_q={q}")
    if an['verdict'] == 'IMPOSSIBLE':
        qq, classes = an['cert']
        print(f"   cover q={qq}: { {r:[offs[i] for i in classes[r]] for r in sorted(classes)} }")
    elif an['verdict'] == 'PINNED':
        print(f"   pins={an['pins']}")
    print()

if __name__ == '__main__':
    for a in (2,3,4,5,6,8,10,16):
        analyze(a)
