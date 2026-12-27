"""Independent checks of claims in compute/REPORT_peaks.md, built on audit_peaks.py."""
import sys, os, collections, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_peaks as ap

ap.PR = ap.sieve(600000)

def chain(N, T=None):
    k = N.bit_length(); TT = k // 5 if T is None else T
    S = ap.G_of(N); out = [len(S)]
    for _ in range(TT):
        S = ap.step_of(S); out.append(len(S))
    return k, TT, out

def main():
    LIMIT = 50000
    fails = []
    for N in range(32, LIMIT + 1, 2):
        bad, sizes = ap.analyse(N)
        if bad:
            fails.append(dict(N=N, t=bad["t"], n=bad["size_S"], m=bad["size_step"]))
    print("independent failures:", len(fails))
    by_t = collections.Counter(f["t"] for f in fails)
    print("by_t:", dict(by_t))
    kinds = collections.Counter()
    for f in fails:
        if f["n"] > 5 * f["m"]:
            kinds[(f["t"], "too_few")] += 1
        if 5 * f["m"] > 2 * f["n"]:
            kinds[(f["t"], "too_many")] += 1
    print("kinds:", dict(kinds))
    total_tf = sum(v for (t, k), v in kinds.items() if k == "too_few")
    total_tm = sum(v for (t, k), v in kinds.items() if k == "too_many")
    print("too_few total", total_tf, "too_many total", total_tm, "m=0 total",
          sum(1 for f in fails if f["m"] == 0))

    # bit-length bins
    bins = [(32, 511), (512, 2047), (2048, 8191), (8192, 32767), (32768, 50000)]
    Fs = set(f["N"] for f in fails)
    for lo, hi in bins:
        base = (hi - lo) // 2 + 1
        nf = sum(1 for N in range(lo, hi + 1, 2) if N in Fs)
        print("bin", lo, hi, "fail/base", nf, base)

    # N=2p stats
    prime = ap.PR
    two_p = [N for N in range(32, LIMIT + 1, 2) if prime[N // 2]]
    print("N=2p base", len(two_p), "fails", sum(1 for N in two_p if N in Fs))
    for t in (0, 1, 2):
        tf = [f for f in fails if f["t"] == t and prime[f["N"] // 2]]
        print(" t", t, "N=2p fails", len(tf), "of", dict(by_t)[t],
              "too_few", sum(1 for f in tf if f["n"] > 5 * f["m"]))
    last2p = max([N for N in two_p if N in Fs], default=None)
    print("last N=2p failure", last2p)

    for d in (3, 5, 7, 105):
        div = [N for N in range(32, LIMIT + 1, 2) if N % d == 0]
        ndiv = [N for N in range(32, LIMIT + 1, 2) if N % d != 0]
        fd = sum(1 for N in div if N in Fs)
        fn = sum(1 for N in ndiv if N in Fs)
        print("d", d, "div fails/base", fd, len(div), "nondiv", fn, len(ndiv))
    for d in (3, 5, 7):
        print("mod", d, [sum(1 for N in range(32, LIMIT + 1, 2) if N % d == r and N in Fs) for r in range(d)])
    print("mod3 base", [sum(1 for N in range(32, LIMIT + 1, 2) if N % 3 == r) for r in range(3)])
    print("t=2 mod3", collections.Counter(f["N"] % 3 for f in fails if f["t"] == 2))
    print("t=2 mod7", collections.Counter(f["N"] % 7 for f in fails if f["t"] == 2))
    print("div by 105 base", sum(1 for N in range(32, LIMIT + 1, 2) if N % 105 == 0))

    # examples / extremes from REPORT
    print("--- chains")
    for N in (412, 644, 1730, 1838, 2398, 4834, 5188, 8656, 18400, 25408, 30446, 31624,
              526166, 540256):
        k, T, cs = chain(N)
        print("N", N, "k", k, "T", T, "chain", cs,
              "ratios", [round(cs[i + 1] / cs[i], 6) for i in range(len(cs) - 1)])

if __name__ == "__main__":
    main()
