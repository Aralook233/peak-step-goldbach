# verify_final.py
# (1) extended half-line upper-wall census + diagnostics at the 4 failures
# (2) real-window structure at 2^20 (min span, gap congruence mod 6)
# (3) reflected singular-series sum over the mod-6 lattice (honest C_s')
# (4) pure-alternation violators k=5..10: reflected residue classes + smallest N
# (5) n=12 violator family: reflected coverage of N mod 2310

import math
from itertools import product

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

def prefix_offsets(gaps):
    offs = [0]; s = 0
    for g in gaps:
        s += g; offs.append(s)
    return offs

def q_test(N, offs, q):
    bad = {(-x) % q for x in offs} | {(N - x) % q for x in offs}
    if len(bad) < q:
        return True
    for x in offs:
        t = q - x
        if t < 0:
            continue
        if sum(1 for y in offs if (t + y) % q == 0) == 1:
            mx = [y for y in offs if (N - t - y) % q == 0]
            if len(mx) == 0 or (len(mx) == 1 and N - t - mx[0] == q):
                return True
    return False

def allowed_classes(gaps, q):
    offs = prefix_offsets(gaps)
    return {N0 for N0 in range(q) if q_test(N0, offs, q)}

def crt_min(allowed_by_q, span, maxN):
    # allowed_by_q: dict q -> set of residues mod q (all primes <= n), q=2 included
    mods = sorted(allowed_by_q.keys())
    if any(len(allowed_by_q[q]) == 0 for q in mods):
        return None, 0  # dead
    M = 1
    for q in mods:
        M *= q
    best = None
    total = 1
    for q in mods:
        total *= len(allowed_by_q[q])
    if total > 200000:
        return None, total  # too many to enumerate
    for combo in product(*[sorted(allowed_by_q[q]) for q in mods]):
        # CRT: N = r_q mod q
        N = 0
        for q, r in zip(mods, combo):
            Mq = M // q
            inv = pow(Mq, -1, q)
            N = (N + r * Mq * inv) % M
        if N >= span + 6 and N <= maxN and (best is None or N < best):
            best = N
    return best, total

def G_of(N, plist, isp):
    half = N // 2
    g = []
    for p in plist:
        if p > half:
            break
        if isp[N - p]:
            g.append(p)
    return g

def main():
    # ---- (1) extended census to 60000 + diagnostics
    NMAX = 60000
    isp = sieve_upto(NMAX)
    plist = [i for i in range(NMAX + 1) if isp[i]]
    fails = []
    for N in range(64, NMAX + 1, 2):
        g = G_of(N, plist, isp)
        n = len(g)
        if n < 6:
            continue
        gaps = [g[i+1]-g[i] for i in range(n-1)]
        peaks = [j for j in range(1, n-2) if gaps[j-1] < gaps[j] > gaps[j+1]]
        m = len(peaks)
        if 5*m > 2*n:
            fails.append(N)
    print(f"[1] half-line upper-wall failures (5m>2n) for even N in [64,{NMAX}]: {fails}")
    for N in (644, 1658, 4834, 5188):
        g = G_of(N, plist, isp)
        n = len(g); gaps = [g[i+1]-g[i] for i in range(n-1)]
        peaks = [j for j in range(1, n-2) if gaps[j-1] < gaps[j] > gaps[j+1]]
        m = len(peaks); pk = set(peaks)
        c = sum(1 for j in peaks if j-2 not in pk)
        b = sum(1 for j in range(n-5) if gaps[j] < gaps[j+1] > gaps[j+2] < gaps[j+3] > gaps[j+4])
        print(f"     N={N}: n={n}, m={m}, c={c}, b={b}, 5m={5*m} vs 2n={2*n}, "
              f"2n/5-c={2*n/5-c:.2f}, b>{2*n/5-c}: {b > 2*n/5 - c}")

    # ---- (2) real-window structure at 2^20 (N = 2^20 = 1 mod 3)
    N = 2**20
    isp2 = sieve_upto(N)
    pl2 = [i for i in range(N // 2 + 2) if isp2[i]]
    g = G_of(N, pl2, isp2)
    n = len(g); gaps = [g[i+1]-g[i] for i in range(n-1)]
    wins = []
    for j in range(n-5):
        if gaps[j] < gaps[j+1] > gaps[j+2] < gaps[j+3] > gaps[j+4]:
            wins.append(gaps[j:j+5])
    allmod6 = all(all(gg % 6 == 0 for gg in w) for w in wins)
    minspan = min(sum(w) for w in wins)
    print(f"[2] N=2^20: {len(wins)} windows, all gaps ==0 mod 6: {allmod6}, min window span = {minspan}")

    # ---- (3) reflected singular-series sum over mod-6 lattice
    pl500 = primes_upto(500)
    def sing(N, offs):
        S = 1.0
        for p in pl500:
            if p == 2:
                nu = 1
            else:
                nu = len({(-h) % p for h in offs} | {(N - h) % p for h in offs})
            if nu >= p:
                return 0.0
            S *= (1.0 - nu / p) * (1.0 - 1.0 / p) ** (-12)
        return S
    for H in (200, 300):
        tot = 0.0; cnt = 0; cnt_pos = 0
        for g1 in range(6, H - 24, 6):
            for g2 in range(6, H - 18, 6):
                for g3 in range(6, H - 12, 6):
                    for g4 in range(6, H - 6, 6):
                        for g5 in range(6, H, 6):
                            ssum = g1+g2+g3+g4+g5
                            if ssum > H:
                                continue
                            if not (g1 < g2 and g2 > g3 and g3 < g4 and g4 > g5):
                                continue
                            offs = [0, g1, g1+g2, g1+g2+g3, g1+g2+g3+g4, ssum]
                            S = sing(N, offs)
                            tot += S; cnt += 1
                            if S > 0:
                                cnt_pos += 1
        print(f"[3] mod-6-lattice zigzag shapes span<=H={H}: {cnt} shapes ({cnt_pos} admissible), "
              f"sum(S)={tot:.4e},  C_s' = sum(S)/H^5 = {tot/H**5:.5f}")

    # ---- (4) pure-alternation violators k=5..10 (min-span (a,b) from cover table)
    alts = {5: (14,16), 6: (2,208), 7: (2,208), 8: (22,188), 9: (22,188), 10: (30,2280)}
    pl60 = primes_upto(60)
    for k in (5,6,7,8,9,10):
        a, b = alts[k]
        gaps = [a,b]*k + [a]
        n = 2*k + 2
        span = sum(gaps)
        allowed = {}
        for q in pl60:
            if q > n:
                break
            allowed[q] = allowed_classes(gaps, q)
        dead = any(len(v) == 0 for v in allowed.values())
        if dead:
            deadq = [q for q, v in allowed.items() if len(v) == 0]
            print(f"[4] k={k} (a,b)=({a},{b}) span={span}: REFLECTED-DEAD at q={deadq}")
        else:
            best, total = crt_min(allowed, span, 10**9)
            print(f"[4] k={k} (a,b)=({a},{b}) span={span}: allowed N classes = {total} "
                  f"mod {math.prod(allowed)}, smallest admissible N = {best}")

    # ---- (5) n=12 violator family (a,b,c): reflected coverage of N mod 2310
    # gaps = [a,b,a,b,a,c,a,b,a,b,a], violator iff b>a and c>a (5m-2n=+1)
    cov = set()
    for a in range(2, 32, 2):
        for b in range(a+2, 52, 2):
            for c in range(a+2, 202, 2):
                gaps = [a,b,a,b,a,c,a,b,a,b,a]
                span = 6*a + 4*b + c
                if span > 200:
                    continue
                allowed = {}
                ok = True
                for q in pl60:
                    if q > 12:
                        break
                    al = allowed_classes(gaps, q)
                    if len(al) == 0:
                        ok = False; break
                    allowed[q] = al
                if not ok:
                    continue
                # combine mod 2310 (q = 2,3,5,7,11)
                best, total = crt_min(allowed, span, 4000)
                if best is not None:
                    cov.add(best % 2310)
    print(f"[5] n=12 violator family (span<=200): covers {len(cov)} even classes mod 2310: "
          f"{sorted(cov)[:20]} ...")

    print("verify_final done.")

if __name__ == "__main__":
    main()
