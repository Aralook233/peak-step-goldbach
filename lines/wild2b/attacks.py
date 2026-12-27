# -*- coding: utf-8 -*-
"""attacks.py -- five attacks on H2.3 (L-goldbach-hpe18v-peaks), wild2b.

H2.3 (single round, t=0): E_N = S + (n-3)/3 in [-(4n/15+1+W), 8n/15-1-W]
  <=>  S >= -3n/5 - W (U wall, 5m<=2n)  AND  S <= n/5 - W (L wall, 5m>=n).
  S = sum_i A_i A_{i+1}, A_i = sign(d_i), d_i = g_i - g_{i-1} (even curvature),
  g = palindrome, so A is antisymmetric (A_j = -A_{m-1-j}).

Attacks:
  A1  discrete Gauss-Bonnet + boundary defect
  A2  step-CA Lyapunov / entropy potential
  A3  third-difference 2-adic / Lucas (binomial coeff mod p) structure
  A4  tie/peak trade-off + sieve 3-AP bound
  A5  NEW: path-graph spectral certificate S = A^T B A
"""
import sys, time, math
import numpy as np
sys.path.insert(0, r"F:\GoldBach\hpe_work\wild2b")
from core import sieve_upto, goldbach_full, gap_stats, step_positions, rounds_stats

ANCHOR = 1 << 20

# ---------------------------------------------------------------- helpers
def alt_palindrome(n):
    """pure-alternation palindrome gaps g = 2,4,2,4,...,2 (n elements)."""
    L = n - 1
    g = np.array([4 if i % 2 == 1 else 2 for i in range(L)], dtype=np.int64)
    # force palindrome (already is for odd L; ensure symmetric for any L)
    g = np.minimum(g, g[::-1])
    return g

def mirror_half_decomp(st):
    """S = 2*S_half + center; return S_half, center. (route1 Lemma 1)"""
    A = st['A']; m = len(A)  # m = n-2
    # S = sum_{j=0}^{m-2} A[j]A[j+1]
    S_half = 0
    for j in range((m - 1) // 2):
        S_half += int(A[j] * A[j + 1])
    center = int(A[(m - 2) // 2] * A[(m - 2) // 2 + 1]) if (m - 1) % 2 == 1 else 0
    return S_half, center

# ---------------------------------------------------------------- A1
def attack1(st, N):
    n = st['n']; A = st['A']; m = len(A)
    S = st['S']; D0 = st['D0']; W = st['W']; C = st['C']
    # pair decomposition of E_N + 4n/15
    # E_N + 4n/15 = 8n/5 - 4 - 2C - D0 ;  wall(U): 2C+D0 <= 8n/5 - 3 + W
    EN_plus = 8 * n / 5 - 4 - 2 * C - D0
    margin_U = (8 * n / 5 - 3 + W) - (2 * C + D0)
    # exact alternation deficit
    n_alt = max(n, 12)
    alt_deficit = 2 * n_alt / 5 - 3  # pure alternation 2C+D0=2(n-3), wall 8n/5-3+W(alt); W(alt)=?
    # winding = m - mv
    winding = st['m'] - st['mv']
    Sh, cen = mirror_half_decomp(st)
    # pair terms: each mirror pair contributes 2*A[j]A[j+1] in {-2,0,+2}
    pair_vals = [2 * int(A[j] * A[j + 1]) for j in range((m - 1) // 2)]
    n_flip_pair = sum(1 for v in pair_vals if v == -2)   # flip mirror-pairs = C/2
    return dict(EN_plus=EN_plus, margin_U=margin_U, alt_deficit=alt_deficit,
                winding=winding, S_half=Sh, center=cen, C_half=C / 2,
                n_flip_pair=n_flip_pair, m=m)

# ---------------------------------------------------------------- A3
def attack3(x, st):
    """third-difference congruences (Lucas)."""
    s = x.astype(np.int64)
    e = st['e']  # e_i = d_{i+1}-d_i = s_{i+2}-3s_{i+1}+3s_i-s_{i-1}
    # e corresponds to i = 2..n-2 (0-based in st['e'] index t -> s[t],s[t+1],s[t+2],s[t+3])
    n = len(s)
    bad3 = bad4 = bad2 = 0
    for t in range(len(e)):
        s0, s1, s2, s3 = s[t], s[t + 1], s[t + 2], s[t + 3]
        if (s3 - s2 - s1 + s0) % 4 != e[t] % 4:  # e ≡ s3 + s2 - s1 - s0 (mod 4)  [3≡-1]
            bad4 += 1
        if (s3 - s0) % 3 != e[t] % 3:            # e ≡ s3 - s0 (mod 3)  [C(3,1)=C(3,2)≡0]
            bad3 += 1
        if e[t] % 2 != 0:
            bad2 += 1
    # sign-blindness: perturb each element by 12*k (preserves mod 3 & mod 4) -> sign word flips
    return dict(bad2=bad2, bad3=bad3, bad4=bad4, n_e=len(e))

# ---------------------------------------------------------------- A4
def attack4_exhaustive(lim):
    """min over even N of (m + cT - n/5)/n for c in {0.5,1,2,5}."""
    primes = sieve_upto(lim)
    best = {c: (1e9, None) for c in (0.5, 1, 2, 5)}
    worst_fail = None
    for N in range(64, lim + 1, 2):
        x = goldbach_full(N, primes)
        if len(x) < 5:
            continue
        g = np.diff(x)
        st = gap_stats(g)
        n, m, T = st['n'], st['m'], st['ties']
        for c in best:
            val = (m + c * T - n / 5) / n
            if val < best[c][0]:
                best[c] = (val, (N, n, m, T))
        if 5 * m < n:
            if worst_fail is None or (m / n) < worst_fail[0]:
                worst_fail = (m / n, (N, n, m, T))
    return best, worst_fail

# ---------------------------------------------------------------- A5
def attack5(st):
    """S = A^T B A with B the path adjacency; spectral bound."""
    A = st['A']; m = len(A); n = st['n']
    S = st['S']
    S_form = int(sum(A[j] * A[j + 1] for j in range(m - 1)))
    # min eigenvalue of path adjacency on m nodes = 2 cos(pi m/(m+1))
    lam_min = 2 * math.cos(math.pi * m / (m + 1))
    nz = int((A != 0).sum())
    spectral_bound = lam_min * nz   # A^T B A >= lam_min ||A||^2
    # antisymmetry-compatible extremizer (alternation): A^T B A = -(m-1)
    alt_value = -(m - 1)
    return dict(S=S, S_form=S_form, lam_min=lam_min, nz=nz,
                spectral_bound=spectral_bound, alt_value=alt_value)

# ---------------------------------------------------------------- main
def main():
    t0 = time.time()
    primes_anchor = sieve_upto(ANCHOR)

    print("=" * 100)
    print("ANCHOR N = 2^20")
    x = goldbach_full(ANCHOR, primes_anchor)
    g = np.diff(x)
    st = gap_stats(g)
    n = st['n']

    print("\n----- A1: discrete Gauss-Bonnet -----")
    r = attack1(st, ANCHOR)
    print(f"  E_N + 4n/15 = 8n/5 - 4 - 2C - D0 = {r['EN_plus']:.1f}")
    print(f"  U-wall margin  (8n/5-3+W) - (2C+D0) = {r['margin_U']:.1f}  (>=0 required)")
    print(f"  winding m-m_v = {r['winding']}   (boundary defect, I3-pinned)")
    print(f"  S = 2*S_half + center = 2*({r['S_half']}) + {r['center']} = {2*r['S_half']+r['center']}")
    print(f"  mirror flip-pairs = {r['n_flip_pair']}  (= C/2 = {r['C_half']})")
    print(f"  pure-alternation deficit (excess 2C+D0 over wall) ~ 2n/5 - 3 - W = {r['alt_deficit']:.1f}")
    # alternation counterexample
    g_alt = alt_palindrome(30)
    st_alt = gap_stats(g_alt)
    print(f"  alternation n=30: S={st_alt['S']}, E_N+4n/15={8*30/5-4-2*st_alt['C']-st_alt['D0']:.2f}  (wall needs >= -1-W) -> VIOLATES")

    print("\n----- A2: Lyapunov / entropy -----")
    rs = rounds_stats(ANCHOR, primes_anchor, 8)
    print("  round   n      m      r=m/n   span      TV      energy   maxgap")
    for t, rnd in enumerate(rs):
        if rnd is None:
            print(f"  t={t}: died"); break
        print(f"  t={t}: {rnd['n']:6d} {rnd['m']:6d} {rnd['m']/rnd['n']:.4f}  "
              f"{rnd['span']:8d} {rnd['TV']:9d} {rnd['energy']:10d} {rnd['maxgap']:6d}")
    # per-round potential ratios
    print("  potential ratios (t+1/t):")
    names = ['n', 'span', 'TV', 'energy', 'maxgap']
    for nm in names:
        seq = [rs[t][nm] for t in range(len(rs)) if rs[t] is not None]
        ratios = [seq[t + 1] / seq[t] for t in range(len(seq) - 1) if seq[t] > 0]
        print(f"    {nm:6s}: " + " ".join(f"{v:.3f}" for v in ratios))

    print("\n----- A3: third-difference Lucas/2-adic -----")
    r3 = attack3(x, st)
    print(f"  #e = {r3['n_e']}   mod-2 violations={r3['bad2']}  mod-3 violations={r3['bad3']}  mod-4 violations={r3['bad4']}")
    # sign-blindness demo: add 12 to all elements preserves residues mod 3,4 but changes sign word
    x2 = x + 12
    st2 = gap_stats(np.diff(x2))
    print(f"  sign-blindness: s+12 keeps mod3/mod4 residues; S = {st['S']} -> {st2['S']}  (sign word changed)")

    print("\n----- A4: tie/peak trade-off -----")
    # anchor value
    print(f"  anchor: m={st['m']}, ties={st['ties']}, n/5={n/5:.1f}  m+1*T={st['m']+st['ties']}")

    print("\n----- A5: path-graph spectral certificate -----")
    r5 = attack5(st)
    print(f"  S = A^T B A = {r5['S']} (form={r5['S_form']})")
    print(f"  lam_min(B) = {r5['lam_min']:.4f}  ||A||^2 = {r5['nz']}")
    print(f"  spectral bound S >= lam_min*||A||^2 = {r5['spectral_bound']:.1f}")
    print(f"  antisymmetry-compatible alternation A^T B A = {r5['alt_value']}  (= -(m-1))")
    print(f"  wall needs S >= -3n/5 = {-3*n/5:.1f};  spectral bound vs wall gap = "
          f"{(-3*n/5) - r5['spectral_bound']:.1f}")

    print(f"\nelapsed {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
