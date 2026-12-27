#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
from fractions import Fraction
from math import log, exp
sys.path.insert(0, r"F:\GoldBach\hpe_work\srefl")
from srefl_core import primes_upto, S_free, S_refl, S_refl_min, S_refl_max, EULER_GAMMA, TWIN

print("=" * 92)
print("PART 2 (capped) - full primorial sets Q={3,...,p}: min_c and max_c, growth fits")
print("=" * 92)
allprimes = primes_upto(127)
ps = [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,
      101,103,107,109,113,127]
print(f"{'p':>4} {'|Q|':>4} | {'min_c=S_free':>14} | {'min_c~':>9} | {'max_c~':>9} | {'max_c/log2p':>11} | {'min_c/logp':>10} | {'max_c/mu(0.64log2p)':>15}")
print("-" * 96)
for p in ps:
    Q = [q for q in allprimes if q <= p]
    smin, P, Lmin = S_refl_min(Q)
    smax, P, Lmax = S_refl_max(Q)
    fmn = float(smin); fmx = float(smax)
    lg = log(p); lg2 = lg*lg
    print(f"{p:>4} {len(Q):>4} | {str(smin):>14} | {fmn:>9.4f} | {fmx:>9.4f} | {fmx/lg2:>11.4f} | {fmn/lg:>10.4f} | {fmx/(0.64*lg2):>15.4f}")

print("\nGrowth constants (asymptotic):")
print(f"  min_c ~ e^gamma * log p         : e^gamma = {exp(EULER_GAMMA):.6f}")
print(f"  max_c ~ (1/2)*Pi2^-1*e^{{2gamma}}*log^2 p = {0.5*(1/TWIN)*(exp(EULER_GAMMA))**2:.6f}")
print(f"  Twin prime constant Pi2 = {TWIN}")
print(f"  max_c / mu = {0.5*(1/TWIN)*(exp(EULER_GAMMA))**2:.6f} / 0.64 = {0.5*(1/TWIN)*(exp(EULER_GAMMA))**2/0.64:.6f}")

print("\n" + "=" * 92)
print("PART 3 - decisive comparison: max_c S_refl vs mu = 0.64 log^2 N")
print("         (N = 2^k coprime to ALL odd primes -> sits at max_c)")
print("=" * 92)

def sieve(n):
    bs = bytearray(b'\x01') * (n + 1)
    bs[0] = bs[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if bs[i]:
            bs[i*i::i] = bytearray(len(bs[i*i::i]))
    return [i for i in range(n + 1) if bs[i]]

def max_c_float(N):
    """2 * prod_{odd q <= N} q/(q-2)  via logs (float)."""
    primes = sieve(N)
    s = log(2.0)
    for q in primes:
        if q == 2:
            continue
        s += -log(1 - 2.0 / q)
    return exp(s)

print(f"{'k':>4} {'N=2^k':>12} | {'max_c S_refl(<=N)':>20} | {'mu=0.64 log^2 N':>16} | {'ratio':>8}")
print("-" * 70)
for k in [10, 12, 14, 16, 18, 20, 22, 24]:
    N = 1 << k
    mc = max_c_float(N)
    mu = 0.64 * log(N) ** 2
    print(f"{k:>4} {N:>12} | {mc:>20.4f} | {mu:>16.4f} | {mc/mu:>8.4f}")

print(f"\nAsymptotic ratio (N -> inf): max_c/mu = 2.4031/0.64 = {0.5*(1/TWIN)*(exp(EULER_GAMMA))**2/0.64:.4f}")

print("\n" + "=" * 92)
print("PART 4 - minus-sign demonstration (refadm nu vs correct nu)")
print("=" * 92)
q, N, T = 3, 1, [0, 1]
refadm = set(T) | set((N - t) % q for t in T)
correct = set((-t) % q for t in T) | set((N - t) % q for t in T)
print(f"q={q}, N mod q={N%q}, offsets T={T}")
print(f"  refadm  nu = |{{d}} U {{N-d}}|  = {sorted(refadm)}  size {len(refadm)}  -> {'OBSTRUCTED' if len(refadm)>=q else 'admissible (WRONG)'}")
print(f"  correct nu = |{{-d}} U {{N-d}}| = {sorted(correct)}  size {len(correct)}  -> {'OBSTRUCTED' if len(correct)>=q else 'admissible'}")
vals = [p0 for p0 in range(q) if all((p0+t) % q != 0 and (N-p0-t) % q != 0 for t in T)]
print(f"  direct placement: valid p0 = {vals}  -> {'admissible' if vals else 'OBSTRUCTED (direct truth)'}")
