"""hpe-census3 clean reference implementation (Python).

Convention (matches the desk claim and the auditor's full-anchor):
  G(N) = FULL symmetric set of odd primes p < N with (N-p) prime, sorted s_1<...<s_n.
  gaps   g_i = s_{i+1} - s_i           (i = 1..n-1)
  d_i    = g_i - g_{i-1}               (i = 2..n-1)   second differences
  peaks  = { s_i : d_i > 0 > d_{i+1} }  (left endpoints of strict local maxima of gaps)
  step(S) = peaks(S)
  chain: S_0 = G(N), S_{t+1} = step(S_t);  valid t: t < (1+log2 N)/5
  round-t condition: 0<|S_t|, |S_t| <= 5|S_{t+1}|, 5|S_{t+1}| <= 2|S_t|
"""
import math, sys

def sieve(n):
    b = bytearray(b'\x01') * (n + 1)
    b[0] = b[1] = 0
    i = 2
    while i * i <= n:
        if b[i]:
            b[i*i::i] = b'\x00' * (((n - i*i)//i) + 1)
        i += 1
    return b

def peaks_of(s):
    """Strict local maxima of the gap sequence; returns list of peak values s[i]."""
    n = len(s)
    if n < 4:
        return []
    out = []
    g_prev = s[1] - s[0]
    for i in range(1, n - 2):
        g_cur = s[i + 1] - s[i]
        g_next = s[i + 2] - s[i + 1]
        if g_cur > g_prev and g_next < g_cur:
            out.append(s[i])
        g_prev = g_cur
    return out

def full_set_from_lower(L, N):
    """Full symmetric set from the lower-half primes L (sorted, all < N/2)."""
    half = N // 2
    mid = [half] if (half & 1) and half >= 3 and isprime_cached[half] else []
    return L + mid + [N - p for p in reversed(L)]

# global for full_set_from_lower
isprime_cached = None

def lower_half(N, isprime, primes):
    half = N // 2
    return [p for p in primes if p < half and isprime[N - p]]

def check_N(N, isprime, primes):
    half = N // 2
    L = lower_half(N, isprime, primes)
    S = full_set_from_lower(L, N)
    T = (1 + math.log2(N)) / 5.0
    max_t = math.ceil(T) - 1
    sizes = []
    for t in range(max_t + 1):
        n = len(S)
        step = peaks_of(S)
        m = len(step)
        if not (n > 0 and n <= 5 * m and 5 * m <= 2 * n):
            return (False, t, sizes + [n, m])
        sizes.append(n)
        S = step
    return (True, None, None)

def anchor_stats(N, isprime, primes):
    """n, m, S=sum A_i A_{i+1}, tie stats (B,T1,T0,W), D=max|d_i|."""
    half = N // 2
    L = lower_half(N, isprime, primes)
    Sfull = full_set_from_lower(L, N)
    n = len(Sfull)
    g = [Sfull[i + 1] - Sfull[i] for i in range(n - 1)]
    d = [g[i] - g[i - 1] for i in range(1, n - 1)]
    A = [1 if x > 0 else (-1 if x < 0 else 0) for x in d]
    Ssum = sum(A[i] * A[i + 1] for i in range(len(A) - 1))
    m = 0
    for i in range(1, n - 2):
        if g[i] > g[i - 1] and g[i + 1] < g[i]:
            m += 1
    # tie-run stats over A (runs of zeros = runs of equal consecutive gaps)
    B = T1 = T0 = 0
    i = 0
    while i < len(A):
        if A[i] == 0:
            j = i
            while j < len(A) and A[j] == 0:
                j += 1
            r = j - i
            B += 1
            if r == 1:
                T1 += 1
            else:
                T0 += 1
            i = j
        else:
            i += 1
    W = 3 - B + 2 * T1 + T0
    D = max(abs(x) for x in d) if d else 0
    return dict(n=n, m=m, S=Ssum, B=B, T1=T1, T0=T0, W=W, D=D)

def main():
    global isprime_cached
    if len(sys.argv) > 1 and sys.argv[1] == "anchors":
        # anchor + D for 2^16 and 2^27
        for N in (1 << 16, 1 << 20, 1 << 27):
            isprime = sieve(N)
            isprime_cached = isprime
            primes = [p for p in range(3, N, 2) if isprime[p]]
            st = anchor_stats(N, isprime, primes)
            lnN = math.log(N)
            lnlnN = math.log(lnN)
            print(f"N=2^{int(math.log2(N))}: n={st['n']} m={st['m']} S={st['S']} "
                  f"B={st['B']} T1={st['T1']} T0={st['T0']} W={st['W']} D={st['D']} "
                  f"D/(lnN lnlnN)^2={st['D']/(lnN*lnlnN)**2:.6f}")
        return

    MAXN = int(sys.argv[1]) if len(sys.argv) > 1 else 70000
    isprime = sieve(MAXN)
    isprime_cached = isprime
    primes = [p for p in range(3, MAXN, 2) if isprime[p]]

    # specific N spot checks
    for N in (5188, 8656, 31642, 43346):
        ok, t, chain = check_N(N, isprime, primes)
        print(f"N={N}: ok={ok} first_fail_t={t} chain={chain}")

    fails = []
    for N in range(32, MAXN + 1, 2):
        ok, t, chain = check_N(N, isprime, primes)
        if not ok:
            fails.append((N, t, chain))

    print(f"scan even N in [32,{MAXN}]: total failures = {len(fails)}")
    by_round = {}
    for N, t, c in fails:
        by_round.setdefault(t, []).append(N)
    for t in sorted(by_round):
        print(f"  round t={t}: count={len(by_round[t])} largest={max(by_round[t])}")
    in_range = [f for f in fails if 31625 <= f[0] <= 70000]
    print(f"failures in [31625,70000]: {len(in_range)}")
    print("all failures (N, t, chain):")
    for N, t, c in fails:
        print(f"  {N} t={t} chain={c}")

if __name__ == "__main__":
    main()
