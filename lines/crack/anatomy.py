# -*- coding: utf-8 -*-
"""hpe-crack: interior anatomy of the within-N reflected binary correlation rho_N(d).

rho_N(d) = #{s : s, s+d, N-s, N-s-d all prime}
         = |G(N) ∩ (G(N) - d)|   (d-fold self-intersection of the Goldbach set)
         = autocorrelation of 1_G at lag d.

Deliverables:
  * rho_N(d) histogram over d  (total mass = n(n-1)/2, NOT n-1 -- correction to l2prob)
  * consecutive gap profile g(d)  (total mass = n-1)
  * singular series S(N,d) = prod_p (1 - nu_p/p)(1 - 1/p)^{-4}, nu_p = #{0,-d,N,N-d} mod p
  * b(N) = #5-gap alternation windows (+-+-), and b/n vs 2/15 vs 1/15
  * where windows sit inside the rho_N histogram
"""
import numpy as np
import math, sys

def sieve(n):
    if n < 2:
        return np.zeros(0, dtype=np.int64)
    s = bytearray([1])*(n+1)
    s[0] = s[1] = 0
    for i in range(2, int(n**0.5)+1):
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
    return np.array([i for i in range(2, n+1) if s[i]], dtype=np.int64)

def primes_list(n):
    if n < 2:
        return []
    s = bytearray([1])*(n+1)
    s[0] = s[1] = 0
    for i in range(2, int(n**0.5)+1):
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(2, n+1) if s[i]]

def gset_and_isG(N):
    """Return sorted G(N) list and boolean isG array (length N+1)."""
    isprime = bytearray([1])*(N+1)
    isprime[0] = isprime[1] = 0
    for i in range(2, int(N**0.5)+1):
        if isprime[i]:
            isprime[i*i::i] = bytearray(len(isprime[i*i::i]))
    isG = np.zeros(N+1, dtype=bool)
    for a in range(3, N-2):  # a prime and N-a prime
        if isprime[a] and isprime[N-a]:
            isG[a] = True
    G = np.nonzero(isG)[0].astype(np.int64)
    return G, isG

def rho_hist(isG):
    """rho_N(d) for all d via linear autocorrelation (FFT, zero-padded)."""
    x = isG.astype(np.float64)
    n = len(x)
    pad = 2*n
    f = np.fft.rfft(x, n=pad)
    ac = np.fft.irfft(f*np.conj(f), n=pad)  # ac[d] = sum_a x[a]x[a+d], valid d < n
    return ac[:n]

def singular_series(N, d, primes):
    """S(N,d) = prod_p (1 - nu_p/p)(1 - 1/p)^{-4}, nu_p = #distinct {0,-d,N,N-d} mod p."""
    val = 1.0
    for p in primes:
        r0 = 0
        r1 = (-d) % p
        r2 = N % p
        r3 = (N - d) % p
        nu = len({r0, r1, r2, r3})
        local = (1.0 - nu/p) * ((1.0 - 1.0/p) ** -4)
        val *= local
    return val

def analyze(N, primes):
    G, isG = gset_and_isG(N)
    n = len(G)
    rho = rho_hist(isG)
    # total mass over d>0
    total_all = sum(int(round(rho[d])) for d in range(1, N+1))
    total_pairs = n*(n-1)//2
    # consecutive gap profile
    gaps = (G[1:] - G[:-1]).astype(np.int64)
    from collections import Counter
    gprof = Counter(gaps.tolist())
    # alternation windows (5-gap +-+-)
    g = gaps
    dcurv = g[1:] - g[:-1]  # d_i = g_i - g_{i-1}, length n-2
    a = np.sign(dcurv).astype(np.int64)  # +1,-1,0
    L = len(a)
    b5pp = sum(1 for j in range(L-3) if a[j]>0 and a[j+1]<0 and a[j+2]>0 and a[j+3]<0)
    b5vp = sum(1 for j in range(L-3) if a[j]<0 and a[j+1]>0 and a[j+2]<0 and a[j+3]>0)
    b5 = b5pp + b5vp
    m  = sum(1 for j in range(L-1) if a[j]>0 and a[j+1]<0)
    # where windows sit: collect the 5 gap values of each +-+- window
    window_gaps = []
    for j in range(L-3):
        if a[j]>0 and a[j+1]<0 and a[j+2]>0 and a[j+3]<0:
            window_gaps.append((int(g[j]), int(g[j+1]), int(g[j+2]), int(g[j+3]), int(g[j+4])))
    # rho at those gap values
    win_rho = []
    for wg in window_gaps:
        vals = [int(round(rho[dv])) for dv in wg]
        win_rho.append(vals)
    return dict(N=N, n=n, rho=rho, total_all=total_all, total_pairs=total_pairs,
                gaps=gaps, gprof=gprof, b5=b5, b5pp=b5pp, b5vp=b5vp, m=m,
                window_gaps=window_gaps, win_rho=win_rho, G=G)

if __name__ == "__main__":
    Ns = [2**16, 2**17, 2**18, 2**19, 2**20]
    primes = primes_list(2**20)  # enough for singular series at all N<=2^20
    for N in Ns:
        r = analyze(N, primes)
        n = r['n']
        rho = r['rho']
        # support and top gaps of rho
        dvals = [(d, int(round(rho[d]))) for d in range(2, N+1, 2) if rho[d] > 0.5]
        dvals.sort(key=lambda x: -x[1])
        top = dvals[:8]
        supp = len(dvals)
        mx = dvals[0][1] if dvals else 0
        # gap profile stats
        gprof = r['gprof']
        mean_gap = r['G'][-1]-r['G'][0] if n>1 else 0
        # singular series at a few d
        dset = [2,4,6,8,10,12,18,30,60,90]
        if top:
            dset += [t[0] for t in top[:3]]
        Sd = {}
        logN = math.log(N)
        for d in sorted(set(dset)):
            if d >= N: continue
            Sd[d] = singular_series(N, d, primes)
        print(f"\n=== N={N} (2^{int(round(math.log2(N)))})  n=r(N)={n} ===")
        print(f"  rho_N(d) total mass = {r['total_all']}   n(n-1)/2 = {r['total_pairs']}   "
              f"{'MATCH' if r['total_all']==r['total_pairs'] else 'MISMATCH'}")
        print(f"  rho support (#distinct even d with rho>0) = {supp}, max rho = {mx}")
        print(f"  rho top gaps (d, rho): {top}")
        print(f"  gap profile: #consecutive pairs = {n-1}, top gaps {gprof.most_common(6)}, "
              f"mean gap = {mean_gap/n:.3f}")
        print(f"  b5(+ - + -) = {r['b5']} (pp={r['b5pp']}, vp={r['b5vp']}),  m={r['m']}")
        print(f"  b/n = {r['b5']/n:.5f}   vs 2/15={2/15:.5f}   vs 1/15={1/15:.5f}")
        print(f"  b5 - 2(n-5)/15 = {r['b5'] - 2*(n-5)/15:+.2f}")
        print(f"  singular series S(N,d):")
        for d in sorted(Sd):
            if d <= 2 or d in (6,12,18,30,60,90) or d==sorted(Sd)[0]:
                pred = Sd[d]*N/(logN**4)
                actual = int(round(rho[d]))
                print(f"     d={d:5d}  S={Sd[d]:9.4f}  pred=S*N/log^4N={pred:9.2f}  rho_N(d)={actual:6d}  ratio={actual/max(pred,1e-9):.3f}")
        # where windows sit: compare window-gap rho vs typical rho
        if r['win_rho']:
            wrho = np.array(r['win_rho'], dtype=np.float64)
            allrho = np.array([int(round(rho[d])) for d in range(2, N+1, 2) if rho[d]>0.5], dtype=np.float64)
            print(f"  window-gap rho values: mean={wrho.mean():.3f} median={np.median(wrho):.3f} "
                  f"max={wrho.max():.1f}  |  all positive-rho mean={allrho.mean():.3f}")
            print(f"  #windows={len(r['win_rho'])}, #distinct window gaps={len(set(tuple(w) for w in r['win_rho']))}")
