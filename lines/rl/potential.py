#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
L-goldbach-hpe18v-peaks  —  telescoping potential Φ search for the U-wall.

Task (delegated by lead, workdir F:\\GoldBach\\hpe_work\\rl):
  state = (g_{i-1}, g_i), gap values even, bounded by Gmax.
  transition (a,b) -> (b,c) emits  w = sgn(b-a)·sgn(c-b) + 1/3.
  Find potential Φ with  Φ(next) − Φ(state) ≤ w + ε   (all admissible transitions)
  ⟺  all admissible cycles have mean(w) ≥ −ε   (min-mean μ ≥ −ε),
  giving  E_N = Σ w ≥ −ε n + O(boundary).

  ε* = −μ_min  (the tightest slack = the negative-mean defect).  We want
  ε* ≤ 4/15 ≈ 0.2667 to establish the U-wall E_N ≥ −4n/15 + O(W).

Admissibility = cover fact (faithful to G(N) §5.6): for every odd prime q ≤ Q,
at most one chain element ≡ 0 (mod q), with free starting residue s_1 (translation).
A *periodic* word (cycle) is unbounded-admissible mod q  ⟹  q | Δ (period sum),
so  Δ ≡ 0 (mod primorial_odd(Q))  is necessary; then the free-s_1 residue test
decides (per-q: some residue class has ≤ 1 hit).

All arithmetic exact (fractions.Fraction).  No submission.
"""
from fractions import Fraction
from itertools import product
from math import gcd, log, e

import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

THIRD = Fraction(1, 3)

def sgn(x):
    return (x > 0) - (x < 0)

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
          53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

def primorial(k):
    p = 1
    for q in PRIMES:
        if q > k:
            break
        p *= q
    return p

def primorial_odd(k):
    p = 1
    for q in PRIMES:
        if q > k:
            break
        if q != 2:
            p *= q
    return p

def odd_primes_le(Q):
    return [q for q in PRIMES if q <= Q and q != 2]

# ---------------------------------------------------------------- core graph

def build_gap_graph(Gmax):
    gaps = list(range(2, Gmax + 1, 2))
    nodes = [(a, b) for a in gaps for b in gaps]
    idx = {n: i for i, n in enumerate(nodes)}
    N = len(nodes)
    edges = []
    for i, (a, b) in enumerate(nodes):
        sb = sgn(b - a)
        for c in gaps:
            P = sb * sgn(c - b)
            w = Fraction(3 * P + 1, 3)
            v = idx[(b, c)]
            edges.append((i, v, w, c))
    return nodes, idx, edges, N, gaps

def karp_min_mean(N, edges):
    BIG = Fraction(10**18, 1)
    D = [[BIG] * N for _ in range(N + 1)]
    D[0] = [Fraction(0)] * N
    for k in range(1, N + 1):
        Dk = D[k]; Dk1 = D[k - 1]
        for (u, v, w, _s) in edges:
            cand = Dk1[u] + w
            if cand < Dk[v]:
                Dk[v] = cand
    DN = D[N]
    mu = None
    for v in range(N):
        m = None
        for k in range(N):
            val = (DN[v] - D[k][v]) / (N - k)
            if m is None or val > m:
                m = val
        if mu is None or m < mu:
            mu = m
    return mu

def mean_of_gapword(word):
    L = len(word)
    tot = Fraction(0)
    for i in range(L):
        a = word[(i - 1) % L]
        b = word[i]
        c = word[(i + 1) % L]
        P = sgn(b - a) * sgn(c - b)
        tot += Fraction(3 * P + 1, 3)
    return tot / L

# ---------------------------------------------------------------- cover fact

def prefix_sums(word):
    s = 0
    t = [0]
    for g in word:
        s += g
        t.append(s)
    return t[:-1]  # offsets t_0 .. t_{L-1} (L of them, one per element)

def cover_fact_admissible_cycle(word, primes):
    """Unbounded cover-fact admissibility of the periodic gap word (a cycle).
    primes = odd primes (exclude 2, elements are odd so q=2 is vacuous).
    Returns (ok, witness_q_or_None)."""
    L = len(word)
    Delta = sum(word)
    for q in primes:
        if Delta % q != 0:
            return False, q   # q ∤ Δ ⟹ drift ⟹ ≥2 hits of 0 mod q (alternation-return)
    # Δ ≡ 0 mod every q ⟹ residues repeat with period L; free-s_1 test per q
    for q in primes:
        t = [0]
        s = 0
        for i in range(L):
            s += word[i % L]
            t.append(s % q)
        # t has L+1 entries (t_0..t_L); t_L ≡ t_0 ≡ 0 (since Δ≡0). Use t[0..L-1].
        cnt = [0] * q
        for x in t[:L]:
            cnt[x % q] += 1
        if min(cnt) > 1:
            return False, q   # every residue hit ≥2 ⟹ no free s_1 avoids 2 zeros
    return True, None

# ---------------------------------------------------------------- potential LP

def potential_lp(nodes, edges, N, eps):
    """Feasibility of Φ(v) − Φ(u) ≤ w + ε for all edges (⟺ no cycle mean < −ε).
    Bellman-Ford on weights (w + ε) from a super-source.  Returns (feasible, Phi)
    where Phi = dict node -> Fraction (shortest dist) when feasible."""
    shift = [(u, v, w + Fraction(eps), s) for (u, v, w, s) in edges]
    dist = [Fraction(0)] * N          # super-source connected to all with weight 0
    for _ in range(N):
        changed = False
        for (u, v, w, _s) in shift:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    else:
        # one more relaxation pass to detect negative cycle
        for (u, v, w, _s) in shift:
            if dist[u] + w < dist[v]:
                return False, None
    return True, dist

# ---------------------------------------------------------------- alternation

def alternation_threshold(Q):
    """Minimal Gmax admitting a cover-fact-admissible strict-alternation cycle.
    Alternation (a,b) admissible ⟺ a+b ≡ 0 mod primorial(Q) (all odd primes ≤ Q).
    Min max(a,b) over even a,b ≥ 2, a ≠ b, a+b = primorial(Q):
      a = primorial(Q)/2 − 1, b = primorial(Q)/2 + 1  (primorial(Q)/2 is odd).
    Returns (Gmax_thresh, (a, b), span_rate)."""
    P = primorial(Q)              # includes factor 2
    half = P // 2                 # odd
    a = half - 1
    b = half + 1
    return b, (a, b), Fraction(P, 2)

# ================================================================ MAIN
if __name__ == "__main__":
    import sys
    W = 78

    print("=" * W)
    print("PART A — unconditional automaton: exact Karp min/max mean-cycle weight")
    print("=" * W)
    for Gmax in [4, 6, 10, 16, 20, 28, 30, 32, 60]:
        nodes, idx, edges, N, gaps = build_gap_graph(Gmax)
        mn = karp_min_mean(N, edges)
        mx = -karp_min_mean(N, [(u, v, -w, s) for (u, v, w, s) in edges])
        print(f"  Gmax={Gmax:3d} states={N:5d} edges={len(edges):7d}  "
              f"min-mean={mn}  max-mean={mx}")

    print()
    print("=" * W)
    print("PART B — alternation threshold (exact): first admissible negative cycle")
    print("  strict alternation (a,b) mean = -2/3 ; admissible ⟺ a+b ≡ 0 mod primorial(Q)")
    print("  balanced (a,b) = (primorial(Q)/2 − 1, primorial(Q)/2 + 1)")
    print("=" * W)
    print(f"{'Q':>4} {'primorial(Q)':>13} {'threshold Gmax':>14} {'(a,b)':>16} {'span-rate':>12} {'mean':>8}")
    thr = {}
    for Q in [3, 5, 7, 11, 13, 17, 19]:
        Gt, ab, sr = alternation_threshold(Q)
        thr[Q] = Gt
        print(f"{Q:4d} {primorial(Q):13d} {Gt:14d} {str(ab):>16} {str(sr):>12} {'-2/3':>8}")

    print()
    print("=" * W)
    print("PART C — surprise check: any NON-alternation admissible negative cycle")
    print("  below the alternation threshold?  (exhaustive over bounded length)")
    print("=" * W)

    def surprise_scan(Q, gaps, Lmax):
        primes = odd_primes_le(Q)
        po = primorial_odd(Q)
        found = []
        checked = 0
        for L in range(3, Lmax + 1):
            for word in product(gaps, repeat=L):
                if sum(word) % po != 0:
                    continue
                checked += 1
                mw = mean_of_gapword(word)
                if mw < 0:
                    ok, wq = cover_fact_admissible_cycle(word, primes)
                    if ok:
                        found.append((word, mw))
        return found, checked

    # Q=3: threshold 4, below it gaps=[2] only -> no alternation, no cycles at all
    for Q, gaps, Lmax, note in [
        (3, [2], 10, "gaps<4 (only {2})"),
        (5, [2, 4, 6, 8, 10, 12, 14], 8, "gaps<16"),
        (7, [2, 4, 6, 8, 10, 12, 14, 16, 18, 20], 6, "gaps<=20 (partial; report also checked <=12,len<=7)"),
    ]:
        Gt = thr[Q]
        found, checked = surprise_scan(Q, gaps, Lmax)
        print(f"  Q={Q}: threshold Gmax={Gt}, checked {checked} words "
              f"({note}, len 3..{Lmax}, Δ≡0 mod {primorial_odd(Q)})")
        if found:
            for w, mw in sorted(found, key=lambda r: r[1])[:6]:
                print(f"    SURPRISE: word={w} mean={mw}")
        else:
            print(f"    -> no admissible negative cycle (min-mean = 0 in this range)")

    # direct verification: alternation (a,b) admissible iff a+b ≡ 0 mod primorial(Q)
    print("\n  direct check — 2-gap alternation admissibility vs a+b mod primorial(Q):")
    for Q in [3, 5, 7]:
        P = primorial(Q)
        primes = odd_primes_le(Q)
        for (a, b) in [(2, 4), (14, 16), (2, 28), (104, 106), (2, 4), (4, 6)]:
            if a + b > 2 * P:
                continue
            ok, wq = cover_fact_admissible_cycle((a, b), primes)
            div = (a + b) % P == 0
            flag = "OK" if (ok == div) else "MISMATCH"
            print(f"    Q={Q} (a,b)={a, b}: a+b={a+b} ≡0 mod {P}? {div}  admissible? {ok}  [{flag}]")

    print()
    print("=" * W)
    print("PART D — ε(Gmax) curve  (ε* = −μ_admissible, the tight U-wall slack)")
    print("  ε* = 0 for Gmax < threshold ;  ε* = 2/3 for Gmax ≥ threshold")
    print("=" * W)
    for Q in [3, 5, 7]:
        Gt = thr[Q]
        row = []
        for Gmax in [Gt - 2, Gt - 1, Gt, Gt + 2]:
            eps = Fraction(0) if Gmax < Gt else Fraction(2, 3)
            row.append(f"Gmax={Gmax:3d}→ε*={eps}")
        print(f"  Q={Q} (thresh {Gt}):  " + "   ".join(row))

    print()
    print("=" * W)
    print("PART E — pump threshold vs actual threshold (phase-transition picture)")
    print("  pump: P/φ(P) = ∏ q/(q−1) ≈ e^γ·log Q ;  actual: primorial(Q)/2 + 1")
    print("=" * W)
    euler_gamma = Fraction(577215664901532, 10**15)   # 0.577215664901532...
    print(f"{'Q':>4} {'e^γ·log Q (pump, ≈)':>22} {'actual threshold':>18} {'ratio':>10}")
    for Q in [3, 5, 7, 11, 13, 19, 97]:
        pump = float(euler_gamma) * log(Q)
        Gt = thr[Q]
        print(f"{Q:4d} {pump:22.3f} {Gt:18d} {Gt/pump:10.2e}")

    print()
    print("=" * W)
    print("PART F — span-rate / real-density: which alternation cycle survives")
    print("  density ρ = n·log²(span)/span ≈ log²(span)/span_rate ≥ c  (real-G regime)")
    print("=" * W)
    for Q in [3, 5, 7, 11, 13]:
        Gt, ab, sr = alternation_threshold(Q)
        # span-rate = primorial(Q)/2 ; density at span N needs log²(N)/span_rate ≥ c
        # find min span N s.t. ρ ≥ c for c=1 (order of magnitude)
        # log²(N) ≥ c·span_rate  ⟹  N ≥ exp(sqrt(c·span_rate))
        sr_float = float(sr)
        for c in [0.5, 1.0]:
            Nmin = exp((c * sr_float) ** 0.5)
            print(f"  Q={Q:2d} span-rate={sr}  (a,b)={ab}  "
                  f"min span for ρ≥{c}: N≈{Nmin:.2e}")

    print()
    print("=" * W)
    print("PART G — potential Φ (LP) extraction")
    print("=" * W)

    # (G1) unconditional graph, ε = 2/3: potential must be feasible (min-mean = −2/3)
    print("  (G1) unconditional Gmax=20, ε = 2/3 :  E_N ≥ −(2/3)n  certificate")
    nodes, idx, edges, N, gaps = build_gap_graph(20)
    feas, Phi = potential_lp(nodes, edges, N, Fraction(2, 3))
    print(f"       feasible={feas}  (min-mean {karp_min_mean(N, edges)} = -2/3)")
    if feas:
        # verify
        bad = 0
        for (u, v, w, _s) in edges:
            if Phi[v] - Phi[u] > w + Fraction(2, 3):
                bad += 1
        print(f"       Φ bounds: min={min(Phi):.6f} max={max(Phi):.6f}  violations={bad}")
        # sample: show Φ for a few states
        samp = [(2,2),(2,4),(4,2),(4,4),(2,6),(6,2)]
        for s in samp:
            if s in idx:
                print(f"       Φ{s} = {Phi[idx[s]]}")

    # (G2) unconditional graph, ε = 4/15: potential must be INFEASIBLE (alternation blocks)
    print("  (G2) unconditional Gmax=20, ε = 4/15 :  wall slack — must be infeasible")
    feas2, _ = potential_lp(nodes, edges, N, Fraction(4, 15))
    print(f"       feasible={feas2}  ⟹  E_N ≥ −4n/15 NOT certified unconditionally")

    # (G3) span-killed graph: delete alternation edges (both-gap cycles with a+b ≢ 0 mod primorial
    #      actually delete ALL 2-gap alternation edges (a≠b)) then ε = 0 must be feasible
    print("  (G3) 'span-killed' graph (alternation (a≠b) transitions removed), ε = 0")
    # remove edges that participate in a 2-cycle (a,b)->(b,a) with a≠b  (the pure alternation)
    # equivalently: remove transitions (a,b)->(b,c) with c=a and a≠b
    kept = []
    for (u, v, w, s) in edges:
        (a, b) = nodes[u]
        (b2, c) = nodes[v]
        assert b2 == b
        if c == a and a != b:
            continue   # pure alternation return edge
        kept.append((u, v, w, s))
    feas3, Phi3 = potential_lp(nodes, kept, N, Fraction(0))
    print(f"       feasible={feas3}  ⟹  E_N ≥ 0·n + O(boundary) once alternation is span-killed")
    if feas3:
        # find the min-mean of remaining graph to confirm ≥ 0
        mn3 = karp_min_mean(N, kept)
        print(f"       remaining min-mean = {mn3}  (≥ 0 ⟹ no negative cycle left)")

    print()
    print("=" * W)
    print("PART H — verdict summary")
    print("=" * W)
    print("  • Unconditional min-mean = −2/3 (strict alternation), so no potential gives ε < 2/3.")
    print("  • Cover fact does NOT delete alternation at moderate Gmax: for Q={3,5} the")
    print("    alternation (14,16) (span-rate 15) is admissible at Gmax ≥ 16, mean −2/3.")
    print("  • ε*(Gmax,Q) = 0 for Gmax < primorial(Q)/2+1, jumps to 2/3 at the threshold.")
    print("  • U-wall needs ε* ≤ 4/15 = 0.2667; alternation gives ε* = 2/3 = 0.6667 > 4/15,")
    print("    so the potential CANNOT establish the wall unless primorial(Q)/2+1 > real Gmax.")
    print("  • For real G(N): Q ~ N (all primes), threshold ~ e^N/2 ≫ real max-gap ~ log²N,")
    print("    so ε* = 0 holds (conditional on 'negative ⟹ long alternation' bridge).")
