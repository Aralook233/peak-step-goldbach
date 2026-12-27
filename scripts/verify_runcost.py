# verify_runcost.py
# (A) Lemma B modular facts: for q <= k+1, q !| d, both APs {j*d} and {j*d+a} cover Z/q
# (B) run-cost table (k+1)*primorial(k+1) vs cover/REPORT.md values, 0 mismatches
# (C) k_max(N) for N = 2^16..2^22 vs ln N  (correction: knapsack wrote logN/loglogN)
# (D) uniform-run 2-parameter average singular series  (bounded average)
# (E0) sanity: real G(N) passes the reflected local test for all even N <= 2000
# (E1) minimal violator: non-reflected vs reflected local admissibility
# (E2/E3) k=9/k=10 alternation violators: reflected admissibility vs N

import math

def primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i*i::i] = b"\x00" * (((n - i*i)//i) + 1)
    return [i for i in range(n + 1) if s[i]]

def sieve_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i*i::i] = b"\x00" * (((n - i*i)//i) + 1)
    return s

def primorial(k):
    r = 1
    for p in primes_upto(k):
        r *= p
    return r

def prefix_offsets(gaps):
    offs = [0]
    s = 0
    for g in gaps:
        s += g
        offs.append(s)
    return offs

def locally_admissible_reflected(N, gaps, plist):
    # Full reflected local test: for every prime q <= n there is a shift t with
    #   #{i : t+s_i = 0 mod q} <= 1 and (if =1 then t+s_i = q, i.e. the pin)
    #   #{i : N-t-s_i = 0 mod q} <= 1 and (if =1 then N-t-s_i = q)
    offs = prefix_offsets(gaps)
    n = len(offs)
    for q in plist:
        if q > n:
            break
        ok = False
        bad = {(-x) % q for x in offs} | {(N - x) % q for x in offs}
        if len(bad) < q:
            ok = True
        for x in offs:
            t = q - x
            if t < 0:
                continue
            if sum(1 for y in offs if (t + y) % q == 0) == 1:
                mx = [y for y in offs if (N - t - y) % q == 0]
                if len(mx) == 0 or (len(mx) == 1 and N - t - mx[0] == q):
                    ok = True
                    break
        if not ok:
            return False, q
    return True, None

def locally_admissible_nonreflected(N, gaps, plist):
    # knapsack-style: offset set misses a class, or exact pin r = q - s_i
    offs = prefix_offsets(gaps)
    n = len(offs)
    for q in plist:
        if q > n:
            break
        classes = {x % q for x in offs}
        if len(classes) < q:
            continue
        ok = False
        for x in offs:
            t = q - x
            if t < 0:
                continue
            if sum(1 for y in offs if (t + y) % q == 0) == 1:
                ok = True
                break
        if not ok:
            return False, q
    return True, None

def run_singular_series(N, a, d, k, plist, maxp):
    offs = {0, a}
    for j in range(1, k + 2):
        offs.add(j * d)
        offs.add(j * d + a)
    offs = sorted(offs)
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
        S *= (1.0 - nu / p) * (1.0 - 1.0 / p) ** (-2 * len(offs))
    return S

def main():
    pl200 = primes_upto(200)

    # ---- (A) Lemma B modular facts
    mism = 0; cases = 0
    for k in range(1, 31):
        for q in pl200:
            if q > k + 1:
                break
            for d in range(2, 301):
                if d % q == 0:
                    continue
                s1 = {(j * d) % q for j in range(k + 2)}
                cases += 1
                if len(s1) != q:
                    mism += 1
                for a in range(1, 60):
                    s2 = {(j * d + a) % q for j in range(k + 1)}
                    if len(s2) != q:
                        mism += 1
    print(f"[A] Lemma B: both APs cover Z/q for q<=k+1, q!|d: {cases} (d,q,k) cases, {mism} mismatches")

    # ---- (B) run-cost table vs cover/REPORT.md
    cover = {1: 12, 2: 18, 3: 24, 4: 150, 5: 180, 6: 1470, 7: 1680,
             8: 1890, 9: 2100, 10: 25410, 11: 27720}
    mism = 0
    for k in range(2, 12):
        v = (k + 1) * primorial(k + 1)
        if v != cover[k]:
            mism += 1
    print(f"[B] run-cost (k+1)*primorial(k+1) vs cover table k=2..11: {mism} mismatches")

    # ---- (C) k_max(N) vs ln N
    print("\n  N        k*  (k*+1)P(k*+1)   ln N")
    for kk in (16, 18, 20, 22):
        N = 2 ** kk
        kstar = 0
        for k in range(1, 100):
            if (k + 1) * primorial(k + 1) <= N - 6:
                kstar = k
            else:
                break
        print(f"2^{kk:<3}  {kstar:5d}  {(kstar+1)*primorial(kstar+1):9d}  {math.log(N):6.2f}")

    # ---- (D) uniform-run 2-parameter average singular series
    N = 2 ** 20
    for k in (1, 2, 3):
        M = 60
        tot = 0.0; cnt = 0
        for a in range(2, M, 2):
            for d in range(2 * a + 2, 2 * M, 2):
                tot += run_singular_series(N, a, d, k, pl200, 200)
                cnt += 1
        print(f"[D] k={k}: avg S(a,d) over {cnt} (a,d) pairs = {tot/cnt:.2f}  (bounded average)")

    # ---- (E0) sanity: real G(N) must pass the reflected local test
    pl2000 = primes_upto(2000)
    isp = sieve_upto(2000)
    badE0 = 0
    for N in range(64, 2001, 2):
        g = []
        for p in pl2000:
            if p > N // 2:
                break
            if isp[N - p]:
                g.append(p)
        if len(g) < 2:
            continue
        gaps = [g[i+1] - g[i] for i in range(len(g)-1)]
        ok, q = locally_admissible_reflected(N, gaps, pl2000)
        if not ok:
            badE0 += 1
            if badE0 <= 3:
                print(f"  E0 sanity failure at N={N}, q={q}")
    print(f"[E0] real G(N) passes reflected local test for all even N in [64,2000]: {badE0} failures")

    # ---- (E1) minimal violator
    g_min = [2,10,2,10,2,4,2,10,2,10,2]
    pl50 = primes_upto(50)
    badnr = 0
    for N in range(62, 402, 2):
        ok, q = locally_admissible_nonreflected(N, g_min, pl50)
        if not ok:
            badnr += 1
    print(f"[E1a] minimal violator, NON-reflected test: all even N in [62,400] admissible: {badnr == 0}")

    classes_pass = set()
    for N in range(62, 8002, 2):
        ok, q = locally_admissible_reflected(N, g_min, pl50)
        if ok:
            classes_pass.add(N % 2310)
    print(f"[E1b] minimal violator, REFLECTED test: residue classes mod 2310 admitting it: "
          f"{sorted(classes_pass)}")

    # ---- (E2) k=9 violator
    run = [30,2280]*10
    sep = [2286, 2478, 6, 2478, 2286]
    g9 = run + sep + list(reversed(run))
    assert sum(g9) == 55734 and len(g9) == 45
    res9 = []
    for N in range(55740, 56000, 2):
        ok, q = locally_admissible_reflected(N, g9, pl50)
        if ok:
            res9.append(N)
    print(f"[E2] k=9 violator (n=46, span=55734), REFLECTED: N in [55740,56000] admissible: {res9[:12]}")
    for N in (60000, 10**6, 2**20):
        ok, q = locally_admissible_reflected(N, g9, pl50)
        print(f"     N={N}: reflected-admissible = {ok}" + ("" if ok else f" (fails q={q})"))

    # ---- (E3) k=10 violator
    run10 = [880,1430]*11
    sep10 = [1474, 1680, 6, 1680, 1474]
    g10 = run10 + sep10 + list(reversed(run10))
    assert sum(g10) == 57134
    res10 = []
    for N in range(57140, 57400, 2):
        ok, q = locally_admissible_reflected(N, g10, pl50)
        if ok:
            res10.append(N)
    print(f"[E3] k=10 violator (n=50, span=57134), REFLECTED: N in [57140,57400] admissible: {res10[:12]}")
    for N in (60000, 2**20):
        ok, q = locally_admissible_reflected(N, g10, pl50)
        print(f"     N={N}: reflected-admissible = {ok}" + ("" if ok else f" (fails q={q})"))

    print("verify_runcost done.")

if __name__ == "__main__":
    main()
