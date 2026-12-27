# -*- coding: utf-8 -*-
"""
constructions.py -- admissible counterexample families for propagation.

Base: h = primorial(n) = product of all primes <= n. Gaps in {h-2, h, h+2}.
Offsets stay in {0, 2} mod q for every prime q | h (the walk only moves by
+-2, and every +2 is cancelled by a -2 inside each block), so the offset set
spans at most 2 classes mod every q <= n -> locally ADMISSIBLE (no pin needed).

Blocks (each contributes exactly one peak, the leading h+2):
  B4 = [h+2, h, h-2, h]      merged gap 4h, non-peak run len 3 -> E += 0
  B6 = [h+2, h, h, h, h-2, h] merged gap 6h, non-peak run len 5 -> E += 2

Family F4(k): [B4^k, h+2, mirror]                  n = 8k+2, m = 2k, E = 0
Family F46(j, k=j+8): [B4,B6]^j [B4]^(k-j) h+2 mirror   n = 8k+12j+2, m = 2(k+j)
"""
import sys, json
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
from attack import step_analysis, conds, all_conds, admissible_offsets
from core import primes_upto, offsets_from_gaps


def primorial(n):
    p = 1
    for q in primes_upto(n):
        p *= q
    return p


def blocks_gaps(h, seq):
    """seq = list of 4/6; return gap list [h+2, h...] per block."""
    g = []
    for s in seq:
        if s == 4:
            g += [h + 2, h, h - 2, h]
        else:
            g += [h + 2, h, h, h, h - 2, h]
    return g


def F4(h, k):
    half = blocks_gaps(h, [4] * k)
    return half + [h + 2] + list(reversed(half))


def F46(h, j, k):
    half = blocks_gaps(h, [4, 6] * j + [4] * (k - j))
    return half + [h + 2] + list(reversed(half))


def check(tag, g, h):
    st = step_analysis(g)
    st1 = step_analysis(st['new_gaps'])
    c0 = conds(st)
    c1 = conds(st1)
    an = admissible_offsets(offsets_from_gaps(list(g)))
    pal = list(g) == list(g[::-1])
    even = all(x > 0 and x % 2 == 0 for x in g)
    print(f"[{tag}] n={st['n']} m={st['m']} b={st['b']} E={st['E']} span={sum(g)}")
    print(f"   pal={pal} even={even} verdict={an['verdict']}")
    print(f"   round0: U={c0['U']} L={c0['L']} Sup={c0['Sup']} Slo={c0['Slo']} all={all_conds(st)}")
    print(f"   n1={st1['n']} m1={st1['m']} b1={st1['b']} E1={st1['E']} merged_sample={st['new_gaps'][:6]}...")
    print(f"   round1: U={c1['U']} L={c1['L']} Sup={c1['Sup']} Slo={c1['Slo']} all={all_conds(st1)}")
    return dict(g=g, st=st, st1=st1, c0=c0, c1=c1, ver=an['verdict'], an=an)


if __name__ == '__main__':
    out = {}
    # F4: L' and Slo' fail for k <= 14 (m = 2k <= 28 -> n1 < 30); k=15: L' holds, Slo' fails
    for (tag, k) in (('F4-k8', 8), ('F4-k14', 14), ('F4-k15', 15)):
        n = 8 * k + 2
        h = primorial(n)
        out[tag] = check(tag, F4(h, k), h)
    # F46: j=4,k=12 (n=146): U' fails; j=20,k=28 (n=466): U' fails ALONE (L' holds);
    #      j=21,k=29 (n=486): Sup' fails (and U' fails, L' holds)
    for (tag, j, k) in (('F46-j4', 4, 12), ('F46-j20', 20, 28), ('F46-j21', 21, 29)):
        n = 8 * k + 12 * j + 2
        h = primorial(n)
        out[tag] = check(tag, F46(h, j, k), h)
    json.dump({t: {kk: vv for kk, vv in v.items() if kk != 'g'} for t, v in out.items()},
              open(r'F:\GoldBach\hpe_work\propagation\constructions.json', 'w'),
              indent=1, default=str)
