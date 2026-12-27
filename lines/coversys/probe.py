# -*- coding: utf-8 -*-
"""
probe.py -- Erdős–Selfridge covering-system probe for the L-goldbach bad templates.

Question (lead):
  A U-bad palindromic even-gap word w (offset set T = prefix sums, 0 in T, all even)
  'realizes' iff infinitely many (s0, N) make s0+T_j and N-s0-T_j all prime.
  Does T admit a finite covering system {a_i mod q_i} (DISTINCT moduli q_i, prime)
  such that every placement s0 hits a composite?  If yes => 'covered' (new 1-sided
  obstruction).  If no => cover-free (k-tuple / level-2).

Two covering strengths (both computed):
  SINGLE-HIT : class a mod q forces >=1 offset s0+T_j == 0 mod q  (composite unless
               the value IS q).  Residue set K_q = { -T_j mod q }, size k_q.
  DOUBLE-HIT : class a mod q forces >=2 distinct offsets == 0 mod q (one of them is
               forced composite by the pin argument, cover/REPORT.md).  Residue set
               K2_q = { a : #(T_j == -a mod q) >= 2 }.

All arithmetic exact (Python ints).
"""
from collections import Counter
from math import gcd, isqrt

def sieve_upto(lim):
    if lim < 2:
        return []
    s = bytearray(b'\x01') * (lim + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(lim) + 1):
        if s[i]:
            s[i * i::i] = b'\x00' * (((lim - i * i) // i) + 1)
    return [i for i in range(2, lim + 1) if s[i]]

def offsets_from_gaps(g):
    s = [0]
    for x in g:
        s.append(s[-1] + x)
    return s

def peaks(g):
    """m = # strict interior peaks (A_i=+1 then A_{i+1}=-1), n = L+1."""
    L = len(g)
    n = L + 1
    A = []
    for i in range(1, L):
        d = g[i] - g[i-1]
        A.append(1 if d > 0 else (-1 if d < 0 else 0))
    m = sum(1 for j in range(len(A)-1) if A[j] == 1 and A[j+1] == -1)
    return m, n

def probe_template(name, gaps, Q=97, Q2=509):
    T = offsets_from_gaps(gaps)
    n = len(T)
    span = sum(gaps)
    m, _ = peaks(gaps)
    ubad = (5*m > 2*n)
    lbad = (5*m < n)
    pal = list(gaps) == list(gaps[::-1])
    even = all(x > 0 and x % 2 == 0 for x in gaps)
    print("="*70)
    print(f"TEMPLATE {name}")
    print(f"  gaps = {gaps}")
    print(f"  n={n}  span={span}  m={m}  U-bad(5m>2n)={ubad}  L-bad={lbad}  pal={pal} even={even}")
    print(f"  offsets T = {T}")

    # ---- per-prime single/double hit ----
    single_full = []   # q with k_q == q  (single-hit covers Z/q alone)
    double_full = []   # q with K2_q == Z/q (killed at q)
    kq = {}
    k2q = {}
    for q in sieve_upto(Q):
        cnt = Counter(t % q for t in T)
        k_q = len(cnt)
        # single-hit residues a:  a == -t mod q  ->  t == -a mod q
        k2 = sum(1 for a in range(q) if cnt[(-a) % q] >= 2)
        kq[q] = k_q
        k2q[q] = k2
        if k_q == q:
            single_full.append(q)
        if k2 == q:
            double_full.append(q)

    print(f"  [single-hit] primes q<= {Q} with k_q==q (full single cover): {single_full}")
    print(f"  [double-hit] primes q<= {Q} with K2_q==Z/q (killed at q):     {double_full}")

    # k_q for the small primes explicitly
    small = [q for q in sieve_upto(97) if q <= 97]
    print(f"  k_q (|T mod q|) for primes <= 97:")
    print("    " + " ".join(f"{q}:{kq[q]}" for q in small))

    # double-hit counts for primes <= 23
    print(f"  K2_q (double-hit residue count) for primes <= 23:")
    print("    " + " ".join(f"{q}:{k2q[q]}" for q in small if q <= 23))

    # ---- admissibility (plain): find s0 with s0+t_j != 0 mod q, all q <= Q ----
    # free residues mod q = Z/q \ { -t mod q }
    ps = sieve_upto(Q)
    # CRT search for a free residue class mod P = prod ps
    free_frac = 1.0
    P = 1
    for q in ps:
        P *= q
        free_frac *= (q - kq[q]) / q
    # CRT: build one free residue class mod P = prod ps (free mod every q <= Q)
    # free residues mod q = Z/q \ { -t mod q }; pick smallest free a_q, CRT combine.
    crt_r, crt_m = 0, 1
    crt_ok = True
    for q in ps:
        taken = {(-t) % q for t in T}
        if len(taken) == q:
            crt_ok = False      # single-hit full cover at q: no free residue mod q
            break
        aq = next(a for a in range(q) if a not in taken)
        # solve x = crt_r mod crt_m, x = aq mod q
        inv = pow(crt_m % q, -1, q)
        tt = ((aq - crt_r) % q) * inv % q
        crt_r = crt_r + crt_m * tt
        crt_m *= q
    # crt_r mod P is a valid free s0; find minimal nonneg free by scanning near 0
    s0 = None
    if crt_ok:
        for cand in range(0, 2_000_000):
            ok = True
            for q in ps:
                if any((cand + t) % q == 0 for t in T):
                    ok = False
                    break
            if ok:
                s0 = cand
                break
    # free class mod P: count
    free_modP = 0
    # brute over residues 0..P-1 is too big; instead report density + a witness
    print(f"  plain-admissible witness s0 (s0+T_j != 0 mod q, all q<={Q}): {s0}")
    print(f"  free-residue density over primes<={Q}: prod(1 - k_q/q) = {free_frac:.10f}")
    if not crt_ok:
        print(f"  NOTE: single-hit full cover at some q<= {Q} => NO plain-free residue (not plain-admissible).")

    # ---- beyond Q: for q > span, k_q = n (distinct offsets) ----
    big = [q for q in sieve_upto(Q2) if Q < q]
    if big:
        for q in big:
            assert len(set(t % q for t in T)) == n, (q, len(set(t % q for t in T)))
    print(f"  for q > span={span}: k_q = n = {n} (offsets distinct mod q), K2_q empty (no repeats).")
    print(f"  verified for all primes {Q} < q <= {Q2}.")

    # ---- cover-freedom certificate (single-hit, distinct primes) ----
    # uncovered density using all k_q classes at each prime <= Q :
    uncov = 1.0
    for q in ps:
        uncov *= (1 - kq[q] / q)
    print(f"  [cover-freedom] max single-hit coverage over distinct primes<={Q} leaves")
    print(f"       uncovered density = prod_q (1 - k_q/q) = {uncov:.10f}  (> 0 => no finite covering of Z).")
    return dict(n=n, span=span, m=m, ubad=ubad, kq=kq, k2q=k2q,
                single_full=single_full, double_full=double_full, free_frac=free_frac, s0=s0)

if __name__ == "__main__":
    Q = 97
    # 1) the sharpest U-bad word (sat REPORT, MISSION line 90)
    probe_template("sharp [2,10,2,10,2,4,2,10,2,10,2]",
                   [2,10,2,10,2,4,2,10,2,10,2], Q=Q)
    # 2) the (2,8,2,8,4,6) witness cycle (hpe-rl: Q={3,5}, Gmax>=8, rate 5)
    probe_template("cycle (2,8,2,8,4,6)",
                   [2,8,2,8,4,6], Q=Q)
    # 3) the (2,10,4,10)^j family (hpe-sat cascade counterexample base cycle)
    for j in (1, 2, 3, 5):
        probe_template(f"family (2,10,4,10)^{j}",
                       [2,10,4,10]*j, Q=Q)
    # 4) the cascade counterexample word [2,10,4,10]^j + [2]
    probe_template("cascade [2,10,4,10]^2+[2]",
                   [2,10,4,10,2,10,4,10,2], Q=Q)
