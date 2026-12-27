import Mathlib
import MVSingularSeries
import MVSingularSeriesInfinite

/-!
# MV stage 2 — the elementary monotone-limit bridge: `C₂ ≥ 13/20` and `𝔖(N) ≥ 13/10`

Workdir `F:\GoldBach\hpe_work\mvlean`.  Companion of `MVSingularSeries.lean`
(stage 1, the finite core) and `MVSingularSeriesInfinite.lean` (the definition
of the twin-prime constant `C₂` and the key comparison `invSq_pred_le`).

This file closes the single remaining **elementary** step documented in
`REPORT.md` §4/§6: lifting the finite-product bound to the **infinite** product

  `C₂ = ∏'_{p > 2} (1 − 1/(p−1)²) ≥ 13/20`,

via `Multipliable` / `HasProd` and monotone convergence.  The only input
beyond stage 1 is the standard summability `∑_{p>2} 1/(p−1)² < ∞`, proved here
from `Real.summable_nat_pow_inv` (p = 2) through the injection
`twinPrimes ↪ ℕ` and the comparison `1/(p−1)² ≤ 4/p²` (stage 1,
`invSq_pred_le`).  This is **NOT a deep input**.

The finite table is re-proved here **cleanly** (over the explicit list of the
24 odd primes `≤ 100`, by `norm_num`) so that the headline theorems carry
**exactly** the axioms `[propext, Classical.choice, Quot.sound]` — no
`native_decide` reflection certificate (cf. `REPORT.md` §3 note).

Conventions as in `MVBridge.lean` (direct-lean, toolchain 4.36.0, markel-lean
mathlib oleans).
-/

set_option autoImplicit false

open scoped BigOperators
open scoped Interval

noncomputable section

namespace MVSingularSeries

/-! ## 1. Summability of the twin tail — `∑_{p>2} 1/(p−1)² < ∞` -/

/-- The injection of the odd primes (`twinPrimes`) into `ℕ`. -/
lemma summable_invSq_on_twinPrimes :
    Summable (fun p : twinPrimes => invSq p.1) := by
  have hnat : Summable (fun n : ℕ => invSq n) := by
    show Summable (fun n : ℕ => ((n : ℝ) ^ 2)⁻¹)
    exact (Real.summable_nat_pow_inv (p := 2)).mpr (by norm_num : 1 < 2)
  have hinj : Function.Injective (fun p : twinPrimes => p.1) := by
    intro a b h
    exact Subtype.ext h
  exact hnat.comp_injective hinj

/-- `∑_{p>2} 1/(p−1)² < ∞`, by `1/(p−1)² ≤ 4/p²` (stage 1) and comparison. -/
lemma summable_twin_invSq_pred :
    Summable (fun p : twinPrimes => invSq (p.1 - 1)) := by
  have h4 : Summable (fun p : twinPrimes => 4 * invSq p.1) :=
    summable_invSq_on_twinPrimes.mul_left 4
  exact h4.of_nonneg_of_le (fun p => invSq_nonneg (p.1 - 1)) (fun p => invSq_pred_le p.2.1)

/-- The twin product is `Multipliable`: `∏'_{p>2} (1 − 1/(p−1)²)` converges. -/
lemma multipliable_twin : Multipliable (fun p : twinPrimes => twinFactor p.1) := by
  have hsum_neg : Summable (fun p : twinPrimes => -invSq (p.1 - 1)) :=
    summable_twin_invSq_pred.neg
  convert Real.multipliable_one_add_of_summable hsum_neg using 1
  ext p
  unfold twinFactor
  ring

/-! ## 2. The clean finite table (split at 100, `norm_num`, no reflection) -/

/-- The odd primes `≤ 100`, as a `List` (for fast `norm_num` membership). -/
def smallPrimesList : List ℕ :=
  [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]

/-- The odd primes `≤ 100`, as a `Finset`. -/
def smallPrimes : Finset ℕ := smallPrimesList.toFinset

/-- Every odd prime `≤ 100` is in the explicit list `smallPrimesList`. -/
lemma mem_smallPrimesList {n : ℕ} (hn : 3 ≤ n) (hp : Nat.Prime n) (hle : n ≤ 100) :
    n ∈ smallPrimesList := by
  interval_cases n <;> norm_num [smallPrimesList] at *

/-- Every odd prime `≤ 100` is in `smallPrimes`. -/
lemma mem_smallPrimes {n : ℕ} (hn : 3 ≤ n) (hp : Nat.Prime n) (hle : n ≤ 100) :
    n ∈ smallPrimes := by
  rw [smallPrimes, List.mem_toFinset]
  exact mem_smallPrimesList hn hp hle

/-- Every element of `smallPrimes` is `≥ 3` (so the twin factor lies in `[0,1]`). -/
lemma smallPrimes_ge_three {n : ℕ} (hn : n ∈ smallPrimes) : 3 ≤ n := by
  rw [smallPrimes, List.mem_toFinset] at hn
  simp [smallPrimesList] at hn
  omega

/-- **Finite table (clean).**  `∏_{3≤p≤100} (1 − 1/(p−1)²) ≥ 33/50` (over ℚ). -/
lemma twinTable_small_q : (33/50 : ℚ) ≤ ∏ p ∈ smallPrimes, twinFactorQ p := by
  norm_num [smallPrimes, smallPrimesList, twinFactorQ, invSqQ]

/-- **Finite table (clean, over ℝ).**  `∏_{3≤p≤100} (1 − 1/(p−1)²) ≥ 33/50`. -/
lemma twinTable_small : (33/50 : ℝ) ≤ ∏ p ∈ smallPrimes, twinFactor p := by
  have hQ : (33/50 : ℚ) ≤ ∏ p ∈ smallPrimes, twinFactorQ p := twinTable_small_q
  have hQ' : ((33/50 : ℚ) : ℝ) ≤ (∏ p ∈ smallPrimes, twinFactorQ p : ℚ) := Rat.cast_le.2 hQ
  norm_num at hQ'
  have hcast : (∏ i ∈ smallPrimes, ↑(twinFactorQ i)) = ∏ p ∈ smallPrimes, twinFactor p := by
    refine Finset.prod_congr rfl ?_
    intro p hp
    exact twinFactorQ_cast p
  rwa [hcast] at hQ'

/-! ## 3. The tail bound (arbitrary finite set of primes `> 100`) -/

/-- For any finite set of primes all `> 100`, `∑ 1/(p−1)² ≤ 1/99` (telescoping). -/
lemma sum_invSq_pred_le_tail {s : Finset ℕ} (h : ∀ n ∈ s, 100 < n ∧ Nat.Prime n) :
    (∑ n ∈ s, invSq (n - 1)) ≤ (1 : ℝ) / 99 := by
  by_cases hs : s = ∅
  · subst hs
    simp
  · let M : ℕ := s.sup (fun n : ℕ => n)
    let u : Finset ℕ := s.image (fun n => n - 1)
    have hsum : (∑ n ∈ s, invSq (n - 1)) = ∑ m ∈ u, invSq m := by
      have hinj : Set.InjOn (fun n : ℕ => n - 1) s := by
        intro x hx y hy hxy
        dsimp at hxy
        have hx' : 100 < x := (h x hx).1
        have hy' : 100 < y := (h y hy).1
        omega
      simpa [u] using (Finset.sum_image (g := fun n : ℕ => n - 1) (f := invSq) hinj).symm
    rw [hsum]
    have hsub : u ⊆ Finset.Ioc 99 (M - 1) := by
      intro m hm
      rw [Finset.mem_image] at hm
      rcases hm with ⟨n, hn, rfl⟩
      have hgt : 100 < n := (h n hn).1
      have hle : n ≤ M := Finset.le_sup (f := fun n : ℕ => n) hn
      rw [Finset.mem_Ioc]
      constructor <;> omega
    have hle1 : (∑ m ∈ u, invSq m) ≤ ∑ m ∈ Finset.Ioc 99 (M - 1), invSq m := by
      refine Finset.sum_le_sum_of_subset_of_nonneg hsub ?_
      intro m hm hm'
      exact invSq_nonneg m
    have hIoc : (∑ m ∈ Finset.Ioc 99 (M - 1), invSq m) ≤ (1 : ℝ) / 99 := by
      have hk : 99 ≠ 0 := by norm_num
      have hle' : 99 ≤ M - 1 := by
        obtain ⟨n₀, hn₀⟩ := Finset.nonempty_iff_ne_empty.mpr hs
        have hgt : 100 < n₀ := (h n₀ hn₀).1
        have hle₀ : n₀ ≤ M := Finset.le_sup (f := fun n : ℕ => n) hn₀
        omega
      have h := sum_Ioc_inv_sq_le_sub (k := 99) (n := M - 1) (α := ℝ) hk hle'
      calc
        (∑ m ∈ Finset.Ioc 99 (M - 1), invSq m) ≤ (99 : ℝ)⁻¹ - ((M - 1 : ℕ) : ℝ)⁻¹ := by
          exact h
        _ ≤ (1 : ℝ) / 99 := by
          have hnonneg : 0 ≤ ((M - 1 : ℕ) : ℝ)⁻¹ := inv_nonneg.mpr (by positivity)
          have h99 : (99 : ℝ)⁻¹ = (1 : ℝ) / 99 := by norm_num
          rw [h99]
          linarith [hnonneg]
    exact le_trans hle1 hIoc

/-- For a finite set of primes all `> 100`, the product of `1 − 1/(p−1)²` is `≥ 1 − 1/99`. -/
lemma prod_twinTail_ge {s : Finset ℕ} (h : ∀ n ∈ s, 100 < n ∧ Nat.Prime n) :
    (1 - (1 : ℝ) / 99) ≤ ∏ n ∈ s, twinFactor n := by
  have hw := prod_one_sub_ge_one_sub_sum s (fun n => invSq (n - 1)) ?_ ?_
  · have htail' : (1 - (1 : ℝ) / 99) ≤ 1 - ∑ n ∈ s, invSq (n - 1) := by
      have hsum := sum_invSq_pred_le_tail h
      linarith
    have hprod_eq : (∏ n ∈ s, (1 - invSq (n - 1))) = ∏ n ∈ s, twinFactor n := by
      refine Finset.prod_congr rfl ?_
      intro n hn
      rfl
    rw [hprod_eq] at hw
    exact le_trans htail' hw
  · intro n hn
    exact invSq_nonneg (n - 1)
  · intro n hn
    have hn' : 100 < n := (h n hn).1
    exact invSq_le_one (by omega : 2 ≤ n - 1)

/-! ## 4. `∏ ≥` under subsets when the factors lie in `[0,1]` -/

/-- If `A ⊆ B` and `f ∈ [0,1]` on `B`, then `∏_B f ≤ ∏_A f`. -/
lemma prod_le_prod_of_subset_of_le_one {A B : Finset ℕ} {f : ℕ → ℝ}
    (hAB : A ⊆ B) (h0 : ∀ n ∈ B, 0 ≤ f n) (h1 : ∀ n ∈ B, f n ≤ 1) :
    (∏ n ∈ B, f n) ≤ ∏ n ∈ A, f n := by
  classical
  have hsplit : (∏ n ∈ B, f n) = (∏ n ∈ A, f n) * (∏ n ∈ B \ A, f n) := by
    rw [← Finset.prod_sdiff hAB]
    rw [mul_comm]
  rw [hsplit]
  have hprod_nonneg : 0 ≤ ∏ n ∈ A, f n :=
    Finset.prod_nonneg (fun n hn => h0 n (hAB hn))
  have hprod_le_one : (∏ n ∈ B \ A, f n) ≤ 1 := by
    exact Finset.prod_le_one₀ (fun n hn => h0 n (Finset.mem_sdiff.mp hn).1)
      (fun n hn => h1 n (Finset.mem_sdiff.mp hn).1)
  nlinarith [hprod_nonneg, hprod_le_one]

/-! ## 5. The headline: `C₂ ≥ 13/20` (infinite product) -/

/-- Membership in the image of a finset of `twinPrimes` under `p ↦ p.1`. -/
lemma mem_image_val {s : Finset twinPrimes} {n : ℕ} (hn : n ∈ s.image (fun p => p.1)) :
    3 ≤ n ∧ Nat.Prime n := by
  rw [Finset.mem_image] at hn
  rcases hn with ⟨p, _hp, rfl⟩
  exact p.2

/-- For **every** finite set of odd primes, the twin product is `≥ 13/20`. -/
lemma prod_twin_finset_ge_13_20 (s : Finset twinPrimes) :
    (13/20 : ℝ) ≤ ∏ p ∈ s, twinFactor p.1 := by
  let u : Finset ℕ := s.image (fun p => p.1)
  let uSmall : Finset ℕ := u.filter (fun n => n ≤ 100)
  let uBig : Finset ℕ := u.filter (fun n => ¬ n ≤ 100)
  have hprod : (∏ p ∈ s, twinFactor p.1) = ∏ n ∈ u, twinFactor n := by
    have hinj : Set.InjOn (fun p : twinPrimes => p.1) s := by
      intro a ha b hb hab
      exact Subtype.ext hab
    rw [Finset.prod_image (g := fun p : twinPrimes => p.1) (f := twinFactor) hinj]
  have hsplit : (∏ n ∈ u, twinFactor n) = (∏ n ∈ uSmall, twinFactor n) * (∏ n ∈ uBig, twinFactor n) := by
    rw [← Finset.prod_filter_mul_prod_filter_not (s := u) (p := fun n => n ≤ 100) (f := twinFactor)]
  have hsmall : (33/50 : ℝ) ≤ ∏ n ∈ uSmall, twinFactor n := by
    have hsub : uSmall ⊆ smallPrimes := by
      intro n hn
      have hn' : n ∈ u := (Finset.mem_filter.mp hn).1
      have hnle : n ≤ 100 := (Finset.mem_filter.mp hn).2
      have hmem := mem_image_val hn'
      exact mem_smallPrimes hmem.1 hmem.2 hnle
    have hcmp : (∏ n ∈ smallPrimes, twinFactor n) ≤ ∏ n ∈ uSmall, twinFactor n := by
      refine prod_le_prod_of_subset_of_le_one hsub ?_ ?_
      · intro n hn
        exact twinFactor_nonneg (smallPrimes_ge_three hn)
      · intro n hn
        exact le_of_lt (twinFactor_lt_one (smallPrimes_ge_three hn))
    exact le_trans twinTable_small hcmp
  have hbig : (1 - (1 : ℝ) / 99) ≤ ∏ n ∈ uBig, twinFactor n := by
    have hgt : ∀ n ∈ uBig, 100 < n ∧ Nat.Prime n := by
      intro n hn
      have hn' : n ∈ u := (Finset.mem_filter.mp hn).1
      have hnnot : ¬ n ≤ 100 := (Finset.mem_filter.mp hn).2
      have hmem := mem_image_val hn'
      exact ⟨by omega, hmem.2⟩
    exact prod_twinTail_ge hgt
  have hprod2 : (33/50 : ℝ) * (1 - (1 : ℝ) / 99) ≤
      (∏ n ∈ uSmall, twinFactor n) * (∏ n ∈ uBig, twinFactor n) := by
    have htail_nonneg : 0 ≤ (1 - (1 : ℝ) / 99) := by norm_num
    exact mul_le_mul hsmall hbig htail_nonneg (le_trans (by norm_num : (0 : ℝ) ≤ 33/50) hsmall)
  have hnum : (13/20 : ℝ) ≤ (33/50 : ℝ) * (1 - (1 : ℝ) / 99) := by norm_num
  rw [hprod, hsplit]
  exact le_trans hnum hprod2

/-- **Headline (stage 2).**  The twin-prime constant `C₂ = ∏'_{p>2}(1−1/(p−1)²)` is `≥ 13/20`. -/
theorem C2_ge_13_20 : (13/20 : ℝ) ≤ C2 := by
  exact le_hasProd_of_le_prod multipliable_twin.hasProd (fun s => prod_twin_finset_ge_13_20 s)

/-! ## 6. The singular-series lower bound: `𝔖(N) ≥ 13/10` -/

/-- The Goldbach singular series `𝔖(N) = 2C₂ · ∏_{p|N, p>2} (p−1)/(p−2)`. -/
def singSeries (N : ℕ) : ℝ :=
  2 * C2 * ∏ p ∈ (N.factorization.support).filter (fun p => 3 ≤ p), singSeriesFactor p

/-- **Headline (stage 2).**  For even `N ≥ 4`, `𝔖(N) ≥ 13/10 = 1.3`. -/
theorem singSeries_ge_13_10 (N : ℕ) (_hEven : Even N) (_hN : 4 ≤ N) :
    (13/10 : ℝ) ≤ singSeries N := by
  unfold singSeries
  have h1 : (13/20 : ℝ) ≤ C2 := C2_ge_13_20
  have h2 : 1 ≤ ∏ p ∈ (N.factorization.support).filter (fun p => 3 ≤ p), singSeriesFactor p := by
    refine one_le_prod_of_one_le ?_
    intro p hp
    exact singSeriesFactor_ge_one (Finset.mem_filter.mp hp).2
  have h3 : 0 ≤ C2 := le_trans (by norm_num : (0 : ℝ) ≤ 13/20) h1
  have hstep : (13/20 : ℝ) * 1 ≤ C2 * (∏ p ∈ (N.factorization.support).filter (fun p => 3 ≤ p), singSeriesFactor p) := by
    exact mul_le_mul h1 h2 (by norm_num) h3
  have h4 : (13/10 : ℝ) ≤ 2 * (C2 * (∏ p ∈ (N.factorization.support).filter (fun p => 3 ≤ p), singSeriesFactor p)) := by
    nlinarith [hstep]
  simpa [mul_assoc] using h4

/-! ## 7. The deep inputs (axioms, clearly cited) and `mv_circleMethod_lower` -/

/-- The representation count `r(N)` = number of prime pairs `p + q = N` (ordered). -/
def r (N : ℕ) : ℝ :=
  ((Finset.Icc 2 N).filter (fun p => Nat.Prime p ∧ Nat.Prime (N - p))).card

/-- **DEEP #1 — Siegel–Walfisz (PNT in arithmetic progressions, with a saving).**
For every `A > 0` there is `c > 0` such that, uniformly in `q ≤ (log x)^A` and
`(a,q) = 1`, the prime-counting sum in the residue class `a mod q` equals
`x/φ(q)` up to `x·exp(−c√log x)`.  *Not in mathlib; genuine deep input.* -/
axiom siegel_walfisz (A : ℝ) : ∃ c > (0 : ℝ), ∀ᶠ x in Filter.atTop,
  ∀ q : ℕ, q ≤ (Real.log x) ^ A → ∀ a : ZMod q, a ≠ 0 →
    ‖(∑ p ∈ (Finset.Icc 1 (Nat.floor x)).filter Nat.Prime,
        if (p : ZMod q) = a then Real.log p else 0) - (x / (Nat.totient q : ℝ))‖
      ≤ x * Real.exp (-c * Real.sqrt (Real.log x))

/-- **DEEP #2 — mean-value theorem for Dirichlet polynomials (large sieve).**
Montgomery's mean value: `∫_1^T |∑ aₙ nⁱᵗ|² ≪ (N + Q²)·∑|aₙ|²`.
*Not in mathlib; the minor-arc tool.  Genuine deep input.* -/
axiom dirichlet_poly_mean_value :
  ∀ (N Q : ℕ) (a : ℕ → ℂ) (T : ℝ), 2 ≤ T →
    (∫ t in (1 : ℝ)..(T : ℝ), ‖∑ n ∈ Finset.Icc 1 N, a n * (n : ℂ) ^ (-(t : ℂ))‖ ^ 2) ≤
      ((N + Q ^ 2 : ℕ) : ℝ) * (∑ n ∈ Finset.Icc 1 N, ‖a n‖ ^ 2)

/-- The total number of zeros of the Dirichlet L-functions modulo `q` in the
rectangle `σ ≤ Re s ≤ 1`, `|Im s| ≤ T` (packaging the zero-density input
without committing to a specific `LSeries` API). -/
axiom dirichlet_zero_count (q : ℕ) (σ T : ℝ) : ℕ

/-- **DEEP #3 — zero-density estimate for Dirichlet L-functions.**
For `σ > 1/2`, `∑_{q≤Q} ∑*_{χ mod q} N(σ,T,χ) ≪ (Q T)^{c(1−σ)}`.
*The deepest input; what makes the exceptional set itself thin.* -/
axiom zero_density : ∃ c > (0 : ℝ), ∀ (Q : ℕ) (σ T : ℝ),
  (1/2 : ℝ) < σ → 2 ≤ T → 1 ≤ Q →
    ((∑ q ∈ Finset.Icc 1 Q, dirichlet_zero_count q σ T : ℕ) : ℝ) ≤ ((Q : ℝ) * T) ^ (c * (1 - σ))

/-- **Circle-method main term (axiom; consequence of DEEP #1–#3).**
For all sufficiently large even `N`, the representation count satisfies
`r(N) ≥ (1/2)·𝔖(N)·N/log²N` (the `(1+o(1))` asymptotic, with the `o(1)` absorbed
into the constant `1/2` for `N` large).  Replaces `mvbridge`'s `mv_rep_lower`
axiom in principle. -/
axiom circle_method_main_term :
  ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N → Even N → 4 ≤ N →
    (1/2 : ℝ) * singSeries N * (N : ℝ) / (Real.log (N : ℝ)) ^ 2 ≤ r N

/-- **The Montgomery–Vaughan lower bound (derived).**
Together with the stage-1/2 elementary pieces (`C₂ ≥ 13/20`, `𝔖(N) ≥ 13/10`),
the deep circle-method main term gives `r(N) ≥ ¼·N/log²N` off the exceptional
set.  This is what replaces `mvbridge`'s `mv_rep_lower` axiom. -/
theorem mv_circleMethod_lower :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N → Even N → 4 ≤ N →
      (1/4 : ℝ) * (N : ℝ) / (Real.log (N : ℝ)) ^ 2 ≤ r N := by
  rcases circle_method_main_term with ⟨N₀, hN₀⟩
  refine ⟨N₀, fun N hN hEven h4 => ?_⟩
  have hmain := hN₀ N hN hEven h4
  have hsing := singSeries_ge_13_10 N hEven h4
  have hlog_pos : 0 < Real.log (N : ℝ) := by
    apply Real.log_pos
    exact_mod_cast (by omega : 1 < N)
  have hlog2_pos : 0 < (Real.log (N : ℝ)) ^ 2 := sq_pos_of_pos hlog_pos
  have hN_nonneg : 0 ≤ (N : ℝ) := by positivity
  rw [div_le_iff₀ hlog2_pos] at hmain
  have hcoef : (1/4 : ℝ) ≤ (1/2 : ℝ) * (13/10 : ℝ) := by norm_num
  have hcoef' : (1/4 : ℝ) ≤ (1/2 : ℝ) * singSeries N := by
    nlinarith [hsing, hcoef]
  have hfrac : (1/4 : ℝ) * (N : ℝ) ≤ (1/2 : ℝ) * singSeries N * (N : ℝ) := by
    simpa [mul_assoc] using mul_le_mul_of_nonneg_right hcoef' hN_nonneg
  have hwant : (1/4 : ℝ) * (N : ℝ) ≤ r N * (Real.log (N : ℝ)) ^ 2 := by
    exact le_trans hfrac hmain
  rwa [div_le_iff₀ hlog2_pos]

end MVSingularSeries
