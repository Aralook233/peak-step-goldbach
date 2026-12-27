"""Adversarial residue-class probes on ACTUAL G(N).

Part 1 (exhaustive): all even N in [31626, 2e7) with N % 30030 in
{11440, 3432, 8176} (11440/3432 = t=0 extreme classes of the maximal
sifted model mod 30030; 8176 = the single class violating first at t=2
in the cyclic model).  All rounds; report failures and worst margins.

Part 2 (samples at 1e8): classes {11440, 3432, 8176, 2 mod 30} and N=2p;
all rounds; report worst margins.

Part 3: primes-only dynamics: desk step on {odd primes <= N} for
N = 2^26, 2^28: ratios per round vs the [1/5, 2/5] window.
"""
import numpy as np
import time

def sieve_upto(M):
    s = np.ones(M + 1, dtype=bool)
    s[0:2] = False
    for i in range(2, int(M ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return s

def rounds_of(S, Tmax):
    """Run step iterations; return per-round (n, m, ratio) and fail info."""
    out = []
    S = np.asarray(S, dtype=np.int64)
    for t in range(Tmax):
        n = len(S)
        if n == 0:
            out.append((n, 0, None))
            return out, t, "empty"
        g = np.diff(S)
        if len(g) < 3:
            m = 0
        else:
            m = int(((g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])).sum())
        out.append((n, m, m / n if n else None))
        if 5 * m < n:
            return out, t, "lower"
        if 5 * m > 2 * n:
            return out, t, "upper"
        if len(g) < 3:
            return out, t + 1, "empty"
        pk = (g[1:-1] > g[:-2]) & (g[1:-1] > g[2:])
        S = S[1:-2][pk]
    return out, None, "pass"

def probe(Ns, label, P):
    fails = []
    margins = {}
    for N in Ns:
        idx = np.arange(3, N - 2, dtype=np.int64)
        S = idx[P[idx] & P[N - idx]]
        Tmax = (1 + N.bit_length()) // 5
        out, t, kind = rounds_of(S, Tmax)
        if t is not None:
            fails.append((N, t, kind, out[-1][0], out[-1][1] if len(out) > 1 else out[-1][1]))
        for tt, (n, m, r) in enumerate(out):
            if m is not None and n:
                up = 5 * m - n
                dn = 2 * n - 5 * m
                key = tt
                if key not in margins or min(up, dn) < margins[key][0]:
                    margins[key] = (min(up, dn), up, dn, N, n, m)
    print(f"[{label}] {len(Ns)} N: failures={len(fails)}")
    for f in fails[:10]:
        print("   FAIL", f)
    for tt in sorted(margins):
        mn, up, dn, N, n, m = margins[tt]
        print(f"   t={tt}: min margin {mn} (up={up}, dn={dn}) at N={N} n={n} m={m}")

t0 = time.time()
M2 = 20_000_000
P = sieve_upto(M2)
print(f"sieve to {M2} in {time.time()-t0:.1f}s")
t0 = time.time()
for c in (11440, 3432, 8176):
    Ns = list(range(c if c % 2 == 0 else c + 30030, M2 + 1, 30030))
    Ns = [N for N in Ns if N % 2 == 0 and N >= 31626]
    probe(Ns, f"exhaustive c={c} mod 30030", P)
print(f"part1 done in {time.time()-t0:.1f}s")

t0 = time.time()
M8 = 100_000_000
P8 = sieve_upto(M8)
print(f"sieve to {M8} in {time.time()-t0:.1f}s")
t0 = time.time()
rng = np.random.default_rng(20261220)
for c in (11440, 3432, 8176):
    cand = [N for N in range(2**24, M8, 2) if N % 30030 == c]
    pick = [cand[i] for i in rng.choice(len(cand), size=30, replace=False)]
    probe(pick, f"samples c={c} mod 30030", P8)
cand2 = [N for N in range(2**24, M8, 2) if N % 30 == 2]
pick2 = [cand2[i] for i in rng.choice(len(cand2), size=30, replace=False)]
probe(pick2, "samples N=2 mod 30", P8)
# N = 2p
pvals = [i for i in range(3 * 10**7, 5 * 10**7) if P8[i]]
pickp = [2 * int(pvals[i]) for i in rng.choice(len(pvals), size=30, replace=False)]
probe(pickp, "samples N=2p (p in [3e7,5e7])", P8)
print(f"part2 done in {time.time()-t0:.1f}s")

# Part 3: primes-only dynamics
for NN in (2**26, 2**28):
    t0 = time.time()
    Pm = sieve_upto(NN)
    S = np.nonzero(Pm[3:NN - 2])[0] + 3
    Tmax = (1 + NN.bit_length()) // 5
    out, t, kind = rounds_of(S, Tmax)
    ratios = [f"{r:.4f}" if r is not None else "-" for (n, m, r) in out]
    print(f"primes-only N=2^{NN.bit_length()-1}: n0={out[0][0]}, rounds {len(out)}, "
          f"ratios {ratios}, first fail: {t} ({kind})")
    del Pm
