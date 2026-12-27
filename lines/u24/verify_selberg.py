# verify_selberg.py
# Lemma 1 checks: uniform reflected 12-prime Selberg upper bound
# (A) nu(p) formula exactness:  nu(p) = |{-h_j mod p} U {N-h_j mod p}|
#     equals #{t mod p : P(t)=prod_j (t+h_j)(N-t-h_j) = 0 mod p}
# (B) |A_d| = nu(d)*N/d + O(nu(d))  for composite d (nu(d) same union formula)
# (C) W(H;N) vs Selberg bound consistency on small N (ratio should be << 1)
# All counts exact, no asymptotics assumed.

import math
import random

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

def nu_formula(p, N, offs):
    return len({(-h) % p for h in offs} | {(N - h) % p for h in offs})

def nu_direct(p, N, offs):
    cnt = 0
    for t in range(p):
        for h in offs:
            if (t + h) % p == 0 or (N - t - h) % p == 0:
                cnt += 1
                break
    return cnt

def count_Ad(d, N, offs):
    cnt = 0
    for t in range(1, N + 1):
        for h in offs:
            if (t + h) % d == 0 or (N - t - h) % d == 0:
                cnt += 1
                break
    return cnt

def singular_series(N, offs, plist, maxp=500):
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

C12 = 2**12 * math.factorial(12)   # classical Selberg constant for k=12

def main():
    plist = primes_upto(200)
    random.seed(20261221)

    # ---- (A) nu(p) exactness, 200 random reflected patterns, all p <= 97
    mism = 0; cases = 0
    for _ in range(200):
        N = 2 * random.randint(30, 500)
        g = sorted(random.sample(range(2, 60, 2), 5))
        offs = [0]
        s = 0
        for x in g:
            s += x; offs.append(s)
        for p in plist:
            if p > 97: break
            cases += 1
            if nu_formula(p, N, offs) != nu_direct(p, N, offs):
                mism += 1
    print(f"[A] nu(p) formula vs direct count: {cases} cases, {mism} mismatches")

    # ---- (B) |A_d| = nu(d)N/d + O(nu(d)) for composite d
    mism = 0; cases = 0; worst = 0.0
    dlist = [d for d in range(2, 301) if all(d % (q*q) != 0 for q in (2,3,5,7,11))]
    for _ in range(60):
        N = 2 * random.randint(30, 500)
        g = sorted(random.sample(range(2, 60, 2), 5))
        offs = [0]
        s = 0
        for x in g:
            s += x; offs.append(s)
        for d in dlist:
            cases += 1
            nu = len({(-h) % d for h in offs} | {(N - h) % d for h in offs})
            c = count_Ad(d, N, offs)
            err = abs(c - nu * N / d)
            worst = max(worst, err / max(nu, 1))
            if err > nu + 1e-9:
                mism += 1
    print(f"[B] |A_d| = nu(d)N/d + O(nu(d)): {cases} cases, {mism} mismatches, worst |r_d|/nu = {worst:.3f}")

    # ---- (C) W(H;N) vs Selberg bound, exhaustive small N (zigzag patterns)
    maxr = 0.0; wpos = 0; total = 0
    for N in (60, 100, 160, 240):
        smax = min(N // 4, 48)
        isp = sieve_upto(N + 200)
        lnN = math.log(N)
        for g1 in range(2, smax - 6, 2):
            for g2 in range(g1 + 2, smax - 4, 2):
                for g3 in range(2, min(g2, smax - 2), 2):
                    for g4 in range(g3 + 2, smax, 2):
                        for g5 in range(2, min(g4, smax), 2):
                            ssum = g1+g2+g3+g4+g5
                            if ssum > smax: continue
                            if not (g2 > g3 and g4 > g5): continue
                            offs = [0, g1, g1+g2, g1+g2+g3, g1+g2+g3+g4, ssum]
                            h5 = ssum
                            W = 0
                            for t in range(1, N // 2 + 1):
                                ok = True
                                for h in offs:
                                    x = t + h; y = N - t - h
                                    if not (x < N + 200 and y >= 2 and isp[x] and isp[y]):
                                        ok = False; break
                                if ok:
                                    W += 1
                            total += 1
                            if W > 0:
                                wpos += 1
                                S = singular_series(N, offs, plist, maxp=200)
                                if S > 0:
                                    B = C12 * S * N * (math.log(2*h5+3)) ** 12 / (lnN ** 24)
                                    r = W / B
                                    maxr = max(maxr, r)
    print(f"[C] W vs Selberg bound: {total} zigzag patterns over N in {{60,100,160,240}}, "
          f"{wpos} with W>0, max ratio r = W/B = {maxr:.3e}  (B with C12 = 2^12*12!)")

    # ---- (C2) spot: window offsets of the minimal violator (2,10,2,10,2)
    for N in (1000, 10000, 100000):
        offs = [0, 2, 12, 14, 24, 26]
        S = singular_series(N, offs, plist, maxp=500)
        lnN = math.log(N)
        B = C12 * S * N * (math.log(2*26+3)) ** 12 / (lnN ** 24)
        print(f"[C2] window (2,10,2,10,2) at N={N}: S = {S:.1f}, Selberg allowance B = {B:.4e}")

    print("verify_selberg done.")

if __name__ == "__main__":
    main()
