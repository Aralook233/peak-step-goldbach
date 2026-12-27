"""
(F) xterm x ot — locate the 7.3-sigma bias.
Decompose the drift E_N = S + (n-3)/3 = 4*SDD + X + (n-3)/3 into
the pure-sign piece 4*SDD and the sign*magnitude piece X.

Compute exactly for N = 2^16 .. 2^22:
  n, m, C, S, E_N, D0, W, D, q=2D+1,
  M1 = sum d_p * sgn(d_{p+1})   (magnitude-weighted sign coupling),
  P  = sum d_p * d_{p+1}        (sign-blind pair energy),
  X  = (4/q) M1 - (4/q^2) P,
  SDD = sum D_q(d_i) D_q(d_{i+1}),  D_q(x)=sign(x)/2 - x/q,
  check S == 4*SDD + X exactly.

Then compare with exchangeable-model predictions:
  S_model    = -(n-3-D0)/3            (unweighted sign autocorr -1/3),
  M1_model   = -(1/3)*sum_{non-tie p} |d_p|   (magnitude-weighted -1/3),
  P_model    = -(1/3)*sum_{non-tie p} |d_p||d_{p+1}|.

Which term carries the persistent deviation from -1/3?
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

def stats(N):
    ip = sieve(N)
    s = G_of(N, ip)
    n = len(s)
    g = [s[i+1] - s[i] for i in range(n-1)]
    d = [g[i] - g[i-1] for i in range(1, n-1)]   # d_i, i = 2..n-1, length n-2
    A = [1 if x > 0 else (-1 if x < 0 else 0) for x in d]
    # S = sum_{i=2}^{n-2} A_i A_{i+1}: A has length n-2 (indices 2..n-1),
    # products run over adjacent A entries, count n-3
    S = sum(A[i] * A[i+1] for i in range(len(A) - 1))
    # peaks
    m = 0
    for i in range(1, n-2):
        if g[i] > g[i-1] and g[i+1] < g[i]:
            m += 1
    # turnings C
    C = sum(1 for i in range(len(A)-1) if A[i] * A[i+1] == -1)
    # tie counts
    D0 = sum(1 for i in range(len(A)-1) if A[i] == 0 or A[i+1] == 0)
    # B = A_2 - A_{n-1} -> A[0] - A[-1]
    B = A[0] - A[-1]
    # tie runs over A
    T1 = T0 = 0
    i = 0
    while i < len(A):
        if A[i] == 0:
            j = i
            while j < len(A) and A[j] == 0:
                j += 1
            r = j - i
            if r == 1:
                T1 += 1
            else:
                T0 += 1
            i = j
        else:
            i += 1
    W = 3 - B + 2*T1 + T0
    D = max(abs(x) for x in d)
    q = 2*D + 1
    # M1 = sum_{p=2}^{n-2} d_p * sgn(d_{p+1})
    M1 = 0
    P = 0
    SDD = 0.0
    TV = sum(abs(x) for x in d)
    for p in range(len(d) - 1):
        dp = d[p]; dp1 = d[p+1]
        M1 += dp * (1 if dp1 > 0 else (-1 if dp1 < 0 else 0))
        P += dp * dp1
        Dq = (lambda x: (1/2 if x > 0 else (-1/2 if x < 0 else 0)) - x/q)
        SDD += Dq(dp) * Dq(dp1)
    X = (4.0/q)*M1 - (4.0/(q*q))*P
    fourSDD = 4.0 * SDD
    EN = S + (n-3)/3.0
    # model values
    S_model = -(n-3-D0)/3.0
    # M1_model: sum over non-tie pairs of -(1/3)|d_p|
    M1_model = 0.0
    P_model = 0.0
    sum_non_tie_abs = 0.0
    for p in range(len(d) - 1):
        if A[p] != 0 and A[p+1] != 0:
            M1_model += -(1.0/3) * abs(d[p])
            P_model += -(1.0/3) * abs(d[p]) * abs(d[p+1])
            sum_non_tie_abs += abs(d[p])
    X_model = (4.0/q)*M1_model - (4.0/(q*q))*P_model
    # SDD model under exchangeable sign law (independent signs, fixed |d|)
    SDD_model = 0.0
    for p in range(len(d) - 1):
        ap = A[p]; ap1 = A[p+1]
        if ap == 0 or ap1 == 0:
            SDD_model += 0.0
        else:
            # E[D_q(d_p)D_q(d_{p+1})] with signs independent, E[sign sign'] = -1/3
            sd = -(1.0/3) * (1/2)*(1/2)  # E[sign/2 * sign'/2]
            sdx = 0.0  # E[sign_p/2 * (-d_{p+1}/q)] + E[(-d_p/q) sign_{p+1}/2] -> 0 by E[sign]=0
            dx = (-abs(d[p])/q) * (-abs(d[p+1])/q) * (-1.0/3)  # E[(-d_p/q)(-d_{p+1}/q)] * sign-sign'
            SDD_model += sd + sdx + dx
    fourSDD_model = 4.0 * SDD_model
    return dict(N=N, n=n, m=m, C=C, S=S, EN=EN, D0=D0, W=W, D=D, q=q,
                M1=M1, P=P, X=X, SDD=SDD, fourSDD=fourSDD, TV=TV,
                S_model=S_model, M1_model=M1_model, P_model=P_model,
                X_model=X_model, fourSDD_model=fourSDD_model,
                sum_non_tie_abs=sum_non_tie_abs)

def main():
    print(f"{'N':>9} {'n':>6} {'m/n':>8} {'S/(n-3)':>9} {'E_N/n':>8} "
          f"{'M1/TVnt':>9} {'S/(n-3-D0)':>12} | "
          f"{'4SDD/n':>8} {'X/n':>8} {'4SDD_m/n':>9} {'X_m/n':>8}")
    rows = []
    for k in range(16, 23):
        N = 1 << k
        r = stats(N)
        rows.append(r)
        n = r['n']
        mnn = r['m']/n
        Snorm = r['S']/(n-3)
        ENn = r['EN']/n
        M1norm = r['M1']/r['sum_non_tie_abs'] if r['sum_non_tie_abs'] else 0
        Snorm_nt = r['S']/(n-3-r['D0']) if (n-3-r['D0']) else 0
        print(f"{N:>9} {n:>6} {mnn:>8.5f} {Snorm:>9.5f} {ENn:>8.4f} "
              f"{M1norm:>9.5f} {Snorm_nt:>12.5f} | "
              f"{r['fourSDD']/n:>8.4f} {r['X']/n:>8.4f} "
              f"{r['fourSDD_model']/n:>9.4f} {r['X_model']/n:>8.4f}")
    print()
    print("Exchangeable reference: unweighted sign autocorr = -1/3 = -0.33333")
    print("                      magnitude-weighted M1/TV = -1/3 (if signs exchangeable)")
    print()
    print("Decomposition check (S == 4*SDD + X) and E_N = 4*SDD + X + (n-3)/3:")
    for r in rows:
        n = r['n']
        lhs = r['S']
        rhs = r['fourSDD'] + r['X']
        EN = r['EN']
        EN_rhs = r['fourSDD'] + r['X'] + (n-3)/3.0
        print(f"  N=2^{int(math.log2(r['N']))}: S={lhs:.2f}  4SDD+X={rhs:.2f}  diff={lhs-rhs:.2e} | "
              f"E_N={EN:.4f}  (4SDD+X+(n-3)/3)={EN_rhs:.4f}  diff={EN-EN_rhs:.2e}")
    print()
    # which term carries the persistent deviation
    print("Deviation-from-model per term (Delta = measured - exchangeable model), in units of n:")
    print(f"{'N':>9} {'d4SDD/n':>9} {'dX/n':>9} {'E_N/n':>8} {'sum/n':>9}")
    for r in rows:
        n = r['n']
        d4 = (r['fourSDD'] - r['fourSDD_model'])/n
        dX = (r['X'] - r['X_model'])/n
        ENn = r['EN']/n
        print(f"{r['N']:>9} {d4:>9.4f} {dX:>9.4f} {ENn:>8.4f} {(d4+dX):>9.4f}")

if __name__ == '__main__':
    main()
