# -*- coding: utf-8 -*-
"""hpe-prime: anchor reproduction + prime-side exploration at 2^20.

Reproduces the desk anchor (FINAL_STATUS / positive REPORT) and then measures
the objects needed for the per-N prime-theorem reductions:
  (a) gap empirical law + order-1 Markov transition matrix -> S_Markov vs S
  (b) #ties (consecutive 3-APs) vs total #3-APs in G(N) (reflected 3-APs)
  (c) the 3-AP midpoint profile A(b) and its sign/slope autocorrelation
  (d) ternary-Goldbach sign-extraction failure (normalized r_3 excess)
"""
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

def gap_stats(g):
    n = len(g) + 1
    A = np.zeros(len(g) - 1, dtype=np.int64)
    for i in range(1, len(g)):
        d = g[i] - g[i - 1]
        A[i - 1] = 1 if d > 0 else (-1 if d < 0 else 0)
    m = 0; mv = 0
    for i in range(len(A) - 1):
        if A[i] == 1 and A[i + 1] == -1: m += 1
        if A[i] == -1 and A[i + 1] == 1: mv += 1
    C = m + mv
    B = A[0] - A[-1]
    D0 = 0; T1 = 0; T0 = 0
    for i in range(len(A) - 1):
        a, b = A[i], A[i + 1]
        if a == 0 or b == 0: D0 += 1
        if (a == 1 and b == 0) or (a == 0 and b == -1): T1 += 1
        if a == 0 and b == 0: T0 += 1
    S = int((A[:-1] * A[1:]).sum())
    ties = int((A == 0).sum())
    W = 3 - B + 2 * T1 + T0
    return dict(n=n, m=m, mv=mv, C=C, B=B, D0=D0, T1=T1, T0=T0, S=S,
                ties=ties, W=W, A=A)

def main():
    N = 2 ** 20
    t0 = time.time()
    primes = sieve_upto(N)
    x = goldbach_full(N, primes).astype(np.int64)
    g = (x[1:] - x[:-1]).astype(np.int64)
    st = gap_stats(g)
    n, m, C, S, W, ties = st['n'], st['m'], st['C'], st['S'], st['W'], st['ties']
    A = st['A']
    dvals = np.diff(g).astype(np.int64)  # d_i = g_i - g_{i-1}, i=2..n-1 (len n-2)
    D = int(np.abs(dvals).max())
    q = 2 * D + 1
    EN = S + (n - 3) / 3
    print("=== ANCHOR (2^20) ===")
    print(f"n={n} m={m} m/n={m/n:.4f} C={C} C/n={C/n:.4f} S={S} S/n={S/n:.4f}")
    print(f"B={st['B']} D0={st['D0']} T1={st['T1']} T0={st['T0']} W={W} ties={ties}")
    print(f"D={D} q={q} E_N={EN} E_N/n={EN/n:.5f}")
    print(f"U-wall: S>= -3n/5-W = {-3*n/5 - W:.2f} ; L-wall S<= n/5-W = {n/5 - W:.2f}")
    print(f"trivial E_N >= -2(n-3)/3 = {-2*(n-3)/3:.2f}")

    # ---------------------------------------------------------------- (a) Markov
    # order-1 transition matrix of gap VALUES
    print("\n=== (a) gap Markov: S from order-1 transition vs actual S ===")
    gvals, idx = np.unique(g, return_inverse=True)
    ng = len(gvals)
    # transition counts T[a,b] = #(i: g_i = a, g_{i+1} = b)
    T = np.zeros((ng, ng), dtype=np.int64)
    for i in range(len(g) - 1):
        T[idx[i], idx[i + 1]] += 1
    # empirical pair law
    P1 = T.sum(axis=1).astype(float)  # row marginal ~ counts of g_i
    # S_Markov = sum over triples (a,b,c) sgn(b-a)sgn(c-b) P(a,b)P(b,c)/P(b)
    # using count form: sum_{a,b,c} sgn(b-a)sgn(c-b) * T[a,b]*T[b,c]/(sum_b T[a,b]) approx
    # exact: E[sgn(b-a)sgn(c-b)] = sum_{a,b,c} sgn(b-a)sgn(c-b) * P(a,b)*P(b,c)/P(b)
    sg = np.zeros((ng, ng), dtype=np.float64)
    for a in range(ng):
        for b in range(ng):
            sg[a, b] = np.sign(gvals[b] - gvals[a])  # sgn(g_{i+1} - g_i)
    # probability of transition a->b
    rowsum = T.sum(axis=1, keepdims=True).astype(float)
    P = T / np.where(rowsum == 0, 1, rowsum)
    P1n = T.sum(axis=1).astype(float) / T.sum()
    # S_Markov = sum_{a,b,c} sg[a,b]*sg[b,c] * P1n[a]*P[a,b]*P[b,c]
    # = sum_b P1n[b] * (sum_a sg[a,b] P[a,b] P1n[a]/P1n[b]) * (sum_c sg[b,c] P[b,c])
    Smar = 0.0
    for b in range(ng):
        # left = E[sgn(b - g_{i-1}) | g_i = b]
        numer = sum(P1n[a] * P[a, b] * sg[a, b] for a in range(ng))
        denom = sum(P1n[a] * P[a, b] for a in range(ng))
        left = numer / denom if denom > 0 else 0.0
        right = sum(P[b, c] * sg[b, c] for c in range(ng))
        Smar += denom * left * right
    print(f"distinct gaps = {ng},  S actual = {S},  S_Markov(order-1) = {Smar:.3f}")
    print(f"S_Markov/n = {Smar/n:.4f}  (S/n = {S/n:.4f})")

    # ---------------------------------------------------------------- (b) 3-APs
    print("\n=== (b) ties vs total 3-APs in G(N) ===")
    # total 3-APs: for each midpoint b in G, count a in G, a<b with 2b-a in G
    Gset = set(int(v) for v in x)
    Glist = [int(v) for v in x]
    # use binary search via sorted list and set membership
    three_ap = 0
    # faster: for each pair (a,c) with a+c even, midpoint in G
    # use convolution-free direct: for each b in G, count a in G, a<b, (2b-a) in G
    for b in Glist:
        for a in Glist:
            if a >= b:
                break
            c = 2 * b - a
            if c in Gset and c != b:
                three_ap += 1
    print(f"total 3-APs in G(N) = {three_ap},  ties(consecutive) = {ties}")
    print(f"ratio 3AP/n = {three_ap/n:.4f}, ties/n = {ties/n:.4f}")

    # ---------------------------------------------------------------- (c) profile
    print("\n=== (c) 3-AP midpoint profile A(b) ===")
    # A(b) = #{a in G, a<b : 2b-a in G}
    bmap = {}
    for b in Glist:
        cnt = 0
        for a in Glist:
            if a >= b:
                break
            if (2 * b - a) in Gset:
                cnt += 1
        bmap[b] = cnt
    Aprof = np.array([bmap[b] for b in Glist], dtype=np.int64)
    # slope sign B_i = sign(A(s_{i+1}) - A(s_{i-1}))
    Bslope = np.zeros(len(Glist) - 2, dtype=np.int64)
    for i in range(1, len(Glist) - 1):
        Bslope[i - 1] = 1 if Aprof[i + 1] > Aprof[i - 1] else (-1 if Aprof[i + 1] < Aprof[i - 1] else 0)
    # sign autocorrelation of the profile slope (compare to S which uses A_i)
    # A_i = sign(d_i) has length n-2 (indices 2..n-1 -> positions 0..n-3 in dvals)
    # Bslope has length n-2 too (positions i=1..n-2 -> 0..n-3)
    Sprof = int((Bslope[:-1] * Bslope[1:]).sum())
    print(f"A(b) mean = {Aprof.mean():.3f}, max = {Aprof.max()}")
    print(f"S (gap curvature) = {S},  S_profile (3AP slope autocorr) = {Sprof}")
    print(f"S_profile/n = {Sprof/n:.4f} vs S/n = {S/n:.4f}")
    # correlation between A_i and Bslope_i
    corr = float(np.corrcoef(A, Bslope)[0, 1])
    print(f"corr(sign d_i, slope-sign of A(b)) = {corr:.4f}")

    # ---------------------------------------------------------------- (d) ternary
    print("\n=== (d) ternary-Goldbach sign extraction (quantified failure) ===")
    # d_i = m_i - s_i with m_i = s_{i-1}+s_{i+1}-s_i (odd).  r_3 increasing => sign(m_i-s_i)=sign d_i.
    # We show Helfgott's error >> the signal |d_i| * d/dn(main term).
    # main term r3(n) ~ S3(n) n^2/(2 log^3 n); derivative wrt n ~ S3 * n / log^3 n (roughly)
    # signal for sign detection ~ |d_i| * S3 * n / log^3 n ; error ~ S3 * n^2/log^3 n * loglogn/logn
    logn = math.log(n)
    signal = D * (N / logn ** 3)   # scale (times S3, cancelled)
    error = (n ** 2 / logn ** 3) * (math.log(logn) / logn)
    print(f"D={D}, signal ~ |d_i|*n/log^3n ~ {signal:.2e}")
    print(f"Helfgott error ~ n^2/log^3n * loglogn/logn ~ {error:.2e}")
    print(f"error/signal ratio ~ {error/signal:.2e}  (>>1 => sign unrecoverable)")

    print(f"\n[total {time.time()-t0:.1f}s]")

if __name__ == '__main__':
    main()
