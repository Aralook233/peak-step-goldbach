#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Final: growth-law fit (log vs log^2) and the decisive comparison to mu(n)=0.64 log^2 n."""
import sys
from fractions import Fraction
from math import log
sys.path.insert(0, r"F:\GoldBach\hpe_work\srate")
from srate_core import primes_upto, S_free_exact

EULER_GAMMA = 0.5772156649015329
e_g = 1.781072417990198  # e^gamma

allQ = primes_upto(199)
ps = [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,
      101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199]

print("p   |Q|   S_free          S/log(Q)   S/(e^g log Q)   S/log^2(Q)")
print("-" * 72)
for p in ps:
    Q = [q for q in allQ if q <= p]
    S = S_free_exact(Q)[0]
    fl = float(S)
    lg = log(p)
    print(f"{p:3d}  {len(Q):2d}  {fl:10.6f}   {fl/lg:8.4f}   {fl/(e_g*lg):10.4f}   {fl/(lg*lg):10.5f}")

print()
print("=== decisive comparison  S(n) = 2P/phi(P) ~ e^g log n  vs  mu(n) = 0.64 log^2 n ===")
print(f"e^gamma = {e_g:.6f}")
# crossing: e^g log n = 0.64 log^2 n  =>  log n = e^g / 0.64
lg_cross = e_g / 0.64
n_cross = 2.718281828459045 ** lg_cross
print(f"crossing: log n = e^g/0.64 = {lg_cross:.3f}  =>  n = {n_cross:.1f} (S<mu for all larger n)")
# concrete point at N = 2^20, n ~ 8478
for n in [100, 1000, 8478, 10**4, 10**5]:
    Sn = e_g * log(n)
    mun = 0.64 * (log(n)**2)
    print(f"  n={n:>7}: S(n)~{Sn:7.3f}   mu(n)~{mun:7.3f}   ratio S/mu = {Sn/mun:.4f}")
