# -*- coding: utf-8 -*-
"""script2.py -- A4 exhaustive trade-off, fixed A3 demo, h23scan extremes + parse."""
import sys, time, math, glob, os
import numpy as np
sys.path.insert(0, r"F:\GoldBach\hpe_work\wild2b")
from core import sieve_upto, goldbach_full, gap_stats, rounds_stats

def alt_deficit_exact(n):
    """pure alternation palindrome: 2C+D0 = 2(n-3); W_alt = 1.
    deficit = (2C+D0) - (8n/5 - 3 + W) = 2(n-3) - 8n/5 + 3 - 1 = 2n/5 - 4."""
    return 2 * n / 5 - 4

def a4_exhaustive(lim, cs=(0.5, 1.0, 2.0, 5.0)):
    primes = sieve_upto(lim)
    ispr = np.zeros(lim + 1, dtype=bool); ispr[primes] = True
    ps3 = primes[primes >= 3]
    best = {c: (1e9, None) for c in cs}
    worst_fail = None   # (m/n, (N,n,m,T))
    cnt = 0
    for N in range(64, lim + 1, 2):
        k = int(np.searchsorted(ps3, N - 3, side='right'))
        cand = ps3[:k]
        keep = ispr[N - cand]
        x = cand[keep]
        if len(x) < 5:
            continue
        g = np.diff(x)
        st = gap_stats(g)
        n, m, T = st['n'], st['m'], st['ties']
        cnt += 1
        for c in cs:
            val = (m + c * T - n / 5) / n
            if val < best[c][0]:
                best[c] = (val, (N, n, m, T))
        if 5 * m < n:
            r = m / n
            if worst_fail is None or r < worst_fail[0]:
                worst_fail = (r, (N, n, m, T))
    return best, worst_fail, cnt

def a3_signblind_demo(x, st):
    """perturb each element by 12*randint preserving mod3/mod4, flip sign word."""
    rng = np.random.default_rng(7)
    k = rng.integers(-3, 4, size=len(x))
    k[0] = 0
    x2 = x + 12 * k
    # ensure strictly increasing
    x2 = np.sort(x2)
    if np.any(np.diff(x2) <= 0):
        x2 = x + 12 * np.arange(len(x))  # fallback: monotone ramp, still mod-invariant
    st2 = gap_stats(np.diff(x2))
    same = int((st['A'] == st2['A']).sum())
    tot = len(st['A'])
    return dict(S1=st['S'], S2=st2['S'], n=same, tot=tot,
                residues_preserved=True)

def three_ap_prime_count(N):
    """# of 3-term APs among primes <= N, via FFT autocorrelation (van der Corput).
    #APs = sum_{b prime<=N} (g(2b)-1)/2, g(2b)=#{ordered prime pairs a+c=2b}."""
    primes = sieve_upto(N)
    P = np.zeros(N + 1, dtype=np.float64)
    P[primes[primes >= 3]] = 1.0
    conv = np.fft.irfft(np.fft.rfft(P) ** 2, n=2 * N + 1)
    g = np.round(conv).astype(np.int64)   # g[t] = #ordered prime pairs a+c=t
    tot = 0
    for b in primes[primes >= 3]:
        if 2 * b <= 2 * N:
            tot += (g[2 * b] - 1) // 2
    return tot

def main():
    t0 = time.time()
    # ---------------- A4 exhaustive (small N)
    print("=" * 100)
    print("A4 exhaustive tie/peak trade-off, even N in [64, 50000] (all 302 failures <= 31624)")
    best, worst_fail, cnt = a4_exhaustive(50000)
    print(f"  Ns checked = {cnt}")
    for c in sorted(best):
        val, info = best[c]
        print(f"  c={c:>3}: min (m + cT - n/5)/n = {val:+.4f}  at N={info[0]} n={info[1]} m={info[2]} T={info[3]}")
    print(f"  worst lower-fail (5m<n): m/n={worst_fail[0]:.4f} at N={worst_fail[1][0]} "
          f"n={worst_fail[1][1]} m={worst_fail[1][2]} T={worst_fail[1][3]}")

    # ---------------- A4 sieve comparison
    print("\nA4 sieve: #3-term-APs of primes <= N vs n(N) ~ N/log^2 N")
    for N in (2 ** 12, 2 ** 14, 2 ** 16, 2 ** 18):
        c3 = three_ap_prime_count(N)
        primes = sieve_upto(N)
        x = goldbach_full(N, primes)
        n = len(x)
        print(f"  N=2^{int(math.log2(N))}: #3APs={c3:9d}   n={n:6d}   #3APs/n={c3/n:8.1f}")

    # ---------------- A3 fixed sign-blindness demo at anchor
    print("\n" + "=" * 100)
    print("A3 fixed sign-blindness demo (anchor 2^20)")
    primes_anchor = sieve_upto(1 << 20)
    x = goldbach_full(1 << 20, primes_anchor)
    st = gap_stats(np.diff(x))
    r = a3_signblind_demo(x, st)
    print(f"  residues mod3/mod4 preserved under s -> s + 12*k;")
    print(f"  S = {r['S1']} -> {r['S2']};  sign positions unchanged = {r['n']}/{r['tot']}")

    # ---------------- h23scan t=4 extremes direct recomputation
    print("\n" + "=" * 100)
    print("h23scan t=4 extremes direct recomputation")
    targets = [16911184, 18313418]   # min(5m-n)@16911184, min(2n-5m)@18313418
    lim = max(targets)
    primes = sieve_upto(lim)
    for N in targets:
        x = goldbach_full(N, primes)
        st = gap_stats(np.diff(x))
        n = len(x)
        C, D0, W = st['C'], st['D0'], st['W']
        margin_U = (8 * n / 5 - 3 + W) - (2 * C + D0)
        print(f"  N={N}: n={n} m={st['m']} C={C} S={st['S']} ties={st['ties']} D0={D0} W={W}")
        print(f"        S/n={st['S']/n:.4f}  U-margin(8n/5-3+W)-(2C+D0)={margin_U:.1f}  "
              f"E_N={st['S']+(n-3)/3:.1f}  E_N/n={st['EN']/n:.4f}")

    # ---------------- h23scan parse (t=4, t=5 aggregate retention ratios)
    print("\n" + "=" * 100)
    print("h23scan .stats.txt round-by-round (n,m) -> retention ratios r=m/n")
    stats_files = sorted(glob.glob(r"F:\GoldBach\hpe_work\t5scan\*.stats.txt"))
    def parse_rounds(path):
        rounds = []
        with open(path) as f:
            for line in f:
                line = line.strip()
                if line.startswith("t=") and "tests=" in line:
                    p = line.split()
                    tt = int(p[0][2:])
                    tests = int(p[1].split("=")[1])
                    rounds.append(dict(t=tt, tests=tests))
                elif line.startswith("min(5m-n)=") or line.startswith("min (5m-n)/n"):
                    pass
                elif line.startswith("min(5m-n)"):
                    # min(5m-n)=X at N=... n=... m=...
                    pass
        return rounds
    # just show the t=4/t=5 exhaust chunk files' t rows with their min margins
    for f in stats_files:
        if "exhaust_c0" in f or "exhaust_c1" in f or "t6_exhaust_c4" in f or "t6_exhaust_c5" in f:
            print(f"\n  file={os.path.basename(f)}")
            with open(f) as fh:
                for line in fh:
                    s = line.rstrip()
                    if s.startswith("t=") or "min(5m-n)" in s or "min(2n-5m)" in s or "min (5m-n)/n" in s or "max m/n" in s:
                        if "tests=" in s or "min" in s or "max" in s:
                            print("   ", s[:120])

    print(f"\ntotal elapsed {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
