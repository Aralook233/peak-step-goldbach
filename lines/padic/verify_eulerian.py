# -*- coding: utf-8 -*-
# Per-level Eulerian emergence: is S^{(b,b')} ~ -N^{(b,b')}/3 for each level block?
import padic_decomp as P

primes = P.ensure_primes(140000)
for N in (65536, 65538, 100000, 1048576):
    c = P.core(N)
    d = c['d']; m = len(d)
    Bmax = 12
    Sbb = {}
    Nbb = {}
    for j in range(m - 1):
        dj = int(d[j]); dj1 = int(d[j + 1])
        bj = P.msb(dj); bj1 = P.msb(dj1)
        if bj is None or bj1 is None:
            continue
        if bj > Bmax or bj1 > Bmax:
            continue
        Nbb[(bj, bj1)] = Nbb.get((bj, bj1), 0) + 1
        Sbb[(bj, bj1)] = Sbb.get((bj, bj1), 0) + (1 if dj > 0 else -1) * (1 if dj1 > 0 else -1)
    print(f"\nN={N} n={c['n']}: per-level S^((b,b'))/N^((b,b')) vs Eulerian -1/3")
    totS = totN = 0
    for key in sorted(Sbb):
        b, bp = key
        nbb = Nbb[key]; sbb = Sbb[key]
        ratio = sbb / nbb if nbb else 0
        totS += sbb; totN += nbb
        print(f"   (b,b')=({b},{bp}): N={nbb:5d}  S={sbb:5d}  S/N={ratio:+.3f}")
    print(f"   TOTAL: N={totN} S={totS}  S/N={totS/totN:+.4f}  (Eulerian -1/3={-1/3:.4f})")
print("done")
