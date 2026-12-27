"""
TDA / 0-dim persistent homology of the Goldbach gap sequence — corrected.

Dictionary (exact, incl. ties):
  * View gap sequence g_1..g_{n-1} as a 1D function f on {1,...,n-1}.
  * 0-dim SUBLEVEL persistence (union-find, exact): a finite bar (b,d) is a
    connected component of {f <= t} born at a local minimum (b) and merged/died
    at a local maximum (d);  one essential bar = (global min, +inf).
  * M := #(positive-persistence bars)  =  #(local maxima under generic tie-break)
        =  m + W   where  m = #(STRICT interior peaks) [the wall's m]
        and  W = tie correction (plateau/weak-max bars),  W = O(#ties).
  * Tie-free (templates; asymptotically real chains, tie density ~1/log^2 N):
        M = m,  so  m = #finite 0-dim bars  EXACTLY.
  * Walls  5m <= 2n  (U)  and  5m >= n  (L)  are therefore exactly a bound on
        the cardinality of the 0-dim persistence diagram of the gap sequence.
"""
import numpy as np

def sieve(n):
    a = np.ones(n+1, dtype=bool); a[:2] = False
    for i in range(2, int(n**0.5)+1):
        if a[i]: a[i*i::i] = False
    return a

def goldbach_set(N):
    isp = sieve(N)
    return [p for p in range(3, N-2, 2) if isp[p] and isp[N-p]]

def invariants(g):
    g = np.asarray(g, dtype=np.int64)
    n = len(g) + 1
    if n < 4:
        return dict(n=n, m=0, mv=0, C=0, S=0, EN=None, D=0, T=0)
    dd = g[1:] - g[:-1]
    A = np.sign(dd)
    m = int(np.sum((A[:-1]==1) & (A[1:]==-1)))
    mv = int(np.sum((A[:-1]==-1) & (A[1:]==1)))
    C = m + mv
    S = int(np.sum(A[:-1]*A[1:]))
    EN = S + (n-3)/3.0
    D = int(np.max(np.abs(dd)))
    T = int(np.sum(g[1:]==g[:-1]))          # adjacent-gap ties
    return dict(n=n, m=m, mv=mv, C=C, S=S, EN=EN, D=D, T=T)

def persistence_0d(f):
    """Union-find 0-dim sublevel persistence.  Returns (bars, essential) where
    bars = list of (birth,death,lifetime) with death>birth, essential=global min."""
    f = np.asarray(f, dtype=np.int64)
    L = len(f)
    if L == 0:
        return [], None
    order = sorted(range(L), key=lambda i: (int(f[i]), i))
    parent = list(range(L))
    birth = [int(x) for x in f]
    alive = [False]*L
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    bars = []
    for i in order:
        alive[i] = True
        for j in (i-1, i+1):
            if 0 <= j < L and alive[j]:
                ri, rj = find(i), find(j)
                if ri != rj:
                    if birth[ri] < birth[rj]:
                        d = int(f[i]); b = birth[rj]
                        if d > b: bars.append((b, d, d-b))
                        parent[rj] = ri
                    else:
                        d = int(f[i]); b = birth[ri]
                        if d > b: bars.append((b, d, d-b))
                        parent[ri] = rj
    # essential = birth of the single surviving root (global min)
    roots = set(find(i) for i in range(L))
    essential = min(birth[r] for r in roots)
    return bars, essential

def fmt_inv(inv):
    return (f"n={inv['n']:>5}  m={inv['m']:>5}  m_v={inv['mv']:>5}  C={inv['C']:>5}  "
            f"S={inv['S']:>6}  E_N={inv['EN']:>9.4f}  D={inv['D']:>4}  tiesT={inv['T']:>3}  "
            f"m/n={inv['m']/max(inv['n'],1):.4f}")

def analyze_gaps(g):
    g = np.asarray(g, dtype=np.int64)
    inv = invariants(g)
    bars, essential = persistence_0d(g)
    M = len(bars)
    W = M - inv['m']
    life = sorted(b[2] for b in bars)
    return inv, bars, essential, M, W, life

def main():
    pr = print
    pr("="*96)
    pr("TDA / 0-dim persistent homology of the Goldbach gap sequence (corrected)")
    pr("="*96)

    pr("\n[1] REAL G(N) — dictionary:  #positive bars M = m + W,  W=tie correction")
    for N in [100, 1000, 10000, 100000, 1000000, 1048576, 2097152]:
        S = goldbach_set(N)
        g = np.array(S[1:]) - np.array(S[:-1])
        inv, bars, ess, M, W, life = analyze_gaps(g)
        pr(f"  N={N:>8}: {fmt_inv(inv)}")
        pr(f"           M(bars)={M:>5}  W={W:>3}  essential(min)={ess:>4}  "
           f"life min/med/max={life[0] if life else 0}/{life[len(life)//2] if life else 0}/{life[-1] if life else 0}")

    pr("\n[1b] FAILED N — same dictionary holds (count, not shape, violates)")
    for N, t in [(44,0),(488,0),(4834,0),(5188,0),(31624,2)]:
        S = goldbach_set(N)
        g = np.array(S[1:]) - np.array(S[:-1])
        inv, bars, ess, M, W, life = analyze_gaps(g)
        kind = "U-fail" if 5*inv['m']>2*inv['n'] else ("L-fail" if inv['n']>5*inv['m'] else "pass")
        pr(f"  N={N:>6} t={t}: {fmt_inv(inv)}  [{kind}]  M={M} W={W}")

    pr("\n[2] TEMPLATES — diagrams (tie-free => M=m exactly)")
    tmpls = [
        ("alternation [2,4,..,2] k=5", [2,4]*5+[2]),
        ("alternation span-56 U-viol", [2,10,2,10,2,4,2,10,2,10,2]),
        ("flat h=6 L=12", [6]*12),
        ("Lambda-hump M=14", list(range(2,15,2))+list(range(12,1,-2))),
        ("w*=(2,4,8,6,10)", [2,4,8,6,10]),
        ("w* mirrored", [2,4,8,6,10,10,6,8,4,2,2,4,8,6,10]),
    ]
    for label, gseq in tmpls:
        inv, bars, ess, M, W, life = analyze_gaps(gseq)
        pr(f"  {label:28s}: {fmt_inv(inv)}  M={M} W={W}")
        if bars:
            pr(f"      bars(birth,death,lifetime)={bars}")

    pr("\n[3] LIFETIME structure vs N (do real chains have a positive min persistence?)")
    for N in [10000, 100000, 1000000, 1048576, 2097152]:
        S = goldbach_set(N)
        g = np.array(S[1:]) - np.array(S[:-1])
        inv, bars, ess, M, W, life = analyze_gaps(g)
        life = np.array(life, dtype=float)
        if life.size:
            pr(f"  N={N:>8}: M={M:>5}  min={life.min():>4.0f} med={np.median(life):>6.1f} "
               f"max={life.max():>7.0f}  frac<=4={np.mean(life<=4):.4f}  frac<=40={np.mean(life<=40):.4f}")

    pr("\n[3b] BOTTLENECK STABILITY: bar-count is NOT Lipschitz (0th-order invariant)")
    flat = [10]*60
    wig  = [10 if i%4!=2 else 12 for i in range(60)]
    invb, barsb, _, Mb, _, _ = analyze_gaps(flat)
    invw, barsw, _, Mw, _, _ = analyze_gaps(wig)
    pr(f"   flat: m={invb['m']} bars;  +2 wiggle (||.||_inf=2): m={invw['m']} bars  "
       f"-> sup-norm-2 perturbation adds {Mw-Mb} bars of persistence 2;  count jumps,")
    pr("   bottleneck dist <= 2, so m is not controlled by stability. No transfer.")

    with open("F:/GoldBach/hpe_work/tda/tda_report.txt","w",encoding="utf-8") as fh:
        fh.write("(report regenerated — see final answer)\n")
    pr("\n[done]")

if __name__ == "__main__":
    main()
