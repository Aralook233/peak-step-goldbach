#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys, time
from fractions import Fraction
from math import log, exp
sys.path.insert(0, r"F:\GoldBach\hpe_work\srefl")
from srefl_core import (primes_upto, primorial, phi, S_free, S_refl,
                        S_refl_min, S_refl_max, brute_L_max,
                        EULER_GAMMA, TWIN)

def f(x):
    return float(x)

print("=" * 90)
print("PART 0 - brute-force cross-check of L_max = prod_{q|N}(q-1)*prod_{q!|N}(q-2)")
print("=" * 90)

allok = True
for Q in [{3}, {5}, {3,5}, {3,7}]:
    P = primorial(Q)
    print(f"\nQ = {sorted(Q)}  (P = {P})")
    for N in range(P):
        bf, mask = brute_L_max(Q, N)
        Lc = 1
        for q in Q:
            Lc *= (q-1) if N % q == 0 else (q-2)
        if bf != Lc:
            allok = False
            print(f"  N mod P = {N:2d}  brute L_max = {bf:2d}  closed-form = {Lc:2d}  MISMATCH")
    print(f"  (all N mod P checked)")

print(f"\n  brute-force vs closed form: {'ALL MATCH' if allok else 'MISMATCH FOUND'}")

print("\n" + "=" * 90)
print("PART 1 - exact tables: singletons, pairs, triple (S_free vs S_refl min/max)")
print("=" * 90)

sets = [{3}, {5}, {7}, {3,5}, {3,7}, {3,5,7}]
print(f"\n{'Q':>10} | {'P':>5} | {'S_free':>10} | {'S_refl min_c':>14} | {'S_refl max_c':>14} | {'L_min':>7} | {'L_max':>7}")
print("-" * 88)
for Q in sets:
    P = primorial(Q)
    sf, _ = S_free(Q)
    smin, P2, Lmin = S_refl_min(Q)
    smax, P3, Lmax = S_refl_max(Q)
    print(f"{str(sorted(Q)):>10} | {P:>5} | {str(sf):>10} | {str(smin):>14} | {str(smax):>14} | {Lmin:>7} | {Lmax:>7}")

print("\n" + "=" * 90)
print("PART 2 - full primorial sets Q = {3,...,p}: min_c and max_c, growth fits")
print("=" * 90)

allprimes = primes_upto(199)
ps = [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,
      101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199]

hdr = (f"{'p':>4} {'|Q|':>4} | {'min_c=S_free':>12} | {'min_c~':>9} | "
       f"{'max_c':>14} | {'max_c~':>9} | {'max_c/log2p':>11} | {'min_c/logp':>10} | {'max_c/mu':>10}")
print(hdr)
print("-" * 100)
rows = []
for p in ps:
    Q = [q for q in allprimes if q <= p]
    smin, P, Lmin = S_refl_min(Q)
    smax, P, Lmax = S_refl_max(Q)
    fmn = float(smin); fmx = float(smax)
    lg = log(p); lg2 = lg*lg
    rows.append((p, len(Q), fmn, fmx, fmx/lg2, fmn/lg, fmx/(0.64*lg2)))
    print(f"{p:>4} {len(Q):>4} | {str(smin):>12} | {fmn:>9.4f} | {str(smax):>14} | {fmx:>9.4f} | {fmx/lg2:>11.4f} | {fmn/lg:>10.4f} | {fmx/(0.64*lg2):>10.4f}")

print("\nGrowth-constant check (p = 199):")
p = 199
Q = [q for q in allprimes if q <= p]
lg = log(p)
smin = float(S_refl_min(Q)[0]); smax = float(S_refl_max(Q)[0])
print(f"  min_c = {smin:.6f}   vs  e^gamma*log p = {exp(EULER_GAMMA)*lg:.6f}")
pred_max = 2 * (1/TWIN) * (exp(EULER_GAMMA)*lg)**2
print(f"  max_c = {smax:.6f}   vs  2*Pi2^-1*(e^gamma*log p)^2 = {pred_max:.6f}")
print(f"  Pi2 (twin) = {TWIN}")
print(f"  2*Pi2^-1*(e^gamma)^2 = {2*(1/TWIN)*(exp(EULER_GAMMA))**2:.6f}")

print("\n" + "=" * 90)
print("PART 3 - decisive comparison: max_c vs mu(N)=0.64 log^2 N  (N = 2^k, coprime to odd primes)")
print("=" * 90)
print(f"\n{'k':>4} {'N=2^k':>12} | {'max_c S_refl(<=N)':>22} | {'mu=0.64 log^2 N':>16} | {'ratio S_refl/mu':>16}")
print("-" * 82)
for k in [10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]:
    N = 1 << k
    Q = primes_upto(N)  # all odd primes <= N; N=2^k coprime to all of them
    smax = float(S_refl_max(Q)[0])
    mu = 0.64 * log(N) ** 2
    print(f"{k:>4} {N:>12} | {smax:>22.4f} | {mu:>16.4f} | {smax/mu:>16.4f}")

print("\n" + "=" * 90)
print("PART 4 - minus-sign demonstration: refadm nu vs correct nu (the KEY INSIGHT slip)")
print("=" * 90)
q, N, T = 3, 1, [0, 1]
refadm = set(T) | set((N - t) % q for t in T)
correct = set((-t) % q for t in T) | set((N - t) % q for t in T)
print(f"q={q}, N mod q={N%q}, offsets T={T}")
print(f"  refadm  nu = |{{d}} U {{N-d}}|  = {sorted(refadm)}  size {len(refadm)}  {'OBSTRUCTED' if len(refadm)>=q else 'admissible'}")
print(f"  correct nu = |{{-d}} U {{N-d}}| = {sorted(correct)}  size {len(correct)}  {'OBSTRUCTED' if len(correct)>=q else 'admissible'}")
vals = []
for p0 in range(q):
    if all((p0 + t) % q != 0 and (N - p0 - t) % q != 0 for t in T):
        vals.append(p0)
print(f"  direct placement check: valid p0 = {vals}  -> {'admissible' if vals else 'OBSTRUCTED'}")
