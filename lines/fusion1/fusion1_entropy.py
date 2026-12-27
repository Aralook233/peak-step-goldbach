# -*- coding: utf-8 -*-
"""Conditional entropy of sign chain: lattice (N≢0 mod3) vs mixed (N≡0 mod3)."""
import numpy as np
from math import log2
from collections import Counter, defaultdict
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
except Exception:
    pass

def build_G(N):
    isp = np.ones(N + 1, dtype=bool)
    isp[:2] = False
    for p in range(2, int(N**0.5) + 1):
        if isp[p]:
            isp[p*p::p] = False
    idx = np.arange(3, N - 2)
    mask = isp[idx] & isp[N - idx]
    return idx[mask]

def sign_word(N):
    G = build_G(N)
    g = np.diff(G)
    d = np.diff(g)
    A = np.sign(d).astype(np.int8)     # length n-2
    residues = (g % 6).astype(np.int8) # length n-1 (gap residues)
    return A, g, residues

def H_of_counter(counter, total):
    h = 0.0
    for c in counter.values():
        p = c / total
        h -= p * log2(p)
    return h

def factor_complexity(A, L):
    enc = [int(x) + 1 for x in A]
    n = len(A)
    seen = set()
    for i in range(n - L + 1):
        h = 0
        for j in range(L):
            h = h * 3 + enc[i + j]
        seen.add(h)
    return len(seen)

def entropies(A):
    n = len(A)
    lst = [int(x) for x in A]
    H0 = H_of_counter(Counter(lst), n)
    pairs = Counter((lst[i], lst[i+1]) for i in range(n - 1))
    trips = Counter((lst[i], lst[i+1], lst[i+2]) for i in range(n - 2))
    H01 = H_of_counter(pairs, n - 1)
    H012 = H_of_counter(trips, n - 2)
    H1 = H01 - H0          # H(A_{i+1} | A_i)
    H2 = H012 - H01        # H(A_{i+2} | A_i, A_{i+1})
    return H0, H1, H2

def cond_on_residue(A, residues):
    """H(A_i | g_i mod6, g_{i+1} mod6); A_i = sgn(g_{i+1}-g_i)."""
    n = len(A)
    bins = defaultdict(Counter)
    for i in range(n):
        bins[(int(residues[i]), int(residues[i+1]))][int(A[i])] += 1
    H = 0.0
    for k, c in bins.items():
        p = sum(c.values()) / n
        H += p * H_of_counter(c, sum(c.values()))
    return H, len(bins)

print("=== LATTICE class (N≢0 mod3) ===", flush=True)
for N in [2**16, 2**18, 2**20, 2**22]:
    A, g, res = sign_word(N)
    n = len(A)
    H0, H1, H2 = entropies(A)
    pL = [factor_complexity(A, L) for L in (1,2,3,4,5,6,8,10,12)]
    rs = sorted(set(int(x) for x in res))
    print(f"  N={N}: n={n}  H0={H0:.4f} H1={H1:.4f} H2={H2:.4f}  "
          f"p(L)=[1:{pL[0]},2:{pL[1]},3:{pL[2]},4:{pL[3]},5:{pL[4]},6:{pL[5]},8:{pL[6]},10:{pL[7]},12:{pL[8]}]  "
          f"gap-res mod6={rs}")
    sys.stdout.flush()

print("\n=== MIXED class (N≡0 mod3) ===", flush=True)
for N in [65538, 262146, 1048578, 4194306]:
    A, g, res = sign_word(N)
    n = len(A)
    H0, H1, H2 = entropies(A)
    pL = [factor_complexity(A, L) for L in (1,2,3,4,5,6,8,10,12)]
    Hcond, nb = cond_on_residue(A, res)
    rs = sorted(set(int(x) for x in res))
    print(f"  N={N}: n={n}  H0={H0:.4f} H1={H1:.4f} H2={H2:.4f}  "
          f"p(L)=[1:{pL[0]},2:{pL[1]},3:{pL[2]},4:{pL[3]},5:{pL[4]},6:{pL[5]},8:{pL[6]},10:{pL[7]},12:{pL[8]}]  "
          f"gap-res mod6={rs}  H(A|gmod6-pair)={Hcond:.4f} bins={nb}")
    sys.stdout.flush()

print("\ndone.", flush=True)
