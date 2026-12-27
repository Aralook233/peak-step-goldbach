# -*- coding: utf-8 -*-
"""extract_small.py -- list admissible/pinned palindromes at n=12..18 over {2,4,6};
and extract fully-propagating real G(N) examples (round-0 and round-1 both valid)."""
import sys, json
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
from sweep_main import gen_pal_full, step_analysis, all_conds, mod3_fast
from attack import admissible_offsets
from core import offsets_from_gaps, goldbach_full, sieve_upto

print("=== small-n admissible/pinned palindromes over {2,4,6} ===")
for n in (12, 14, 16, 18):
    found = []
    for g in gen_pal_full((2, 4, 6), n - 1):
        m3 = mod3_fast(g)
        if m3 is not None:
            continue
        an = admissible_offsets(offsets_from_gaps(list(g)))
        if an['verdict'] in ('ADMISSIBLE', 'PINNED'):
            found.append((an['verdict'], list(g), [p['r'] for p in (an['pins'] or [])]))
    print(f"n={n}: {len(found)}")
    for v, g, pins in found:
        print(f"   {v} g={g} pins={pins}")

print("=== fully propagating real G(N), N <= 20000 ===")
isp = sieve_upto(20000)
hits = []
for N in range(4, 20000, 2):
    G = goldbach_full(N, isp)
    if len(G) < 4:
        continue
    g = [G[i + 1] - G[i] for i in range(len(G) - 1)]
    st = step_analysis(g)
    st1 = step_analysis(st['new_gaps'])
    if all_conds(st) and all_conds(st1):
        hits.append((N, len(G), st['m'], st1['n'], st1['m'], st1['b'], st1['E']))
print("count:", len(hits))
print(hits[:12])
