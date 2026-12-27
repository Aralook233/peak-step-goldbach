#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Numerical verification of the uniform-h second moment of the binary Goldbach
representation function:

    sum_{n<=X} r(n) r(n+h)  =  S(h) * X^3 / log^4 X * (1 + O_A(log^{-A} X)),
    uniformly in even 2 <= h <= X^{1-eps},

with
    S(h) = (1/3) * 2 * prod_{p>2, p !| h} (1 - 1/(p-1)^4)
                       * prod_{p>2, p |  h} (1 + 1/(p-1)^3)
and (equivalently)
    S(h) = (1/3) * sum_{q>=1} (mu(q)/phi(q))^4 c_q(h),
where c_q(h) = sum_{(a,q)=1} e(ah/q) is the Ramanujan sum.

The script performs three independent checks:
  (1) Euler product  ==  Ramanujan-sum series   (closed-form equality);
  (2) a table of S(h) exhibiting S(2)=S(4)=S(8)=... and S(h) ~ 1;
  (3) direct summation of r(n)r(n+h) versus S(h) X^3 / log^4 X.

Plain Python (stdlib only); no sympy/mpmath required.
"""

import math
import time

# ----------------------------------------------------------------------------
#  Number-theoretic primitives
# ----------------------------------------------------------------------------

def linear_sieve(n):
    """Return (mu, phi, primes) for 1..n via a linear sieve."""
    mu   = [0] * (n + 1)
    phi  = [0] * (n + 1)
    is_comp = [False] * (n + 1)
    primes = []
    mu[1] = 1
    phi[1] = 1
    for i in range(2, n + 1):
        if not is_comp[i]:
            primes.append(i)
            mu[i] = -1
            phi[i] = i - 1
        for p in primes:
            ip = i * p
            if ip > n:
                break
            is_comp[ip] = True
            if i % p == 0:
                mu[ip] = 0
                phi[ip] = phi[i] * p
                break
            else:
                mu[ip] = -mu[i]
                phi[ip] = phi[i] * (p - 1)
    return mu, phi, primes


def primes_up_to(n):
    _, _, pr = linear_sieve(n)
    return pr


def ramanujan_sum(q, h, mu, phi):
    """c_q(h) = mu(q/g) * phi(q) / phi(q/g),  g = gcd(q,h).  Exact (int)."""
    g = math.gcd(q, h)
    qg = q // g
    return mu[qg] * (phi[q] // phi[qg])


# ----------------------------------------------------------------------------
#  Singular series, two independent formulas
# ----------------------------------------------------------------------------

def singular_series_product(h, primes):
    """S(h) via the Euler product (Proposition 5.1)."""
    s = 2.0 / 3.0          # (1/3) * 2 : the archimedean 1/3 and the p=2 factor
    for p in primes:
        if p == 2:
            continue
        pm1 = p - 1
        if h % p == 0:
            s *= 1.0 + 1.0 / (pm1 ** 3)
        else:
            s *= 1.0 - 1.0 / (pm1 ** 4)
    return s


def singular_series_ramanujan(h, Q, mu, phi):
    """S(h) = (1/3) sum_{q<=Q} (mu(q)/phi(q))^4 c_q(h)."""
    s = 0.0
    for q in range(1, Q + 1):
        if mu[q] == 0:            # non-squarefree q have mu(q)=0 -> weight 0
            continue
        c = ramanujan_sum(q, h, mu, phi)
        s += c / float(phi[q] ** 4)   # (mu(q)/phi(q))^4 = 1/phi(q)^4 for squarefree q
    return s / 3.0


# ----------------------------------------------------------------------------
#  Direct summation of r(n) r(n+h)
# ----------------------------------------------------------------------------

def representation_counts(N, primes):
    """r[n] = # ordered prime pairs (p1,p2) with p1+p2 = n, for 0<=n<=N."""
    r = [0] * (N + 1)
    plist = primes
    npr = len(plist)
    for i in range(npr):
        p = plist[i]
        # ordered pairs: inner loop over all primes q with p+q <= N
        for j in range(npr):
            s = p + plist[j]
            if s > N:
                break
            r[s] += 1
    return r


def second_moment(X, h, r):
    """sum_{n<=X} r(n) r(n+h) using the precomputed r[] table."""
    return sum(r[n] * r[n + h] for n in range(1, X + 1))


# ----------------------------------------------------------------------------
#  Main
# ----------------------------------------------------------------------------

def main():
    t0 = time.time()

    P_MAX = 1000000          # primes for the Euler product (tail ~ O(P^{-3}))
    Q_SERIES = 100000        # truncation for the Ramanujan series
    _, _, primes_prod = linear_sieve(P_MAX)

    print("=" * 84)
    print("CHECK 1: Euler product  ==  Ramanujan-sum series   (S(h), h even <= 200)")
    print("=" * 84)
    muQ, phiQ, _ = linear_sieve(Q_SERIES)
    max_abs_diff = 0.0
    for h in range(2, 201, 2):
        sp = singular_series_product(h, primes_prod)
        sr = singular_series_ramanujan(h, Q_SERIES, muQ, phiQ)
        d = abs(sp - sr)
        max_abs_diff = max(max_abs_diff, d)
        if h <= 20 or h in (30, 60, 210):
            print(f"  h={h:3d}  product={sp:.12f}  series={sr:.12f}  |diff|={d:.2e}")
    print(f"  ... max |product - series| over even h<=200 = {max_abs_diff:.3e}")
    print()

    print("=" * 84)
    print("CHECK 2: S(h) table  -- dependence on odd part only, S(h) ~ 1")
    print("=" * 84)
    for h in [2, 4, 8, 16, 6, 12, 10, 30, 210, 2*3*5*7*11]:
        sp = singular_series_product(h, primes_prod)
        oddpart = h
        while oddpart % 2 == 0:
            oddpart //= 2
        print(f"  h={h:4d}  (odd part {oddpart:3d})  S(h)={sp:.12f}")
    print()

    print("=" * 84)
    print("CHECK 3: direct summation  vs  S(h) X^3 / log^4 X")
    print("=" * 84)
    print("  (error is 1 + O(log^{-A}X): convergence is slow, order 1/log X)")
    print()
    Hs = [2, 6, 30, 210]
    for X in [10**3, 10**4, 10**5]:
        N = X + max(Hs)          # need r[n+h] up to X+h
        pr = primes_up_to(N)
        t1 = time.time()
        r = representation_counts(N, pr)
        t2 = time.time()
        logX = math.log(X)
        for h in Hs:
            sp = singular_series_product(h, primes_prod)
            sigma = second_moment(X, h, r)
            pred = sp * X**3 / (logX ** 4)
            ratio = sigma / pred
            print(f"  X={X:7d}  h={h:4d}  sum={sigma:>15d}  "
                  f"S(h)X^3/log^4X={pred:.6e}  ratio={ratio:.5f}")
        print(f"      [r[] convolution for X={X}: {t2-t1:.2f}s]")
        print()

    print(f"total wall time: {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
