# -*- coding: utf-8 -*-
"""
residual_scan.py -- find ALL locally-admissible (no covering prime) cases for
the middle tie-free V, up to large a, using the full engine local_analysis.
"""
import sys
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps

def middle_offsets(av):
    left = list(range(2, 2*av+1, 2)) + [2*av+2] + list(range(2*av, 2, -2)) + [2]
    gaps = left + left[:-1][::-1]
    s = 0; vals = [0]
    for g in gaps:
        s += g; vals.append(s)
    return vals

# local_analysis with Q = n (full).  ADMISSIBLE means locally admissible (residual).
resid = []
pinned = []
for a in range(2, 3001):
    offs = middle_offsets(a)
    n = len(offs)
    an = local_analysis(offs, n)
    if an['verdict'] == 'ADMISSIBLE':
        resid.append(a)
    elif an['verdict'] == 'PINNED':
        pinned.append((a, [p['r'] for p in an['pins']]))
print(f"residual (ADMISSIBLE) a in [2,3000]: {resid}")
print(f"pinned a in [2,3000]: {pinned}")
