# TDA / persistent homology applied to the L-goldbach-hpe18v-peaks wall

Workdir `F:\GoldBach\hpe_work\tda`.  Scripts: `tda_persistence.py`,
`check_unionfind.py`, `check_lifetime_floor.py`.  Conventions identical to
`struct/scan_iter.py` and `FINAL_STATUS.md` (§1–§2).

## 0. Object

G(N) = { odd p ∈ [3, N−3] : p prime, N−p prime } (both orientations), sorted
s₁<…<sₙ, gaps g_i = s_{i+1}−s_i (all even), curvature d_i = g_i − g_{i−1},
A_i = sign(d_i).  Wall peak count **m = #{i ∈ [2,n−2] : d_i > 0 > d_{i+1}}** =
number of strict interior local maxima of the gap sequence.  The step operator
picks exactly the left endpoints of these peak gaps (`step_card_eq`).

View the gap sequence as a 1D function f : {1,…,n−1} → 2ℤ, f(i)=g_i.

## 1. The exact dictionary (Task 1)

**m = #(finite 0-dimensional sublevel-persistence bars of f)** (walls at +∞).

Verified: 0-dim sublevel persistence via union-find (exact, handles ties).
A finite bar (b,d) = a connected component of {f ≤ t} born at a local minimum
b and merged/dead at a local maximum d; one essential bar = (global min, +∞).

* **Tie-free** (all four templates; asymptotically real chains, tie density
  ~1/log²N → 0): **#positive-persistence bars = m exactly.**  Each strict
  interior local maximum is a merge event = one death = one finite bar.
* **With ties** (finite real N): **#positive bars = M = m + W**, where W is
  precisely the report's tie-broken excess (`M = m + W`, W = O(#ties) = o(n)).

So the two walls are, verbatim, **a cardinality bound on the 0-dim persistence
diagram of the gap function**:

> **U-wall 5m ≤ 2n** ⟺ #{finite 0-dim bars} ≤ 2n/5 (up to the W-correction)
> **L-wall 5m ≥ n**  ⟺ #{finite 0-dim bars} ≥ n/5

**E_N and S are affine in the total critical count C = m + m_v** (the number of
0-dim persistence *events*: births m + deaths m_v, balanced m_v ≈ m since
m−m_v = (A₂−A_{n−1})/2 + tie terms = O(#ties)):

* S = (n−3) − 2C − D0_tie  (identity I11; D0_tie = tie correction from A_i=0)
* E_N := S + (n−3)/3 = (4/3)(n−3) − 2C − D0_tie   [verified: N=1e5 gives
  (4/3)·1617 − 2·1067 − 124 = −102 = E_N ✓]

Hence H2.3 (|E_N| ≤ 4n/15 + O(W)) ⟺ C within ±2n/15 of 2(n−3)/3 ⟺ (C≈2m)
**m within ±n/15 of (n−3)/3** — the Eulerian centre 1/3.  The lifetime
(death−birth) of each bar is invisible to the wall; only the *count* matters.

## 2. Computed diagrams (Task 2)

Real chains — m/n → 1/3 (well inside [0.2, 0.4]):

| N | n | m | m/n | #bars M | W | life min/med/max |
|---|---|---|---|---|---|---|
| 100 | 12 | 0 | 0.000 | 2 | 2 | 6/6/6 |
| 1000 | 56 | 15 | 0.268 | 15 | 0 | 6/24/30 |
| 10⁴ | 254 | 80 | 0.315 | 82 | 2 | 6/36/192 |
| 10⁵ | 1620 | 543 | 0.335 | 557 | 14 | 6/72/324 |
| 10⁶ | 10804 | 3500 | 0.324 | 3562 | 62 | 6/102/750 |
| 2²⁰ | 8478 | 2791 | 0.329 | 2829 | 38 | 6/138/988 |
| 2²¹ | 14942 | 4983 | 0.334 | 5029 | 46 | 6/162/1476 |

Failed N (count violation is the whole story):

| N | t | m/n | kind |
|---|---|---|---|
| 44 | 0 | 0.1667 | L-fail (n>5m) |
| 488 | 0 | 0.0556 | L-fail |
| 4834 | 0 | 0.4160 | U-fail (5m>2n) |
| 5188 | 0 | 0.4237 | U-fail |

Templates (tie-free ⇒ M = m; bars listed):

| template | n | m | m/n | bars (b,d,life) | verdict |
|---|---|---|---|---|---|
| alternation [2,4,…] k=5 | 12 | 5 | 0.4167 | (2,4,2)×5 | U-fail |
| alternation span-56 [2,10,…] | 12 | 5 | 0.4167 | (2,4,2),(2,10,8)×4 | U-fail |
| flat h=6, L=12 | 13 | 0 | 0.000 | ∅ | L-fail + step=∅ |
| Λ-hump M=14 | 14 | 1 | 0.0714 | (2,14,12) | L-fail |
| w*=(2,4,8,6,10) | 6 | 1 | 0.1667 | (6,8,2) | L-fail |
| w* mirrored | 16 | 3 | 0.1875 | (6,8,2)×3,(2,10,8) | L-fail |

**Do the diagrams separate?** Yes — but *only by cardinality* m, which is the
already-exhausted combinatorial invariant.  alternation → m/n≈1/2, flat → 0,
Λ-hump/w* → ≲0.2, real → ≈1/3.  The lifetime *distributions* of the templates
(alternation: all bars lifetime 2 or 8; Λ-hump: one bar lifetime 12) do not
carry information that the count does not already carry for separation.

**Is there a persistence statistic that provably distinguishes real from bad
using ONLY reflection + admissibility?**  **No.**  Reflection (palindromic
gaps) + admissibility (local CRT/sifting) does not pin down the count: the
symmetric alternating palindrome (m/n=1/2) and the symmetric flat chain
(m/n=0) both satisfy reflection+admissibility (struct/REPORT §1, §4; sifted
models P=30,210,2310 violate both bounds).  The count m — and a fortiori any
persistence statistic derived from the gap sequence — is exactly the object
those models already show is uncontrollable by reflection+admissibility.  The
only separating statistic is m itself, and m is not separated by reflection
+admissibility.

## 3. Bottleneck stability — negative (Task 3)

Stability theorem: d_B(Dgm f, Dgm g) ≤ ‖f−g‖_∞.  But **m is a 0-th-order
invariant (diagram cardinality) and is NOT Lipschitz in the bottleneck metric**.
Demonstrated: a flat chain (m=0) and a sup-norm-2 wiggle (m=15) have bottleneck
distance ≤ 2, yet the bar count jumps by 15.  Arbitrarily many bars of
arbitrarily small persistence cost arbitrarily small bottleneck distance.

Consequences:
1. **No transfer of "typical" peak structure between neighboring N.**  G(N)
   and G(N+2) are functions on *different* domains (n−1 vs n′−1 vertices) with
   unrelated values (Goldbach representations reshuffle entirely under N→N+2);
   there is no metric in which they are close, so stability is inapplicable,
   not merely weak.
2. **No transfer chain → step-image.**  step(S) is a *decimation* (sums gaps
   over peak-to-peak intervals), not a sup-norm perturbation of S; the two are
   not close in any metric that stability uses.  The cascade (multi-round
   statement) has no persistence-stability purchase — consistent with the known
   fact that the per-round clauses do not propagate (contract/REPORT).
3. **Even when a metric exists** (real chain vs a nearby chain), cardinality is
   not controlled, so m cannot be pushed through the wall by stability.

A conditional rescue (recorded for completeness, not a route): if real chains
had a *positive minimum persistence* δ, then the δ-thresholded count would be
stable and m could transfer between δ-close chains.  Empirically real chains
show min lifetime **6** at every N ≥ 10⁴ (lifetimes 2,4 occur only at small N;
660 N ≤ 4000 have min ≤ 4).  This is not a theorem, and it does not separate
templates from real chains (they are not δ-close), so it does not open the
wall.

## 4. Verdict (Task 4)

**TDA does not open a new route.**  It provides a faithful, clean *re-encoding*
of the already-mapped structure and one precise *negative* explanation:

* The wall **is** a statement about the 0-dim persistence diagram of the gap
  sequence — specifically its **cardinality** (n/5 ≤ #bars ≤ 2n/5).  This is
  the "dictionary" and it is exact.
* Every lifetime moment of the diagram (birth/death/persistence values) is
  governed by the joint gap law — the same **level-2/3 wall (H2.3 / S-FLUC /
  GCH)** that all fourteen prior lines converge on.  TDA's extra (real-valued)
  information therefore does not reduce the hardness: it sits on top of the
  same missing input.
* The flagship stability theorem is the *wrong instrument* for the wall:
  the wall is a cardinality statement, cardinality is not bottleneck-continuous,
  and the objects one would want to compare (G(N) vs G(N+2), S vs step(S)) are
  not close in any relevant metric.  So stability cannot transfer the wall.
* Separation of templates from real chains is **by count alone**, and the count
  is not determined by reflection+admissibility — so no persistence statistic
  provably separates them on those hypotheses alone.

**Conclusion: option (b) of the brief — TDA is another confirmation of the
wall, not a new route.**  Net positive deliverable: the exact dictionary
(m = #finite 0-dim bars; E_N = (4/3)(n−3) − 2C − D0_tie, C = #events), which
gives a compact topological language for the whole reduction chain, and the
negative result that persistence stability is structurally unable to carry the
wall.  No submission.
