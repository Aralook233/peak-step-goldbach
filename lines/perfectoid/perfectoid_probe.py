# -*- coding: utf-8 -*-
"""
perfectoid_probe.py -- p-adic / perfectoid reformulation probe of the wall.

Conventions (= padic/REPORT.md, newtool/dfpeak.py):
  N even; G(N) = {s_1<...<s_n} = {p in [3,N-3] : p, N-p prime}, n = r(N).
  g_i = s_{i+1}-s_i (i=1..n-1) positive even gaps.
  d_i = g_i - g_{i-1} = s_{i+1}-2s_i+s_{i-1} (i=2..n-1), all EVEN.
  A_i = sign(d_i) in {+1,-1,0};  S = sum_{i=2}^{n-2} A_i A_{i+1}.
  Wall: 5m<=2n <=> S >= -3n/5-W ; 5m>=n <=> S <= n/5-W. Eulerian S=-(n-3)/3.

Question (this probe): is the ARCHIMEDEAN sign word A (= the peak structure
g_{i-1}<g_i>g_{i+1} <=> A_i=+1,A_{i+1}=-1) coupled to p-adic data
(v_p(d_i), d_i mod p^k)?  Ostrowski says no (norm independence); the reflection
i|->n+1-i already forces the *marginal* sign to be perfectly balanced at every
valuation level.  The only non-reflection-fixed coupling lives in
  (a) the conditional sign given d_i mod p^k  (residue classes r and p^k-r are
      paired by reflection, so only the "symmetric" classes 0 and p^k/2 are
      forced balanced -- the others are free and must be measured);
  (b) the joint sign-product A_i A_{i+1} binned by (v_p(d_i), v_p(d_{i+1})).
"""
import numpy as np
from fractions import Fraction


def sieve_upto(lim):
    if lim < 2:
        return np.array([], dtype=np.int64)
    s = np.ones(lim + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


_PRIMES = None
_PLIM = 0


def ensure_primes(lim):
    global _PRIMES, _PLIM
    if _PLIM < lim:
        _PRIMES = sieve_upto(lim)
        _PLIM = lim
    return _PRIMES


def goldbach_full(N, primes=None):
    if primes is None:
        primes = ensure_primes(N)
    isp = np.zeros(N + 1, dtype=bool)
    isp[primes[primes <= N]] = True
    p = primes[(primes >= 3) & (primes <= N - 3)]
    return p[isp[N - p]]


def vp(x, p):
    """p-adic valuation of |x|; None if x == 0."""
    x = abs(int(x))
    if x == 0:
        return None
    c = 0
    while x % p == 0:
        x //= p
        c += 1
    return c


def core(N):
    s = goldbach_full(N)
    n = len(s)
    g = np.diff(s).astype(np.int64)
    d = np.diff(g).astype(np.int64)     # len m = n-2, d_i for i=2..n-1
    A = np.sign(d).astype(np.int64)
    S = int((A[:-1] * A[1:]).sum())
    return dict(N=N, s=s, n=n, g=g, d=d, A=A, S=S)


def sign_vs_valuation(c, p, maxlev=12):
    """Per-level sign balance: returns dict level -> [n_pos, n_neg, imbalance].
    Reflection forces imbalance == 0 at every level for every p (theorem)."""
    d = c['d']
    bal = {}
    for x in d:
        if x == 0:
            continue
        v = vp(x, p)
        if v > maxlev:
            v = maxlev
        sgn = 1 if x > 0 else -1
        bal.setdefault(v, [0, 0])
        bal[v][0 if sgn > 0 else 1] += 1
    return bal


def sign_vs_residue(c, mod):
    """Conditional sign given d mod `mod` (SIGNED residue, Python % semantics).
    Returns dict r -> [n_pos, n_neg, n_tie].
    Reflection i|->n+1-i maps d_i |-> -d_i, so residue class r is paired with
    class (mod - r); classes r=0 and r=mod/2 are self-paired (forced balanced).
    The genuinely free parameters are the others: E[A | d=r] = -E[A | d=-r]."""
    d = c['d']
    res = {}
    for x in d:
        r = int(x) % mod          # signed residue (representative 0..mod-1)
        sgn = 1 if x > 0 else (-1 if x < 0 else 0)
        res.setdefault(r, [0, 0, 0])  # pos, neg, zero
        if sgn > 0:
            res[r][0] += 1
        elif sgn < 0:
            res[r][1] += 1
        else:
            res[r][2] += 1
    return res


def signproduct_vs_valuation_pairs(c, p, maxlev=6):
    """Joint: for adjacent sign pairs, mean of A[j]A[j+1] binned by
    (v_p(d[j]), v_p(d[j+1])).  Returns dict (l,l') -> [sum, count].
    The wall object S is the total; coupling = drift of the per-bin ratio
    away from the global S/n ~ -1/3."""
    d = c['d']
    A = c['A']
    m = len(d)
    agg = {}
    for j in range(m - 1):
        dj = int(d[j]); dj1 = int(d[j + 1])
        if dj == 0 or dj1 == 0:
            continue
        l = min(vp(dj, p), maxlev)
        lp = min(vp(dj1, p), maxlev)
        prod = int(A[j]) * int(A[j + 1])
        agg.setdefault((l, lp), [0, 0])
        agg[(l, lp)][0] += prod
        agg[(l, lp)][1] += 1
    return agg


def gap_residue_structure(c):
    """Gap residues mod 6 (staircase).  Returns dict r -> count for r in {0,2,4},
    plus the number of adjacent gap pairs that alternate (2<->4) vs not."""
    g = c['g']
    gmod = g % 6
    counts = {0: int((gmod == 0).sum()), 2: int((gmod == 2).sum()),
              4: int((gmod == 4).sum())}
    alt = same = 0
    for i in range(len(g) - 1):
        a, b = int(gmod[i]), int(gmod[i + 1])
        if (a in (2, 4) and b in (2, 4) and a != b):
            alt += 1
        else:
            same += 1
    return counts, alt, same


def point_biserial(x_sign, y_cont):
    """Point-biserial correlation between a binary sign (+1/-1) and a
    continuous/integer variable y.  Returns Pearson r."""
    x = np.asarray(x_sign, dtype=float)
    y = np.asarray(y_cont, dtype=float)
    m = (x != 0) & (~np.isnan(y))
    x = x[m]; y = y[m]
    if len(x) < 3:
        return float('nan')
    sx = x.std(); sy = y.std()
    if sx == 0 or sy == 0:
        return 0.0
    return float(((x - x.mean()) * (y - y.mean())).sum() / (len(x) * sx * sy))


def report_one(N, primes):
    c = core(N)
    d = c['d']; A = c['A']; S = c['S']; n = c['n']
    m = len(d)
    nz = int((d != 0).sum())
    print("=" * 84)
    print(f"N={N}  (N mod 3 = {N % 3}, N mod 4 = {N % 4})  n={n}  "
          f"m=n-2={m}  S={S}  S/n={S / n:+.4f}  ties(d_i=0)={m - nz}")
    # marginal sign balance (reflection)
    npos = int((d > 0).sum()); nneg = int((d < 0).sum())
    print(f"  marginal sign: #(d>0)={npos}  #(d<0)={nneg}  "
          f"(reflection => equal)  {'OK' if npos == nneg else 'UNBALANCED'}")

    # ---- Table: sign vs valuation (reflection-forced balance) ----
    print("  sign vs v_p(d_i)  [reflection theorem: imbalance == 0 for all p,l]:")
    for p in (2, 3, 5):
        bal = sign_vs_valuation(c, p)
        maximb = max(abs(npos - nneg) for (npos, nneg) in bal.values()) \
            if bal else 0
        print(f"    p={p}: levels={sorted(bal)}  max|imbalance|={maximb}  "
              f"{'== 0 (sign-blind)' if maximb == 0 else '*** NONZERO ***'}")

    # ---- Table: conditional sign given d mod 6 (SIGNED residue) ----
    print("  sign vs d mod 6 (signed residue; reflection: E[A|2] = -E[A|4]):")
    res6 = sign_vs_residue(c, 6)
    for r in sorted(res6):
        p_, n_, z_ = res6[r]
        tot = p_ + n_ + z_
        mean = (p_ - n_) / tot if tot else float('nan')
        print(f"    d≡{r} mod6: +{p_}  -{n_}  tie{z_}   "
              f"E[A|{r}]={mean:+.4f}")
    # mod 3 (staircase prime) and mod 4 (2-adic residue) signed tables
    for mod in (3, 4, 8):
        rr = sign_vs_residue(c, mod)
        print(f"    d mod {mod} (signed): " +
              "  ".join(f"{r}:+{rr[r][0]}/-{rr[r][1]}"
                        + (f"/t{rr[r][2]}" if rr[r][2] else "")
                        for r in sorted(rr)))

    # ---- Table: joint sign-product vs valuation pairs (p-adic S refinement) ----
    print(f"  sign-product A_i A_('i+1') binned by (v_2(d_i), v_2(d_i+1)) "
          f"(global S/n = {S / n:.4f}):")
    agg2 = signproduct_vs_valuation_pairs(c, 2, maxlev=5)
    levels = sorted(set([k[0] for k in agg2] + [k[1] for k in agg2]))
    hdr = "       " + "".join(f"{l:>8d}" for l in levels)
    print(hdr)
    for l in levels:
        row = f"  v2={l:>2d} "
        for lp in levels:
            if (l, lp) in agg2:
                s_, cnt = agg2[(l, lp)]
                row += f"{s_ / cnt:>+8.3f}"
            else:
                row += "        "
        print(row)
    # p=3 (the staircase prime)
    print("  sign-product binned by (v_3(d_i), v_3(d_i+1)) "
          "(staircase prime):")
    agg3 = signproduct_vs_valuation_pairs(c, 3, maxlev=4)
    levels3 = sorted(set([k[0] for k in agg3] + [k[1] for k in agg3]))
    hdr3 = "       " + "".join(f"{l:>8d}" for l in levels3)
    print(hdr3)
    for l in levels3:
        row = f"  v3={l:>2d} "
        for lp in levels3:
            if (l, lp) in agg3:
                s_, cnt = agg3[(l, lp)]
                row += f"{s_ / cnt:>+8.3f}"
            else:
                row += "        "
        print(row)

    # ---- gap residue structure (staircase, real chain) ----
    cnts, alt, same = gap_residue_structure(c)
    totg = len(c['g'])
    print(f"  gap residues mod 6: 0:{cnts[0]}({cnts[0]/totg:.3f}) "
          f"2:{cnts[2]}({cnts[2]/totg:.3f}) 4:{cnts[4]}({cnts[4]/totg:.3f})  "
          f"| adjacent gap pairs: alternate={alt}, same/non-alt={same}")

    # ---- point-biserial correlation scalars ----
    v2arr = np.array([vp(int(x), 2) if x != 0 else np.nan for x in d])
    v3arr = np.array([vp(int(x), 3) if x != 0 else np.nan for x in d])
    dmod6 = (d % 6).astype(float)
    r_v2 = point_biserial(A, v2arr)
    r_v3 = point_biserial(A, v3arr)
    r_m6 = point_biserial(A, dmod6)
    print(f"  point-biserial corr: sign~v2={r_v2:+.4f}  sign~v3={r_v3:+.4f}  "
          f"sign~|d|mod6={r_m6:+.4f}")
    return c


def main():
    primes = ensure_primes(4_300_000)
    Ns = [100, 1000, 10000, 30000, 65536, 65538, 100000, 262144,
          1000000, 1048576, 4194304]
    # ensure coverage of N mod 3 in {0,1,2}:
    Ns += [99996, 99998, 100002]
    seen = set()
    for N in Ns:
        if N in seen:
            continue
        seen.add(N)
        report_one(N, primes)
    print("\ndone.")


if __name__ == "__main__":
    main()
