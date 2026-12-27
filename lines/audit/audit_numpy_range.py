"""Independent numpy re-scan of the frozen peaks statement for even N in [32, X].
Second independent implementation behind pure-Python audit_peaks.py.
Usage: python audit_numpy_range.py [X]
"""
import sys, json, time
import numpy as np

X = int(sys.argv[1]) if len(sys.argv) > 1 else 200000

def sieve(n):
    a = np.ones(n + 1, dtype=bool)
    a[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if a[i]:
            a[i*i::i] = False
    return a

def step(S):
    n = len(S)
    if n < 4:
        return S[:0]
    g = S[1:] - S[:-1]
    # peak gap index i (0-based gap, 1..n-3): g[i] > g[i-1] and g[i] > g[i+1]
    # retained point is left endpoint S[i].
    idx = np.nonzero((g[1:-1] > g[:-2]) & (g[1:-1] > g[2:]))[0] + 1
    return S[idx]

def main():
    t0 = time.time()
    isp = sieve(X)
    fails = []
    rounds = 0
    for N in range(32, X + 1, 2):
        rr = isp[3:N-2:2]              # p = 3,5,...,N-3
        ll = isp[N-3:2:-2]             # N-p = N-3, N-5, ..., 3
        assert len(rr) == len(ll)
        S = (3 + 2 * np.nonzero(rr & ll)[0]).astype(np.int64)
        if N <= 2000:
            assert len(S) == len(set(S.tolist())) and all(S[i] < S[i+1] for i in range(len(S)-1))
        m0 = len(S)
        T = N.bit_length() // 5         # floor((1+floor log2 N)/5)
        Sn = S
        for t in range(T):
            rounds += 1
            n = len(Sn)
            Sc = step(Sn)
            m = len(Sc)
            ok = (n > 0) and (n <= 5 * m) and (5 * m <= 2 * n)
            if not ok:
                fails.append((N, t, n, m))
                break
            Sn = Sc
    # Compare with pure-Python results stored by audit_peaks when available
    print("X", X, "time %.2fs" % (time.time() - t0), "rounds", rounds)
    print("num failing N", len(fails))
    print("by t", {t: sum(1 for f in fails if f[1] == t) for t in range(8)})
    print("last", fails[-1] if fails else None)
    print("max failing N", max([f[0] for f in fails], default=None))
    with open(r"F:\GoldBach\hpe_work\audit\audit_numpy_%d.json" % X, "w") as fh:
        json.dump({"X": X, "rounds": rounds, "failures": fails}, fh)

if __name__ == "__main__":
    main()
