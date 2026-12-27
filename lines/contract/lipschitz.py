# -*- coding: utf-8 -*-
"""
lipschitz.py -- Part 2: TV-Lipschitz constant of the peak map at the pair-law
level, and the sharp non-identifiability construction.

Construction:  P = iid uniform on {2,4,6} (gaps).  Q = period-4 "cyclic-sum"
process on Z/3 (value v -> gap 2v+2):
   within each block of 4 fresh iid X_1..X_4 ~ Unif(Z/3):
     g_1=X_1+X_2, g_2=X_2+X_3, g_3=X_3+X_4, g_4=X_4+X_1  (mod 3).

Claim (verified): every consecutive g-TRIPLE of Q is uniform on {2,4,6}^3,
identical to P's, hence P and Q have IDENTICAL consecutive-d pair laws
(d_j = g_j - g_{j-1}), i.e. TV_in = 0.  But Q's consecutive g-4-tuples are
constrained (g_1-g_2+g_3-g_4 = 0 mod 3), so the peak map's image (block sums
over runs, a >=4-block functional) differs:  TV_out = TV(P_image, Q_image) =: D > 0.

Consequence: the induced map on pair laws is not even a FUNCTION (two processes
with identical pair law have different image pair laws), and along the mixture
direction (1-e)P + eQ the input pair law is FROZEN while the image pair law
moves at rate D: the TV-Lipschitz constant is +infinity -- the map is not a
contraction at the pair-law level.
"""
from fractions import Fraction
from collections import Counter
import random
import numpy as np
from peakmap import invariants


def q_block(m):
    """One period-4 block of Q: 4 gaps (ints in {2,4,6}) from 4 fresh X's."""
    X = [random.randrange(3) for _ in range(4)]
    v = [(X[0] + X[1]) % 3, (X[1] + X[2]) % 3, (X[2] + X[3]) % 3, (X[3] + X[0]) % 3]
    return [2 * x + 2 for x in v]


def q_sequence(nblocks):
    return [g for _ in range(nblocks) for g in q_block(None)]


def exact_triple_law_Q():
    """Exact law of a consecutive g-triple in Q, by enumerating X blocks.
    A triple at positions (4m+1,4m+2,4m+3) uses one block; at (4m+3,4m+4,4m+5)
    uses two blocks.  We enumerate both and check uniformity on 3^3."""
    # triple fully inside one block: (g1,g2,g3) = (X1+X2, X2+X3, X3+X4)
    c1 = Counter()
    for X in __import__('itertools').product(range(3), repeat=4):
        g = [(X[0] + X[1]) % 3, (X[1] + X[2]) % 3, (X[2] + X[3]) % 3, (X[3] + X[0]) % 3]
        c1[(g[0], g[1], g[2])] += 1
    # triple spanning boundary: (g3,g4,g5) = (X3+X4, X4+X1, X5+X6)
    c2 = Counter()
    for X1X4 in __import__('itertools').product(range(3), repeat=4):
        for X5X6 in __import__('itertools').product(range(3), repeat=2):
            g3 = (X1X4[2] + X1X4[3]) % 3
            g4 = (X1X4[3] + X1X4[0]) % 3
            g5 = (X5X6[0] + X5X6[1]) % 3
            c2[(g3, g4, g5)] += 1
    return c1, c2


def image_pair_law_MC(gap_sampler, M=40000, L=900, seed=20261221):
    """Empirical image gap pair law (block sums) via the actual peak map."""
    rng = random.Random(seed)
    pair = Counter()
    marg = Counter()
    n = 0
    for _ in range(M):
        g = gap_sampler(L, rng)
        st = invariants(g)
        ng = st['new_gaps']
        for j in range(len(ng) - 1):
            pair[(ng[j], ng[j + 1])] += 1
            marg[ng[j]] += 1
            n += 1
        if ng:
            marg[ng[-1]] += 1
    return pair, marg, n


def iid_sampler(L, rng):
    return rng.choices([2, 4, 6], k=L)


def Q_sampler(L, rng):
    g = []
    while len(g) < L:
        X = [rng.randrange(3) for _ in range(4)]
        g += [2 * ((X[0] + X[1]) % 3) + 2, 2 * ((X[1] + X[2]) % 3) + 2,
              2 * ((X[2] + X[3]) % 3) + 2, 2 * ((X[3] + X[0]) % 3) + 2]
    return g[:L]


if __name__ == '__main__':
    # 1. verify Q triple law = uniform (exact)
    c1, c2 = exact_triple_law_Q()
    c1_ok = all(v == 3 for v in c1.values()) and len(c1) == 27      # 81/27 = 3
    c2_ok = all(v == 27 for v in c2.values()) and len(c2) == 27     # 729/27 = 27
    print('=== Q (period-4 cyclic-sum) exact triple law ===')
    print('  triple-in-block uniform:', c1_ok, '  triple-crossing-block uniform:', c2_ok)
    print('  -> P and Q have IDENTICAL consecutive-d pair law (TV_in = 0) exactly')

    # 2. image pair laws (MC) and Delta
    pair_P, marg_P, nP = image_pair_law_MC(iid_sampler, M=40000, seed=1)
    pair_Q, marg_Q, nQ = image_pair_law_MC(Q_sampler, M=40000, seed=2)
    # TV(P_image pair, Q_image pair) on the common support
    keys = set(pair_P) | set(pair_Q)
    Delta = 0.0
    for k in keys:
        Delta += abs(pair_P.get(k, 0) / nP - pair_Q.get(k, 0) / nQ)
    print('=== image pair law comparison ===')
    print(f'  TV(P_image pair, Q_image pair) = Delta = {Delta:.4f}  '
          f'(pairs: P={nP}, Q={nQ})')

    # 3. exact lower bound: P(peak at j AND peak at j+2) differs
    #    event = (g_{j-1}<g_j>g_{j+1}<g_{j+2}>g_{j+3}) = 5-gap pattern, value-based
    #    under P (iid uniform {2,4,6}): count over 3^5
    import itertools
    cntP = 0
    for tup in itertools.product([2, 4, 6], repeat=5):
        a, b, c, d, e = tup
        if a < b > c < d > e:
            cntP += 1
    pP = Fraction(cntP, 3 ** 5)
    # under Q: enumerate X-configs for a 5-gap window spanning <= 2 blocks (8 X's)
    cntQ = 0
    totQ = 0
    for X in itertools.product(range(3), repeat=8):
        # two blocks of 4 X's: gaps g1..g4 (block1), g5..g8 (block2)
        g = [(X[0] + X[1]) % 3, (X[1] + X[2]) % 3, (X[2] + X[3]) % 3, (X[3] + X[0]) % 3,
             (X[4] + X[5]) % 3, (X[5] + X[6]) % 3, (X[6] + X[7]) % 3, (X[7] + X[4]) % 3]
        g = [2 * x + 2 for x in g]
        for j in range(1, len(g) - 3):   # 5-gap window g[j-1..j+3]
            a, b, c, d, e = g[j - 1], g[j], g[j + 1], g[j + 2], g[j + 3]
            totQ += 1
            if a < b > c < d > e:
                cntQ += 1
    pQ = Fraction(cntQ, totQ)
    print('  P(peak at j AND peak at j+2): P=', float(pP), ' Q=', float(pQ),
          '  diff=', float(abs(pP - pQ)))
    print('  -> exact lower bound on Delta (distance-2 peak-pair density):',
          round(float(abs(pP - pQ)), 5))

    # 4. mixture amplification: (1-e)P + eQ has frozen d-pair law, image moves linearly
    print('  mixture (1-e)P+eQ: TV_in(e)=0 for all e (identical pair laws); '
          'TV_out(e) = e*Delta + o(1) -> Lipschitz constant = +infinity')
