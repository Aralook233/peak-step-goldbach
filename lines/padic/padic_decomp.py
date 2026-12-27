# -*- coding: utf-8 -*-
"""
padic_decomp.py -- 2-adic / dyadic layered decomposition of S = sum_i A_i A_{i+1}
for the gap sequence of G(N) = {p in [3,N-3] : p, N-p prime} (N even, full set).

Conventions (= newtool/dfpeak.py, route1/REPORT.md):
  s_1 < ... < s_n = G(N) full antipodal set, n = r(N) (even).
  g_i = s_{i+1}-s_i (i=1..n-1), all positive even.
  d_i = g_i - g_{i-1} = s_{i+1} - 2 s_i + s_{i-1} (i=2..n-1), all EVEN.
  A_i = sign(d_i);  S = sum_{i=2}^{n-2} A_i A_{i+1}.
Walls (Thm 4 newtool): 5m<=2n <=> S >= -3n/5 - W ; 5m>=n <=> S <= n/5 - W.
Eulerian mean: S = -(n-3)/3.

Two DIFFERENT dyadic notions appear, and keeping them apart is the point:

  LOW-BIT (2-adic): x mod 2^k, 2-adic valuation v2(x), the residue path
     r_i = s_i mod 2^k.  This is where oddness, evenness, and the central
     reflection symmetry live.  It is sign-blind: it cannot see whether
     x > 0 or x < 0 (that is archimedean data).

  HIGH-BIT (archimedean/MSB): the most significant binary digit of |x|.
     This is what determines sign(x).  Its "level" is bit-length(x).

The correct binary-limb expansion of the sign is the MSB decomposition, and
its level index is the archimedean magnitude -- NOT a 2-adic congruence.
"""
import cmath
import math
from collections import Counter
import numpy as np


def sieve_upto(lim):
    if lim < 2:
        return np.array([], dtype=np.int64)
    s = np.ones(lim + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


_PRIMES = None
_PLIM = 0


def ensure_primes(lim):
    global _PRIMES, _PLIM
    if _PLIM < lim:
        _PRIMES = sieve_upto(lim)
        _PLIM = lim
    return _PRIMES


def goldbach_full(N, primes=None):
    if primes is None:
        primes = ensure_primes(N)
    isp = np.zeros(N + 1, dtype=bool)
    isp[primes[primes <= N]] = True
    p = primes[(primes >= 3) & (primes <= N - 3)]
    return p[isp[N - p]]


def v2(x):
    x = int(x)
    if x == 0:
        return None
    if x < 0:
        x = -x
    return (x & -x).bit_length() - 1


def msb(x):
    """most-significant bit position of |x| (0-indexed); None if x==0."""
    x = int(x)
    if x == 0:
        return None
    return abs(x).bit_length() - 1


def eta_b(x, b):
    """eta_b(x) = sign(x) if msb(|x|) == b else 0.
    Exact: sign(x) = sum_{b>=0} eta_b(x)."""
    if msb(x) == b:
        return 1 if x > 0 else -1
    return 0


def sign_msb_check(x):
    tot = 0
    for b in range(0, 70):
        tot += eta_b(x, b)
    return tot


def core(N):
    s = goldbach_full(N)
    n = len(s)
    g = np.diff(s).astype(np.int64)        # gaps, len n-1
    d = np.diff(g).astype(np.int64)        # d_i, i=2..n-1 ; len m=n-2
    m = len(d)
    A = np.sign(d).astype(np.int64)
    S = int((A[:-1] * A[1:]).sum())
    msb_arr = np.array([msb(int(x)) if msb(int(x)) is not None else -1
                        for x in d], dtype=np.int64)
    return dict(N=N, s=s, n=n, g=g, d=d, A=A, S=S, msb=msb_arr)


def S_msb_matrix(c, Bmax=20):
    """S^{(b,b')} = sum_j eta_b(d_j) eta_{b'}(d_{j+1})."""
    d = c['d']
    m = len(d)
    mat = {}
    for b in range(1, Bmax + 1):
        for bp in range(1, Bmax + 1):
            mat[(b, bp)] = 0
    for j in range(m - 1):
        dj = int(d[j]); dj1 = int(d[j + 1])
        bj = msb(dj); bj1 = msb(dj1)
        if bj is None or bj1 is None:
            continue
        sj = 1 if dj > 0 else -1
        sj1 = 1 if dj1 > 0 else -1
        if bj <= Bmax and bj1 <= Bmax:
            mat[(bj, bj1)] += sj * sj1
    return mat


def msb_balance(c):
    """for each MSB level b: N_b^+, N_b^-, and their difference."""
    d = c['d']
    bal = {}
    for x in d:
        b = msb(int(x))
        if b is None:
            continue
        sgn = 1 if x > 0 else -1
        bal.setdefault(b, [0, 0])
        bal[b][0 if sgn > 0 else 1] += 1
    return bal


def twisted_sum(s, a, k):
    return sum(cmath.exp(2j * math.pi * a * int(x) / (1 << k)) for x in s)


def fact3_detail(N):
    s = goldbach_full(N)
    k = v2(N) + 1
    M = N >> v2(N)   # odd
    out = []
    for a in (1, 2, 3, 4, 5, 6, 7):
        z = twisted_sum(s, a, k)
        # predicted line angle: z = rho * e^{i pi a M / 2}, rho real
        pred = z.conjugate() * ((-1) ** a)
        dev = abs(z - pred)
        # project onto the predicted line, get signed rho
        line = cmath.exp(1j * math.pi * a * M / 2)
        rho = (z * line.conjugate()).real
        out.append((a, abs(z), abs(z.real), abs(z.imag), dev, rho))
    return k, M, out


# ------------------------------------------------------------------ main
def main():
    print("=" * 78)
    print("PART 0 -- the sign is HIGH-BIT (archimedean), not LOW-BIT (2-adic)")
    print("=" * 78)
    bad_msb = 0
    for x in list(range(-2000, 2001)) + [2 ** 30 - 7, -2 ** 30 + 7, 3 * 2 ** 12 + 5]:
        if sign_msb_check(x) != (1 if x > 0 else (-1 if x < 0 else 0)):
            bad_msb += 1
    print("MSB decomposition  sign(x)==sum_b eta_b(x)  violations:", bad_msb)
    # demonstrate that low bits do NOT determine sign:
    #   3 (positive) and -1 (negative) are both = 3 mod 4
    print("low-bit blindness:  3 == -1 (mod 4) but sign(3)=+1, sign(-1)=-1")
    print("  -> x mod 2^k does not determine sign(x); the sign lives at the MSB.")

    print()
    print("=" * 78)
    print("PART 1 -- verify lead facts 1,1',2,3 on many N (both N mod 4 classes)")
    print("=" * 78)
    primes = ensure_primes(140000)
    v_fact1 = v_fact1p = v_fact2 = v_lemma1 = 0
    v_refl_val = v_refl_sign = v_refl_res = v_msbbal = v_fact3 = 0
    N_list = list(range(64, 260, 2)) + list(range(500, 700, 2)) + \
             [1000, 2048, 4096, 8192, 16384, 30000, 65536, 100000,
              2046, 8194, 16386, 32766, 65538, 100002]
    count = 0
    for N in N_list:
        s = goldbach_full(N, primes)
        n = len(s)
        if n < 5:
            continue
        count += 1
        c = core(N)
        d = c['d']; m = len(d)
        # fact 1: d_i even
        for dj in d:
            if int(dj) % 2 != 0:
                v_fact1 += 1
        # fact 1': mod-4 classification (d_j = s[j]-2s[j+1]+s[j+2] in 0-based)
        for j in range(m):
            # d_j = d_{j+2} = s[j+2]-2 s[j+1]+s[j]
            dd = int(d[j]) % 4
            want = 0 if (int(s[j + 2]) % 4 == int(s[j]) % 4) else 2
            if dd != want:
                v_fact1p += 1
        # fact 2: balanced coords same parity
        par = { (int(x) - N // 2) % 2 for x in s }
        if len(par) != 1:
            v_fact2 += 1
        # lemma 1 skew symmetry
        for j in range(m):
            if int(d[j]) != -int(d[m - 1 - j]):
                v_lemma1 += 1
        # reflection: MSB preserved, sign flipped
        for j in range(m):
            j2 = m - 1 - j
            if (msb(int(d[j])) is None) != (msb(int(d[j2])) is None):
                v_refl_val += 1
            elif msb(int(d[j])) is not None:
                if msb(int(d[j])) != msb(int(d[j2])):
                    v_refl_val += 1
                if int(d[j]) > 0 and int(d[j2]) > 0:
                    v_refl_sign += 1
                if int(d[j]) < 0 and int(d[j2]) < 0:
                    v_refl_sign += 1
        # residue central symmetry mod 2^k, k = v2(N)+1
        k = v2(N) + 1
        for j in range(n):
            if (int(s[j]) % (1 << k)) != ((N - int(s[n - 1 - j])) % (1 << k)):
                v_refl_res += 1
        # MSB-level balance N_b^+ = N_b^-
        bal = msb_balance(c)
        for b, (npos, nneg) in bal.items():
            if npos != nneg:
                v_msbbal += 1
        # fact 3: twisted-sum line pinning at k = v2(N)+1 (relative tol)
        _k, _M, res = fact3_detail(N)
        for (a, absz, _re, _im, dev, _rho) in res:
            if dev > 1e-9 * (1.0 + absz):
                v_fact3 += 1
    print("N instances tested:", count)
    print("  fact1   d_i even (v2>=1)              violations:", v_fact1)
    print("  fact1'  d_i mod4 = [s_{i+-1} mod4]   violations:", v_fact1p)
    print("  fact2   balanced coords same parity    violations:", v_fact2)
    print("  lemma1  d skew-symmetric               violations:", v_lemma1)
    print("  refl    MSB preserved                  violations:", v_refl_val)
    print("  refl    sign flipped                   violations:", v_refl_sign)
    print("  residue central symmetry mod 2^k       violations:", v_refl_res)
    print("  MSB-level balance N_b^+ = N_b^-        violations:", v_msbbal)
    print("  fact3   twisted-sum line pinning       violations:", v_fact3)

    print()
    print("=" * 78)
    print("PART 2 -- fact 3 detail (line pinning at k = v2(N)+1)")
    print("=" * 78)
    for N in (2048, 2046, 65536, 65538):
        k, M, res = fact3_detail(N)
        print(f"N={N} (v2(N)={v2(N)}, M=N/2^v2={M}, k={k}): z(a)=rho*e^(i*pi*a*M/2)")
        for (a, absz, absre, absim, dev, rho) in res:
            kind = "iR (odd a)" if a % 2 else "R (even a)"
            print(f"   a={a}: |z|={absz:10.3f} |Re|={absre:10.3f} |Im|={absim:10.3f} "
                  f"rho={rho:+10.3f} dev={dev:.2e}  [{kind}]")

    print()
    print("=" * 78)
    print("PART 3 -- MSB level decomposition S = sum_{b,b'} S^{(b,b')}")
    print("=" * 78)
    for N in (65536, 65538, 100000, 1048576):
        c = core(N)
        n = c['n']; S = c['S']
        mat = S_msb_matrix(c)
        Stot = sum(mat.values())
        bal = msb_balance(c)
        print(f"\nN={N}  n={n}  S={S}  S/n={S/n:+.4f}")
        print(f"  sum S^((b,b')) = {Stot}   {'OK' if Stot==S else 'MISMATCH vs S='+str(S)}")
        print(f"  Eulerian -(n-3)/3 = {-(n-3)/3:+.3f}   R_padic=S+(n-3)/3={S+(n-3)/3:+.3f}")
        # diagonal vs off-diagonal
        diag = sum(mat[(b, b)] for b in range(1, 21))
        off = Stot - diag
        print(f"  diag sum_b S^((b,b)) = {diag}   off-diag = {off}")
        print("  MSB-level balance (level: N+ = N-):")
        for b in sorted(bal):
            npos, nneg = bal[b]
            print(f"    msb={b:2d}: N+={npos:5d}  N-={nneg:5d}  {'BALANCED' if npos==nneg else '***UNBALANCED***'}")
        print("  S^{(b,b')} matrix (rows/cols b=1..10, zeros blank):")
        hdr = "      " + "".join(f"{bp:6d}" for bp in range(1, 11))
        print(hdr)
        for b in range(1, 11):
            row = "".join(f"{mat[(b,bp)]:6d}" if mat[(b, bp)] != 0 else "      "
                          for bp in range(1, 11))
            print(f"  b={b:2d} {row}")

    print()
    print("=" * 78)
    print("PART 4 -- extremizers: reflection+oddness alone cannot pin S=-n/3")
    print("=" * 78)
    for n in (12, 30, 100):
        kk = n // 2
        g_alt = [2 if (i % 2 == 0) else 4 for i in range(n - 1)]
        assert g_alt == g_alt[::-1]
        d_alt = np.diff(np.array(g_alt, dtype=np.int64))
        A_alt = np.sign(d_alt).astype(np.int64)
        S_alt = int((A_alt[:-1] * A_alt[1:]).sum())
        g_uni = [2 * (i + 1) for i in range(kk)] + [2 * (kk - 1 - i) for i in range(kk - 1)]
        assert len(g_uni) == n - 1 and g_uni == g_uni[::-1]
        d_uni = np.diff(np.array(g_uni, dtype=np.int64))
        A_uni = np.sign(d_uni).astype(np.int64)
        S_uni = int((A_uni[:-1] * A_uni[1:]).sum())
        s_alt = [3]
        for gi in g_alt:
            s_alt.append(s_alt[-1] + gi)
        s_uni = [3]
        for gi in g_uni:
            s_uni.append(s_uni[-1] + gi)
        odd_alt = all(x % 2 == 1 for x in s_alt)
        odd_uni = all(x % 2 == 1 for x in s_uni)
        even_d_alt = all(x % 2 == 0 for x in d_alt)
        even_d_uni = all(x % 2 == 0 for x in d_uni)
        print(f"n={n}: alt S={S_alt} (want {-(n-3)}), uni S={S_uni} (want {n-5}); "
              f"s odd: {odd_alt}/{odd_uni}; d even: {even_d_alt}/{even_d_uni}")

    print()
    print("=" * 78)
    print("PART 5 -- walls <-> R_padic (=E_N) equivalence (re-verify, exact)")
    print("=" * 78)
    from fractions import Fraction
    v_wall = 0
    checked = 0
    for N in range(64, 4000, 2):
        s = goldbach_full(N, primes)
        n = len(s)
        if n < 5:
            continue
        c = core(N)
        S = c['S']; A = c['A']
        B = int(A[0]) - int(A[-1])
        D0 = T1 = T0 = 0
        for i in range(len(A) - 1):
            a_, b_ = int(A[i]), int(A[i + 1])
            if a_ == 0 or b_ == 0:
                D0 += 1
            if (a_ == 1 and b_ == 0) or (a_ == 0 and b_ == -1):
                T1 += 1
            if a_ == 0 and b_ == 0:
                T0 += 1
        W = 3 - B + 2 * T1 + T0
        wallU = Fraction(-3 * n, 5) - W
        wallL = Fraction(n, 5) - W
        EN = Fraction(3 * S + n - 3, 3)          # = S + (n-3)/3 exactly
        lo = Fraction(-4 * n - 15 - 15 * W, 15)  # = -4n/15 - 1 - W
        hi = Fraction(8 * n - 15 - 15 * W, 15)   # = 8n/15 - 1 - W
        ok = ((S >= wallU) == (EN >= lo)) and ((S <= wallL) == (EN <= hi))
        if not ok:
            v_wall += 1
        checked += 1
    print("wall<->R_padic equivalence checks (exact rational):",
          checked, "violations:", v_wall)

    print()
    print("=" * 78)
    print("PART 6 -- emergence of -n/3 in the uniform odd-residue model")
    print("=" * 78)
    rng = np.random.default_rng(20241221)
    n = 100
    trials = 20000
    Ss = []
    for _ in range(trials):
        kk = n // 2
        half = 2 * rng.integers(1, 200, size=kk - 1)
        gaps = list(half) + [2 * rng.integers(1, 200)] + list(half[::-1])
        d = np.diff(np.array(gaps, dtype=np.int64))
        A = np.sign(d).astype(np.int64)
        Ss.append(int((A[:-1] * A[1:]).sum()))
    Ss = np.array(Ss)
    print(f"random palindromic even-gap model, n={n}, {trials} trials:")
    print(f"   S/n mean={Ss.mean()/n:+.4f}  (Eulerian = -(n-3)/(3n) = {-(n-3)/(3*n):+.4f})")
    print(f"   S/n range=[{Ss.min()/n:+.3f}, {Ss.max()/n:+.3f}] vs full "
          f"[{-(n-3)/n:+.3f}, {(n-5)/n:+.3f}]")
    print(f"   P(S < -3n/5) [U fail]={(Ss < -3*n/5).mean():.4f}  "
          f"P(S > n/5) [L fail]={(Ss > n/5).mean():.4f}")
    # real G(N) comparison
    for N in (65536, 1048576):
        c = core(N)
        print(f"   real G({N}): S/n = {c['S']/c['n']:+.4f}  (n={c['n']})")

    print()
    print("done.")


if __name__ == "__main__":
    main()
