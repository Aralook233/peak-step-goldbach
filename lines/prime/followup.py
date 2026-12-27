# -*- coding: utf-8 -*-
"""hpe-prime follow-up: corrected ternary sign-extraction failure + slope profile."""
import math, time
import numpy as np

def sieve_upto(lim):
    s = np.ones(lim + 1, dtype=bool); s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]

def goldbach_full(N, primes):
    isp = np.zeros(N + 1, dtype=bool)
    isp[primes[primes <= N]] = True
    p = primes[(primes >= 3) & (primes <= N - 3)]
    return p[isp[N - p]]

def main():
    N = 2 ** 20
    primes = sieve_upto(N)
    x = goldbach_full(N, primes).astype(np.int64)
    g = (x[1:] - x[:-1]).astype(np.int64)
    n = len(x)
    dvals = np.diff(g).astype(np.int64)
    A = np.sign(dvals).astype(np.int64)
    D = int(np.abs(dvals).max())
    S = int((A[:-1] * A[1:]).sum())
    ties = int((A == 0).sum())

    # ---- probabilities
    Pup = float((A == 1).sum()) / len(A)
    Pdown = float((A == -1).sum()) / len(A)
    P0 = float((A == 0).sum()) / len(A)
    extrem = int(((A[:-1] * A[1:]) == -1).sum())   # sign changes = turning points
    print(f"n={n}  P(up)={Pup:.4f} P(down)={Pdown:.4f} P(0)={P0:.4f}")
    print(f"P(extremum)= C/(n-3) = {extrem/(n-3):.4f}  (exchangeable = 2/3 = 0.6667)")
    print("E[A_i A_{i+1}] = S/(n-3) = %.4f  (exchangeable = -1/3 = -0.3333)" % (S/(n-3)))

    # ---- corrected ternary sign-extraction failure
    logN = math.log(N)          # numbers s_i ~ N, use log N not log n
    loglogN = math.log(logN)
    # r3(t) ~ S3 * t^2/(2 log^3 t);  d/dt ~ S3 * t (2log t - 3)/log^4 t
    deriv = N * (2 * logN - 3) / (logN ** 4)      # per unit d_i, times S3/2
    sig_typ = 30 * deriv / 2                       # typical |d_i| ~ 30
    sig_max = D * deriv / 2
    err = (N ** 2 / (2 * logN ** 3)) * (loglogN / logN)   # times S3
    print(f"\n=== ternary sign extraction (corrected, log N) ===")
    print(f"log N = {logN:.3f},  derivative of main term ~ {deriv:.1f} (x S3/2)")
    print(f"signal (typ |d_i|~30) ~ {sig_typ:.1f} ; signal (max |d_i|={D}) ~ {sig_max:.1f} (x S3)")
    print(f"Helfgott abs error ~ {err:.1f} (x S3)")
    print(f"error/signal(typ) ~ {err/sig_typ:.0f} ;  error/signal(max) ~ {err/sig_max:.0f}")

    # ---- slope-conditioned-on-value profile (E[A_i | g_i = b] vs b)
    gvals, idx = np.unique(g, return_inverse=True)
    ng = len(gvals)
    T = np.zeros((ng, ng), dtype=np.int64)
    for i in range(len(g) - 1):
        T[idx[i], idx[i + 1]] += 1
    # E[A_i | g_i=b] = (colsum of a<b minus a>b)/colsum  (backward: g_{i-1}->b)
    colsum = T.sum(axis=0).astype(float)
    sg = np.sign(gvals[:, None] - gvals[None, :])  # sg[a,b]=sgn(a-b)=sgn(g_{i-1}-b)
    # for transition a->b, A_i = sgn(b - a) = -sg[a,b]
    weighted = (T.astype(float) * (-sg)).sum(axis=0)  # sum over a of T[a,b]*sgn(b-a)
    Eslope = np.divide(weighted, colsum, out=np.zeros_like(weighted), where=colsum > 0)
    print(f"\n=== E[A_i | g_i=b] profile ===")
    print("max |E[A_i|b]| over b = %.4f,  rms = %.4f" % (np.abs(Eslope).max(), np.sqrt((Eslope**2).mean())))
    # value-dependence: correlation of Eslope with gap value b
    bigb = colsum > 20
    print("corr(E[A_i|b], b) over well-sampled b = %.4f" % np.corrcoef(Eslope[bigb], gvals[bigb])[0, 1])
    # S_Markov = sum_b P(b) E[A_i|b] E[A_{i+1}|b] = -sum_b P(b) E[A_i|b]^2  (palindromy)
    P1n = colsum / colsum.sum()
    Smar = -float((P1n * Eslope ** 2).sum())
    print(f"S (actual) = {S},  S_Markov(order-1 value) = {Smar:.2f},  S_exchangeable = {-((n-3)/3):.2f}")

    print(f"\nties={ties}, D={D}")

if __name__ == '__main__':
    main()
