# -*- coding: utf-8 -*-
"""probe2.py -- final focused computations for the covering verdict."""
from collections import Counter
from math import isqrt

def sieve_upto(lim):
    if lim < 2:
        return []
    s = bytearray(b'\x01') * (lim + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(lim) + 1):
        if s[i]:
            s[i * i::i] = b'\x00' * (((lim - i * i) // i) + 1)
    return [i for i in range(2, lim + 1) if s[i]]

def offsets(g):
    s = [0]
    for x in g:
        s.append(s[-1] + x)
    return s

def double_hit_full(T, q):
    cnt = Counter(t % q for t in T)
    return all(cnt[a] >= 2 for a in range(q))

def single_hit_full(T, q):
    return len(set(t % q for t in T)) == q

# ---------- (2,10,4,10)^j double-hit threshold ----------
print("=== (2,10,4,10)^j : exact double-hit killing primes (per j) ===")
for j in range(1, 13):
    g = [2,10,4,10]*j
    T = offsets(g)
    killers = [q for q in sieve_upto(97) if double_hit_full(T, q)]
    singles = [q for q in sieve_upto(97) if single_hit_full(T, q)]
    n = len(T)
    # U-bad check: m = # strict interior peaks
    A = [1 if g[i]>g[i-1] else -1 for i in range(1,len(g))]
    m = sum(1 for k in range(len(A)-1) if A[k]==1 and A[k+1]==-1)
    print(f"  j={j:2d}  n={n:3d}  span={sum(g):4d}  m={m:2d}  U-bad={5*m>2*n}  "
          f"single-hit-full@ {singles}  DOUBLE-HIT-KILLED@ {killers}")

# ---------- sharp word: admissibility certificate ----------
print()
print("=== sharp word admissibility certificate (all primes) ===")
T = offsets([2,10,2,10,2,4,2,10,2,10,2])
n = len(T); span = 56
# primes <= span need check; primes > span have k_q = n < q automatically
ps_small = sieve_upto(span)
max_k = 0
for q in ps_small:
    kq = len(set(t % q for t in T))
    max_k = max(max_k, kq)
    assert kq < q, q
print(f"  all primes q <= {span}: k_q < q (verified; max k_q = {max_k}).")
print(f"  all primes q > {span}: k_q = n = {n} < q (offsets distinct).")
print(f"  => k_q < q for EVERY prime  =>  template is admissible at every prime.")

# explicit free residue per prime <= 97 (smallest s0-residue avoiding all single-hits)
print("  free residue a_q mod q (smallest) for primes <= 97:")
free_res = {}
for q in sieve_upto(97):
    taken = {(-t) % q for t in T}
    aq = next(a for a in range(q) if a not in taken)
    free_res[q] = aq
line = ""
for q in sieve_upto(97):
    line += f"{q}:{free_res[q]} "
    if q == 47:
        line += "\n    "
print("    " + line)

# CRT combine to get an explicit admissible s0
crt_r, crt_m = 0, 1
for q in sieve_upto(97):
    aq = free_res[q]
    inv = pow(crt_m % q, -1, q)
    tt = ((aq - crt_r) % q) * inv % q
    crt_r += crt_m * tt
    crt_m *= q
print(f"  CRT witness s0 = crt_r mod primorial(97) (a valid admissible placement):")
print(f"    s0 = {crt_r}")

# minimal free s0 by scan (for a small usable witness)
s0min = None
for cand in range(0, 200_000_000):
    if all(all((cand + t) % q != 0 for t in T) for q in sieve_upto(97)):
        s0min = cand
        break
print(f"  minimal admissible s0 (scan < 2e8): {s0min}")

# verify the minimal witness is genuinely free mod all q<=97
if s0min is not None:
    ok = all(all((s0min + t) % q != 0 for t in T) for q in sieve_upto(97))
    print(f"  verify minimal s0 free mod all q<=97: {ok}")
    # also show the offset primes candidate values are all coprime to every q<=97
    vals = [s0min + t for t in T]
    print(f"  offset values s0+T_j = {vals}")

# ---------- free density (singular-series factor) for the sharp word ----------
print()
print("=== sharp word: Hardy-Littlewood singular-series factor ===")
prod = 1.0
for q in sieve_upto(10000):
    kq = len(set(t % q for t in T))
    prod *= (1 - kq/q) * (q/(q-1))**0  # placeholder
prod = 1.0
for q in sieve_upto(10000):
    kq = len(set(t % q for t in T))
    prod *= (1 - kq/q)
print(f"  prod_{q<=10000} (1 - k_q/q) = {prod:.6e}   (finite-product lower bound on real density)")
# note: the true k-tuple singular series uses (1 - k_q/q)/(1 - 1/q)^k form; report raw
