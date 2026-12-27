# verify_split.py
# Span-split and census checks for the upper wall 5m <= 2n (prove_b normalization:
# G(N) = {p <= N/2 : p, N-p prime}, n = |G(N)|, gaps g_i, peaks, windows b, components c).
# (A) exact identity m = c + b and  5m > 2n  <=>  5b > 2n - 5c  (Thm U)
# (B) b_{>H} <= 12.5 N / H  at every breakpoint H (span budget)
# (C) census of upper-wall failures N <= 30000 (expect {4834, 5188})
# (D) table at 2^16..2^22, incl. n/(C2*N/log^2 N) convergence check
# (E) average reflected singular series over zigzag shapes of span <= H  (C_avg)

import math
from bisect import bisect_right

def sieve_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i*i::i] = b"\x00" * (((n - i*i)//i) + 1)
    return s

def primes_upto(n):
    s = sieve_upto(n)
    return [i for i in range(n + 1) if s[i]]

def stats_of(N, plist, isp):
    half = N // 2
    g = []
    for p in plist:
        if p > half:
            break
        if isp[N - p]:
            g.append(p)
    n = len(g)
    if n < 6:
        return None
    gaps = [g[i+1] - g[i] for i in range(n-1)]
    peaks = [j for j in range(1, n-2) if gaps[j-1] < gaps[j] > gaps[j+1]]
    m = len(peaks)
    pk = set(peaks)
    c = sum(1 for j in peaks if j-2 not in pk)
    b = 0
    spans = []
    for j in range(n-5):
        if gaps[j] < gaps[j+1] > gaps[j+2] < gaps[j+3] > gaps[j+4]:
            b += 1
            spans.append(sum(gaps[j:j+5]))
    assert m == c + b, (N, m, c, b)
    return dict(N=N, n=n, m=m, c=c, b=b, gaps=gaps, spans=sorted(spans))

def singular_series(N, offs, plist, maxp):
    S = 1.0
    for p in plist:
        if p > maxp:
            break
        if p == 2:
            nu = 1
        else:
            nu = len({(-h) % p for h in offs} | {(N - h) % p for h in offs})
        if nu >= p:
            return 0.0
        S *= (1.0 - nu / p) * (1.0 - 1.0 / p) ** (-12)
    return S

def main():
    NMAX = 30000
    isp = sieve_upto(NMAX)
    plist = [i for i in range(NMAX + 1) if isp[i]]

    # ---- (A),(B),(C) census
    failU = []
    viol_span = 0
    checked_N = 0
    for N in range(64, NMAX + 1, 2):
        st = stats_of(N, plist, isp)
        if st is None:
            continue
        checked_N += 1
        n, m, c, b = st["n"], st["m"], st["c"], st["b"]
        assert m == c + b
        f1 = (5 * m > 2 * n)
        f2 = (5 * b > 2 * n - 5 * c)
        assert f1 == f2, (N, n, m, c, b)
        if f1:
            failU.append(N)
            assert b >= n // 15 + 1, (N, n, b)   # Thm U(iv)
        spans = st["spans"]
        for H in set(spans):
            bgt = len(spans) - bisect_right(spans, H)
            if bgt * H > 12.5 * N + 1e-9:
                viol_span += 1
                if viol_span <= 3:
                    print(f"  span-budget violation: N={N} H={H} bgt={bgt} 12.5N/H={12.5*N/H:.1f}")
    print(f"[A] m=c+b and 5m>2n <=> 5b>2n-5c: {checked_N} N checked, 0 violations")
    print(f"[C] upper-wall failures (5m>2n) for even N in [64,{NMAX}]: {failU}")
    print(f"[B] b_{{>H}} <= 12.5N/H at all breakpoints: {viol_span} violations over {checked_N} N")

    # ---- (D) table at powers of two
    C2 = 0.66016181584686957
    print("\n  N       n       m      c      b      b/n     c/n     m/n     2n/5-c   b<2n/5-c  5m<=2n  n/pred")
    for k in (16, 18, 20, 22):
        N = 2 ** k
        isp2 = sieve_upto(N)
        pl2 = [i for i in range(N // 2 + 2) if isp2[i]]
        st = stats_of(N, pl2, isp2)
        n, m, c, b = st["n"], st["m"], st["c"], st["b"]
        lnN = math.log(N)
        pred = C2 * N / lnN**2 * (1 + 2 / lnN)
        ok_b = (b <= 2 * n / 5 - c)
        ok_wall = (5 * m <= 2 * n)
        print(f"2^{k:<3} {n:6d} {m:6d} {c:6d} {b:6d}  {b/n:.4f} {c/n:.4f} {m/n:.4f}  "
              f"{2*n/5-c:8.1f}   {ok_b!s:5}    {ok_wall!s:5}   {n/pred:.3f}")

    # ---- (E) average reflected singular series over zigzag shapes
    N = 2 ** 20
    pl500 = primes_upto(500)
    for H in (40, 60):
        tot = 0.0
        cnt = 0
        for g1 in range(2, H - 6, 2):
            for g2 in range(g1 + 2, H - 4, 2):
                for g3 in range(2, min(g2, H - 2), 2):
                    for g4 in range(g3 + 2, H, 2):
                        for g5 in range(2, min(g4, H), 2):
                            ssum = g1+g2+g3+g4+g5
                            if ssum > H:
                                continue
                            if not (g2 > g3 and g4 > g5):
                                continue
                            offs = [0, g1, g1+g2, g1+g2+g3, g1+g2+g3+g4, ssum]
                            tot += singular_series(N, offs, pl500, 500)
                            cnt += 1
        print(f"[E] N=2^20, span<=H={H}: {cnt} zigzag shapes, sum(S) = {tot:.4e}, "
              f"C_avg = {tot/cnt:.2f},  C_mass = sum(S)/H^5 = {tot/H**5:.5f}")

    # (E2) same average over ALL even 5-tuples (not only zigzag) for H=40
    H = 40
    tot = 0.0; cnt = 0
    for g1 in range(2, H - 6, 2):
        for g2 in range(2, H - 4, 2):
            for g3 in range(2, H - 2, 2):
                for g4 in range(2, H, 2):
                    for g5 in range(2, H, 2):
                        ssum = g1+g2+g3+g4+g5
                        if ssum > H:
                            continue
                        offs = [0, g1, g1+g2, g1+g2+g3, g1+g2+g3+g4, ssum]
                        tot += singular_series(N, offs, pl500, 500)
                        cnt += 1
    print(f"[E2] N=2^20, ALL even 5-tuples span<=H={H}: {cnt} shapes, C_avg = {tot/cnt:.2f}")

    print("verify_split done.")

if __name__ == "__main__":
    main()
