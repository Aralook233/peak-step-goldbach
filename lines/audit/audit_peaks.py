"""Independent audit of L-goldbach-hpe18v-peaks finite behaviour.

Definitions transcribed directly from prepare_hpe.json:

  k  = 1 + Nat.log 2 N                     (number of binary digits for N>=2)
  G  = {p in Icc 3 (N-3) : p prime and N-p prime}
  adj a b  <=>  a<b and no x in S has a<x<b   (b immediate successor of a in S)
  step S = { b in S : exists a,c,d in S, adj a b and adj b c and adj c d
                       and b-a < c-b and d-c < c-b }
  S_t = step^[t] G,   t < floor(k/5)
  good t: 0 < |S_t| and |S_t| <= 5*|S_{t+1}| and 5*|S_{t+1}| <= 2*|S_t|
  N is a failure if some t < floor(k/5) is not good.
"""
import json, sys

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 50000

def sieve(n):
    bs = bytearray(b"\x01") * (n + 1)
    bs[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if bs[i]:
            bs[i*i::i] = b"\x00" * (((n - i*i) // i) + 1)
        i += 1
    return bs

PR = sieve(LIMIT + 10)

def G_of(N):
    # Finset.Icc 3 (N-3) filtered by p prime and N-p prime
    return [p for p in range(3, N - 2) if PR[p] and PR[N - p]]

def step_of(S):
    # S ascending list. b=s[i] is a left endpoint of an interior gap held
    # by four consecutive elements a=s[i-1] < b=s[i] < c=s[i+1] < d=s[i+2].
    # adj a b  <=> consecutive in S.  Peak: b-a < c-b and d-c < c-b.
    m = len(S)
    out = []
    for i in range(1, m - 2):
        a, b, c, d = S[i-1], S[i], S[i+1], S[i+2]
        g1, g2, g3 = b - a, c - b, d - c
        if g1 < g2 and g3 < g2:
            out.append(b)
    return out

def analyse(N, trace=False):
    """Return None if N is good for all t, else dict describing first bad t."""
    k = N.bit_length()          # == 1 + floor(log2 N)
    T = k // 5
    S = G_of(N)
    sizes = [len(S)]
    bad = None
    for t in range(T):
        Sn = step_of(S)
        sizes.append(len(Sn))
        good = (len(S) > 0 and len(S) <= 5 * len(Sn) and 5 * len(Sn) <= 2 * len(S))
        if not good and bad is None:
            bad = dict(N=N, t=t, k=k, T=T, size_S=len(S), size_step=len(Sn),
                       nonempty=len(S) > 0,
                       lower=len(S) <= 5 * len(Sn),
                       upper=5 * len(Sn) <= 2 * len(S),
                       S=S[:20] if trace else None)
        S = Sn
        if len(S) == 0:
            # further steps stay empty, but the first empty S as *input* is caught
            # at the next t if t+1<T; fill remaining sizes with 0.
            if bad is None and t + 1 < T:
                # S_t (empty) is input for t; it was good iff 0<|S| fails
                sizes.extend([0] * (T - len(sizes) + 1))
                bad = dict(N=N, t=t + 1, k=k, T=T, size_S=0, size_step=0,
                           nonempty=False, lower=True, upper=True, S=[])
            break
    return bad, sizes

def main():
    fails = []
    min_ok = {}
    for N in range(32, LIMIT + 1, 2):
        bad, sizes = analyse(N)
        if bad:
            fails.append(dict(N=N, **{k: v for k, v in bad.items() if k != "N"}))
    print("limit", LIMIT, "even N considered", len(range(32, LIMIT + 1, 2)))
    print("number of failing N:", len(fails))
    if fails:
        print("first 20 failures:", fails[:20])
        print("last 10 failures:", fails[-10:])
        last = fails[-1]["N"]
        bad, sizes = analyse(31624, trace=True)
        print("failing N values tail:", [f["N"] for f in fails[-10:]])
    # detail of the claimed last failure
    for N in (31624,):
        k = N.bit_length(); T = k // 5
        S = G_of(N)
        print(f"\nN={N} k={k} floor(k/5)={T} |G|={len(S)}")
        for t in range(T + 1):
            Snext = step_of(S)
            print(f"  t={t} |S_t|={len(S)} |step S_t|={len(Snext)} "
                  f"good_nonempty={len(S)>0} "
                  f"|S|<=5|st|={len(S)<=5*len(Snext)} 5|st|<=2|S|={5*len(Snext)<=2*len(S)}")
            if t == T:
                break
            S = Snext
        print("  S_2 (first 60):", S[:60])
    # Also report all even N in [32, LIMIT] where the t=0 nonemptiness itself fails
    emptyG = [N for N in range(32, LIMIT + 1, 2) if not G_of(N)]
    print("N in [32,LIMIT] with G empty:", emptyG[:50], "count", len(emptyG))

if __name__ == "__main__":
    main()
