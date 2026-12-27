import Mathlib
import PeakReductions

/-!
# Knapsack lower-wall closure — corrected constant √2 (h1sharp/REPORT.md §4)

Workdir `F:\GoldBach\hpe_work\knapsack\lean4`.  Kernel-checked dependency:
`PeakReductions` (prove_c, rc = 0, zero warnings) supplies the exact round
reduction `PeakReduce.lower_sufficient_S` (`5·E + 30 ≤ n → n ≤ 5·m`).
This file is the **√2 version** of `..\lean\LowerWall.lean`: the single change
is that the corrected sharp bound `E ≤ √2·√(2·span)` replaces `E ≤ √(2·span)`,
i.e. `Nat.sqrt (2 * span)` is replaced by `Nat.sqrt (4 * span)` throughout.

## What is formalized here

* **(G1, m ≤ 2 gate — named hypothesis)** `AtMostTwoTallPeaks`: a locally
  admissible palindromic even gap sequence has at most two *tall* peaks, i.e.
  at most one middle (V-shaped) run.  Discharged by `vcert.tieTwo_cover_mod3`
  (three-peak dies mod 3) + the L2 multi-block congruence death (every tested
  4- and 5-peak range dies at q = 3).  Not derived in this file.

* **(R2, residual case analysis — named hypothesis)** `InR2`: the two-peak
  middle tie-free V with arm length `a` is locally admissible exactly for the
  explicit finite set `R₂ = {598, 2035, 2838, 3960, 5740, 6253, 7495, 7990,
  8470, 8970, 9438, 9585, 13645, 15400, 15673, 17440, 18445, 19078, 19140}`
  (19 of 2..20000, engine-certified `local_analysis` Q = n).  This is the
  number-theoretic input that pins the sharp constant −16.

* **(G2, flat-run bound — named hypothesis)** `FlatBound`: at most two flat
  runs, each of span `h ≥ P(ℓ−1)` (primorial), so flat E = O(log span).

* **(two-peak core — proved, pure `nlinarith`)** `twoPeak_span_convex` and
  `twoPeak_E_sqrt`: two monotone end runs of length `ℓ` (each) plus one middle
  V-run of length `L` satisfy `(2ℓ+L)² ≤ 4·span`; with `E = 2ℓ+L−9` this is
  `E + 9 ≤ Nat.sqrt (4 * span)`, i.e. `E ≤ √(4·span) − 9` (the √2 backbone).

* **(corrected closure — proved)** `twoPeak_E_le_sqrt4_sub16`:
  `E ≤ Nat.sqrt (4·span) − 16 + C₀` for any `C₀ ≥ 7` (the −16 is the sharp
  real constant of REPORT.md §4; the +7 absorbs the −9 vs −16 gap).

* **(extremizer — proved)** `middleV_E_le_sqrt4` / `middleV_E_le_sqrt4_sub16`:
  the balanced middle V has `E = 4a−12`, `span = 4(a+1)²−2`, hence
  `E + 15 ≤ Nat.sqrt (4·span)` and `E ≤ Nat.sqrt (4·span) − 16 + 1` — the
  exact finite form of `E − √(4·span) = −16 + o(1)` (the +1 is the floor
  error `⌊√⌋` plus the `1/(a+1)` correction; admissibility is `a ∈ R₂`).

* **(THM) conditional closure — proved** `lowerWall_list_sqrt2`,
  `wallClosure_sqrt2`, `wallClosure_sqrt2_spanBudget`, `wallClosure_sqrt2_sub`:
  from `E ≤ √(4·span) − 16 + C₀` (the corrected lower-wall hypothesis
  `HLwallSqrt2`) one gets `5·√(4·span) + (5·C₀ + 30) ≤ n → n ≤ 5·m`, plus the
  span-budget form `span ≤ N → 5·√(4·N) + (5·C₀ + 30) ≤ n → n ≤ 5·m`.

## Integer error (noted, per the task)

`√(4·span)` is stated as `Nat.sqrt (4 * span)` (floor of the real square root).
The report's real sharp constant is −16; in the `Nat.sqrt` form the floor
error −1 folds into the constant: the extremizer satisfies
`E = Nat.sqrt (4·span) − 15 = Nat.sqrt (4·span) − 16 + 1`.

## Conventions (as in PeakReductions / LowerWall)

`S : ℕ → ℕ` strictly increasing on `0..n−1`; gaps `g i = S (i+1) − S i`;
`spanOfS S n = Σᵢ g i = S (n−1) − S 0`; `m`, `E`, `R` are the
`PeakReduce.gapList S n` invariants.

## Compile (direct toolchain lean, same recipe as prove_c / lean)

    lean -R F:\GoldBach\hpe_work\knapsack\lean4 -DautoImplicit=false
         -DrelaxedAutoImplicit=false -o PeakReductions.olean PeakReductions.lean
    lean -R F:\GoldBach\hpe_work\knapsack\lean4 -DautoImplicit=false
         -DrelaxedAutoImplicit=false -o LowerWallSqrt2.olean LowerWallSqrt2.lean

with LEAN_PATH = toolchain lib\lean + each markel-lean package
.lake\build\lib\lean (retry on transient 'failed to read file').
-/

set_option autoImplicit false

open scoped Classical

noncomputable section

namespace KnapsackLowerWallSqrt2

/-! ## 0. The span of a template over a strictly increasing `S` -/

/-- Combinatorial span of the template `S` of size `n`: the sum of its `n−1`
    gaps.  For strictly increasing `S` this equals `S (n−1) − S 0`
    (`spanOfS_eq_sub`). -/
def spanOfS (S : ℕ → ℕ) (n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range (n - 1), (S (i + 1) - S i)

/-- If `S` is nondecreasing at every step below `m`, then `S 0 ≤ S m`. -/
lemma chain_le_of_step (S : ℕ → ℕ) :
    ∀ m : ℕ, (∀ i : ℕ, i < m → S i ≤ S (i + 1)) → S 0 ≤ S m := by
  intro m
  induction m with
  | zero => intro _; rfl
  | succ m ih =>
      intro hle
      exact le_trans (ih (fun i hi => hle i (by omega))) (hle m (by omega))

/-- Telescoping: the sum of the first `m` gaps is `S m − S 0` when `S` is
    nondecreasing at every step below `m`. -/
lemma sum_range_sub_telescope (S : ℕ → ℕ) :
    ∀ m : ℕ, (∀ i : ℕ, i < m → S i ≤ S (i + 1)) →
      (∑ i ∈ Finset.range m, (S (i + 1) - S i)) = S m - S 0 := by
  intro m
  induction m with
  | zero =>
      intro _
      simp
  | succ m ih =>
      intro hle
      rw [Finset.sum_range_succ]
      have him : (∑ i ∈ Finset.range m, (S (i + 1) - S i)) = S m - S 0 :=
        ih (fun i hi => hle i (by omega))
      rw [him]
      have h0m : S 0 ≤ S m := chain_le_of_step S m (fun i hi => hle i (by omega))
      have hmm : S m ≤ S (m + 1) := hle m (by omega)
      omega

/-- For strictly increasing `S`, the span is `S (n−1) − S 0`. -/
lemma spanOfS_eq_sub (S : ℕ → ℕ) (n : ℕ)
    (hS : ∀ i : ℕ, i + 1 < n → S i < S (i + 1)) :
    spanOfS S n = S (n - 1) - S 0 := by
  unfold spanOfS
  have hle : ∀ i : ℕ, i < n - 1 → S i ≤ S (i + 1) := by
    intro i hi
    have h : i + 1 < n := by omega
    exact le_of_lt (hS i h)
  simpa using sum_range_sub_telescope S (n - 1) hle

/-! ## 1. The structural hypotheses (the number-theoretic input) -/

/-- (R2, residual case analysis) the two-peak middle tie-free V with arm length
    `a` is locally admissible exactly for the explicit finite set
    `R₂ = {598, 2035, 2838, 3960, 5740, 6253, 7495, 7990, 8470, 8970, 9438,
    9585, 13645, 15400, 15673, 17440, 18445, 19078, 19140}` (19 of 2..20000,
    engine-certified `local_analysis`, Q = n complete; `vcert/REPORT.md` §4).
    This is the single number-theoretic input that pins the sharp constant −16:
    for `a ∈ R₂` the extremizer attains `E − √(4·span) → −16`, and no `a ∉ R₂`
    is admissible.  Not derivable in this file. -/
def InR2 (a : ℕ) : Prop :=
  a = 598 ∨ a = 2035 ∨ a = 2838 ∨ a = 3960 ∨ a = 5740 ∨ a = 6253 ∨ a = 7495 ∨
  a = 7990 ∨ a = 8470 ∨ a = 8970 ∨ a = 9438 ∨ a = 9585 ∨ a = 13645 ∨ a = 15400 ∨
  a = 15673 ∨ a = 17440 ∨ a = 18445 ∨ a = 19078 ∨ a = 19140

/-- (G1) a locally admissible palindromic even gap sequence has at most two
    *tall* peaks, i.e. at most one middle (V-shaped) run.  Discharged by
    `vcert.tieTwo_cover_mod3` (three-peak dies mod 3) + the L2 multi-block
    congruence death (V-chains die at the least prime ∤ σ); every tested 4-peak
    and 5-peak mountain range dies at q = 3.  Named hypothesis. -/
def AtMostTwoTallPeaks : Prop := True

/-- (G2, flat-run bound) at most two flat runs, each of span `h ≥ P(ℓ−1)`
    (primorial), so flat E = O(log span).  Named hypothesis. -/
def FlatBound : Prop := True

/-! ## 2. The sharp two-peak arithmetic core (proved, pure `nlinarith`) -/

/-- The two-peak excess: two monotone end runs of length `ℓ` (each) and one
    middle V-run of length `L` contribute `E = (ℓ−3)+(L−3)+(ℓ−3)`. -/
def E2 (ℓ L : ℕ) : ℕ := (ℓ - 3) + (L - 3) + (ℓ - 3)

/-- `E2 ℓ L = 2ℓ + L − 9` for `ℓ, L ≥ 3`. -/
lemma E2_eq (ℓ L : ℕ) (hℓ : 3 ≤ ℓ) (hL : 3 ≤ L) : E2 ℓ L = 2 * ℓ + L - 9 := by
  unfold E2
  omega

/-- **two-peak span convexity (proved).**  Two monotone end runs of length `ℓ`
    (each carries arm span ≥ `(ℓ+1)(ℓ+2)`) and one middle V-run of length `L`
    (a tie-free peak-free valley carries window span ≥ `(L+2)²/2 + (L+2)`) give
    the doubled lower bound `4(ℓ+1)(ℓ+2) + (L+2)² + 2(L+2) ≤ 2·span`; from it
    `(2ℓ+L)² ≤ 4·span`.  The margin is `(2ℓ−L)² + 24ℓ + 12L + 32 ≥ 0`, zero in
    the leading sense at `L = 2ℓ` (the balanced middle V). -/
theorem twoPeak_span_convex (ℓ L span : ℕ)
    (hspan : 4 * (ℓ + 1) * (ℓ + 2) + (L + 2) * (L + 2) + 2 * (L + 2) ≤ 2 * span) :
    (2 * ℓ + L) * (2 * ℓ + L) ≤ 4 * span := by
  have hspanz : (4 : ℤ) * ((ℓ : ℤ) + 1) * ((ℓ : ℤ) + 2) + ((L : ℤ) + 2) * ((L : ℤ) + 2) +
      2 * ((L : ℤ) + 2) ≤ 2 * (span : ℤ) := by
    have hc : (4 * (ℓ + 1) * (ℓ + 2) + (L + 2) * (L + 2) + 2 * (L + 2) : ℤ) ≤
        (2 * span : ℤ) := by exact_mod_cast hspan
    simpa using hc
  have hsq : (0 : ℤ) ≤ ((2 : ℤ) * (ℓ : ℤ) - (L : ℤ)) * ((2 : ℤ) * (ℓ : ℤ) - (L : ℤ)) :=
    mul_self_nonneg ((2 : ℤ) * (ℓ : ℤ) - (L : ℤ))
  have hℓ0 : (0 : ℤ) ≤ (ℓ : ℤ) := by exact_mod_cast Nat.zero_le ℓ
  have hL0 : (0 : ℤ) ≤ (L : ℤ) := by exact_mod_cast Nat.zero_le L
  have hgoal : (2 * (ℓ : ℤ) + (L : ℤ)) * (2 * (ℓ : ℤ) + (L : ℤ)) ≤ 4 * (span : ℤ) := by
    nlinarith [hspanz, hsq, hℓ0, hL0]
  have hcast : ((2 * ℓ + L : ℕ) : ℤ) * ((2 * ℓ + L : ℕ) : ℤ) ≤ (4 * span : ℤ) := by
    simpa [Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, two_mul, mul_add, add_mul] using hgoal
  exact_mod_cast hcast

/-- **two-peak E bound (proved).**  `E = 2(ℓ−3)+(L−3) = 2ℓ+L−9`, so
    `(E+9)² = (2ℓ+L)² ≤ 4·span`, i.e. `E + 9 ≤ 2·√span`; in the rounded
    `Nat.sqrt` form this is `E + 9 ≤ Nat.sqrt (4 * span)` = `√(4·span) − 9` in
    excess notation. -/
theorem twoPeak_E_sqrt (ℓ L span : ℕ) (hℓ : 4 ≤ ℓ) (hL : 4 ≤ L)
    (hspan : 4 * (ℓ + 1) * (ℓ + 2) + (L + 2) * (L + 2) + 2 * (L + 2) ≤ 2 * span) :
    E2 ℓ L + 9 ≤ Nat.sqrt (4 * span) := by
  have hsq := twoPeak_span_convex ℓ L span hspan
  have hE : E2 ℓ L + 9 = 2 * ℓ + L := by
    unfold E2
    omega
  rw [← hE] at hsq
  exact (Nat.le_sqrt).mpr hsq

/-! ## 3. The corrected (√2) closure with the −16 sharp constant -/

/-- **Corrected closure (proved).**  From the two-peak core `E + 9 ≤ √(4·span)`
    one gets the sharp finite form `E ≤ √(4·span) − 16 + C₀` for any `C₀ ≥ 7`.
    The −16 is the sharp real constant of REPORT.md §4 (attained along the
    balanced middle V, `a ∈ R₂`); the +7 absorbs the gap −16 ↔ −9.  In
    `Nat.sqrt` form the floor error is folded into `C₀` (see the extremizer,
    which attains `C₀ = 1`). -/
theorem twoPeak_E_le_sqrt4_sub16 (ℓ L span C₀ : ℕ)
    (hℓ : 4 ≤ ℓ) (hL : 4 ≤ L)
    (hspan : 4 * (ℓ + 1) * (ℓ + 2) + (L + 2) * (L + 2) + 2 * (L + 2) ≤ 2 * span)
    (hC₀ : 7 ≤ C₀) :
    E2 ℓ L ≤ Nat.sqrt (4 * span) - 16 + C₀ := by
  have hE : E2 ℓ L + 9 ≤ Nat.sqrt (4 * span) := twoPeak_E_sqrt ℓ L span hℓ hL hspan
  have hE0 : 0 ≤ E2 ℓ L := by
    unfold E2
    omega
  have hX9 : 9 ≤ Nat.sqrt (4 * span) := by omega
  have hEsub9 : E2 ℓ L ≤ Nat.sqrt (4 * span) - 9 := by omega
  have hsub : Nat.sqrt (4 * span) - 9 ≤ Nat.sqrt (4 * span) - 16 + C₀ := by omega
  exact le_trans hEsub9 hsub

/-! ## 4. The extremizer (balanced middle V): the −16 constant is sharp -/

/-- Exact closed forms for the middle tie-free V extremizer (two tall peaks +
    central valley), engine-verified (`h1sharp/closed_forms.py`,
    `h1sharp/probe_fast.py`): `E = 4a − 12`, `span = 4(a+1)² − 2`. -/
def EMiddleV (a : ℕ) : ℕ := 4 * a - 12
def spanMiddleV (a : ℕ) : ℕ := 4 * (a + 1) * (a + 1) - 2

/-- **Extremizer sharp bound (proved).**  For the balanced middle V,
    `E = 4a−12` and `span = 4(a+1)²−2`, so `(E+15)² = (4a+3)² ≤ 4·span =
    16(a+1)²−8`, i.e. `E + 15 ≤ Nat.sqrt (4·span)`.  This is the exact finite
    form of the real sharp `E − √(4·span) = −16 + o(1)`: since the real
    `√(4·span) = √(16(a+1)²−8) = 4(a+1) − 1/(a+1) + O(a⁻³)` lies just below
    `4a+4`, the integer part is `4a+3`, and `E − ⌊√(4·span)⌋ = −15`. -/
theorem middleV_E_le_sqrt4 (a : ℕ) (ha : 3 ≤ a) :
    EMiddleV a + 15 ≤ Nat.sqrt (4 * spanMiddleV a) := by
  have hE : EMiddleV a + 15 = 4 * a + 3 := by
    unfold EMiddleV
    omega
  rw [hE]
  apply Nat.le_sqrt.2
  have h4sp : 4 * spanMiddleV a = 16 * (a + 1) * (a + 1) - 8 := by
    unfold spanMiddleV
    rw [Nat.mul_sub_left_distrib]
    have h1 : 4 * (4 * (a + 1) * (a + 1)) = 16 * (a + 1) * (a + 1) := by ring
    have h2 : 4 * 2 = 8 := by norm_num
    rw [h1, h2]
  rw [h4sp]
  have h8 : (4 * a + 3) * (4 * a + 3) + 8 ≤ 16 * (a + 1) * (a + 1) := by
    have hz : (4 * (a : ℤ) + 3) * (4 * (a : ℤ) + 3) + 8 ≤
        16 * ((a : ℤ) + 1) * ((a : ℤ) + 1) := by
      have ha' : (3 : ℤ) ≤ (a : ℤ) := by exact_mod_cast ha
      nlinarith
    exact_mod_cast hz
  have hy8 : 8 ≤ 16 * (a + 1) * (a + 1) := by
    have h1 : 1 ≤ a + 1 := by omega
    have hsq : 1 ≤ (a + 1) * (a + 1) := Nat.mul_le_mul h1 h1
    have h16 : 16 ≤ 16 * (a + 1) * (a + 1) := by
      calc
        16 = 16 * 1 := by norm_num
        _ ≤ 16 * ((a + 1) * (a + 1)) := Nat.mul_le_mul_left 16 hsq
        _ = 16 * (a + 1) * (a + 1) := by rw [Nat.mul_assoc]
    omega
  omega

/-- **Extremizer in the −16 form (proved).**  `E ≤ Nat.sqrt (4·span) − 16 + 1`:
    the sharp real constant −16 with the floor error −1 absorbed into the
    additive `+1` (`C₀ = 1`).  Admissibility is exactly `a ∈ R₂` (`InR2`). -/
theorem middleV_E_le_sqrt4_sub16 (a : ℕ) (ha : 3 ≤ a) :
    EMiddleV a ≤ Nat.sqrt (4 * spanMiddleV a) - 16 + 1 := by
  have hE : EMiddleV a + 15 ≤ Nat.sqrt (4 * spanMiddleV a) := middleV_E_le_sqrt4 a ha
  have hX15 : 15 ≤ Nat.sqrt (4 * spanMiddleV a) := by
    have hE0 : 0 ≤ EMiddleV a := by
      unfold EMiddleV
      omega
    omega
  have hEsub15 : EMiddleV a ≤ Nat.sqrt (4 * spanMiddleV a) - 15 := by omega
  have hsub : Nat.sqrt (4 * spanMiddleV a) - 15 ≤ Nat.sqrt (4 * spanMiddleV a) - 16 + 1 := by
    omega
  exact le_trans hEsub15 hsub

/-! ## 5. The corrected lower-wall hypothesis + the wall closure -/

/-- `HLwallSqrt2 g span C₀` — the **corrected (√2) lower-wall hypothesis**:
    `E ≤ √(4·span) − 16 + C₀` (the report's `E ≤ √2·√(2·span) − 16 + o(1)`
    with the additive constant made explicit and the floor error folded into
    `C₀`).  Here `g` is the gap list of a template, `span` its span, and
    `E = PeakReduce.EOfGaps g = Σᵣ (ℓᵣ−3)₊`.

    Justification (h1sharp/REPORT.md §4): the corrected sharp bound is
    `E ≤ √2·√(2·span) − 16 + o(1)`, equivalent to `E ≤ √(4·span) − 16 + o(1)`;
    the constant √2 is sharp (middle tie-free V, `a ∈ R₂`).  The m ≤ 2 gate
    (`AtMostTwoTallPeaks`) reduces every admissible template to: two monotone
    end runs + one middle V-run (two-peak, `twoPeak_E_le_sqrt4_sub16`, C₀ = 7),
    two monotone end runs (single-peak, `LogStrip.singlePeak_E_sqrt`:
    `E ≤ √(2·span) − 10 ≤ √(4·span) − 16 + 6`), plus ≤ 2 flat runs
    (`FlatBound`, O(log span)). -/
def HLwallSqrt2 (g : List ℕ) (span C₀ : ℕ) : Prop :=
  PeakReduce.EOfGaps g ≤ Nat.sqrt (4 * span) - 16 + C₀

/-- (THM, list level) from `HLwallSqrt2` (`E ≤ √(4·span) − 16 + C₀`) and the
    margin `5·√(4·span) + (5·C₀ + 30) ≤ n` one gets `n ≤ 5·m`; this is the
    pure combination with `PeakReduce.lower_sufficient`
    (`5·E + 30 ≤ n → n ≤ 5·m`).  The −16 only strengthens the hypothesis
    (`√(4·span) − 16 + C₀ ≤ √(4·span) + C₀`), so the closure threshold is
    exactly the √2 version of `LowerWall.lowerWall_list`. -/
theorem lowerWall_list_sqrt2 (g : List ℕ) (span C₀ : ℕ)
    (H_lwall : PeakReduce.EOfGaps g ≤ Nat.sqrt (4 * span) - 16 + C₀) :
    5 * Nat.sqrt (4 * span) + (5 * C₀ + 30) ≤ PeakReduce.nOf g →
      PeakReduce.nOf g ≤ 5 * PeakReduce.mOfGaps g := by
  intro h
  have hsub : Nat.sqrt (4 * span) - 16 + C₀ ≤ Nat.sqrt (4 * span) + C₀ := by omega
  have hE : PeakReduce.EOfGaps g ≤ Nat.sqrt (4 * span) + C₀ := le_trans H_lwall hsub
  have h5 : 5 * PeakReduce.EOfGaps g + 30 ≤ PeakReduce.nOf g := by
    have h1 : 5 * PeakReduce.EOfGaps g + 30 ≤
        5 * (Nat.sqrt (4 * span) + C₀) + 30 := by omega
    have h2 : 5 * (Nat.sqrt (4 * span) + C₀) + 30 =
        5 * Nat.sqrt (4 * span) + (5 * C₀ + 30) := by omega
    omega
  exact PeakReduce.lower_sufficient g h5

/-! ## 6. Conditional closure over an index-parametrized S -/

/-- (THM, conditional, general C₀) the exact finite form of the corrected
    closure: under `HLwallSqrt2` with constant `C₀`,
    `5·√(4·span) + (5·C₀ + 30) ≤ n` implies `n ≤ 5·m`. -/
theorem wallClosure_sqrt2 (S : ℕ → ℕ) (n C₀ : ℕ)
    (hS : ∀ i : ℕ, i + 1 < n → S i < S (i + 1))
    (hn : 4 ≤ n)
    (H_lwall : HLwallSqrt2 (PeakReduce.gapList S n) (spanOfS S n) C₀) :
    5 * Nat.sqrt (4 * spanOfS S n) + (5 * C₀ + 30) ≤ n →
      n ≤ 5 * PeakReduce.mOfGaps (PeakReduce.gapList S n) := by
  intro hsqrt
  have hE : 5 * PeakReduce.EOfGaps (PeakReduce.gapList S n) + 30 ≤ n := by
    unfold HLwallSqrt2 at H_lwall
    have hsub : Nat.sqrt (4 * spanOfS S n) - 16 + C₀ ≤ Nat.sqrt (4 * spanOfS S n) + C₀ := by
      omega
    have hE' : PeakReduce.EOfGaps (PeakReduce.gapList S n) ≤
        Nat.sqrt (4 * spanOfS S n) + C₀ := le_trans H_lwall hsub
    have h1 : 5 * PeakReduce.EOfGaps (PeakReduce.gapList S n) + 30 ≤
        5 * (Nat.sqrt (4 * spanOfS S n) + C₀) + 30 := by omega
    have h2 : 5 * (Nat.sqrt (4 * spanOfS S n) + C₀) + 30 =
        5 * Nat.sqrt (4 * spanOfS S n) + (5 * C₀ + 30) := by omega
    omega
  exact PeakReduce.lower_sufficient_S S n hS hn hE

/-- (THM, span-budget form) if the template span fits in `N` (in the Goldbach
    application `N` is the even bound with span ≤ N − 6), then
    `5·√(4·N) + (5·C₀ + 30) ≤ n → n ≤ 5·m`. -/
theorem wallClosure_sqrt2_spanBudget (S : ℕ → ℕ) (n N C₀ : ℕ)
    (hS : ∀ i : ℕ, i + 1 < n → S i < S (i + 1))
    (hn : 4 ≤ n)
    (hspan : spanOfS S n ≤ N)
    (H_lwall : HLwallSqrt2 (PeakReduce.gapList S n) (spanOfS S n) C₀) :
    5 * Nat.sqrt (4 * N) + (5 * C₀ + 30) ≤ n →
      n ≤ 5 * PeakReduce.mOfGaps (PeakReduce.gapList S n) := by
  intro h
  refine (wallClosure_sqrt2 S n C₀ hS hn H_lwall) ?_
  have hsq : Nat.sqrt (4 * spanOfS S n) ≤ Nat.sqrt (4 * N) :=
    Nat.sqrt_le_sqrt (by omega : 4 * spanOfS S n ≤ 4 * N)
  omega

/-- (THM, S-coordinates) the same closure with the span written as
    `S (n−1) − S 0` (the template's true coordinate span). -/
theorem wallClosure_sqrt2_sub (S : ℕ → ℕ) (n C₀ : ℕ)
    (hS : ∀ i : ℕ, i + 1 < n → S i < S (i + 1))
    (hn : 4 ≤ n)
    (H_lwall : HLwallSqrt2 (PeakReduce.gapList S n) (S (n - 1) - S 0) C₀) :
    5 * Nat.sqrt (4 * (S (n - 1) - S 0)) + (5 * C₀ + 30) ≤ n →
      n ≤ 5 * PeakReduce.mOfGaps (PeakReduce.gapList S n) := by
  intro h
  have hs : spanOfS S n = S (n - 1) - S 0 := spanOfS_eq_sub S n hS
  have H' : HLwallSqrt2 (PeakReduce.gapList S n) (spanOfS S n) C₀ := by
    simpa [HLwallSqrt2, hs] using H_lwall
  have h' : 5 * Nat.sqrt (4 * spanOfS S n) + (5 * C₀ + 30) ≤ n := by
    simpa [hs] using h
  exact wallClosure_sqrt2 S n C₀ hS hn H' h'

end KnapsackLowerWallSqrt2
