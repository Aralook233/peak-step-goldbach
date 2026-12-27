# -*- coding: utf-8 -*-
"""
hpe-m1 — direct attack on the magnitude-weighted wall M1 (L-goldbach-hpe18v-peaks).

M1 = sum_{p=2}^{n-2} d_p * sgn(d_{p+1}) = sum_p |d_p| * A_p A_{p+1}
X  = (4/q) M1 - (4/q^2) P ,  P = sum_p d_p d_{p+1},  q = 2D+1, D = max|d_i|.
S  = 4*SDD + X  (exact),  E_N = S + (n-3)/3 = 4*SDD + X + (n-3)/3.
I5: M1 = TV - |d_2| - 2*sum_turn |d_p| - sum_tie |d_p|,  TV = sum_i |d_i|.

Deliverables:
  (1) exact E_N decomposition in terms of M1, tie terms, P;
      wall threshold  E_N >= -4n/15  <=>  M1 >= -q(3n-5)/20 - q*SDD + P/q.
  (2) split M1 = M1_small(|d_p|<=T) + M1_large(|d_p|>T) for T = mu,2mu,4mu,8mu.
  (3) M1/TV and per-layer deviation from the exchangeable -1/3.
  (4) bethe finite-alphabet reference m(mmax) = -1/3 + 1/(3 mmax^2), mmax = T/2.
"""
import math, sys
sys.setrecursionlimit(100000)

def sieve(n):
    b = bytearray(b'\x01') * (n + 1)
    b[0] = b[1] = 0
    i = 2
    while i * i <= n:
        if b[i]:
            b[i*i::i] = b'\x00' * (((n - i*i)//i) + 1)
        i += 1
    return b

def G_of(N, ip):
    half = N // 2
    small = [p for p in range(3, half, 2) if ip[p] and ip[N - p]]
    mid = [half] if (half & 1) and half >= 3 and ip[half] else []
    return small + mid + [N - p for p in reversed(small)]

def sgn(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)

def stats(N):
    ip = sieve(N)
    s = G_of(N, ip)
    n = len(s)
    g = [s[i+1] - s[i] for i in range(n-1)]
    d = [g[i] - g[i-1] for i in range(1, n-1)]   # d_i, i=2..n-1, length n-2
    A = [sgn(x) for x in d]
    TV = sum(abs(x) for x in d)
    D = max(abs(x) for x in d)
    q = 2*D + 1
    span = sum(g)
    mu = span / (n - 1)   # mean gap = (N-6)/(n-1)
    # M1, P, SDD over source pairs p = 0..len(d)-2  (= d_2 .. d_{n-2})
    M1 = 0
    P = 0
    SDD = 0.0
    sum_turn = 0
    sum_tie = 0
    for p in range(len(d) - 1):
        dp = d[p]; dp1 = d[p+1]
        M1 += dp * sgn(dp1)
        P += dp * dp1
        Dq = (lambda x: (0.5 if x > 0 else (-0.5 if x < 0 else 0.0)) - x/q)
        SDD += Dq(dp) * Dq(dp1)
        if A[p] * A[p+1] == -1:
            sum_turn += abs(dp)
        if dp != 0 and dp1 == 0:
            sum_tie += abs(dp)
    X = (4.0/q)*M1 - (4.0/(q*q))*P
    fourSDD = 4.0 * SDD
    S = sum(A[i]*A[i+1] for i in range(len(A)-1))
    EN = S + (n-3)/3.0
    # I5 check
    lhs = M1
    rhs = TV - abs(d[0]) - 2*sum_turn - sum_tie
    # d_2 = d[0], d_{n-1} = d[-1] = -d[0]
    assert abs(d[-1]) == abs(d[0]), (N, abs(d[-1]), abs(d[0]))
    # S == 4 SDD + X check (float)
    # exact integer identity checks
    return dict(N=N, n=n, d=d, A=A, TV=TV, D=D, q=q, span=span, mu=mu,
                M1=M1, P=P, SDD=SDD, fourSDD=fourSDD, X=X, S=S, EN=EN,
                sum_turn=sum_turn, sum_tie=sum_tie, d2=abs(d[0]), I5_ok=(lhs == rhs))

def bethe_m(mmax):
    """Exact E[sgn(b-a)sgn(c-b)] over a,b,c uniform in 1..mmax."""
    tot = 0
    for a in range(1, mmax+1):
        for b in range(1, mmax+1):
            for c in range(1, mmax+1):
                tot += sgn(b-a)*sgn(c-b)
    return tot / (mmax**3)

def main():
    Ns = [1 << k for k in range(16, 23)]
    Ts_scale = [1, 2, 4, 8]
    print("=" * 100)
    print("M1 direct attack — exact identities + wall threshold")
    print("=" * 100)
    print(f"{'N':>8} {'n':>6} {'TV':>9} {'D':>5} {'q':>6} {'mu':>8} "
          f"{'M1':>11} {'M1/TV':>8} {'S':>7} {'E_N/n':>8} {'I5':>4}")
    rows = []
    for N in Ns:
        r = stats(N)
        rows.append(r)
        print(f"{N:>8} {r['n']:>6} {r['TV']:>9} {r['D']:>5} {r['q']:>6} "
              f"{r['mu']:>8.2f} {r['M1']:>11} {r['M1']/r['TV']:>8.4f} "
              f"{r['S']:>7} {r['EN']/r['n']:>8.4f} {str(r['I5_ok']):>4}")

    print()
    print("=" * 100)
    print("(1) EXACT RELATION — E_N = 4*SDD + (4/q)M1 - (4/q^2)P + (n-3)/3")
    print("    with M1 = TV - |d_2| - 2*sum_turn|d_p| - sum_tie|d_p|  (I5)")
    print("=" * 100)
    print("Wall: m <= 2n/5  <=>  E_N >= -(4n/15 + 1 + W).  Solve for M1:")
    print("    E_N >= -4n/15  <=>  M1 >= -q(3n-5)/20 - q*SDD + P/q")
    print("    E_N >= -(4n/15+1+W)  <=>  M1 >= -q(3n/5+W)/4 - q*SDD + P/q")
    print()
    print(f"{'N':>8} {'n':>6} {'M1* (E=-4n/15)':>16} {'M1* / TV':>10} "
          f"{'actual M1/TV':>13} {'M1* / (M1)':>12} {'E_N/n':>8} {'wall -4/15':>11}")
    for r in rows:
        n, q, SDD, P = r['n'], r['q'], r['SDD'], r['P']
        M1star = -q*(3*n - 5)/20.0 - q*SDD + P/q
        print(f"{r['N']:>8} {n:>6} {M1star:>16.1f} {M1star/r['TV']:>10.3f} "
              f"{r['M1']/r['TV']:>13.4f} {M1star/r['M1'] if r['M1'] else 0:>12.3f} "
              f"{r['EN']/n:>8.4f} {-4/15:>11.4f}")

    print()
    print("=" * 100)
    print("(3) SPLIT — M1 = M1_small(|d_p|<=T) + M1_large(|d_p|>T), T = mu,2mu,4mu,8mu")
    print("     exchangeable reference: small layer ~ -(1/3)*TV_small/TV")
    print("=" * 100)
    for r in rows:
        n, d, A, TV, mu = r['n'], r['d'], r['A'], r['TV'], r['mu']
        print(f"\nN=2^{int(math.log2(r['N']))}  n={n}  mu={mu:.2f}  TV={TV}  "
              f"D={r['D']}  M1/TV={r['M1']/TV:.4f}")
        hdr = f"  {'T':>8} {'#large':>7} {'TV_sm/TV':>9} {'TV_lg/TV':>9} "
        hdr += f"{'M1_sm/TV':>9} {'M1_lg/TV':>9} {'M1_sm/TV_sm':>12} {'M1_lg/TV_lg':>12} "
        hdr += f"{'bethe(T/2)':>11}"
        print(hdr)
        for sc in Ts_scale:
            T = sc * mu
            M1_sm = 0; M1_lg = 0; TV_sm = 0; TV_lg = 0; n_lg = 0
            # also count non-tie source magnitudes for the per-layer sign average
            for p in range(len(d) - 1):
                dp = d[p]
                term = dp * sgn(d[p+1])
                if abs(dp) <= T:
                    M1_sm += term; TV_sm += abs(dp)
                else:
                    M1_lg += term; TV_lg += abs(dp); n_lg += 1
            mmax = max(1, int(T/2))
            bm = bethe_m(mmax) if mmax <= 14 else (-1/3 + 1/(3*mmax*mmax))
            sm_avg = M1_sm/TV_sm if TV_sm else float('nan')
            lg_avg = M1_lg/TV_lg if TV_lg else float('nan')
            print(f"  {T:>8.1f} {n_lg:>7} {TV_sm/TV:>9.4f} {TV_lg/TV:>9.4f} "
                  f"{M1_sm/TV:>9.4f} {M1_lg/TV:>9.4f} {sm_avg:>12.4f} {lg_avg:>12.4f} "
                  f"{bm:>11.4f}")

    print()
    print("=" * 100)
    print("Where does the -0.51 come from?  per-layer deviation from exchangeable -1/3:")
    print("  dev_sm = M1_sm/TV - (-1/3 * TV_sm/TV) ; dev_lg = M1_lg/TV - (-1/3 * TV_lg/TV)")
    print("=" * 100)
    for r in rows:
        d, A, TV, mu = r['d'], r['A'], r['TV'], r['mu']
        print(f"N=2^{int(math.log2(r['N']))} (n={r['n']}):  total dev from -1/3 = "
              f"{r['M1']/TV + 1/3:+.4f}")
        for sc in Ts_scale:
            T = sc * mu
            M1_sm = 0; M1_lg = 0; TV_sm = 0; TV_lg = 0
            for p in range(len(d) - 1):
                dp = d[p]; term = dp * sgn(d[p+1])
                if abs(dp) <= T:
                    M1_sm += term; TV_sm += abs(dp)
                else:
                    M1_lg += term; TV_lg += abs(dp)
            dev_sm = M1_sm/TV - (-1/3 * TV_sm/TV)
            dev_lg = M1_lg/TV - (-1/3 * TV_lg/TV)
            print(f"    T={sc}mu: dev_sm={dev_sm:+.4f}  dev_lg={dev_lg:+.4f}  "
                  f"sum={dev_sm+dev_lg:+.4f}")

if __name__ == '__main__':
    main()
