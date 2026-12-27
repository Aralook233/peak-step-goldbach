# -*- coding: utf-8 -*-
# Focused extra checks: valuation-level balance + companion dyadic identities.
import padic_decomp as P
from collections import Counter

primes = P.ensure_primes(140000)
Nlist = [2048, 2046, 65536, 65538, 100000, 1048576]
for N in Nlist:
    s = P.goldbach_full(N, primes)
    n = len(s)
    if n < 5:
        continue
    c = P.core(N)
    d = c['d']; m = len(d)
    # valuation-level balance: N_l^+ = N_l^-
    pos = Counter(); neg = Counter()
    for x in d:
        x = int(x)
        v = P.v2(x)
        if v is None:
            continue
        if x > 0:
            pos[v] += 1
        else:
            neg[v] += 1
    unbalanced = {l for l in set(pos) | set(neg) if pos[l] != neg[l]}
    # per-level histogram
    hist = Counter(P.v2(int(x)) for x in d if P.v2(int(x)) is not None)
    print(f"N={N} n={n}: valuation-level balance violations={len(unbalanced)}"
          f" (levels: {sorted(unbalanced) if unbalanced else 'none'})")
    print(f"   v2(d_i) histogram: {dict(sorted(hist.items()))}")
    # companion: MSB-level balance already verified in main; restate briefly
    mb = P.msb_balance(c)
    print(f"   MSB-level balance all ok: {all(a==b for a,b in mb.values())}")
    print(f"   sum_i A_i (=sum_b (N_b^+ - N_b^-)) = {int(c['A'].sum())}  (must be 0)")
print("done")
