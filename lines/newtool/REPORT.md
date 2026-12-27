# newtool report: radical tool-building for L-goldbach-hpe18v-peaks

Workdir `F:\GoldBach\hpe_work\newtool`.  **No submission.**  Four seed ideas
(A)–(D) plus the lead's two follow-up seeds (frequency-majorant pass, global-
math pass) were developed into exact identities, all numerically verified
(0 violations where claimed), with the precise missing input stated for each.
**Verdict: no idea closes U or L unconditionally; every route collapses to the
same quantified wall, now stated in a new exact form (Theorem 6).**

Setup (desk convention): N even, full set G(N) = {s_1<...<s_k<N−s_k<...<N−s_1},
|G| = n, gaps g_i = s_{i+1}−s_i, d_i = g_i − g_{i−1} (i = 2..n−1), A_i =
sign(d_i), m = # strict peaks = #i with A_i = +1, A_{i+1} = −1
(equivalently: # downward crossings d_i > 0 > d_{i+1}), m_v = # valleys,
C = m + m_v = # turning points, S = Σ_i A_i A_{i+1} (sign autocorrelation),
B = A_2 − A_{n−1}, T1/T0/D0 = tie-adjacency counts (defs in dfpeak.py).

---

## 1. New exact identities (the tool set; all verified)

**Thm 1 (exact kernel).** D_q(x) := (1/(2q)) Σ_{a=1}^{q−1} cot(πa/q)·sin(2πax/q)
satisfies **D_q(x) = sign(x)/2 − x/q for all |x| < q** (sign(0)=0), and
1_{x>0} = 1/2 + x/q + D_q(x) for x ≠ 0.  Verified exhaustively for all
q ≤ 37, all |x|,|y| < q: 0 violations.

**Thm 2 (DFT collapse — idea (A) carries zero new information).**
[1/2 + x/q + D_q(x)]·[1/2 − y/q − D_q(y)] = (1+sign x)(1−sign y)/4 exactly,
q-independent.  Hence the double character-sum expansion of the peak
indicator is *identical* to the sign algebra; the q-dependence cancels
term by term (the linear and quadratic pieces annihilate).  Verified: 0
violations.  So idea (A) does not create new analytic leverage — but it
does give the exact transport of the problem onto exponential sums, Thm 5.

**Thm 3 (peak identities).** For ANY sequence (ties allowed):
  I1:  m = (1/4)Σ_i (1+A_i)(1−A_{i+1}) − T1/2 − T0/4
  I3:  2(m − m_v) = B + D0 − 2T1 − T0          (tie rigidity, exact)
  I4:  m = C/2 + (B + D0 − 2T1 − T0)/4         (turning-point identity)
  I11: 2C = (n−3) − D0 − S
Verified: 0 violations on 100k random even-gap sequences with ties and on
all 59,965 even N ∈ [64, 120000] (full-set convention).
*Correction to folklore:* the classical |m − m_v| ≤ 1 FAILS with ties
(52,476/100k random, 49,381/59,965 real).  The exact replacement is I3, and
|m − m_v| ≤ 1 + D0/2 (I5b, 0 violations).  Ties are the ONLY obstruction to
the classical alternation balance.

**Thm 4 (bounds ⇔ turning count ⇔ sign autocorrelation).** With
W := 3 − B + 2T1 + T0 = O(1 + T), T = #ties:
   5m ≤ 2n  ⟺  C ≤ 4n/5 − (B+D0−2T1−T0)/2  ⟺  **S ≥ −3n/5 − W**
   5m ≥ n   ⟺  C ≥ 2n/5 − (B+D0−2T1−T0)/2  ⟺  **S ≤  n/5 − W**.
Verified: 0 violations on all N ≤ 60000 and the desk failure instances sit
exactly on their walls: 4834: S=−84 < −76 (upper fail, pure alternation,
T=1); 5188: S=−83 < −71.8 (upper fail); 4078: S=−26 > −26.8 (lower fail,
barely).  Model value: S = −n/3, inside with margins 0.267n / 0.533n.
**The entire desk claim is exactly the statement that the sign
autocorrelation of the Goldbach gap process lies in [−3n/5−O(T), n/5−O(T)].**

**Thm 5 (provable collapse to level-2/3 exponential sums).**
S = 4·Σ_i D_q(d_i)D_q(d_{i+1}) + (2/q)Σ_i[d_i·sign(d_{i+1}) + d_{i+1}·sign(d_i)]
− (4/q²)Σ_i d_i d_{i+1}, and by span budget only (gaps even, Σg_i = N−6):
**|S − 4ΣDD| ≤ 4N/q + 2N²/q² ≤ 16** for q = N/2+1.  Equivalently S is, up to
an O(1) provable error, the cot-weighted sum of the level-3 sums
Σ_i ζ_q^{k d_i + l d_{i+1}} (consecutive 3-gap = 4-element windows of G(N)).
Verified at N = 10^5, 2^20 (diff 2.2 / 3.8 ≤ 16; cot reconstruction identity
(1/(2q))Σ cot·Im L2(t) = Σ D_q(d_i): diff 3e−13).

**Thm 6 (global pass, corrected and verified).**
  G1': TV(g) = Σ|d_i| ≤ (C+1+Z)·range(g), Z = # zero-separated run pairs ≤ T;
       tie-free form TV ≤ 2(m+1)·range (lead's claim; FAILS with ties, the
       correct constant is C+1+Z).  0 violations (100k random, 59,965 real).
  G2:  m ≤ TV/2, and for even gaps m ≤ **TV/4** (each downward crossing
       consumes |d_i|+|d_{i+1}| ≥ 4 on disjoint indices).  0 violations.
  G3:  circular balance R_c = F_c EXACT (true turning number 0);
       **m_c = m_v,c fails exactly when ties are present** (96,928/100k;
       59,965/59,965 real) — the exact circular identity is
       2(m_c − m_v,c) = D0_c − 2T1_c − T0_c (0 violations).
  G4:  antipodal pairing m = 2·m_half + ε, ε = 1_{h > g_{k−1}}, h = N−2s_k
       (the unique middle gap).  0 violations.
  G5:  **parity identities (mod 2, exact):** m ≡ ε (mod 2);
       m_v ≡ 1_{h < g_{k−1}} (mod 2); C ≡ 1_{h ≠ g_{k−1}} (mod 2).
       0 violations on all N ≤ 120000.
  G1–G2 vacuity, quantified: at N = 2^20 (n = 8478, TV = 985,784,
  range = 988): G1' gives m ≥ 498 vs needed n/5 = 1696 (off 3.4×);
  G2 gives m ≤ 246,446 vs needed 2n/5 = 3391 (off 72×).  Median TV/n = 48.7
  ⇒ TV/range ≈ 8×10⁻⁴·n: both global bounds are vacuous for G(N).

**Survey verdicts (classical global theorems — where each fails):**
* Gauss–Bonnet / Hopf index: net turning = 0 — G3 balance only (parity, no
  count).  * Discrete four-vertex: gives m_c ≥ 2 (one antipodal pair) — an
  O(1) lower bound, 10⁴× too weak.  * Borsuk–Ulam: antipodal pairing ⇒
  G4/G5 parity identities — counts are not parity.  * 0-dim persistence:
  the elder rule pairs maxima bijectively with minima around the circle —
  structure, no bound on the number of pairs.  * Sturm oscillation: requires
  g_i to solve a fixed 2nd-order linear recurrence; the Goldbach gap sequence
  does not; the discrete maximum principle kills peaks only for harmonic
  sequences, and the deviation from harmonicity IS d_i − d_{i+1}, the very
  sequence whose crossings we count.

---

## 2. Idea-by-idea results

### (A) Character-sum / DFT route — exact, and it collapses (no leverage)
All identities of §1 verified.  The quantitative picture (freqmajor.py,
N = 2^20, q = 524,289):
* Level-1 (twisted binary-Goldbach sum) F_G(t) = Σ_{s∈G} ζ_q^{ts}: FFT over
  all t; max|F_G(t)| = n (=8475); |F_G(1)| = 217.
* Level-2 L2(t) = Σ_i ζ^{t d_i}: cot-weighted mass spread across ALL
  frequency decades ([1,20): 5.0e9; [20,100): 2.3e9; [100,1000): 2.5e9;
  [1000,262144): 3.6e8) — no small-frequency miracle; the identity needs the
  full range.
* **Decoupling is vacuous by a measured factor:** the unthinned triple sum
  F_G(1)·F_G(−2)·F_G(1) = 8.4×10⁶ exceeds L2(1) = 8476 by 988× ≈ n/8.6 —
  i.e. dropping consecutiveness (the only move that reduces to the level-1
  circle-method for r(N)) loses the content.  Confirmed: the per-N error
  term is NOT the level-1 binary-Goldbach minor-arc object; it is the
  level-2/3 consecutive sum, and bounding it pointwise is the minor-arc
  problem at level ≥ 2 — the same wall, now measured.
* Level-3 L3(k,l) = Σ_i ζ^{k d_i + l d_{i+1}} matches the independent-gap
  model n·Ĝ(k)Ĝ(l−k)Ĝ(−l) at every tested frequency: ratios 1.000, 1.000,
  1.000, 0.998 (k,l ≤ 500), 1.091 at (5000,3000).  The model is right; the
  wall is proving the match.

### (A') Bounded-frequency majorant/minorant (lead seed) — cannot close
With modulus q = N/2+1, even K = 16 gives empirical defect ε ≈ 1 (support
must reach the frequency scale of the observed d-range).  With the
observed-range modulus q_obs = 2D+1 = 1861 (D = max|d| = 930 at 2^20),
deterministic truncated-cot majorants P_K (no LP; freqcot.py):
  K:      1     2     4     8    16    32    64    96   128   192   256
  U-bound 8542  8580  8604  8565  8426  8144  7606  7101  6640  5862  5285
  target 2n/5 = 3391;  eps_K = 0.498 → 0.270 (K=256).
The margin is −1893 at K = 256; extrapolating the exact error law
eps_K ≈ 1/2 − (1/π)Si(2πK/q_obs) (fitted, matches data), closing U requires
eps ≤ (2n/5 − m)/n = 0.0708, i.e. **K ≈ 470 ≈ D/2** — the frequency support
must scale with the observed d-range (≈ c·log²N in N), never O(1).  The
L-side truncated-cot minorant plateaus at ≈237 (target 1696) — bounded
support fails there too.  The error terms at that support are exactly the
L3 sums at modulus q_obs — the level-3 wall, unchanged.  **Conclusion:
bounded-frequency support cannot close U or L; the minimal support is
K ≈ D/2 with the L3 sums as the unavoidable input.**

### (B) Polynomial majorization — reduces to moment inputs that are not provable
* Provable per-N moments (verified exactly, integer arithmetic):
  P1 Σ_{s∈G} s = nN/2 (antipodal); P2 Σ(2s−N)^k = 0, k odd; P3 Σg_i = N−6
  (span); P4 Σd_i = g_{n−1} − g_1 (telescoping).  These are ALL the provable
  moment content: every even centered element moment, every gap moment
  Σg_i^r (r ≥ 2), and every consecutive mixed moment M_{r,s} = Σ d_i^r d_{i+1}^s
  (r+s ≥ 2) is exactly the spacing law — no unconditional n-scale bound.
* The provable quadratic bound is not absurd (M_{2,0} = 2.27×10⁸ vs provable
  9.17×10⁸, factor 4) but the desk needs n-scale precision in the PRODUCT
  Σ P(d_i)P(−d_{i+1}), and even exact second moments do not determine m.
* Integer-polynomial LP (degree d, observed grid ±930, data-driven
  objective): U-bound = 8572 (d=1), 8219 (2), 8338 (3), 7393 (4) vs target
  3391 — margin ≤ −4001; degree must reach the d-scale resolution
  (d ~ D/d_typ ~ 10–20).  Two-scale split (polymajor.py Part 3): the tail
  #(|d| > T) is provable only for T ≥ 512 (≤ TV/T ≤ N/T), and the bulk then
  needs the polynomial sandwich at degree ~ T/d_typ — the same joint-law
  input.  **Missing input (B), exact: bounds Σ_i d_i^r d_{i+1}^s ≪ n·(c·ḡ)^{r+s}
  for r+s ≤ ~20 — the level-3 spacing moments.**

### (C) Invariants under step — exact ones exist, none carries the bounds
invariant.py (N = 2^16..2^20, all rounds): elements always odd (C1 ✓ every
round), gaps always even (C2 ✓), sign-algebra identities I1/I3/I4 hold every
round (C3, combinatorial), monotone-run span law s ≤ √N (C6).  Quasi-monotone
potentials on real G(N) for 6 rounds: span ↓, #runs ↓, #ties ↓, min-gap ↑,
TV ↓ (one exception at t=5), while **max gap ↑** (gaps merge).  BUT: the same
potentials behave identically on the dense sifted model (mod 30030, c=11440),
which violates the desk at t=6 (n=4, m=0 → 5m < n) and t=7 (n=0) — so no
invariant provable from parity/evenness/sign algebra/run laws can close the
desk; any such proof would apply to the dense model.  The ratio m_t/n_t
itself is the only quantity separating G(N) ([0.29, 0.33] all rounds) from
the dense model (collapse to 0) — and it is arithmetic, not combinatorial.
**Missing input (C): none exists — invariants alone cannot close either side
(quantified by the dense-model failure with identical invariants).**

### (D) F2 / finite-field model — theorem in the model, transfer = the wall
* F2 is degenerate (exact): all gaps are even, and peak(λ·g) = peak(g) for
  λ > 0 (homogeneous strict inequalities) — the process is scale-free and
  mod 2 carries zero information.
* Model theorem (exact + MC): for the uniform random n-subset of Z/qZ
  (q → ∞), the peak count has the Eulerian law (recurrence verified):
  E[m] = (n−3)/3, Var[m] = 2(n+1)/45 (matches lit), and
  P(5m<n) = 6.6e−3, 1.1e−5, 3.8e−11, 2.1e−18, 1.8e−36
  P(5m>2n) = 2.7e−2, 4.4e−3, 1.4e−4, 1.7e−6, 3.5e−11
  for n = 30, 60, 120, 200, 400 (≈ exp(−0.2n) / exp(−0.05n)).  MC
  (n=400, q=2^16, 300 trials): E[m]/n = 0.3301, E[C]/n = 0.6590,
  E[S]/n = −0.3317, E[b]/n = 0.1315 (2/15 = 0.1333), 0 failures.
* Real G(N) at 2^20: m/n = 0.3292, C/n = 0.6531, S/n = −0.3457,
  b/n = 0.1366, ties/n = 0.0201 — the empirical window statistics track the
  model at every level (also the L3 ratios 1.000 of §2A).
* Transfer principle (precise): the desk bounds hold ⇔ C ∈ [2n/5−O(T),
  4n/5−O(T)] (Thm 4).  C = Σ_i 1_{d_i d_{i+1} < 0} is a 3-gap window count
  with bounded differences, so the model theorem transfers under the
  hypothesis **H(ε): for every large even N, the empirical joint law of
  (d_i, d_{i+1}) is within TV distance ε of the exchangeable law**; in
  Fourier form: |Σ_i ζ_{2D+1}^{k d_i + l d_{i+1}} − n Ĝ(k)Ĝ(l−k)Ĝ(−l)| ≤ ε n
  for |k|,|l| ≤ 2D+1 (D = max|d| ~ c·log²N).  Needed: ε ≤ margin/2 =
  0.033n (U) / 0.067n (L).  This hypothesis is model-true (verified) and is
  exactly the level-3 spacing equidistribution at polylog modulus — the
  precise bridge, currently open; it is strictly between the provable
  (level-1 minor arcs of r(N), Thm 5's O(1) part) and the unprovable
  (fixed-k HL).

---

## 3. Bottom line

1. The cleanest new statement of the claim: **5m ≤ 2n ⟺ S ≥ −3n/5 − W and
   5m ≥ n ⟺ S ≤ n/5 − W**, where S = Σ sign(g_i−g_{i−1})sign(g_{i+1}−g_i) is
   the sign autocorrelation of the gap process and W = 3−B+2T1+T0 = O(1+T).
   Model: S = −n/3 (margins 0.267n/0.533n); the failure census sits exactly
   on the two walls.
2. Every proposed tool (DFT/cot kernels, polynomial majorants, bounded
   frequency support, TV/global topology, invariants, F2) either collapses
   to an exact identity with no new leverage, or reduces the claim to the
   SAME quantified input: control of the consecutive 3-gap (4-element)
   exponential sums L3(k,l) — equivalently the joint law of (d_i, d_{i+1}) —
   at n-scale precision.  The level-1 circle method is provable but vacuous
   for these sums (decoupling loses a factor ≈ n/8.6 ≈ 10³ at 2^20).
3. Genuinely new exact artifacts delivered: the kernel identity D_q =
   sign/2 − x/q; the DFT collapse theorem; the tie-rigidity identity
   2(m−m_v) = B + D0 − 2T1 − T0 (ties are the sole obstruction to the
   classical balance, and its circular form); the turning-point identity
   m = C/2 + O(T); the S-form equivalence with exact constants; the provable
   collapse |S − 4ΣDD| ≤ 16; the parity identities m ≡ 1_{h>g_{k−1}} (mod 2)
   and C ≡ 1_{h≠g_{k−1}} (mod 2); the corrected TV bounds G1'/G2; the
   measured frequency-support requirement K ≈ D/2 for the sandwich route.
4. Neither U nor L is closed unconditionally.  The precise missing input,
   common to all four ideas, is stated exactly in §2(D): the level-3 spacing
   equidistribution hypothesis H(ε), ε = 0.03–0.07, at modulus 2D+1
   (polylog in N).  It is model-true with wide margins and beyond current
   unconditional methods — the same wall as prove_b/wild2, now reduced to a
   single 3-gap statistic with exact constants.

## 4. Files

* `dfpeak.py` — Thm 1–5 identity verification (exhaustive small q; 100k
  random; all even N ≤ 120000; level-sums at 10^5, 2^20).  **0 violations.**
* `freqmajor.py` — FFT mass analysis of F_G/L2, cot reconstruction, L3 vs
  model ratios, decoupling ratio, LP sandwich (K-curve).
* `freqcot.py` — deterministic truncated-cot majorant/minorant K-curve
  (U closes only at K ≈ 470 ≈ D/2; L plateaus).
* `polymajor.py` — provable moment inventory P1–P5; integer-polynomial
  majorants (d ≤ 4 vacuous); two-scale split table.
* `invariant.py` — round-by-round invariant scan (C1–C7) + dense-model
  contrast (c=11440 violates t=6,7 with the same invariants).
* `f2model.py` + Eulerian-law computations — model theorem (exact law,
  tails exp(−0.2n)/exp(−0.05n), MC match) and the transfer hypothesis H(ε).
* `globalmath.py` — G1'–G6 verified (0 violations), vacuity margins
  quantified; the circular tie identity and the parity identities.
