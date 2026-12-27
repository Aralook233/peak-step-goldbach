import Mathlib

/-!
# MV Singular Series — the elementary lower bound (stage 1)

Workdir `F:\GoldBach\hpe_work\mvlean`.  Companion of `..\mvbridge\MVBridge.lean`
(the lower-wall bridge), which already closes `5m ≥ n` on top of the single
named input `mv_rep_lower : r(N) ≥ c·N/log²N`, `c = 1/4`.

This file proves the **elementary** half of the Montgomery–Vaughan input: the
singular-series lower bound

  `𝔖(N) = 2·C₂·∏_{p|N, p>2} (p−1)/(p−2) ≥ 13/10`,

with `C₂ = ∏_{p>2} (1 − 1/(p−1)²) ≥ 13/20` (the twin-prime constant
`C₂ = 0.6601618…`).  The proof is fully elementary and kernel-checkable:

  1. a finite table (`native_decide`): the truncation
     `∏_{3≤p≤1000} (1 − 1/(p−1)²) ≥ 33/50`;
  2. an analytic tail estimate (Weierstrass product inequality + the
     telescoping bound `∑_{n≥k} 1/n² ≤ 1/(k−1)`): for every finite set of
     primes `> 1000`, `∏ (1 − 1/(p−1)²) ≥ 1 − 1/999`;
  3. hence `∏_{3≤p≤M} (1 − 1/(p−1)²) ≥ 33/50 · (1 − 1/999) ≥ 13/20` for every
     `M ≥ 1000`.

The *infinite* product `C₂` and the full `𝔖(N) ≥ 13/10` are in
`MVSingularSeriesInfinite.lean` (the only extra ingredient there is the
standard monotone convergence of the twin product, whose summable tail
`∑ 1/(p−1)² < ∞` follows from `summable_nat_rpow_inv`).

Conventions as in `MVBridge.lean` (direct-lean, toolchain 4.36.0, markel-lean
mathlib oleans).
-/

set_option autoImplicit false

open scoped BigOperators

noncomputable section

namespace MVSingularSeries

/-! ## 0. Local factors -/

/-- `1/n²` over ℝ. -/
def invSq (n : ℕ) : ℝ := ((n : ℝ) ^ 2)⁻¹

/-- `1/n²` over ℚ (for the `native_decide` finite table). -/
def invSqQ (n : ℕ) : ℚ := ((n : ℚ) ^ 2)⁻¹

/-- The twin-prime local factor `1 - 1/(p-1)²` over ℝ. -/
def twinFactor (p : ℕ) : ℝ := 1 - invSq (p - 1)

/-- The twin-prime local factor `1 - 1/(p-1)²` over ℚ. -/
def twinFactorQ (p : ℕ) : ℚ := 1 - invSqQ (p - 1)

/-- The singular-series local factor at an odd prime `p | N`: `(p-1)/(p-2) ≥ 1`. -/
def singSeriesFactor (p : ℕ) : ℝ := ((p : ℝ) - 1) / ((p : ℝ) - 2)

/-- The truncated twin product over primes `3 ≤ p ≤ P` (over ℚ). -/
def twinProductUpTo (P : ℕ) : ℚ :=
  ∏ p ∈ (Finset.Icc 3 P).filter Nat.Prime, twinFactorQ p

lemma invSqQ_cast (n : ℕ) : (invSqQ n : ℝ) = invSq n := by
  unfold invSqQ invSq
  rw [Rat.cast_inv, Rat.cast_pow]
  norm_num

lemma twinFactorQ_cast (p : ℕ) : (twinFactorQ p : ℝ) = twinFactor p := by
  unfold twinFactorQ twinFactor
  rw [Rat.cast_sub, Rat.cast_one]
  rw [invSqQ_cast]

lemma twinProductUpTo_cast (P : ℕ) :
    (twinProductUpTo P : ℝ) =
      ∏ p ∈ (Finset.Icc 3 P).filter Nat.Prime, twinFactor p := by
  unfold twinProductUpTo
  rw [Rat.cast_prod]
  refine Finset.prod_congr rfl ?_
  intro p hp
  exact twinFactorQ_cast p

/-! ## 1. The local factors lie in `(0,1)` and the singular factor is `≥ 1` -/

lemma invSq_nonneg (n : ℕ) : 0 ≤ invSq n := by
  unfold invSq
  positivity

lemma invSq_pos {n : ℕ} (hn : 0 < n) : 0 < invSq n := by
  unfold invSq
  have h : (0 : ℝ) < (n : ℝ) := by exact_mod_cast hn
  have hsq : 0 < (n : ℝ) ^ 2 := sq_pos_of_pos h
  positivity

lemma invSq_le_one {n : ℕ} (h : 2 ≤ n) : invSq n ≤ 1 := by
  unfold invSq
  have hsq : 0 < (n : ℝ) ^ 2 := by positivity
  rw [inv_le_one₀ hsq]
  have hn1 : (1 : ℝ) ≤ (n : ℝ) := by exact_mod_cast (le_trans (by norm_num : 1 ≤ 2) h)
  nlinarith [sq_nonneg (n : ℝ), hn1]

lemma twinFactor_nonneg {p : ℕ} (hp : 3 ≤ p) : 0 ≤ twinFactor p := by
  unfold twinFactor
  have h0 : 0 ≤ invSq (p - 1) := invSq_nonneg (p - 1)
  have h1 : invSq (p - 1) ≤ 1 := invSq_le_one (by omega : 2 ≤ p - 1)
  linarith

lemma twinFactor_lt_one {p : ℕ} (hp : 3 ≤ p) : twinFactor p < 1 := by
  unfold twinFactor
  have hpos : 0 < invSq (p - 1) := invSq_pos (by omega : 0 < p - 1)
  linarith

lemma singSeriesFactor_ge_one {p : ℕ} (hp : 3 ≤ p) : 1 ≤ singSeriesFactor p := by
  unfold singSeriesFactor
  have hden : 0 < (p : ℝ) - 2 := by
    have : (2 : ℝ) < (p : ℝ) := by exact_mod_cast (by omega : 2 < p)
    linarith
  rw [le_div_iff₀ hden]
  nlinarith [hden]

/-! ## 2. Weierstrass product inequality `∏ (1 - aᵢ) ≥ 1 - ∑ aᵢ` -/

/-- For `0 ≤ aᵢ ≤ 1`, the product `∏ (1 - aᵢ)` is at least `1 - ∑ aᵢ`. -/
lemma prod_one_sub_ge_one_sub_sum (s : Finset ℕ) (a : ℕ → ℝ)
    (ha0 : ∀ i ∈ s, 0 ≤ a i) (ha1 : ∀ i ∈ s, a i ≤ 1) :
    1 - ∑ i ∈ s, a i ≤ ∏ i ∈ s, (1 - a i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
      have hai0 : 0 ≤ a i := ha0 i (by simp)
      have hai1 : a i ≤ 1 := ha1 i (by simp)
      have h1mai : 0 ≤ 1 - a i := sub_nonneg.mpr hai1
      have hs0 : ∀ j ∈ s, 0 ≤ a j := fun j hj => ha0 j (by simp [hj])
      have hs1 : ∀ j ∈ s, a j ≤ 1 := fun j hj => ha1 j (by simp [hj])
      have ihs := ih hs0 hs1
      rw [Finset.sum_insert hi, Finset.prod_insert hi]
      have hsum_nonneg : 0 ≤ ∑ j ∈ s, a j := Finset.sum_nonneg hs0
      have hstep : (1 - a i) * (1 - ∑ j ∈ s, a j) ≤ (1 - a i) * ∏ j ∈ s, (1 - a j) := by
        exact mul_le_mul_of_nonneg_left ihs h1mai
      have hstep2 : 1 - (a i + ∑ j ∈ s, a j) ≤ (1 - a i) * (1 - ∑ j ∈ s, a j) := by
        have hmul : 0 ≤ a i * ∑ j ∈ s, a j := mul_nonneg hai0 hsum_nonneg
        nlinarith [hmul]
      exact le_trans hstep2 hstep

/-! ## 3. The finite table (native_decide) -/

/-- The product over primes `3 ≤ p ≤ 1000` is at least `33/50 = 0.66`. -/
lemma twinProductUpTo_1000_ge_33_50 : (33/50 : ℚ) ≤ twinProductUpTo 1000 := by
  native_decide

/-- ℝ version of the finite table. -/
lemma twinProductUpTo_1000_ge_33_50_real :
    (33/50 : ℝ) ≤ ∏ p ∈ (Finset.Icc 3 1000).filter Nat.Prime, twinFactor p := by
  have hQ : (33/50 : ℚ) ≤ twinProductUpTo 1000 := twinProductUpTo_1000_ge_33_50
  have hQ' : ((33/50 : ℚ) : ℝ) ≤ (twinProductUpTo 1000 : ℝ) := Rat.cast_le.2 hQ
  norm_num at hQ'
  rw [twinProductUpTo_cast] at hQ'
  exact hQ'

/-! ## 4. The analytic tail estimate -/

/-- The sum `∑_{p prime, 1000 < p ≤ M} 1/(p-1)²` is at most `1/999`. -/
lemma sum_twin_tail_le (M : ℕ) (hM : 1000 ≤ M) :
    (∑ p ∈ (Finset.Icc 1001 M).filter Nat.Prime, invSq (p - 1)) ≤ (1 : ℝ) / 999 := by
  let s : Finset ℕ := (Finset.Icc 1001 M).filter Nat.Prime
  have hsum : (∑ p ∈ s, invSq (p - 1)) = ∑ n ∈ s.image (fun p => p - 1), invSq n := by
    rw [← Finset.sum_image]
    intro x hx y hy hxy
    dsimp at hxy
    have hx' : 1001 ≤ x := (Finset.mem_Icc.mp (Finset.mem_filter.mp hx).1).1
    have hy' : 1001 ≤ y := (Finset.mem_Icc.mp (Finset.mem_filter.mp hy).1).1
    omega
  rw [hsum]
  have hsub : s.image (fun p => p - 1) ⊆ Finset.Ioc 999 (M - 1) := by
    intro n hn
    rw [Finset.mem_image] at hn
    rcases hn with ⟨p, hp, rfl⟩
    have hpIcc : p ∈ Finset.Icc 1001 M := (Finset.mem_filter.mp hp).1
    have hp1001 : 1001 ≤ p := (Finset.mem_Icc.mp hpIcc).1
    have hpM : p ≤ M := (Finset.mem_Icc.mp hpIcc).2
    rw [Finset.mem_Ioc]
    constructor <;> omega
  have hle : (∑ n ∈ s.image (fun p => p - 1), invSq n) ≤
      ∑ n ∈ Finset.Ioc 999 (M - 1), invSq n := by
    refine Finset.sum_le_sum_of_subset_of_nonneg hsub ?_
    intro n hn hnm
    exact invSq_nonneg n
  have hIoc : (∑ n ∈ Finset.Ioc 999 (M - 1), invSq n) ≤ (1 : ℝ) / 999 := by
    have h := sum_Ioc_inv_sq_le_sub (k := 999) (n := M - 1) (α := ℝ)
      (by norm_num : 999 ≠ 0) (by omega : 999 ≤ M - 1)
    calc
      (∑ n ∈ Finset.Ioc 999 (M - 1), invSq n) ≤ (999 : ℝ)⁻¹ - ((M - 1 : ℕ) : ℝ)⁻¹ := by
        simpa [invSq] using h
      _ ≤ (1 : ℝ) / 999 := by
        have hnonneg : 0 ≤ ((M - 1 : ℕ) : ℝ)⁻¹ := inv_nonneg.mpr (by positivity)
        have h999 : (999 : ℝ)⁻¹ = (1 : ℝ) / 999 := by norm_num
        rw [h999]
        linarith
  exact le_trans hle hIoc

/-! ## 5. The combined truncation bound -/

/-- For every `M ≥ 1000`, the twin product up to `M` is at least `33/50 · (1 - 1/999)`. -/
lemma twinProductUpTo_M_ge (M : ℕ) (hM : 1000 ≤ M) :
    (33/50 : ℝ) * (1 - (1 : ℝ) / 999) ≤
      ∏ p ∈ (Finset.Icc 3 M).filter Nat.Prime, twinFactor p := by
  have hIcc : Finset.Icc 3 M = Finset.Icc 3 1000 ∪ Finset.Icc 1001 M := by
    ext p
    simp only [Finset.mem_Icc, Finset.mem_union]
    constructor
    · intro hp
      by_cases hle : p ≤ 1000
      · left; exact ⟨hp.1, hle⟩
      · right; exact ⟨(by omega : 1001 ≤ p), hp.2⟩
    · intro hp
      rcases hp with hp | hp
      · exact ⟨hp.1, le_trans hp.2 (by omega : (1000 : ℕ) ≤ M)⟩
      · exact ⟨(by omega : 3 ≤ p), hp.2⟩
  have hfilter : (Finset.Icc 3 M).filter Nat.Prime =
      (Finset.Icc 3 1000).filter Nat.Prime ∪ (Finset.Icc 1001 M).filter Nat.Prime := by
    rw [hIcc, Finset.filter_union]
  have hdisj : Disjoint ((Finset.Icc 3 1000).filter Nat.Prime)
      ((Finset.Icc 1001 M).filter Nat.Prime) := by
    rw [Finset.disjoint_left]
    intro p hp1 hp2
    have h1 : p ≤ 1000 := (Finset.mem_Icc.mp (Finset.mem_filter.mp hp1).1).2
    have h2 : 1001 ≤ p := (Finset.mem_Icc.mp (Finset.mem_filter.mp hp2).1).1
    omega
  have hprod_split : (∏ p ∈ (Finset.Icc 3 M).filter Nat.Prime, twinFactor p)
      = (∏ p ∈ (Finset.Icc 3 1000).filter Nat.Prime, twinFactor p)
        * (∏ p ∈ (Finset.Icc 1001 M).filter Nat.Prime, twinFactor p) := by
    rw [hfilter]
    rw [Finset.prod_union hdisj]
  have hA : (33/50 : ℝ) ≤ ∏ p ∈ (Finset.Icc 3 1000).filter Nat.Prime, twinFactor p :=
    twinProductUpTo_1000_ge_33_50_real
  have htail : (1 - (1 : ℝ) / 999) ≤
      ∏ p ∈ (Finset.Icc 1001 M).filter Nat.Prime, twinFactor p := by
    have hw := prod_one_sub_ge_one_sub_sum ((Finset.Icc 1001 M).filter Nat.Prime)
      (fun p => invSq (p - 1)) ?_ ?_
    · have htail' : (1 - (1 : ℝ) / 999) ≤
          1 - ∑ p ∈ (Finset.Icc 1001 M).filter Nat.Prime, invSq (p - 1) := by
        have hsum := sum_twin_tail_le M hM
        linarith
      have hprod_eq : (∏ p ∈ (Finset.Icc 1001 M).filter Nat.Prime, (1 - invSq (p - 1)))
          = ∏ p ∈ (Finset.Icc 1001 M).filter Nat.Prime, twinFactor p := by
        refine Finset.prod_congr rfl ?_
        intro p hp
        rfl
      rw [hprod_eq] at hw
      exact le_trans htail' hw
    · intro p hp
      exact invSq_nonneg (p - 1)
    · intro p hp
      have hp' : 1001 ≤ p := (Finset.mem_Icc.mp (Finset.mem_filter.mp hp).1).1
      exact invSq_le_one (by omega : 2 ≤ p - 1)
  have hB : (33/50 : ℝ) * (1 - (1 : ℝ) / 999) ≤
      (∏ p ∈ (Finset.Icc 3 1000).filter Nat.Prime, twinFactor p)
        * (∏ p ∈ (Finset.Icc 1001 M).filter Nat.Prime, twinFactor p) := by
    have htail_nonneg : 0 ≤ 1 - (1 : ℝ) / 999 := by norm_num
    exact mul_le_mul hA htail htail_nonneg (le_trans (by norm_num : 0 ≤ (33/50 : ℝ)) hA)
  rw [hprod_split]
  exact hB

/-- For every `M ≥ 1000`, the twin product up to `M` is at least `13/20 = 0.65`. -/
lemma twinProductUpTo_M_ge_13_20 (M : ℕ) (hM : 1000 ≤ M) :
    (13/20 : ℝ) ≤ ∏ p ∈ (Finset.Icc 3 M).filter Nat.Prime, twinFactor p := by
  have h := twinProductUpTo_M_ge M hM
  have hnum : (13/20 : ℝ) ≤ (33/50 : ℝ) * (1 - (1 : ℝ) / 999) := by norm_num
  exact le_trans hnum h

/-! ## 6. The singular series lower bound (truncated twin product) -/

/-- For a finset of reals all `≥ 1`, the product is `≥ 1`. -/
lemma one_le_prod_of_one_le {s : Finset ℕ} {f : ℕ → ℝ} (h : ∀ p ∈ s, 1 ≤ f p) :
    1 ≤ ∏ p ∈ s, f p := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert p s hp ih =>
      have hs : ∀ q ∈ s, 1 ≤ f q := fun q hq => h q (by simp [hq])
      have ih' := ih hs
      have hp1 : 1 ≤ f p := h p (by simp)
      rw [Finset.prod_insert hp]
      have hprod_nonneg : 0 ≤ ∏ q ∈ s, f q := by
        refine Finset.prod_nonneg ?_
        intro q hq
        exact le_trans (by norm_num) (hs q hq)
      have hfp_nonneg : 0 ≤ f p := le_trans (by norm_num) hp1
      nlinarith [hp1, ih', hprod_nonneg, hfp_nonneg]

/-- **Singular series lower bound (truncated form, proved).**  For even `N ≥ 4`
    and every `M ≥ 1000`, with the twin product truncated at `M`, the singular
    series is at least `13/10 = 1.3`:
    `2 · ∏_{3≤p≤M} (1-1/(p-1)²) · ∏_{p|N, 3≤p} (p-1)/(p-2) ≥ 13/10`. -/
theorem singSeries_trunc_lower (N : ℕ) (_hEven : Even N) (_hN : 4 ≤ N) (M : ℕ) (hM : 1000 ≤ M) :
    (13/10 : ℝ) ≤ 2 * (∏ p ∈ (Finset.Icc 3 M).filter Nat.Prime, twinFactor p)
      * (∏ p ∈ (N.factorization.support).filter (fun p => 3 ≤ p), singSeriesFactor p) := by
  have h1 : (13/20 : ℝ) ≤ ∏ p ∈ (Finset.Icc 3 M).filter Nat.Prime, twinFactor p :=
    twinProductUpTo_M_ge_13_20 M hM
  have h2 : 1 ≤ ∏ p ∈ (N.factorization.support).filter (fun p => 3 ≤ p), singSeriesFactor p := by
    refine one_le_prod_of_one_le ?_
    intro p hp
    exact singSeriesFactor_ge_one (Finset.mem_filter.mp hp).2
  have h3 : 0 ≤ ∏ p ∈ (Finset.Icc 3 M).filter Nat.Prime, twinFactor p := by
    refine Finset.prod_nonneg ?_
    intro p hp
    exact twinFactor_nonneg ((Finset.mem_Icc.mp (Finset.mem_filter.mp hp).1).1)
  have hstep : (13/20 : ℝ) * 1 ≤
      (∏ p ∈ (Finset.Icc 3 M).filter Nat.Prime, twinFactor p)
        * (∏ p ∈ (N.factorization.support).filter (fun p => 3 ≤ p), singSeriesFactor p) := by
    exact mul_le_mul h1 h2 (by norm_num) h3
  have h4 : (13/10 : ℝ) ≤ 2 * ((∏ p ∈ (Finset.Icc 3 M).filter Nat.Prime, twinFactor p)
      * (∏ p ∈ (N.factorization.support).filter (fun p => 3 ≤ p), singSeriesFactor p)) := by
    nlinarith [hstep]
  simpa [mul_assoc] using h4

end MVSingularSeries
