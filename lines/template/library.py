# -*- coding: utf-8 -*-
"""
library.py -- Phase 2: template library with embeddability verdicts (plan 4).

Each entry: a palindrome even-gap template crossing an S-wall with margin,
plus its local (CRT) verdict and, when realizable, the explicit N with G(N)
statistics.  Outputs: library.json, library.md
"""
import json
from core import (stats_from_gaps, wall_verdicts, constraint_report,
                  local_analysis, offsets_from_gaps, search_embed,
                  goldbach_full, sieve_upto)

LIB = []

def entry(tid, family, g, note='', B=20000000, Q=47, Gcap=6000000, search=True):
    s = offsets_from_gaps(g)
    st = stats_from_gaps(g)
    wv = wall_verdicts(st)
    _, chk = constraint_report(g)
    bad = [k for k, v in chk.items() if v is False]
    an = local_analysis(s, Q)
    hits = []
    if search and an['verdict'] != 'IMPOSSIBLE':
        hits, _ = search_embed(s, B=B, Q=Q)
    rec = dict(id=tid, family=family, gaps=g, n=st['n'], m=st['m'],
               ratio=wv['ratio'], S=st['S'], W=st['W'],
               up_margin=wv['up_margin'], lo_margin=wv['lo_margin'],
               up_ok=wv['up_ok'], lo_ok=wv['lo_ok'],
               verdict=an['verdict'], pins=an['pins'],
               cert=(an['cert'][0] if an['cert'] else None),
               density=an['density'], constraints_bad=bad,
               hits=[list(h) for h in hits[:3]], note=note)
    # G(N) statistics for small realizations
    if rec['hits'] and rec['hits'][0][1] <= Gcap:
        N = rec['hits'][0][1]
        G = goldbach_full(N)
        gN = [G[i + 1] - G[i] for i in range(len(G) - 1)]
        stN = stats_from_gaps(gN)
        wvN = wall_verdicts(stN)
        rec['GN'] = dict(N=N, n=stN['n'], m=stN['m'], ratio=wvN['ratio'],
                         S=stN['S'], W=stN['W'], up_ok=wvN['up_ok'], lo_ok=wvN['lo_ok'],
                         exact=(len(G) == st['n']),
                         G_exact=(G[:6] if len(G) <= 14 else None))
    LIB.append(rec)
    print('%-12s %-24s n=%3d m=%2d ratio=%.4f upM=%6.2f loM=%6.2f %-11s %s'
          % (tid, family, st['n'], st['m'], wv['ratio'], wv['up_margin'],
             wv['lo_margin'], an['verdict'],
             rec.get('GN', {}).get('N', '')))
    return rec

def main():
    # ---------------- upper wall (S < -3n/5 - W)
    entry('U1', 'alternation n=12 (66,84)', [66, 84] * 5 + [66],
          'maximal strict alternation that is PINNED (r=7): realized subset of G(830)')
    entry('U2', 'alternation n=12 (42,18)', [42, 18] * 5 + [42],
          'free-residue 12-alternation: realized subset of G(364); m=4 (not a violator)')
    entry('U3', 'alternation n=14 (10,200)', [10, 200] * 6 + [10],
          'first n=14 alternation survivor: d=210=primorial(7); admissible, no hit <=2e7')
    entry('U4', 'alternation n=16 (20,190)', [20, 190] * 7 + [20],
          'n=16 alternation survivor: ratio 0.4375; admissible, no hit <=2e7')
    entry('U5', 'alternation n=12 (6,24)', [6, 24] * 5 + [6],
          'same margin as U1 but killed mod 7: class 0 = {0,7d} pin fails')
    entry('U6', 'alternation n=8 (2,4)', [2, 4, 2, 4, 2, 4, 2],
          'killed mod 5: every shift leaves >=2 multiples of 5')
    entry('U7', 'frontier n=16 mixed', [6, 10, 2, 10, 2, 10, 2, 4, 2, 10, 2, 10, 2, 10, 6],
          'best admissible upper margin in exhaustive n=16 alphabet {2..10}')
    # real census upper failures as templates
    for N, tag in ((4834, 'U8'), (5188, 'U9')):
        G = goldbach_full(N)
        g = [G[i + 1] - G[i] for i in range(len(G) - 1)]
        entry(tag, 'real G(%d)' % N, g, 'actual census upper failure at t=0', search=False)
    # ---------------- lower wall (S > n/5 - W)
    entry('L1', 'flat h=6 n=5', [6, 6, 6, 6], 'pinned r=5: G(34) itself violates lower bound')
    entry('L2', 'Lambda s=2 (4,6)', [4, 6, 6, 4], 'pinned r=3: G(26) itself violates')
    entry('L3', 'Lambda s=2 (2,6)', [2, 6, 6, 2], 'pinned r=3: G(22) itself violates')
    entry('L4', 'V s=2 (12,6)', [12, 6, 6, 12], 'pinned r=5: G(46) itself violates')
    entry('L5', 'Lambda6 s=2 (6,12)', [6, 12, 12, 6], 'admissible: realized r=11 subset of G(58); G(58) has m=0 (lower fail)')
    entry('L6', 'flat h=210 n=9', [210] * 8, '9-term AP diff 210: realized (r=199, N=2078)')
    entry('L7', 'flat h=2310 n=9', [2310] * 8, '9-term AP diff 2310: realized (r=80761, N=180002)')
    entry('L8', 'flat h=210 n=5', [210] * 4, '5-term AP diff 210: realized')
    entry('L9', 'Lambda s=3 (4,6,8)', [4, 6, 8, 8, 6, 4], 'killed mod 3 (class 0 has {0,12,24})')
    entry('L10', 'Lambda6 s=3 (6,12,18)', [6, 12, 18, 18, 12, 6], 'killed mod 5')
    entry('L11', 'flat h=2 n=5', [2, 2, 2, 2], 'killed mod 3: offsets {0,2,4,6,8} cover Z/3Z with pairs')
    entry('L12', 'flat h=30 n=9', [30] * 8, 'killed: n=9 >= q=7 with 7|/30 (offsets {30j} cover Z/7Z)')
    entry('L13', 'flat h=210 n=17', [210] * 16, 'killed mod 11: {210j mod 11} = Z/11Z')
    entry('L14', 'flat h=2310 n=17', [2310] * 16, 'killed mod 13')
    entry('L15', 'frontier n=16 lower', [4, 6, 6, 6, 2, 6, 6, 4, 6, 6, 2, 6, 6, 6, 4],
          'best admissible lower margin n=16 (m=0, margin 0.8n)')
    with open('library.json', 'w') as f:
        json.dump(LIB, f, indent=1)

if __name__ == '__main__':
    main()
