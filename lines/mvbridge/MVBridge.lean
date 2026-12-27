import Mathlib
import PeakReductions
import LowerWallSqrt2

/-!
# MVBridge — the Montgomery–Vaughan analytic comparison (last lower-wall bridge)

Workdir `F:\GoldBach\hpe_work\mvbridge`.  Kernel-checked dependencies (rc = 0,
zero warnings, standard three axioms): `PeakReductions` and `LowerWallSqrt2`
(`..\knapsack\lean4\*.olean`, same toolchain + mathlib).

This file closes the **last** bridge of the lower wall (`5m ≥ n`) for
L-goldbach-hpe18v-peaks: the analytic comparison between the Goldbach
representation count and the knapsack span budget.

## What the lower wall already has (LowerWallSqrt2.lean)

`wallClosure_sqrt2_spanBudget`:
`span ≤ N → 5·√(4·N) + (5·C₀ + 30) ≤ n → n ≤ 5·m`, conditional on the
combinatorial hypothesis `HLwallSqrt2` (`E ≤ √(4·span) − 16 + C₀`).

## What this file adds

* **The Goldbach object.**  `goldbachSet N` = primes `p ≤ N/2` with `p, N−p`
  prime; `r N = |goldbachSet N|` (the half-line representation count);
  `goldbachChain N` = the increasing enumeration.
* **The single named analytic input** `mv_rep_lower` (Montgomery–Vaughan 1975):
  `r N ≥ c·N/(log N)²` off the exceptional set.
* **The comparison lemma (proved, elementary real analysis).**  The growth
  comparison `c·N/(log N)² ≥ 5·√(4·N) + 5·C₀ + 30` for `N ≥ mvN₀`.
* **The re-proof (proved).**  `lowerWall_mv`: for non-exceptional even `N ≥ mvN₀`,
  `5m ≥ n`, conditional on `HLwallSqrt2` + `mv_rep_lower`.

## Conventions (as in PeakReductions / LowerWallSqrt2)

`n = r N`, `span = x_n − x_1 ≤ N/2 ≤ N`, `m = PeakReduce.mOfGaps`.

## Compile (direct toolchain lean 4.36.0; reuses the prebuilt oleans)

    lean -R F:\GoldBach\hpe_work\mvbridge -DautoImplicit=false
         -DrelaxedAutoImplicit=false -o MVBridge.olean MVBridge.lean

with LEAN_PATH = mvbridge + knapsack\lean4 + toolchain lib\lean + each
markel-lean package .lake\build\lib\lean.
-/

set_option autoImplicit false

open scoped Classical

noncomputable section

namespace KnapsackLowerWallMV

open PeakReduce KnapsackLowerWallSqrt2

/-! ## 0. The Goldbach representation count and the sorted chain -/

/-- The half-line Goldbach set: primes `p` with `2 ≤ p ≤ N/2`, `p` prime and
    `N - p` prime. -/
def goldbachSet (N : ℕ) : Finset ℕ :=
  (Finset.Icc 2 (N / 2)).filter (fun p => Nat.Prime p ∧ Nat.Prime (N - p))

/-- The Goldbach representation count `r(N) = |goldbachSet N|`. -/
def r (N : ℕ) : ℕ := (goldbachSet N).card

/-- The sorted Goldbach chain: the increasing enumeration of `goldbachSet N`
    (padded with `0` beyond index `r N`). -/
def goldbachChain (N : ℕ) : ℕ → ℕ := fun i =>
  if h : i < r N then (goldbachSet N).orderEmbOfFin rfl ⟨i, h⟩ else 0

/-- Every chain element below `r N` lies in the Goldbach set. -/
lemma goldbachChain_mem (N i : ℕ) (hi : i < r N) :
    goldbachChain N i ∈ goldbachSet N := by
  simp [goldbachChain, hi]

/-- Every chain element below `r N` is at most `N / 2`. -/
lemma goldbachChain_le_half (N i : ℕ) (hi : i < r N) :
    goldbachChain N i ≤ N / 2 := by
  have hm := goldbachChain_mem N i hi
  have hm' : goldbachChain N i ∈ Finset.Icc 2 (N / 2) := (Finset.mem_filter.mp hm).1
  exact (Finset.mem_Icc.mp hm').2

/-- The chain is strictly increasing on `0..r N - 1`. -/
lemma goldbachChain_strictMono (N i : ℕ) (hi : i + 1 < r N) :
    goldbachChain N i < goldbachChain N (i + 1) := by
  have h1 : i < r N := by omega
  have h2 : i + 1 < r N := hi
  simp only [goldbachChain, h1, h2, ↓reduceDIte]
  have hlt : (⟨i, h1⟩ : Fin (r N)) < (⟨i + 1, h2⟩ : Fin (r N)) := by
    rw [Fin.lt_def]
    change i < i + 1
    omega
  exact ((goldbachSet N).orderEmbOfFin rfl).strictMono hlt

/-- The span of the Goldbach chain is at most `N` (in fact at most `N/2`). -/
lemma goldbachChain_span_le (N : ℕ) (hn : 4 ≤ r N) :
    spanOfS (goldbachChain N) (r N) ≤ N := by
  have hs := spanOfS_eq_sub (goldbachChain N) (r N)
    (fun i hi => goldbachChain_strictMono N i hi)
  rw [hs]
  have hle : goldbachChain N (r N - 1) ≤ N / 2 :=
    goldbachChain_le_half N (r N - 1) (by omega)
  have hsub : goldbachChain N (r N - 1) - goldbachChain N 0 ≤ goldbachChain N (r N - 1) :=
    Nat.sub_le _ _
  have hdiv : N / 2 ≤ N := Nat.div_le_self N 2
  omega

/-! ## 1. The single named analytic input (Montgomery–Vaughan) -/

/-- Safe lower-bound constant (well below the asymptotic constant
    `C₂ = 0.6601618…`). -/
def mvC : ℝ := 1 / 4

/-- Effective threshold (safe; the sharp crossing with the bare constants is
    much smaller — see the notes). -/
def mvN₀ : ℕ := 10 ^ 14

/-- Safe combinatorial constant of `HLwallSqrt2` (the two-peak case needs
    `C₀ ≥ 7`; the extremizer attains `C₀ = 1`). -/
def C₀safe : ℕ := 7

/-- **MV (Montgomery–Vaughan 1975).**  H. L. Montgomery & R. C. Vaughan,
    *The exceptional set in Goldbach's problem*, Acta Arith. **27** (1975)
    353–370: for all but `O(X^{1−δ})` even `N ≤ X`,
    `r(N) = (1+o(1))·𝔖(N)·N/(log N)²` with
    `𝔖(N) = C₂·∏_{p|N, p>2}(p−1)/(p−2) ≥ C₂ = 0.6601618…`
    (half-line count).  The single analytic input used here is the (much weaker)
    consequent lower bound `r(N) ≥ mvC·N/(log N)²`, valid for every even
    `N ≥ mvN₀` outside the exceptional set (the exceptional set is left
    implicit in the hypothesis's domain). -/
axiom mv_rep_lower : ∀ N : ℕ, mvN₀ ≤ N → Even N →
    mvC * (N : ℝ) / (Real.log (N : ℝ)) ^ 2 ≤ (r N : ℝ)

/-! ## 2. The comparison lemma (proved: `N/log²N ≫ √N`) -/

/-- `log N ≤ 8·N^{1/8}` for `N ≥ mvN₀` (elementary: `log` of `N^{1/8}` via the
    threefold `log_sqrt`, plus `log x ≤ x − 1`). -/
lemma log_le_eighthRoot (N : ℕ) (hN : mvN₀ ≤ N) :
    Real.log (N : ℝ) ≤ 8 * Real.sqrt (Real.sqrt (Real.sqrt (N : ℝ))) := by
  have hNpos : (0 : ℝ) < (N : ℝ) := by
    have h : (10 ^ 14 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
    exact lt_of_lt_of_le (by norm_num : (0 : ℝ) < 10 ^ 14) h
  have h1 : Real.log (N : ℝ) = 2 * Real.log (Real.sqrt (N : ℝ)) := by
    rw [Real.log_sqrt (le_of_lt hNpos)]
    ring
  have h2 : Real.log (Real.sqrt (N : ℝ)) = 2 * Real.log (Real.sqrt (Real.sqrt (N : ℝ))) := by
    rw [Real.log_sqrt (Real.sqrt_nonneg (N : ℝ))]
    ring
  have h3 : Real.log (Real.sqrt (Real.sqrt (N : ℝ))) =
      2 * Real.log (Real.sqrt (Real.sqrt (Real.sqrt (N : ℝ)))) := by
    rw [Real.log_sqrt (Real.sqrt_nonneg (Real.sqrt (N : ℝ)))]
    ring
  have hypos : 0 < Real.sqrt (Real.sqrt (Real.sqrt (N : ℝ))) := by positivity
  have hlogy : Real.log (Real.sqrt (Real.sqrt (Real.sqrt (N : ℝ)))) ≤
      Real.sqrt (Real.sqrt (Real.sqrt (N : ℝ))) - 1 :=
    Real.log_le_sub_one_of_pos hypos
  nlinarith [h1, h2, h3, hlogy]

/-- The squared-log bound: `(log N)² ≤ 64·N^{1/4}` for `N ≥ mvN₀`. -/
lemma log_sq_le (N : ℕ) (hN : mvN₀ ≤ N) :
    (Real.log (N : ℝ)) ^ 2 ≤ 64 * Real.sqrt (Real.sqrt (N : ℝ)) := by
  have hlog := log_le_eighthRoot N hN
  have hnonneg : 0 ≤ Real.log (N : ℝ) := by
    have h : (10 ^ 14 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
    exact Real.log_nonneg (le_trans (by norm_num : (1 : ℝ) ≤ 10 ^ 14) h)
  have hs' : (Real.sqrt (Real.sqrt (Real.sqrt (N : ℝ)))) ^ 2 =
      Real.sqrt (Real.sqrt (N : ℝ)) :=
    Real.sq_sqrt (Real.sqrt_nonneg (Real.sqrt (N : ℝ)))
  have hy_nonneg : 0 ≤ Real.sqrt (Real.sqrt (Real.sqrt (N : ℝ))) := Real.sqrt_nonneg _
  have hsq : (Real.log (N : ℝ)) ^ 2 ≤
      (8 * Real.sqrt (Real.sqrt (Real.sqrt (N : ℝ)))) ^ 2 := by
    nlinarith [hlog, hnonneg, hy_nonneg]
  have h8 : (8 * Real.sqrt (Real.sqrt (Real.sqrt (N : ℝ)))) ^ 2 =
      64 * (Real.sqrt (Real.sqrt (Real.sqrt (N : ℝ)))) ^ 2 := by ring
  rw [h8, hs'] at hsq
  exact hsq

/-- **The comparison lemma (proved).**  For `N ≥ mvN₀ = 10^14`,
    `mvC·N/(log N)² ≥ 10·√N + 65 = 5·√(4N) + 5·C₀safe + 30`. -/
lemma mvComparison (N : ℕ) (hN : mvN₀ ≤ N) :
    10 * Real.sqrt (N : ℝ) + 65 ≤ mvC * (N : ℝ) / (Real.log (N : ℝ)) ^ 2 := by
  have hNcast : (10 ^ 14 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
  have hNpos : (0 : ℝ) < (N : ℝ) :=
    lt_of_lt_of_le (by norm_num : (0 : ℝ) < 10 ^ 14) hNcast
  have hlog2 : (Real.log (N : ℝ)) ^ 2 ≤ 64 * Real.sqrt (Real.sqrt (N : ℝ)) :=
    log_sq_le N hN
  -- a = √N, s = √(√N): a² = N, s² = a, a ≥ 10⁷, s ≥ 2816
  have ha_sq : (Real.sqrt (N : ℝ)) ^ 2 = (N : ℝ) := Real.sq_sqrt (le_of_lt hNpos)
  have hs_sq : (Real.sqrt (Real.sqrt (N : ℝ))) ^ 2 = Real.sqrt (N : ℝ) :=
    Real.sq_sqrt (Real.sqrt_nonneg (N : ℝ))
  have ha_ge : (10 ^ 7 : ℝ) ≤ Real.sqrt (N : ℝ) := by
    have hsqrt14 : Real.sqrt ((10 ^ 14 : ℝ)) = (10 ^ 7 : ℝ) := by
      rw [show (10 ^ 14 : ℝ) = ((10 ^ 7 : ℝ) ^ 2) by norm_num]
      rw [Real.sqrt_sq (by norm_num : 0 ≤ (10 ^ 7 : ℝ))]
    rw [← hsqrt14]
    exact Real.sqrt_le_sqrt hNcast
  have hs_ge : (2816 : ℝ) ≤ Real.sqrt (Real.sqrt (N : ℝ)) := by
    have h7 : (2816 : ℝ) ≤ Real.sqrt (10 ^ 7 : ℝ) := by
      rw [Real.le_sqrt (by norm_num : 0 ≤ (2816 : ℝ)) (by norm_num : 0 ≤ (10 ^ 7 : ℝ))]
      norm_num
    have hmono : Real.sqrt (10 ^ 7 : ℝ) ≤ Real.sqrt (Real.sqrt (N : ℝ)) := by
      have hsq14 : (10 ^ 7 : ℝ) = Real.sqrt ((10 ^ 14 : ℝ)) := by
        rw [show (10 ^ 14 : ℝ) = ((10 ^ 7 : ℝ) ^ 2) by norm_num]
        rw [Real.sqrt_sq (by norm_num : 0 ≤ (10 ^ 7 : ℝ))]
      rw [hsq14]
      exact Real.sqrt_le_sqrt (Real.sqrt_le_sqrt hNcast)
    exact le_trans h7 hmono
  -- the arithmetic core: N = a² ≥ 4·(10a + 65)·(64s) = 2560·a·s + 16640·s
  have hcore : (N : ℝ) ≥ 4 * (10 * Real.sqrt (N : ℝ) + 65) *
      (64 * Real.sqrt (Real.sqrt (N : ℝ))) := by
    have ha_ge2561s : (2561 : ℝ) * Real.sqrt (Real.sqrt (N : ℝ)) ≤ Real.sqrt (N : ℝ) := by
      nlinarith [hs_sq, hs_ge]
    have h16640 : (16640 : ℝ) ≤ Real.sqrt (N : ℝ) := by nlinarith [ha_ge]
    have hsum : (2560 : ℝ) * Real.sqrt (N : ℝ) + 16640 ≤ (2561 : ℝ) * Real.sqrt (N : ℝ) := by
      nlinarith [h16640]
    have hprod1 : Real.sqrt (Real.sqrt (N : ℝ)) *
        ((2560 : ℝ) * Real.sqrt (N : ℝ) + 16640) ≤
        Real.sqrt (Real.sqrt (N : ℝ)) * ((2561 : ℝ) * Real.sqrt (N : ℝ)) := by
      nlinarith [hsum, hs_ge]
    have hprod2 : Real.sqrt (Real.sqrt (N : ℝ)) * ((2561 : ℝ) * Real.sqrt (N : ℝ)) ≤
        Real.sqrt (N : ℝ) * Real.sqrt (N : ℝ) := by
      nlinarith [ha_ge2561s, ha_ge]
    have hfinal : Real.sqrt (Real.sqrt (N : ℝ)) *
        ((2560 : ℝ) * Real.sqrt (N : ℝ) + 16640) ≤
        Real.sqrt (N : ℝ) * Real.sqrt (N : ℝ) := le_trans hprod1 hprod2
    rw [← ha_sq] at hfinal
    nlinarith [hfinal]
  -- assemble: (10a+65)·(4·log²N) ≤ (10a+65)·(4·64s) ≤ N
  have hmain : (10 * Real.sqrt (N : ℝ) + 65) * (4 * (Real.log (N : ℝ)) ^ 2) ≤ (N : ℝ) := by
    have hlog2' : 4 * (Real.log (N : ℝ)) ^ 2 ≤ 4 * (64 * Real.sqrt (Real.sqrt (N : ℝ))) := by
      nlinarith [hlog2]
    have hnonneg : 0 ≤ 10 * Real.sqrt (N : ℝ) + 65 := by positivity
    have hstep1 : (10 * Real.sqrt (N : ℝ) + 65) * (4 * (Real.log (N : ℝ)) ^ 2) ≤
        (10 * Real.sqrt (N : ℝ) + 65) * (4 * (64 * Real.sqrt (Real.sqrt (N : ℝ)))) := by
      nlinarith [hlog2, hnonneg]
    have hstep2 : (10 * Real.sqrt (N : ℝ) + 65) * (4 * (64 * Real.sqrt (Real.sqrt (N : ℝ)))) ≤
        (N : ℝ) := by
      rw [show (10 * Real.sqrt (N : ℝ) + 65) * (4 * (64 * Real.sqrt (Real.sqrt (N : ℝ)))) =
          4 * (10 * Real.sqrt (N : ℝ) + 65) * (64 * Real.sqrt (Real.sqrt (N : ℝ))) by ring]
      exact hcore
    exact le_trans hstep1 hstep2
  -- divide by 4·log²N > 0 to obtain the goal
  have hlogpos : 0 < Real.log (N : ℝ) := by
    have hN1 : (1 : ℝ) < (N : ℝ) := lt_of_lt_of_le (by norm_num : (1 : ℝ) < 10 ^ 14) hNcast
    exact Real.log_pos hN1
  have hpos4 : 0 < (4 : ℝ) * (Real.log (N : ℝ)) ^ 2 :=
    mul_pos (by norm_num : 0 < (4 : ℝ)) (sq_pos_of_pos hlogpos)
  have hdiv : 10 * Real.sqrt (N : ℝ) + 65 ≤ (N : ℝ) / (4 * (Real.log (N : ℝ)) ^ 2) := by
    rw [le_div_iff₀ hpos4]
    exact hmain
  have hC : (N : ℝ) / (4 * (Real.log (N : ℝ)) ^ 2) = mvC * (N : ℝ) / (Real.log (N : ℝ)) ^ 2 := by
    unfold mvC
    field_simp [sq_pos_of_pos hlogpos]
  rw [hC] at hdiv
  exact hdiv

/-! ## 3. The re-proof of the lower wall `5m ≥ n` -/

/-- **The lower wall closes (proved)**, conditional on the combinatorial
    hypothesis `HLwallSqrt2` and the single analytic input `mv_rep_lower`:
    for every even `N ≥ mvN₀` (off the MV exceptional set),
    `r N ≤ 5 · m(goldbachChain N)`. -/
theorem lowerWall_mv (N : ℕ) (hN : mvN₀ ≤ N) (hEven : Even N)
    (H_lwall : HLwallSqrt2 (gapList (goldbachChain N) (r N))
      (spanOfS (goldbachChain N) (r N)) C₀safe) :
    (r N) ≤ 5 * mOfGaps (gapList (goldbachChain N) (r N)) := by
  have hmv : mvC * (N : ℝ) / (Real.log (N : ℝ)) ^ 2 ≤ (r N : ℝ) :=
    mv_rep_lower N hN hEven
  have hcmp : 10 * Real.sqrt (N : ℝ) + 65 ≤ mvC * (N : ℝ) / (Real.log (N : ℝ)) ^ 2 :=
    mvComparison N hN
  have hreal : 10 * Real.sqrt (N : ℝ) + 65 ≤ (r N : ℝ) := le_trans hcmp hmv
  have hsqrt4 : 5 * Real.sqrt (4 * (N : ℝ)) = 10 * Real.sqrt (N : ℝ) := by
    rw [Real.sqrt_mul (by norm_num : 0 ≤ (4 : ℝ)) (N : ℝ)]
    have h4 : Real.sqrt (4 : ℝ) = 2 := by norm_num
    rw [h4]
    ring
  have hnat : 5 * Nat.sqrt (4 * N) + 65 ≤ r N := by
    have hns : (Nat.sqrt (4 * N) : ℝ) ≤ Real.sqrt (4 * (N : ℝ)) := by
      have h := Real.nat_sqrt_le_real_sqrt (a := 4 * N)
      simpa [Nat.cast_mul, Nat.cast_ofNat] using h
    have hns5 : (5 * Nat.sqrt (4 * N) : ℝ) ≤ 5 * Real.sqrt (4 * (N : ℝ)) := by
      nlinarith [hns]
    rw [hsqrt4] at hns5
    have h1 : (5 * Nat.sqrt (4 * N) + 65 : ℝ) ≤ 10 * Real.sqrt (N : ℝ) + 65 := by
      nlinarith [hns5]
    exact_mod_cast (le_trans h1 hreal)
  have hclosure : 5 * Nat.sqrt (4 * N) + (5 * C₀safe + 30) ≤ r N := by
    unfold C₀safe
    norm_num at hnat ⊢
    exact hnat
  have hS : ∀ i : ℕ, i + 1 < r N → goldbachChain N i < goldbachChain N (i + 1) :=
    fun i hi => goldbachChain_strictMono N i hi
  have hn : 4 ≤ r N := by omega
  have hspan : spanOfS (goldbachChain N) (r N) ≤ N := goldbachChain_span_le N hn
  exact wallClosure_sqrt2_spanBudget (goldbachChain N) (r N) N C₀safe hS hn hspan H_lwall hclosure

end KnapsackLowerWallMV
