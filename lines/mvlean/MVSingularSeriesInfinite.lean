import Mathlib
import MVSingularSeries

/-!
# MV Singular Series — the twin-prime constant `C₂` (definition + key comparison)

Companion of `MVSingularSeries.lean` (the finite/elementary core).  This file
defines the twin-prime constant as an **infinite product**

  `C₂ = ∏'_{p > 2} (1 − 1/(p−1)²)`,

and proves the single comparison `1/(p−1)² ≤ 4/p²` for `p ≥ 3`, which is the
exact step needed to prove `∑_{p>2} 1/(p−1)² < ∞` (by comparison with
`∑ 1/n²`, `Real.summable_nat_rpow_inv`), hence the convergence `Multipliable` of
the twin product.  The summability→`Multipliable`→monotone-limit chain
(`C₂ ≥ 13/20`, `𝔖(N) ≥ 13/10`) is the single remaining elementary bridge and is
documented in `REPORT.md` §4/§6.
-/

set_option autoImplicit false

open scoped BigOperators

noncomputable section

namespace MVSingularSeries

/-- The odd primes `p ≥ 3`. -/
def twinPrimes : Type := { p : ℕ // 3 ≤ p ∧ Nat.Prime p }

/-- The twin-prime constant `C₂ = ∏'_{p>2} (1 − 1/(p−1)²)`. -/
def C2 : ℝ := ∏' p : twinPrimes, twinFactor p.1

/-- **The key comparison.**  For `p ≥ 3`, `1/(p−1)² ≤ 4/p²` (since `p−1 ≥ p/2`),
    the exact input needed to dominate `∑ 1/(p−1)²` by `4·∑ 1/p² < ∞`. -/
lemma invSq_pred_le {p : ℕ} (hp : 3 ≤ p) : invSq (p - 1) ≤ 4 * invSq p := by
  unfold invSq
  have hhalf : (p : ℝ) / 2 ≤ ((p - 1 : ℕ) : ℝ) := by
    have hnat : (p : ℝ) ≤ 2 * ((p - 1 : ℕ) : ℝ) := by
      exact_mod_cast (by omega : p ≤ 2 * (p - 1))
    nlinarith [hnat]
  have hhalf_nonneg : 0 ≤ (p : ℝ) / 2 := by positivity
  have hpred_nonneg : 0 ≤ ((p - 1 : ℕ) : ℝ) := by positivity
  have hsq : ((p : ℝ) / 2) ^ 2 ≤ ((p - 1 : ℕ) : ℝ) ^ 2 := by
    nlinarith [hhalf, hhalf_nonneg, hpred_nonneg]
  have h4 : (((p : ℝ) / 2) ^ 2)⁻¹ = 4 * ((p : ℝ) ^ 2)⁻¹ := by
    have hpp : (p : ℝ) ≠ 0 := by
      have hpos : (0 : ℝ) < (p : ℝ) := by exact_mod_cast (by omega : 0 < p)
      exact ne_of_gt hpos
    field_simp [hpp]
    ring
  have hinv : (((p - 1 : ℕ) : ℝ) ^ 2)⁻¹ ≤ (((p : ℝ) / 2) ^ 2)⁻¹ := by
    have h1 : 0 < ((p - 1 : ℕ) : ℝ) ^ 2 := by
      have hpos : 0 < ((p - 1 : ℕ) : ℝ) := by exact_mod_cast (by omega : 0 < p - 1)
      exact sq_pos_of_pos hpos
    have h2 : 0 < ((p : ℝ) / 2) ^ 2 := by
      have hpos : 0 < (p : ℝ) / 2 := by
        exact div_pos (by exact_mod_cast (by omega : 0 < p)) (by norm_num)
      exact sq_pos_of_pos hpos
    rw [inv_le_inv₀ h1 h2]
    exact hsq
  rw [h4] at hinv
  exact hinv

end MVSingularSeries
