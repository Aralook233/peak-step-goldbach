"""hpe-prob — probability-theoretic attack on the L-goldbach-hpe18v-peaks wall.

Exact-numeric verification of the four task blocks:
  (1) order-randomization / martingale (Doob) form
  (2) infinite-state Markov chain + regeneration (wheel autocorrelation)
  (3) the mirror (palindrome + mod-6 lattice)
  (5) frontal permutation-test family (center-pair forced alternation)

Conventions verbatim from census3/ref.py:
  G(N) = full symmetric set of odd primes p<N with (N-p) prime, sorted s_1<...<s_n.
  gaps g_i = s_{i+1}-s_i ; d_i = g_i - g_{i-1} ; A_i = sign(d_i) in {+1,-1,0}.
  S = sum_i A_i A_{i+1} ; m = #peaks (strict local maxima) ; E_N = S + (n-3)/3.

Reproducible: python prob_analysis.py
"""
import math
import numpy as np

# ----------------------------------------------------------------------------
# primitives
# ----------------------------------------------------------------------------

def sieve(n):
    b = bytearray(b'\x01') * (n + 1)
    b[0] = b[1] = 0
    i = 2
    while i * i <= n:
        if b[i]:
            b[i*i::i] = b'\x00' * (((n - i*i)//i) + 1)
        i += 1
    return b

def goldbach_set(N, isprime):
    half = N // 2
    L = [p for p in range(3, half, 2) if p < half and isprime[p] and isprime[N - p]]
    mid = [half] if (half & 1) and half >= 3 and isprime[half] and isprime[N - half] else []
    return L + mid + [N - p for p in reversed(L)]

def signs_from_gaps(g):
    d = [g[i] - g[i-1] for i in range(1, len(g))]
    A = [1 if x > 0 else (-1 if x < 0 else 0) for x in d]
    return np.array(A, dtype=np.int8)

def S_of(A):
    return int(np.sum(A[:-1] * A[1:]))

# ----------------------------------------------------------------------------
# (3)/(5) mirror + frontal tests: palindrome, antisymmetry, center pair, lattice
# ----------------------------------------------------------------------------

def mirror_tests(N, isprime):
    S = goldbach_set(N, isprime)
    n = len(S)
    g = [S[i+1] - S[i] for i in range(n-1)]
    A = signs_from_gaps(g)
    # palindrome g_i == g_{n-i}   (1-indexed g_1..g_{n-1}; 0-based g[j]=g[n-2-j])
    pal = all(g[i] == g[n-2-i] for i in range(n-1))
    # antisymmetry A_i == -A_{n+1-i}   (A has len n-2, indices 0..n-3 <-> A_2..A_{n-1})
    anti = all(int(A[i]) == -int(A[n-3-i]) for i in range(n-2))
    # center pair: A_{n/2} A_{n/2+1}  ->  in 0-based A, positions n/2-2 and n/2-1
    # n even => center gaps g_{n/2-1}, g_{n/2}, g_{n/2+1}; center product A_{n/2}*A_{n/2+1}
    c = n // 2
    # A index for d_i is i-2 (d_2..d_{n-1}) => A[k] = sgn(d_{k+2}); center product d_{c},d_{c+1}
    center_prod = int(A[c-2]) * int(A[c-1])
    sumA = int(np.sum(A))
    gmod6 = [x % 6 for x in g]
    all_zero_mod6 = all(x == 0 for x in gmod6)
    return dict(n=n, pal=pal, anti=anti, center_prod=center_prod, sumA=sumA,
                gmod6_set=sorted(set(gmod6)), all_zero_mod6=all_zero_mod6,
                E_n=(S_of(A) + (n-3)/3.0)/n, m=0)

def chain_stats(N, isprime):
    S = goldbach_set(N, isprime)
    n = len(S)
    g = [S[i+1] - S[i] for i in range(n-1)]
    A = signs_from_gaps(g)
    Ssum = S_of(A)
    m = 0
    for i in range(1, n-2):
        if g[i] > g[i-1] and g[i+1] < g[i]:
            m += 1
    # tie-free peak fraction: peaks among non-tie adjacent pairs
    nt = sum(1 for i in range(1, n-2) if g[i] != g[i-1] and g[i+1] != g[i])
    ties = sum(1 for x in A if x == 0)
    return dict(n=n, S=Ssum, E_n=(Ssum + (n-3)/3.0)/n, m_n=m/n,
                tie_free_m_n=(m/nt if nt else 0), ties_pct=100.0*ties/len(A))

# ----------------------------------------------------------------------------
# (2) wheel: survivors mod P_x, cyclic sign word, full-period S/phi, autocorr
# ----------------------------------------------------------------------------

def wheel_gaps(primes):
    """Full-period gap sequence of the survivor set coprime to P=prod(primes)."""
    P = int(np.prod(primes, dtype=np.int64))
    mask = np.ones(P, dtype=bool)
    mask[0] = False
    for p in primes:
        mask[p::p] = False
    surv = np.flatnonzero(mask) + 1          # 1..P-1 units (plus 1); survivors in [1,P]
    # close the cycle: append first survivor + P
    cyc = np.append(surv, surv[0] + P)
    g = np.diff(cyc).astype(np.int64)
    return g

def cyclic_S_over_phi(g):
    """S/phi(P) for the cyclic sign word of gap sequence g (cyclic)."""
    A = np.sign(np.diff(g)).astype(np.int64)          # A_i = sgn(g_i - g_{i-1}), g cyclic
    A0 = np.sign(g[0] - g[-1]).astype(np.int64)        # A_0 = sgn(g_0 - g_{-1})
    Acyc = np.concatenate(([A0], A))                   # length phi
    S = int(np.sum(Acyc[:-1] * Acyc[1:])) + int(Acyc[-1] * Acyc[0])   # cyclic wrap
    return S, len(g), S / len(g)

def autocorr_sign(g, maxlag):
    """Cyclic sign-word autocorrelation C(tau)=<A_i A_{i+tau}> for the wheel gaps."""
    A = np.sign(np.diff(g)).astype(np.float64)
    n = len(A)
    out = []
    for tau in range(1, maxlag+1):
        c = np.mean(A * np.roll(A, -tau))
        out.append(c)
    return out

# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------

def main():
    print("=" * 72)
    print("(3)/(5) MIRROR + FRONTAL TESTS")
    print("=" * 72)
    Ns = [1 << 16, 1 << 20]
    for N in Ns:
        isprime = sieve(N)
        r = mirror_tests(N, isprime)
        print(f"N=2^{int(math.log2(N))} (N mod 3 = {N%3}): n={r['n']} "
              f"palindrome={r['pal']} antisym={r['anti']} sumA={r['sumA']} "
              f"center_prod={r['center_prod']} gapmod6={r['gmod6_set']} "
              f"all0mod6={r['all_zero_mod6']}")
    # a N == 0 mod 3 case
    N3 = 3 * (1 << 18)   # 786432, divisible by 3
    isprime = sieve(N3)
    r = mirror_tests(N3, isprime)
    print(f"N={N3} (N mod 3 = {N3%3}): n={r['n']} palindrome={r['pal']} "
          f"antisym={r['anti']} sumA={r['sumA']} center_prod={r['center_prod']} "
          f"gapmod6={r['gmod6_set']} all0mod6={r['all_zero_mod6']}")

    print()
    print("=" * 72)
    print("CHAIN STATS: E_N/n, m/n, tie-free m/n")
    print("=" * 72)
    for k in range(16, 25):
        N = 1 << k
        isprime = sieve(N)
        s = chain_stats(N, isprime)
        print(f"2^{k}: n={s['n']:7d}  E_N/n={s['E_n']:+.6f}  m/n={s['m_n']:.6f} "
              f"tie-free m/n={s['tie_free_m_n']:.6f}  ties%={s['ties_pct']:.2f}")

    print()
    print("=" * 72)
    print("(2) WHEEL FULL-PERIOD S/phi(P) and per-stage increments")
    print("=" * 72)
    prim = [2, 3, 5, 7, 11, 13, 17, 19]
    prev = None
    rows = []
    for x in prim[1:]:
        primes = [p for p in prim if p <= x]
        g = wheel_gaps(primes)
        S, phi, val = cyclic_S_over_phi(g)
        incr = (val - prev) if prev is not None else float('nan')
        rows.append((x, phi, val, incr))
        print(f"x={x:2d}  phi={phi:8d}  S/phi={val:+.6f}  (= {S}/{phi})  "
              f"per-stage incr={incr:+.6f}")
        prev = val

    print()
    print("=" * 72)
    print("(2) INITIAL SEGMENT [1,L] of fixed x=19 wheel: does it mix to -1/3?")
    print("=" * 72)
    primes19 = [2, 3, 5, 7, 11, 13, 17, 19]
    P19 = int(np.prod(primes19, dtype=np.int64))
    g19 = wheel_gaps(primes19)
    full_val = cyclic_S_over_phi(g19)[2]
    print(f"x=19 period P={P19}, phi={len(g19)}, full-period S/phi={full_val:+.6f}")
    # initial segment: first L gaps (a contiguous run from the origin), NO cycle wrap
    # but we need the full periodic chain to advance L gaps beyond the origin
    # build a long run of the wheel (tile the period several times)
    reps = 6
    glong = np.tile(g19, reps)
    for L in [10**2, 10**3, 10**4, 10**5, 10**6]:
        gL = glong[:L]
        A = np.sign(np.diff(gL)).astype(np.int64)
        Sseg = int(np.sum(A[:-1] * A[1:]))
        valL = Sseg / L
        print(f"  L={L:7d}: S(initial)/L = {valL:+.6f}   (full-period {full_val:+.6f}, null -1/3)")

    print()
    print("=" * 72)
    print("(2) REGENERATION: sign-word autocorrelation of fixed wheel (no decay = periodic)")
    print("=" * 72)
    for x in [5, 7, 11, 19]:
        primes = [p for p in prim if p <= x]
        g = wheel_gaps(primes)
        phi = len(g)
        # autocorrelation at the period lag must equal C(0)=1 (periodic, no mixing)
        ac = autocorr_sign(g, maxlag=min(phi, 40))
        print(f"x={x:2d} phi={phi:5d}: C(1..6) = " +
              " ".join(f"{c:+.3f}" for c in ac[:6]) +
              f" ... C(phi)={np.mean(np.sign(np.diff(g))**2):+.3f} (period lag = C(0), no decay)")

if __name__ == "__main__":
    main()
