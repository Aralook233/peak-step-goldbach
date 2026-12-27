#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
search — determine the truth for the pump step:

  Q1: for bounded gaps {2..Gmax}, what is the longest word with mean(w)<0 that is
      cover-fact admissible for ALL primes q in Q?  (Is it bounded, or can it grow?)

  Q2: is there an *aperiodic* (not eventually periodic) bounded-gap word admissible
      for all q in Q with mean(w)<0?

DFS with pruning:
  - admissibility: each q in Q must keep min-residue-multiplicity <= 1.
  - feasibility:   R_cur + (N - n) > 2*N/3  is needed for the final word of length N.
"""
import sys
from core import offsets, sgn, mean_of_linear_word, is_admissible_linear, sign_runs

def dfs(gaps, Q, cur, last_two, R, N_target, best):
    """DFS extending cur.  Returns nothing; records into best (list)."""
    # feasibility: need R + (N_target - n) > 2*N_target/3  => prune otherwise
    n = len(cur) - 1  # number of sign terms so far (if len>=1)
    # admissibility check (linear)
    if len(cur) >= 1:
        for q in Q:
            if not is_admissible_linear(cur, q):
                return
    if len(cur) >= 3:
        # feasibility for negative mean at final length N_target
        # R = number of runs among signs; recompute quickly
        _, Rc, _, _ = sign_runs(cur)
        remaining = N_target - len(cur)
        # each new gap can add at most 1 run; need final R > 2*N_target/3
        if Rc + remaining <= 2 * N_target / 3:
            return
    # record if this is a full-length word
    if len(cur) == N_target:
        mw = mean_of_linear_word(cur)
        if mw < 0:
            best.append((tuple(cur), mw))
        return
    # extend
    for g in range(2, Gmax + 1, 2):
        cur.append(g)
        dfs(gaps, Q, cur, last_two, R, N_target, best)
        cur.pop()

def max_neg_admissible(Gmax, Q, N_target):
    best = []
    cur = []
    dfs(list(range(2, Gmax + 1, 2)), Q, cur, None, 0, N_target, best)
    return best

if __name__ == "__main__":
    # usage: python search.py Gmax N q1 q2 q3 ...
    Gmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    N_target = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    Q = [int(x) for x in sys.argv[3:]] if len(sys.argv) > 3 else [3, 5, 7]
    print(f"Gmax={Gmax} Q={Q} N={N_target}")
    best = max_neg_admissible(Gmax, Q, N_target)
    print(f"found {len(best)} negative-mean admissible words of length {N_target}")
    for w, mw in best[:10]:
        print(f"  {w}  mean={float(mw):+.4f}  runs={sign_runs(w)[2]}/{sign_runs(w)[0]}")
