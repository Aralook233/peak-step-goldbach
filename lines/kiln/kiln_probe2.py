# -*- coding: utf-8 -*-
"""
kiln_probe2.py — (A) wheel gap distribution (exponential tail?); (B) initial
segment [1,N] of a FIXED wheel vs its full-period null: the truncation content.
"""
import numpy as np


def primes_up_to(x):
    ps = []
    for n in range(2, x + 1):
        if all(n % p for p in ps if p * p <= n):
            ps.append(n)
    return ps


def wheel_residues(primes):
    res = np.array([1], dtype=np.int64)
    P = 1
    for p in primes:
        cand = (res[:, None] + np.arange(p, dtype=np.int64)[None, :] * P).ravel()
        res = cand[cand % p != 0]
        P *= p
    return np.sort(res), P


def sign_autocorr_from_gaps(gaps, cyclic=False):
    gaps = np.asarray(gaps, dtype=np.int64)
    if cyclic:
        d = gaps - np.roll(gaps, 1)
    else:
        d = gaps[1:] - gaps[:-1]
    A = np.sign(d).astype(np.int64)
    if cyclic:
        return int(np.sum(A * np.roll(A, -1))), len(A), int(np.sum(A == 0))
    return int(np.sum(A[:-1] * A[1:])), len(A), int(np.sum(A == 0))


if __name__ == "__main__":
    ps19 = primes_up_to(19)
    res, P = wheel_residues(ps19)
    phi = len(res)
    gaps = np.empty(phi, dtype=np.int64)
    gaps[:-1] = np.diff(res)
    gaps[-1] = res[0] + P - res[-1]
    mean_gap = P / phi
    print(f"wheel x=19: P={P}, phi={phi}, mean gap={mean_gap:.3f} "
          f"(= P/phi = e^gamma log P * {mean_gap/(np.euler_gamma*np.log(P)):.3f})")

    # (A) normalized gap histogram vs Exp(1)
    norm = gaps / mean_gap
    edges = np.linspace(0, 5, 26)
    hist, _ = np.histogram(norm, bins=edges, density=True)
    print("\n(A) normalized-gap histogram vs Exp(1) (density, cumulative tail):")
    cum = 0.0
    for i in range(10):
        lo, hi = edges[i], edges[i + 1]
        cum += hist[i] * (hi - lo)
        expc = np.exp(-lo) - np.exp(-hi)
        print(f"  [{lo:4.1f},{hi:4.1f}): obs={hist[i]:.4f}  exp={expc:.4f}  "
              f"tail(obs)={1-cum+hist[i]*(hi-lo):.4f} vs exp e^-lo={np.exp(-lo):.4f}")

    # (B) initial segment S/n vs cut N, for this fixed wheel
    print("\n(B) initial-segment [1,N] sign autocorr S/n (non-cyclic) vs full period:")
    Sfull, _, _ = sign_autocorr_from_gaps(gaps, cyclic=True)
    print(f"  FULL PERIOD (cyclic): S/phi = {Sfull/phi:+.6f}   (null is -1/3)")
    for N in [10_000, 50_000, 100_000, 200_000, 500_000, 1_000_000]:
        if N > P:
            break
        idx = np.searchsorted(res, N, side='right')
        seg = res[:idx]                     # survivors in [1, N]
        g = np.diff(seg)                    # non-cyclic gaps
        if len(g) < 3:
            continue
        S, ng, ties = sign_autocorr_from_gaps(g, cyclic=False)
        print(f"  N={N:>9}: n={idx:>6}  S/n={S/ng:+.6f}  ties={ties}  "
              f"dev from -1/3: {S/ng+1/3:+.6f}")
