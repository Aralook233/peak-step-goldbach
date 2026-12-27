#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
search — exact exhaustive search for admissible negative-mean periodic gap words.
For a prime set Q, enumerate periodic words (even gaps) by period-sum D (a multiple
of 2*primorial(Q)) and period length L; keep those with mean(w)<0 and infinite
admissible (q|D AND missed residue).  Report min span-rate, sharpest aperiodic
(min max_const_alt_run) witness, and min max-gap.
"""
import sys
from fractions import Fraction
from itertools import combinations_with_replacement
sys.path.insert(0, r"F:\GoldBach\hpe_work\constalt")
from core import mean_of_gapword, is_infinite_admissible, admissible_all, max_const_alt_run

def primorial(Q):
    p = 1
    for q in Q:
        p *= q
    return p

def even_compositions(Delta, ell):
    """yield all ell-tuples of even ints >=2 summing to Delta (as tuples)."""
    rem = Delta - 2 * ell
    if rem < 0 or rem % 2 != 0:
        return
    k = rem // 2
    # e_i >= 0, sum e_i = k ; g_i = 2 + 2 e_i
    # iterate over stars-and-bars via combinations_with_replacement of separators
    # positions among k + ell-1 choose ell-1
    if k == 0:
        yield (2,) * ell
        return
    from itertools import combinations
    for seps in combinations(range(k + ell - 1), ell - 1):
        e = []
        prev = -1
        for s in seps:
            e.append(s - prev - 1)
            prev = s
        e.append(k + ell - 1 - prev - 1)
        yield tuple(2 + 2 * x for x in e)

def search(Q, Gmax=None, max_D_mult=1, max_ell=None, only_min_rate=True):
    """Enumerate admissible mean<0 periodic words.
    Returns (min_span_rate, list_of_witnesses, min_const_run_word, min_gmax)."""
    P = primorial(Q)
    best_rate = None
    witnesses = []
    best_aperiodic = None   # (max_const_alt_run, span_rate, word)
    min_gmax = None
    seen = 0
    for mult in range(1, max_D_mult + 1):
        D = 2 * P * mult
        ell_max = D // 2  # gaps >=2
        if max_ell is not None:
            ell_max = min(ell_max, max_ell)
        for ell in range(2, ell_max + 1):
            # span-rate = D/ell; prune if already worse than best
            rate = Fraction(D, ell)
            if best_rate is not None and rate >= best_rate:
                continue
            if Gmax is not None and D > ell * Gmax:
                continue  # some gap would exceed Gmax
            for w in even_compositions(D, ell):
                seen += 1
                mw = mean_of_gapword(w)
                if mw >= 0:
                    continue
                if not admissible_all(w, Q):
                    continue
                # admissible, mean<0
                if best_rate is None or rate < best_rate:
                    best_rate = rate
                    witnesses = [w]
                elif rate == best_rate:
                    witnesses.append(w)
                cr = max_const_alt_run(w)
                gmax = max(w)
                if best_aperiodic is None or (cr, rate) < (best_aperiodic[0], best_aperiodic[1]):
                    best_aperiodic = (cr, rate, w)
                if min_gmax is None or gmax < min_gmax:
                    min_gmax = gmax
    return best_rate, witnesses, best_aperiodic, min_gmax, seen

if __name__ == "__main__":
    Q = [int(x) for x in sys.argv[1].split(',')]
    max_D_mult = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    max_ell = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    Gmax = int(sys.argv[4]) if len(sys.argv) > 4 else 200
    br, wit, aper, mg, seen = search(Q, Gmax=Gmax, max_D_mult=max_D_mult,
                                     max_ell=max_ell)
    print(f"Q={Q}  primorial={primorial(Q)}  D_mult<={max_D_mult}  ell<={max_ell}  "
          f"Gmax<={Gmax}  words_checked={seen}")
    print(f"  min span-rate = {br}")
    if wit:
        for w in wit[:5]:
            print(f"    witness {w}  rate={Fraction(sum(w),len(w))}  "
                  f"mean={mean_of_gapword(w)}  const_run={max_const_alt_run(w)}")
    if aper:
        cr, rate, w = aper
        print(f"  sharpest aperiodic: const_run={cr}  rate={rate}  word={w}  "
              f"gmax={max(w)}")
    print(f"  min max-gap over all admissible mean<0 words = {mg}")
