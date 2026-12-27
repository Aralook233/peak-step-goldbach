# -*- coding: utf-8 -*-
"""final.py -- A3 large-perturbation sign-blindness + A1 exact alternation deficit."""
import sys, numpy as np
sys.path.insert(0, r"F:\GoldBach\hpe_work\wild2b")
from core import sieve_upto, goldbach_full, gap_stats

N = 1 << 20
primes = sieve_upto(N)
x = goldbach_full(N, primes)
st = gap_stats(np.diff(x))

# large perturbation preserving mod 12 (hence mod 3, mod 4): s -> s + 12*k
rng = np.random.default_rng(11)
k = rng.integers(-4000, 4001, size=len(x))
x2 = np.sort(x + 12 * k)
st2 = gap_stats(np.diff(x2))
same_sign = int((st['A'] == st2['A']).sum())
print(f"A3 large perturbation (s -> s+12k, k in [-4000,4000]):")
print(f"  residues mod3 & mod4 preserved pointwise-as-multiset; S = {st['S']} -> {st2['S']}")
print(f"  sign positions equal = {same_sign}/{len(st['A'])}")
# verify residue multiset preserved (mod 3, mod 4)
for q in (3, 4):
    h1 = np.bincount((x % q), minlength=q)
    h2 = np.bincount((x2 % q), minlength=q)
    print(f"  mod {q} residue histogram preserved: {bool((h1 == h2).all())}")

# A1 exact alternation deficit
print("\nA1 alternation (g = 2,4,2,4,...,2):")
for n in (12, 30, 8478):
    g = np.array([4 if i % 2 == 1 else 2 for i in range(n - 1)], dtype=np.int64)
    g = np.minimum(g, g[::-1])  # enforce palindrome
    s = gap_stats(g)
    EN = s['S'] + (n - 3) / 3
    print(f"  n={n}: S={s['S']} C={s['C']} E_N={EN:.2f}  E_N+4n/15={EN + 4*n/15:.2f}  "
          f"(wall needs >= -2)  deficit={2*n/5 - 4:.1f}")

# anchor exact numbers for the report
print("\nAnchor 2^20 summary for report:")
n = st['n']
print(f"  n={n} m={st['m']} C={st['C']} S={st['S']} D0={st['D0']} W={st['W']} "
      f"ties={st['ties']} b={st['b']} E_N={st['S']+(n-3)/3:.1f}")
print(f"  U-wall: S>=-3n/5-W = {-3*n/5 - st['W']:.1f}  (S={st['S']})  margin={st['S'] - (-3*n/5 - st['W']):.1f}")
print(f"  L-wall: S<= n/5-W = {n/5 - st['W']:.1f}  margin={n/5 - st['W'] - st['S']:.1f}")
