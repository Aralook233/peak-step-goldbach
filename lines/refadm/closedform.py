#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify closed forms vs brute force; compute rho_p and admissible density sigma_k."""
from itertools import product
from math import comb

def primes_upto(n):
    ps = []
    for x in range(2, n+1):
        if all(x % q for q in ps if q*q <= x):
            ps.append(x)
    return ps

def rho_brute(p, N, k):
    cnt = 0
    for off in product(range(p), repeat=k-1):
        ds = [0] + list(off)
        S = {d % p for d in ds} | {(N-d) % p for d in ds}
        if len(S) == p:
            cnt += 1
    return cnt

def rho_closed(p, N, k):
    """Closed form. p odd: N=0 -> surjection onto (p-1)/2 pairs; N!=0 -> c=N/2 fixed + (p-3)/2 pairs."""
    if p == 2:
        return (2**(k-1) - 1) if N % 2 == 0 else (2**(k-1))
    if N % p == 0:
        q = (p-1)//2
        return sum((-1)**t * comb(q, t) * (p - 2*t)**(k-1) for t in range(q+1))
    else:
        m = (p-3)//2
        return sum((-1)**t * comb(m, t) * ((p-2*t)**(k-1) - (p-1-2*t)**(k-1)) for t in range(m+1))

print("=== VERIFY closed form vs brute force (obstructing primes p<=2k) ===")
ok = True
for k in (2, 3, 4):
    for p in primes_upto(2*k):
        for N in range(p):
            b = rho_brute(p, N, k)
            c = rho_closed(p, N, k)
            if b != c:
                ok = False
                print(f"MISMATCH k={k} p={p} N={N}: brute={b} closed={c}")
# spot check p>2k gives 0 in closed form (a few primes)
for k in (2, 3, 4):
    for p in (11, 13, 17, 29, 61, 97):
        for N in range(p):
            if rho_closed(p, N, k) != 0:
                ok = False
                print(f"NONZERO for p>2k: k={k} p={p} N={N} rho={rho_closed(p,N,k)}")
print("ALL MATCH" if ok else "FAILED")

print()
print("=== rho_p table (closed form) for obstructing primes p<=2k ===")
for k in (2, 3, 4):
    print(f"-- k={k} --")
    for p in primes_upto(2*k):
        r0 = rho_closed(p, 0, k)
        rne = rho_closed(p, 1, k)  # N!=0 representative
        avg = (r0 + (p-1)*rne) / p
        print(f"  p={p}: rho(N=0)={r0}, rho(N!=0)={rne}, average rho_bar={avg} = {avg:.6f}, "
              f"total classes p^(k-1)={p**(k-1)}, density(N=0)={r0/p**(k-1):.6f}, density(N!=0)={rne/p**(k-1):.6f}")

print()
print("=== sigma_k numerics ===")
from fractions import Fraction
for k in (2, 3, 4):
    ps = primes_upto(2*k)
    sig0 = Fraction(1)      # N == 0 mod every obstructing prime (N=0 mod 210 for k=4)
    sigeven_free = Fraction(1)  # N even, N != 0 mod every odd obstructing prime (max admissible)
    sigavg = Fraction(1)    # average over N mod p independently (typical)
    sigodd0 = Fraction(1)   # N odd, N==0 mod odd primes
    for p in ps:
        r0 = rho_closed(p, 0, k)
        rne = rho_closed(p, 1, k)
        denom = p**(k-1)
        # N == 0 mod p
        sig0 *= Fraction(denom - r0, denom)
        # N even and !=0 mod odd p : p=2 -> N=0; odd p -> N!=0
        rb_even_free = r0 if p == 2 else rne
        sigeven_free *= Fraction(denom - rb_even_free, denom)
        # average rho over N mod p
        rho_bar = Fraction(r0 + (p-1)*rne, p)
        sigavg *= Fraction(denom, denom) - Fraction(rho_bar, denom)
        # N odd (p=2 -> N=1), odd p -> N=0
        rb_odd0 = rne if p == 2 else r0
        sigodd0 *= Fraction(denom - rb_odd0, denom)
    print(f"k={k}: obstructing primes={ps}")
    print(f"   sigma_k(N=0 mod 2*3*5*7)  = {sig0} = {float(sig0):.10f}")
    print(f"   sigma_k(N even, p!|N odd) = {sigeven_free} = {float(sigeven_free):.10f}")
    print(f"   sigma_k(avg over N)       = {sigavg} = {float(sigavg):.10f}")
    print(f"   sigma_k(N odd, p|N odd)   = {sigodd0} = {float(sigodd0):.10f}")
    print()

# Also: the asymptotic "admissible density" sigma_k *should* also include the local factor
# structure; report 1 - sigma for each as "total obstructed density".
for k in (2, 3, 4):
    ps = primes_upto(2*k)
    sigavg = Fraction(1)
    for p in ps:
        r0 = rho_closed(p, 0, k); rne = rho_closed(p, 1, k); denom = p**(k-1)
        rho_bar = Fraction(r0 + (p-1)*rne, p)
        sigavg *= Fraction(denom, denom) - Fraction(rho_bar, denom)
    print(f"k={k}: sigma_k(avg) = {float(sigavg):.10f}  ->  average obstructed density = {1-float(sigavg):.10f}")

