# Residual-aware sharp E-bound for L-goldbach-hpe18v-peaks — report

Workdir `F:\GoldBach\hpe_work\h1sharp`. **No submission.** Reads
`..\vcert\REPORT.md` (residual sets + `C_q` residue law + three-peak mod 3),
`..\logstrip\REPORT.md` + `..\logstrip\LogStrip.lean` (target `E ≤ √(2·span) − 10
+ O(log span)`, `singlePeak_span_convex`, `singlePeak_E_sqrt`),
`..\knapsack\REPORT.md` (L1 run-span ℓ²/2+O(ℓ), L2 separator P(2R)−O(Rℓ²)).

## 0. Verdict (up front)

**The claimed bound `E ≤ √(2·span) − 10 + O(log span)` is FALSE as a uniform
statement.**  The residual V-shapes that `vcert` proved admissible are genuine
carriers, and the *two-peak middle tie-free V* family breaks the √(2·span)
shape outright:

| shape | admissible at | E | span | E − √(2·span) | E/√(2·span) |
|---|---|---|---|---|---|
| unimodal k=7^t | every t | 2k−10 | 2k² | **−10.000** | →1 |
| middle tie-free V a=598 | residual | 2380 | 1435202 | **+685.8** | 1.4048 |
| middle tie-free V a=2035 | residual | 8128 | 16581182 | +2369.3 | 1.4114 |
| middle tie-free V a=5740 | residual | 22948 | 131836322 | +6710.0 | 1.4132 |

**The sharp corrected bound is**

  **E ≤ √2 · √(2·span) + O(log span)  =  √(4·span) · (1 + o(1)),**

with the leading constant **√2** sharp (the middle tie-free V family attains
`E/√(2·span) → √2`), and the sharp finite form along that family

  **E = √2 · √(2·span) − 16 + o(1)**   (`E = 4a−12`, `span = 4(a+1)²−2`,
  so `E − √2·√(2·span) = −16 + 1/(a+1) + O(1/a³)`).

The `logstrip` "max E − √(2·span) = −10.000" was correct **only over the
monotone / single-peak families** — its `exp3.py` never enumerated the
residual V-shapes.  Pricing those residuals exactly (§2) recovers the truth:
the middle V is the extremizer, and the true constant is √2, not 1.

## 1. The topology enumeration (why ≤ 2 tall peaks, and which shapes survive)

Palindromic even gap sequence = a "mountain range".  Peaks = strict local
maxima; maximal runs of non-peak positions have lengths ℓ_r; `E = Σ(ℓ_r−3)₊`.
Palindromicity forces peaks into mirror pairs (plus a possible central peak),
so a template with `m` peaks has `2` monotone **end** runs and `m−1`
V-shaped **middle** runs (each a valley).

* **≥ 3 tall peaks dies mod 3.**  `vcert/TieFreeVCert.tieTwo_cover_mod3` gives
  the uniform certificate for the *central-peak* three-peak family; the
  multi-block congruence-death argument (`knapsack` L2 separator, "V-chains die
  at the smallest prime ∤ σ") kills longer chains.  New probe (`probe_fast.py`,
  engine Q=n exact): every 4-peak and 5-peak mountain range tested is
  IMPOSSIBLE with witness q=3 (4peak 6,6,6,6 already has E/√(2·span)=1.14 but
  dies).  So **m ≤ 2** for an admissible template, i.e. at most **one** middle
  V-run.

* **m = 1 (single peak):** two monotone end runs — `L-conv` (proved,
  `LogStrip.lean`) gives `E ≤ √(2·span) − 10`, sharp at balanced unimodal.
  The *V-armed* single peak (arms are valleys, not monotone) is the 11-element
  residual set below; it is strictly weaker than the middle V (ratio ≤ 0.95).

* **m = 2 (two peaks):** two monotone end runs + **one** middle V-run.  Two
  sub-cases:
  * *short-central-peak* (the "central valley" `C=4` is actually a tiny peak,
    `2<4>2`): residual `(a,b)=(18,2),(33,2),(48,2)` with `b=2, a≡0 (mod 3)`;
    `E = 2a−8`, ratio → 1.
  * *middle tie-free V* (single minimum gap 2, the true valley): admissible
    only for `a ∈ R₂ = {598, 2035, 2838, 3960, 5740, …}` (19 of 2..20000),
    `E = 4a−12`, ratio → **√2**.  **This is the extremizer.**

## 2. Exact pricing of every residual case (engine Q=n, closed form)

### 2a. Single-peak V-arms (11 pairs, all `a,b ≤ 60`)
`arm = [2(a+1),2a,…,2,4,…,2b,2b+2]`, peak `2·max+4`.
* runs `[a+b, a+b]`,  **E = 2(a+b−3)**,
* **span = 2[(a+1)(a+2)+(b+1)(b+2)−2] + 2·max(a,b) + 4**  (exact, verified).

`E/√(2·span) ≤ 0.9504` (at `(2,60)`), `E − √(2·span) ∈ [−7.2, −2.6]`.  All
safely below √2.  (The balanced `a=b` sub-family has **no** residual up to
`m=5000`, so the would-be `→√2` extremal branch is unattainable.)

### 2b. Two-peak short-central-peak `(a,2)`, `a ≡ 0 (mod 3)`
* runs `[a−1, a−1]`,  **E = 2a−8**,
* **span = 2(a+1)(a+2) + 16**  (exact).
`E/√(2·span) → 1`, `E − √(2·span) ≈ −11.1`.  Weak.

### 2c. Middle tie-free V (the extremizer), `a ∈ R₂`
Gap sequence `[2,4,…,2a, 2a+2, 2a,…,4,2,4,…,2a, 2a+2, 2a,…,4,2]`.
* runs `[a−1, 2a−1, a−1]`,  **E = (a−4)+(2a−4)+(a−4) = 4a−12**,
* **span = 4(a+1)² − 2**  (exact, `TieFreeVCert` offsets).
Hence `E/√(2·span) = (4a−12)/√(8(a+1)²−4) = √2·(1 − 4/(a+1) + O(a⁻²)) → √2`,
and `E − √2·√(2·span) = −16 + 1/(a+1) + O(a⁻³) → −16` from below.

## 3. The sharp two-peak inequality (Lean-ready core)

The corrected bound's backbone is the exact arithmetic lemma (the 2-peak analog
of `singlePeak_span_convex`), verified symbolically:

  **(2ℓ + L)² ≤ 4·[ 2(ℓ+1)(ℓ+2) + (L+2)²/2 + (L+2) ],**

whose doubled (division-free) form is
`(2ℓ+L)² ≤ 2·[ 4(ℓ+1)(ℓ+2) + (L+2)² + 2(L+2) ]`, with
`RHS − LHS = (2ℓ−L)² + 24ℓ + 12L + 32 ≥ 0`.  Here `ℓ` = each monotone end-run
length, `L` = middle V-run length, `E = 2(ℓ−3)+(L−3) = 2ℓ+L−9`.  Equality in the
*leading* sense is `L = 2ℓ` (the balanced middle V), so

  `(E+9)² = (2ℓ+L)² ≤ 4·span  ⟹  E ≤ 2·√span − 9 = √2·√(2·span) − 9`.

Together with `L-conv` (m=1) and the m≤2 gate (§1), every admissible template
satisfies `E ≤ √2·√(2·span) + O(log span)` (the `O(log span)` is the ≤2 flat
runs, `h ≥ P(ℓ−1)`, additive and `o(√span)`).

## 4. Main theorem (corrected, exact constants)

**Theorem.**  For every locally admissible palindromic even gap sequence,

  (i)  `E ≤ √2 · √(2·span) + O(log span)`, equivalently `E ≤ 2·√(span)·(1+o(1))`;
  (ii) the constant √2 is **sharp**: the admissible two-peak middle tie-free V
       (`a ∈ R₂`) attains `E/√(2·span) → √2` and
       `E − √2·√(2·span) = −16 + o(1)`.

Worst case (extremizer): two tall peaks, a single minimum gap `2`, arm length
`a ∈ {598, 2035, 2838, 3960, 5740, …}`, giving `E = 4a−12` on
`span = 4(a+1)²−2`.

**Consequence for the lower wall.**  The `knapsack`/`logstrip` route used
`E ≤ √(2·span) ≤ √(2N)` to force `5m ≥ n`.  With the residual V-shapes priced,
that input becomes `E ≤ √2·√(2·span) ≤ √2·√(2N)` — the wall closure now needs
`5·√2·√(2N) + 30 ≤ n` instead of `5·√(2N) + 30 ≤ n`, i.e. the **wall margin is
weakened by the factor √2 ≈ 1.414**, and the closure threshold `N₀ ≈ 1.4×10⁶`
is pushed up accordingly (to ≈ 2·1.4×10⁶ = 2.8×10⁶ at the same margin, since
`n ≈ 1.32 N/log²N` and `√2` rescales the √N term).

## 5. Files

* `ground_truth.py` — engine-exact reconstruction of every residual family;
  prints E, span, `E−√(2·span)`, `E/√(2·span)`, verdict (§0/§2 tables).
* `probe_fast.py` — 4-/5-peak admissibility probe (all IMPOSSIBLE, q=3) +
  closed-form self-check of `E=4a−12`, `span=4(a+1)²−2`.
* `closed_forms.py` — exact `E`, `span` closed forms for V-arm and two-peak
  residuals.
* `ResidualSharp.lean` — Lean-ready statement: `twoPeak_span_convex`
  (proved, pure `nlinarith`) + `twoPeak_E_sqrt` + the corrected main bound
  `E ≤ √2·√(2·span)` with the `m≤2` gate as a named hypothesis.
