"""Independent re-derivation of the L-goldbach-hpe18v-peaks quantities.
Written from scratch by hpe-waiter; does not reuse hpe_work scripts.

Core object: for even N, G(N) = sorted odd primes p < N/2 with (N-p) prime.
Then gaps g_i = s_{i+1}-s_i, d_i = g_i - g_{i-1}, A_i = sgn(d_i),
peaks = {s_i : d_i>0>d_{i+1}} (left endpoints of strict local maxima).
"""
import sys

def sieve(n):
    """Return bytearray is_prime[0..n] (1 if prime)."""
    b = bytearray([1]) * (n + 1)
    if n >= 0:
        b[0] = 0
    if n >= 1:
        b[1] = 0
    i = 2
    while i * i <= n:
        if b[i]:
            b[i*i::i] = bytearray(len(range(i*i, n+1, i)))
        i += 1
    return b

def goldbach_set(N, isprime=None):
    """Return sorted list s of odd primes p < N/2 with N-p prime."""
    half = N // 2
    if isprime is None:
        isprime = sieve(N)
    s = []
    # odd primes p, p < N/2
    for p in range(3, half, 2):
        if isprime[p] and isprime[N - p]:
            s.append(p)
    return s

def analyze_sorted(s):
    """Given sorted list s (length n), compute all derived quantities.

    Returns dict with: n, gaps g (len n-1), d (len n-2, indexed 2..n-1),
    A (sgn of d, indexed 2..n-1), m (#peaks), q (#valleys), D=m-q,
    S = sum_{i=2}^{n-2} A_i A_{i+1}, E_N = S + (n-3)/3.
    """
    n = len(s)
    g = [s[i+1] - s[i] for i in range(n-1)]       # g[0..n-2]  = g_1..g_{n-1}
    # d_i = g_i - g_{i-1} for i = 2..n-1  -> d[j] with j = i-2 in 0..n-3
    d = [g[i] - g[i-1] for i in range(1, n-1)]    # index i-1 in range 1..n-2 -> d list len n-2
    # A_i for i=2..n-1 -> A[k], k = i-2 in 0..n-3
    A = []
    for x in d:
        if x > 0:
            A.append(1)
        elif x < 0:
            A.append(-1)
        else:
            A.append(0)
    # peaks: s_i where d_i>0>d_{i+1}; d index i-2 and i-1 both in range
    m = 0
    q = 0
    # A has indices 0..n-3 corresponding to i=2..n-1
    # peak: A_i=+1 and A_{i+1}=-1 for i=2..n-2 -> A[k]=+1,A[k+1]=-1, k=0..n-4
    for k in range(len(A) - 1):
        if A[k] == 1 and A[k+1] == -1:
            m += 1
        elif A[k] == -1 and A[k+1] == 1:
            q += 1
    S = 0
    for k in range(len(A) - 1):
        S += A[k] * A[k+1]
    E = S + (n - 3) / 3.0
    D = m - q
    return dict(n=n, g=g, d=d, A=A, m=m, q=q, D=D, S=S, E=E,
                span=(s[-1]-s[0]) if n else 0, s=s)

def tie_stats(A):
    """Given sign list A (values -1,0,1), compute tie-run stats.
    B = # maximal runs of zeros; T1 = # singleton tie runs;
    T0 = # long (>=2) tie runs; W = 3 - B + 2*T1 + T0."""
    B = 0
    T1 = 0
    T0 = 0
    i = 0
    L = len(A)
    while i < L:
        if A[i] == 0:
            j = i
            while j < L and A[j] == 0:
                j += 1
            runlen = j - i
            B += 1
            if runlen == 1:
                T1 += 1
            else:
                T0 += 1
            i = j
        else:
            i += 1
    W = 3 - B + 2 * T1 + T0
    return dict(B=B, T1=T1, T0=T0, W=W)

if __name__ == "__main__":
    N = 1 << 20
    ip = sieve(N)
    s = goldbach_set(N, ip)
    r = analyze_sorted(s)
    ts = tie_stats(r['A'])
    print("N =", N)
    print("n =", r['n'])
    print("m (peaks) =", r['m'])
    print("q (valleys) =", r['q'])
    print("D = m-q =", r['D'])
    print("S = sum A_i A_{i+1} =", r['S'])
    print("E_N = S + (n-3)/3 =", r['E'])
    print("tie stats:", ts)
