import SymV

/-!
# Reverse saturation bridge — symmetric tie-free V (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\knapsack\lean6`.  Extends `SymV` (from `lean5`)
with the **reverse** direction of the saturation bridge, which `SymV` documents
as unformalized:

* the **forward** bridge `coversV_of_coversVmod` (saturated modular cover ⟹
  actual template cover, for `q + 1 ≤ a`) is already proved in `SymV`;
* here we prove the **reverse** bridge `coversVmod_of_coversV` (actual cover ⟹
  saturated modular cover), using the periodicity of the quadratic offsets and
  the index-range saturation fact;
* and we assemble the full actual-level equivalence `coversV a q ↔ coversVmod q
  (a mod q)` plus the decidable reduction of `coversV a q` to the finite
  `C_q` law (`a mod q ∈ C_q`).

## What is proved

1. **Periodicity.**  The up-arm quadratic is `q`-periodic
   (`upArm_periodic`); the down-arm and mirror quadratics reduce correctly
   mod `q` (`downArm_periodic`, `mirrorUp_periodic`, `mirrorDown_periodic`).
2. **Index-range saturation.**  `{0, …, 2a} mod q = Z/qZ` whenever
   `2a + 1 ≥ q`, i.e. `a ≥ (q−1)/2` (`indexRange_surj`).
3. **Reverse bridge.**  `coversV a q ⟹ coversVmod q (a mod q)` for all `a`
   (`coversVmod_of_coversV`).
4. **Full equivalence.**  `coversV a q ↔ coversVmod q (a mod q)` for
   `q + 1 ≤ a` (`coversV_iff_coversVmod`), and per-prime `coversV a q ↔
   inCq (a mod q)` for `q ≤ a` (`coversV_iff_inC3 … coversV_iff_inC17`).
5. **Decidable reduction.**  `coversV_decidable`: for `q ≤ a` and
   `q ∈ {3,5,7,11,13,17}`, the actual cover question is decidable and reduces
   to `a mod q ∈ C_q`.

All theorems are `#print axioms`-clean (`[propext, Classical.choice,
Quot.sound]`).  No `sorry`/`admit`/`axiom`/`native_decide`/`bv_decide`.
-/

set_option autoImplicit false
-- `NeZero q` is a `Prop`-valued class; `haveI : NeZero q := ⟨…⟩` is the
-- standard idiom (the `haveILetI` linter misfires on it).
set_option linter.style.haveILetI false

namespace KnapsackSymV

/-! ## 1. Periodicity of the quadratic offsets -/

/-- The canonical representative of `k` in `ZMod q` (`k % q`) has the same
    residue as `k`.  (`ZMod.natCast_eq_natCast_iff'` + `Nat.mod_mod`; this is
    `NeZero`-free.) -/
lemma natCast_mod_eq (k q : ℕ) : ((k % q : ℕ) : ZMod q) = (k : ZMod q) := by
  rw [ZMod.natCast_eq_natCast_iff']
  exact Nat.mod_mod k q

/-- **Periodicity of the up arm.**  The quadratic `x(x+1)` is `q`-periodic:
    shifting the index by `q` leaves the residue unchanged. -/
lemma upArm_periodic (j q : ℕ) : (((j + q) * (j + q + 1) : ℕ) : ZMod q) = ((j * (j + 1) : ℕ) : ZMod q) := by
  push_cast
  have hq : (q : ZMod q) = 0 := ZMod.natCast_self q
  rw [hq]
  ring

/-- **Periodicity of the down arm** (reduction form): the residue of the
    down-arm quadratic depends only on the index `mod q`.  (The shift-by-`q`
    form is only valid below the truncation threshold `d + q ≤ 2a+1`; the
    reduction form is the honest content, and is exactly `down_cast`.) -/
lemma downArm_periodic (a d q : ℕ) (hd : d ≤ 2 * a + 1) :
    (((a + 1) * (a + 2) + d * (2 * a + 1 - d) : ℕ) : ZMod q) =
      (((a + 1) * (a + 2) + (d % q) * (2 * a + 1 - (d % q)) : ℕ) : ZMod q) := by
  rw [down_cast a d q hd]
  rw [down_cast a (d % q) q (le_trans (Nat.mod_le d q) hd)]
  simp [natCast_mod_eq d q]

/-- **Periodicity of the mirror of the up arm** (shift form). -/
lemma mirrorUp_periodic (a j q : ℕ) (hj1 : (j + q) * (j + q + 1) ≤ spanV a)
    (hj2 : j * (j + 1) ≤ spanV a) :
    ((spanV a - (j + q) * (j + q + 1) : ℕ) : ZMod q) =
      ((spanV a - j * (j + 1) : ℕ) : ZMod q) := by
  rw [Nat.cast_sub hj1, Nat.cast_sub hj2, upArm_periodic j q]

/-- **Periodicity of the mirror of the down arm** (reduction form). -/
lemma mirrorDown_periodic (a d q : ℕ) (hd : d ≤ a) :
    ((spanV a - ((a + 1) * (a + 2) + d * (2 * a + 1 - d)) : ℕ) : ZMod q) =
      ((spanV a - ((a + 1) * (a + 2) + (d % q) * (2 * a + 1 - (d % q))) : ℕ) : ZMod q) := by
  have hd2 : d ≤ 2 * a + 1 := by omega
  have hdm : d % q ≤ a := le_trans (Nat.mod_le d q) hd
  have hdm2 : d % q ≤ 2 * a + 1 := by omega
  rw [mirrorDown_cast a d q (down_le_span a d hd) hd2]
  rw [mirrorDown_cast a (d % q) q (down_le_span a (d % q) hdm) hdm2]
  simp [natCast_mod_eq d q]

/-! ## 2. Index-range saturation -/

/-- **Index-range saturation.**  The residues of the indices `{0, …, 2a}` are
    all of `Z/qZ` once `2a + 1 ≥ q`, i.e. `a ≥ (q−1)/2`. -/
lemma indexRange_surj (a q : ℕ) (hq : 0 < q) (h : q ≤ 2 * a + 1) :
    Function.Surjective (fun k : Fin (2 * a + 1) => (k.val : ZMod q)) := by
  haveI : NeZero q := ⟨ne_of_gt hq⟩
  intro r
  refine ⟨⟨r.val, lt_of_lt_of_le (ZMod.val_lt r) h⟩, ?_⟩
  exact ZMod.natCast_zmod_val r

/-! ## 3. The reverse bridge -/

/-- The reduced index `k % q` gives the same up-arm residue. -/
lemma upArm_val_eq (k q : ℕ) :
    (((k % q) * (k % q + 1) : ℕ) : ZMod q) = ((k * (k + 1) : ℕ) : ZMod q) := by
  push_cast
  rw [natCast_mod_eq k q]

/-- **Reverse saturation bridge.**  The actual template cover implies the
    saturated modular cover: every actual offset index `k ≤ 4a+1`, reduced
    mod `q`, lands in one of the four modular families (up arm, down arm,
    mirror up, mirror down) with the *same* residue — this is exactly the
    periodicity of the quadratic offsets.  Holds for **all** `a` (no lower
    bound on `a`; the mirror branch is vacuous for `a = 0`). -/
theorem coversVmod_of_coversV (a q : ℕ) (hq : 0 < q) :
    coversV a q → coversVmod q (a : ZMod q) := by
  intro hcov r
  rcases hcov r with ⟨k, hk_le, hk_eq⟩
  by_cases hleft : k ≤ 2 * a + 1
  · -- left half: sV a k = sVleft a k
    have hk_sV : sV a k = sVleft a k := sV_of_le_center a k hleft
    by_cases hka : k ≤ a
    · -- up arm
      left
      refine ⟨⟨k % q, Nat.mod_lt k hq⟩, ?_⟩
      calc
        (((k % q) * (k % q + 1) : ℕ) : ZMod q)
            = ((k * (k + 1) : ℕ) : ZMod q) := upArm_val_eq k q
        _ = (sV a k : ZMod q) := by simp [hk_sV, sVleft_of_le a k hka]
        _ = r := hk_eq
    · -- down arm
      right; left
      refine ⟨⟨(k - a - 1) % q, Nat.mod_lt (k - a - 1) hq⟩, ?_⟩
      calc
        ((a : ZMod q) + 1) * ((a : ZMod q) + 2) +
            ((k - a - 1) % q : ZMod q) * (2 * (a : ZMod q) + 1 - ((k - a - 1) % q : ZMod q))
          = ((a : ZMod q) + 1) * ((a : ZMod q) + 2) +
            ((k - a - 1 : ℕ) : ZMod q) * (2 * (a : ZMod q) + 1 - ((k - a - 1 : ℕ) : ZMod q)) := by
              rw [natCast_mod_eq (k - a - 1) q]
        _ = (sV a k : ZMod q) := by
              rw [hk_sV, sVleft_of_gt a k (by omega : a < k)]
              exact (down_cast a (k - a - 1) q (by omega : k - a - 1 ≤ 2 * a + 1)).symm
        _ = r := hk_eq
  · -- right half (mirror)
    have hk_gt_center : 2 * a + 1 < k := by omega
    have hk_sV : sV a k = spanV a - sVleft a (4 * a + 1 - k) := sV_of_gt_center a k hk_gt_center
    by_cases hja : 4 * a + 1 - k ≤ a
    · -- mirror up
      right; right; left
      refine ⟨⟨(4 * a + 1 - k) % q, Nat.mod_lt (4 * a + 1 - k) hq⟩, ?_⟩
      have hbound : (4 * a + 1 - k) * ((4 * a + 1 - k) + 1) ≤ spanV a :=
        le_trans (Nat.mul_le_mul hja (Nat.succ_le_succ hja)) (a_mul_le_span a)
      calc
        (4 * ((a : ZMod q) + 1) * ((a : ZMod q) + 1) - 2) -
            ((((4 * a + 1 - k) % q) * ((4 * a + 1 - k) % q + 1) : ℕ) : ZMod q)
          = (4 * ((a : ZMod q) + 1) * ((a : ZMod q) + 1) - 2) -
            (((4 * a + 1 - k) * ((4 * a + 1 - k) + 1) : ℕ) : ZMod q) := by
              rw [upArm_val_eq (4 * a + 1 - k) q]
        _ = (sV a k : ZMod q) := by
              rw [hk_sV, sVleft_of_le a (4 * a + 1 - k) hja]
              exact (mirrorUp_cast a (4 * a + 1 - k) q hbound).symm
        _ = r := hk_eq
    · -- mirror down
      right; right; right
      refine ⟨⟨((4 * a + 1 - k) - a - 1) % q, Nat.mod_lt ((4 * a + 1 - k) - a - 1) hq⟩, ?_⟩
      have hda : (4 * a + 1 - k) - a - 1 ≤ a := by omega
      have hd2 : (4 * a + 1 - k) - a - 1 ≤ 2 * a + 1 := by omega
      have hdown_span :
          (a + 1) * (a + 2) + ((4 * a + 1 - k) - a - 1) * (2 * a + 1 - ((4 * a + 1 - k) - a - 1)) ≤ spanV a :=
        down_le_span a ((4 * a + 1 - k) - a - 1) hda
      calc
        (4 * ((a : ZMod q) + 1) * ((a : ZMod q) + 1) - 2) -
            (((a : ZMod q) + 1) * ((a : ZMod q) + 2) +
              (((4 * a + 1 - k) - a - 1) % q : ZMod q) *
                (2 * (a : ZMod q) + 1 - (((4 * a + 1 - k) - a - 1) % q : ZMod q)))
          = (4 * ((a : ZMod q) + 1) * ((a : ZMod q) + 1) - 2) -
            (((a : ZMod q) + 1) * ((a : ZMod q) + 2) +
              (((4 * a + 1 - k) - a - 1 : ℕ) : ZMod q) *
                (2 * (a : ZMod q) + 1 - (((4 * a + 1 - k) - a - 1 : ℕ) : ZMod q))) := by
              rw [natCast_mod_eq ((4 * a + 1 - k) - a - 1) q]
        _ = (sV a k : ZMod q) := by
              rw [hk_sV, sVleft_of_gt a (4 * a + 1 - k) (by omega : a < 4 * a + 1 - k)]
              exact (mirrorDown_cast a ((4 * a + 1 - k) - a - 1) q hdown_span hd2).symm
        _ = r := hk_eq

/-! ## 4. Full actual-level equivalence -/

/-- **Full equivalence.**  For `q + 1 ≤ a` the actual cover and the saturated
    modular cover coincide: forward is `coversV_of_coversVmod`, reverse is
    `coversVmod_of_coversV`. -/
theorem coversV_iff_coversVmod (a q : ℕ) (ha : q + 1 ≤ a) (hq : 0 < q) :
    coversV a q ↔ coversVmod q (a : ZMod q) := by
  constructor
  · intro h
    exact coversVmod_of_coversV a q hq h
  · intro h
    exact coversV_of_coversVmod a q (by omega : 1 ≤ a) ha h

/-! ## 5. Per-prime equivalence for `q ≤ a` (the `a = q` boundary is vacuous
   because `0 ∉ C_q`) -/

/-- **(B, full) `coversV a 3 ↔ inC3 (a mod 3)` for `3 ≤ a`.**  At the boundary
    `a = 3` both sides are false (`0 ∉ C₃`); for `a > 3` this is the reverse
    bridge plus the forward `coversV_of_inC3`. -/
theorem coversV_iff_inC3 (a : ℕ) (ha : 3 ≤ a) : coversV a 3 ↔ inC3 (a : ZMod 3) := by
  constructor
  · intro h
    exact (Cq_law_mod3 (a : ZMod 3)).1 (coversVmod_of_coversV a 3 (by decide) h)
  · intro h
    rcases eq_or_lt_of_le ha with hEq | hLt
    · subst hEq
      exfalso
      exact (by decide : ¬ inC3 (3 : ZMod 3)) h
    · exact coversV_of_inC3 a (by omega : 4 ≤ a) h

/-- **(B, full) `coversV a 5 ↔ inC5 (a mod 5)` for `5 ≤ a`.** -/
theorem coversV_iff_inC5 (a : ℕ) (ha : 5 ≤ a) : coversV a 5 ↔ inC5 (a : ZMod 5) := by
  constructor
  · intro h
    exact (Cq_law_mod5 (a : ZMod 5)).1 (coversVmod_of_coversV a 5 (by decide) h)
  · intro h
    rcases eq_or_lt_of_le ha with hEq | hLt
    · subst hEq
      exfalso
      exact (by decide : ¬ inC5 (5 : ZMod 5)) h
    · exact coversV_of_inC5 a (by omega : 6 ≤ a) h

/-- **(B, full) `coversV a 7 ↔ inC7 (a mod 7)` for `7 ≤ a`.** -/
theorem coversV_iff_inC7 (a : ℕ) (ha : 7 ≤ a) : coversV a 7 ↔ inC7 (a : ZMod 7) := by
  constructor
  · intro h
    exact (Cq_law_mod7 (a : ZMod 7)).1 (coversVmod_of_coversV a 7 (by decide) h)
  · intro h
    rcases eq_or_lt_of_le ha with hEq | hLt
    · subst hEq
      exfalso
      exact (by decide : ¬ inC7 (7 : ZMod 7)) h
    · exact coversV_of_inC7 a (by omega : 8 ≤ a) h

/-- **(B, full) `coversV a 11 ↔ inC11 (a mod 11)` for `11 ≤ a`.** -/
theorem coversV_iff_inC11 (a : ℕ) (ha : 11 ≤ a) : coversV a 11 ↔ inC11 (a : ZMod 11) := by
  constructor
  · intro h
    exact (Cq_law_mod11 (a : ZMod 11)).1 (coversVmod_of_coversV a 11 (by decide) h)
  · intro h
    rcases eq_or_lt_of_le ha with hEq | hLt
    · subst hEq
      exfalso
      exact (by decide : ¬ inC11 (11 : ZMod 11)) h
    · exact coversV_of_inC11 a (by omega : 12 ≤ a) h

/-- **(B, full) `coversV a 13 ↔ inC13 (a mod 13)` for `13 ≤ a`.** -/
theorem coversV_iff_inC13 (a : ℕ) (ha : 13 ≤ a) : coversV a 13 ↔ inC13 (a : ZMod 13) := by
  constructor
  · intro h
    exact (Cq_law_mod13 (a : ZMod 13)).1 (coversVmod_of_coversV a 13 (by decide) h)
  · intro h
    rcases eq_or_lt_of_le ha with hEq | hLt
    · subst hEq
      exfalso
      exact (by decide : ¬ inC13 (13 : ZMod 13)) h
    · exact coversV_of_inC13 a (by omega : 14 ≤ a) h

/-- **(B, full) `coversV a 17 ↔ inC17 (a mod 17)` for `17 ≤ a`.** -/
theorem coversV_iff_inC17 (a : ℕ) (ha : 17 ≤ a) : coversV a 17 ↔ inC17 (a : ZMod 17) := by
  constructor
  · intro h
    exact (Cq_law_mod17 (a : ZMod 17)).1 (coversVmod_of_coversV a 17 (by decide) h)
  · intro h
    rcases eq_or_lt_of_le ha with hEq | hLt
    · subst hEq
      exfalso
      exact (by decide : ¬ inC17 (17 : ZMod 17)) h
    · exact coversV_of_inC17 a (by omega : 18 ≤ a) h

/-! ## 6. Decidable reduction -/

/-- **`coversV_decidable`.**  For `q ≤ a` and `q ∈ {3,5,7,11,13,17}`, the
    actual cover question `coversV a q` is decidable: it reduces to the finite
    modular law `inCq (a mod q)` (hence to `a mod q ∈ C_q` membership). -/
def coversV_decidable (a q : ℕ) (ha : q ≤ a)
    (hq : q = 3 ∨ q = 5 ∨ q = 7 ∨ q = 11 ∨ q = 13 ∨ q = 17) :
    Decidable (coversV a q) := by
  by_cases h3 : q = 3
  · subst h3
    exact decidable_of_iff' (inC3 (a : ZMod 3)) (coversV_iff_inC3 a ha)
  · by_cases h5 : q = 5
    · subst h5
      exact decidable_of_iff' (inC5 (a : ZMod 5)) (coversV_iff_inC5 a ha)
    · by_cases h7 : q = 7
      · subst h7
        exact decidable_of_iff' (inC7 (a : ZMod 7)) (coversV_iff_inC7 a ha)
      · by_cases h11 : q = 11
        · subst h11
          exact decidable_of_iff' (inC11 (a : ZMod 11)) (coversV_iff_inC11 a ha)
        · by_cases h13 : q = 13
          · subst h13
            exact decidable_of_iff' (inC13 (a : ZMod 13)) (coversV_iff_inC13 a ha)
          · by_cases h17 : q = 17
            · subst h17
              exact decidable_of_iff' (inC17 (a : ZMod 17)) (coversV_iff_inC17 a ha)
            · exfalso
              rcases hq with h | h | h | h | h | h <;> contradiction

end KnapsackSymV
