#!/usr/bin/env python3
"""
Burgess Z-analogue for the binary Goldbach weight -- v2 (q <= X^{1/2} regime,
full shift-uniform max via residue histogram + cyclic correlation).
"""
import math, time

def sieve_primes(limit):
    bs = bytearray([1]) * (limit + 1)
    if limit >= 0: bs[0] = 0
    if limit >= 1: bs[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if bs[i]:
            bs[i*i:limit+1:i] = bytearray(len(bs[i*i:limit+1:i]))
    return bs

def is_prime(x):
    if x < 2: return False
    if x < 4: return True
    if x % 2 == 0: return False
    for d in range(3, int(x ** 0.5) + 1, 2):
        if x % d == 0: return False
    return True

def largest_prime_le(n):
    for x in range(n, 1, -1):
        if is_prime(x): return x
    return 2

def main():
    t0 = time.time()
    Ns = [10_000, 30_000, 100_000, 300_000, 1_000_000, 2_000_000]
    maxN = max(Ns) + 2
    print("sieving to", maxN, "...")
    isp = sieve_primes(maxN)
    prime_list = [n for n in range(3, maxN + 1) if isp[n]]
    print("primes:", len(prime_list), " time %.2fs" % (time.time() - t0))

    # ---------- reflection identity (q ~ X) ----------
    print("\n=== (1) REFLECTION  S_G(a) = chi(-1) * S_G(-a)  [q ~ X, exact integer check] ===")
    N = 1_000_000
    q = largest_prime_le(N)
    half = N // 2
    Gv = [v for v in range(-half, half + 1)
          if (half + v) >= 2 and (half - v) >= 2 and isp[half + v] and isp[half - v]]
    chi_minus1 = (-1) if (q % 4 == 3) else 1
    ok = all(sum((lambda z: 1 if pow(z % q, (q-1)//2, q) == 1 else -1)(v + a) for v in Gv)
             == chi_minus1 * sum((lambda z: 1 if pow(z % q, (q-1)//2, q) == 1 else -1)(v - a) for v in Gv)
             for a in [1, 2, 3, 5, 7, 17, 123, 4096])
    # (recompute with legendre helper for clarity)
    def legendre(a):
        a %= q
        return 0 if a == 0 else (1 if pow(a, (q - 1) // 2, q) == 1 else -1)
    samples = []
    ok = True
    for a in [1, 2, 3, 5, 7, 17, 123, 4096, 99999]:
        Sp = sum(legendre(v + a) for v in Gv)
        Sm = sum(legendre(v - a) for v in Gv)
        if Sp != chi_minus1 * Sm: ok = False
        samples.append((a, Sp, chi_minus1 * Sm))
    for a, Sp, rhs in samples[:6]:
        print(f"  a={a:>6}: S_G(a)={Sp:>6}  chi(-1)S_G(-a)={rhs:>6}")
    print(f"  chi(-1) = {chi_minus1} (q={q}, q mod 4 = {q % 4}); identity holds exactly: {ok}")

    # ---------- main regime q <= X^{1/2}, full shift-uniform max ----------
    print("\n=== (2) q <= X^{1/2}: shift-uniform max |S| over all a mod q ===")
    print(f"{'X':>9} {'q':>6} {'|S_1|max':>9} {'|S_P|max':>9} {'|S_G|max':>9} "
          f"{'sqrt(piX)':>10} {'sqrt(rN)':>10} {'rN':>8} {'piX':>8}")
    rows = []
    for X in Ns:
        q = largest_prime_le(int(X ** 0.5))
        # chi table
        chi_tab = [0] * q
        for a in range(1, q):
            chi_tab[a] = 1 if pow(a, (q - 1) // 2, q) == 1 else -1
        # residue histograms
        n1 = [0] * q
        for n in range(1, X + 1):
            n1[n % q] += 1
        nP = [0] * q
        for p in prime_list:
            if p > X: break
            nP[p % q] += 1
        half = X // 2
        Gv = [v for v in range(-half, half + 1)
              if (half + v) >= 2 and (half - v) >= 2 and isp[half + v] and isp[half - v]]
        nG = [0] * q
        for v in Gv:
            nG[v % q] += 1
        # shift-uniform max via cyclic cross-correlation (O(q^2))
        def max_abs_corr(hist):
            best = 0
            for a in range(q):
                s = 0
                for r in range(q):
                    s += hist[r] * chi_tab[(r + a) % q]
                if abs(s) > best:
                    best = abs(s)
            return best
        m1 = max_abs_corr(n1)
        mP = max_abs_corr(nP)
        mG = max_abs_corr(nG)
        rN = len(Gv)
        piX = sum(nP)
        rows.append((X, q, m1, mP, mG, rN, piX))
        print(f"{X:>9} {q:>6} {m1:>9} {mP:>9} {mG:>9} "
              f"{piX**0.5:>10.1f} {rN**0.5:>10.1f} {rN:>8} {piX:>8}")

    # exponent fit (endpoint), and ratios
    def fit_exp(idx):
        x0, x1 = Ns[0], Ns[-1]
        y0, y1 = rows[0][idx], rows[-1][idx]
        return math.log(y1 / y0) / math.log(x1 / x0)

    print("\n=== (3) EMPIRICAL EXPONENT gamma in |S|max ~ X^gamma (delta=1-gamma) ===")
    for name, idx in [("unweighted", 2), ("prime 1_P", 3), ("Goldbach 1_G", 4)]:
        g = fit_exp(idx)
        print(f"  {name:>11}: gamma ~ {g:.3f}  ->  delta ~ {1 - g:.3f}")

    print("\n=== (4) CANCELLATION RATIOS at X = %d ===" % Ns[-1])
    X = Ns[-1]; _, q, m1, mP, mG, rN, piX = rows[-1]
    print(f"  q={q}, r(N)={rN}, pi(X)={piX}")
    print(f"  |S_P|max / sqrt(piX) = {mP/piX**0.5:.3f}   (O(1) <=> GRH square-root)")
    print(f"  |S_G|max / sqrt(rN)  = {mG/rN**0.5:.3f}   (O(1) <=> W_GB square-root)")
    print(f"  |S_P|max / piX       = {mP/piX:.4f}   |S_G|max / rN = {mG/rN:.4f}  (trivial bound = 1)")
    print(f"\n  reference: DI-1982 delta=1/3 means X^(2/3) error on the tau weight;")
    print(f"  observed prime/Goldbach cancellation sits at delta ~ 1/2 (square root),")
    print(f"  but UNCONDITIONALLY only the unweighted delta=1/2 is proven (Burgess/PV);")
    print(f"  prime & Goldbach square-root are GRH/W_GB-level, not proven.")

    print("\ntotal time %.2fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
