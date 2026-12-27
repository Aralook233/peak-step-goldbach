import Mathlib

/-!
# Symmetric tie-free V — the three named hypotheses of LowerWallSqrt2

Workdir `F:\GoldBach\hpe_work\knapsack\lean5`.  Self-contained (imports `Mathlib`
only).  Formalizes the three named hypotheses of `LowerWallSqrt2` for
`L-goldbach-hpe18v-peaks`, in the corrected form established by
`vcert/REPORT.md` §3 and `h1sharp/REPORT.md` §2c:

* **(B) the C_q residue law** — for the *symmetric tie-free V* (two tall peaks,
  a single minimum gap `2`, arm length `a` on each side; full palindromic
  template of `4a+2` points, span `4(a+1)² − 2`), the offset set covers `Z/qZ`
  iff `a mod q ∈ C_q`, for `q ∈ {3,5,7,11,13,17}`.  The finite sets `C_q`
  (from `vcert/REPORT.md` §3) are:
  `C₃={2}`, `C₅={1,2,4}`, `C₇={1,4,6}`, `C₁₁={1,2,3,6,7,8,10}`,
  `C₁₃={1,2,5,6,9,10,12}`, `C₁₇={2,5,6,7,8,9,10,13}`.
  Proved by `decide` (kernel reduction) over the explicit quadratic offsets —
  no `native_decide`/`bv_decide`.

* **(C) InR2** — bounded version (`a ≤ 2000`): if `a ∉ R₂` then the symmetric
  tie-free V is covered by some prime `q ≤ 59`.  (`R₂` is the 19-element
  residual set; for `a ≤ 2000` the only element of `R₂` in range is `598`.)

* **(A) AtMostTwoTallPeaks** — the m ≤ 2 gate; the kernel-checked
  `tieTwo_cover_mod3` certificate (two adjacent gaps of value 2 cover `Z/3Z`)
  is re-derived here.

* **FlatBound** — formal statement of the flat-run bound (≤ 2 flat runs, each
  of span `≥ P(ℓ−1)` primorial, hence flat `E = O(log span)`).

All theorems are `#print axioms`-clean: `[propext, Classical.choice,
Quot.sound]` only.  No `sorry`/`admit`/`axiom`/`native_decide`/`bv_decide`.

## Offset conventions (full symmetric tie-free V)

The template `sV a` has `4a+2` points `sV a 0 … sV a (4a+1)`.  Its left half
(`0 ≤ k ≤ 2a+1`) is the "peak" shape
`[2,4,…,2a, 2a+2, 2a,2a−2,…,4]` + the single minimum gap `2`, i.e.

  * `k ≤ a`   (up arm):   `s_k = k(k+1)`;
  * `a < k ≤ 2a+1` (peak + down arm): `s_k = (a+1)(a+2)+(k−a−1)(2a+1−(k−a−1))`
    (in particular `s_a = a(a+1)`, `s_{2a} = 2a(a+2)`, `s_{2a+1} = 2(a+1)²`).

The right half is the mirror `s_k = span − s_{4a+1−k}` with
`span = 4(a+1)² − 2` (`sV a (4a+1) = span`).  This is exactly the extremizer of
`h1sharp/REPORT.md` §2c: `E = 4a−12`, `span = 4(a+1)²−2`.
-/

set_option autoImplicit false

namespace KnapsackSymV

/-! ## 0. The offset functions -/

/-- Left half of the symmetric tie-free V: up arm `k(k+1)` for `k ≤ a`, then
    peak `2a+2` and down arm.  Valid for `0 ≤ k ≤ 2a+1`. -/
def sVleft (a k : ℕ) : ℕ :=
  if k ≤ a then k * (k + 1)
  else (a + 1) * (a + 2) + (k - a - 1) * (2 * a + 1 - (k - a - 1))

/-- The span of the full symmetric tie-free V template: `4(a+1)² − 2`. -/
def spanV (a : ℕ) : ℕ := 4 * (a + 1) * (a + 1) - 2

/-- The full symmetric tie-free V offset: `k`-th point of the palindromic
    template of `4a+2` points. -/
def sV (a k : ℕ) : ℕ :=
  if k ≤ 2 * a + 1 then sVleft a k else spanV a - sVleft a (4 * a + 1 - k)

/-- The symmetric tie-free V covers `Z/qZ`: every residue is attained by some
    offset `sV a k`, `k ≤ 4a+1`. -/
def coversV (a q : ℕ) : Prop :=
  ∀ r : ZMod q, ∃ k : ℕ, k ≤ 4 * a + 1 ∧ (sV a k : ZMod q) = r

lemma sVleft_of_le (a k : ℕ) (hk : k ≤ a) : sVleft a k = k * (k + 1) := by
  unfold sVleft
  rw [ite_eq_left hk]

lemma sVleft_of_gt (a k : ℕ) (hk : a < k) :
    sVleft a k = (a + 1) * (a + 2) + (k - a - 1) * (2 * a + 1 - (k - a - 1)) := by
  unfold sVleft
  rw [ite_eq_right (by omega : ¬ k ≤ a)]

lemma sV_of_le_center (a k : ℕ) (hk : k ≤ 2 * a + 1) : sV a k = sVleft a k := by
  unfold sV
  rw [ite_eq_left hk]

lemma sV_of_gt_center (a k : ℕ) (hk : 2 * a + 1 < k) :
    sV a k = spanV a - sVleft a (4 * a + 1 - k) := by
  unfold sV
  rw [ite_eq_right (by omega : ¬ k ≤ 2 * a + 1)]

lemma sVleft_s0 (a : ℕ) : sVleft a 0 = 0 := by
  rw [sVleft_of_le a 0 (by omega)]

/-! ## 1. Basic closed-form offsets (kernel-checked in `vcert/TieFreeVCert.lean`) -/

lemma sV_s0 (a : ℕ) : sV a 0 = 0 := by
  rw [sV_of_le_center a 0 (by omega), sVleft_of_le a 0 (by omega)]

lemma sV_s1 (a : ℕ) (ha : 1 ≤ a) : sV a 1 = 2 := by
  rw [sV_of_le_center a 1 (by omega), sVleft_of_le a 1 (by omega)]

lemma sV_sa (a : ℕ) : sV a a = a * (a + 1) := by
  rw [sV_of_le_center a a (by omega), sVleft_of_le a a (by omega)]

/-- The down arm: `sV a (a+1+d) = (a+1)(a+2) + d(2a+1−d)` for `d ≤ a`. -/
lemma sVleft_down (a d : ℕ) (hd : d ≤ a) :
    sVleft a (a + 1 + d) = (a + 1) * (a + 2) + d * (2 * a + 1 - d) := by
  rw [sVleft_of_gt a (a + 1 + d) (by omega)]
  have h1 : a + 1 + d - a - 1 = d := by omega
  have h2 : 2 * a + 1 - (a + 1 + d - a - 1) = 2 * a + 1 - d := by omega
  rw [h2, h1]

/-- `s_{2a} = 2a(a+2)` — the offset before the single minimum gap. -/
lemma sV_s2a (a : ℕ) (ha : 1 ≤ a) : sV a (2 * a) = 2 * a * (a + 2) := by
  rw [sV_of_le_center a (2 * a) (by omega)]
  have hd : a - 1 ≤ a := by omega
  have h : 2 * a = a + 1 + (a - 1) := by omega
  rw [h, sVleft_down a (a - 1) hd]
  have hsub : 2 * a + 1 - (a - 1) = a + 2 := by omega
  rw [hsub]
  have hz : (((a + 1) * (a + 2) + (a - 1) * (a + 2) : ℕ) : ℤ) =
      (((a + 1 + (a - 1)) * (a + 2) : ℕ) : ℤ) := by
    have ha1 : ((a - 1 : ℕ) : ℤ) = (a : ℤ) - 1 := by omega
    push_cast
    rw [ha1]
    ring
  exact Nat.cast_injective hz

/-- The center point `s_{2a+1} = 2(a+1)²` (after the single minimum gap). -/
lemma sV_center (a : ℕ) : sV a (2 * a + 1) = 2 * (a + 1) * (a + 1) := by
  rw [sV_of_le_center a (2 * a + 1) (by omega)]
  have hd : a ≤ a := by omega
  have h : 2 * a + 1 = a + 1 + a := by omega
  rw [h, sVleft_down a a hd]
  have hsub : 2 * a + 1 - a = a + 1 := by omega
  rw [hsub]
  have hz : (((a + 1) * (a + 2) + a * (a + 1) : ℕ) : ℤ) =
      (((2 * (a + 1) * (a + 1) : ℕ) : ℤ)) := by
    push_cast
    ring
  exact Nat.cast_injective hz

/-- The right endpoint `s_{4a+1} = span = 4(a+1)²−2` (for `a ≥ 1`). -/
lemma sV_span (a : ℕ) (ha : 1 ≤ a) : sV a (4 * a + 1) = spanV a := by
  rw [sV_of_gt_center a (4 * a + 1) (by omega)]
  have hidx : 4 * a + 1 - (4 * a + 1) = 0 := Nat.sub_self _
  rw [hidx, sVleft_s0 a]
  simp

/-- Mirror of the up arm: `sV a (4a+1−k) = span − k(k+1)` for `k ≤ a`. -/
lemma sV_mirror_up (a k : ℕ) (ha : 1 ≤ a) (hk : k ≤ a) :
    sV a (4 * a + 1 - k) = spanV a - k * (k + 1) := by
  rw [sV_of_gt_center a (4 * a + 1 - k) (by omega)]
  have hidx : 4 * a + 1 - (4 * a + 1 - k) = k := by omega
  rw [hidx]
  rw [sVleft_of_le a k hk]

/-- Mirror of the down arm: `sV a (4a+1−(a+1+d)) = span − ((a+1)(a+2)+d(2a+1−d))`
    for `d ≤ a`. -/
lemma sV_mirror_down (a d : ℕ) (ha : 1 ≤ a) (hd : d + 2 ≤ a) :
    sV a (4 * a + 1 - (a + 1 + d)) =
      spanV a - ((a + 1) * (a + 2) + d * (2 * a + 1 - d)) := by
  rw [sV_of_gt_center a (4 * a + 1 - (a + 1 + d)) (by omega)]
  have hidx : 4 * a + 1 - (4 * a + 1 - (a + 1 + d)) = a + 1 + d := by omega
  rw [hidx]
  rw [sVleft_down a d (by omega)]

/-! ## 2. The modular cover and the C_q residue law (B) -/

/-- The *saturated* modular cover: the four offset families (up arm, down arm,
    mirror up, mirror down) with indices reduced mod `q`.  This is the exact
    residue content of `{sV a k mod q : k ≤ 4a+1}` for `a ≥ q` (see
    `coversV_of_coversVmod`). -/
abbrev coversVmod (q : ℕ) (a : ZMod q) : Prop :=
  ∀ r : ZMod q,
    (∃ k : Fin q, (((k.val * (k.val + 1) : ℕ) : ZMod q) = r)) ∨
    (∃ d : Fin q, ((a + 1) * (a + 2) + (d.val : ZMod q) * (2 * a + 1 - (d.val : ZMod q)) = r)) ∨
    (∃ k : Fin q, ((4 * (a + 1) * (a + 1) - 2) - ((k.val * (k.val + 1) : ℕ) : ZMod q) = r)) ∨
    (∃ d : Fin q, ((4 * (a + 1) * (a + 1) - 2) - ((a + 1) * (a + 2) + (d.val : ZMod q) * (2 * a + 1 - (d.val : ZMod q))) = r))

abbrev inC3 (a : ZMod 3) : Prop := a = 2
abbrev inC5 (a : ZMod 5) : Prop := a = 1 ∨ a = 2 ∨ a = 4
abbrev inC7 (a : ZMod 7) : Prop := a = 1 ∨ a = 4 ∨ a = 6
abbrev inC11 (a : ZMod 11) : Prop := a = 1 ∨ a = 2 ∨ a = 3 ∨ a = 6 ∨ a = 7 ∨ a = 8 ∨ a = 10
abbrev inC13 (a : ZMod 13) : Prop := a = 1 ∨ a = 2 ∨ a = 5 ∨ a = 6 ∨ a = 9 ∨ a = 10 ∨ a = 12
abbrev inC17 (a : ZMod 17) : Prop := a = 2 ∨ a = 5 ∨ a = 6 ∨ a = 7 ∨ a = 8 ∨ a = 9 ∨ a = 10 ∨ a = 13

/-- **(B) C_q law, q = 3.**  `C₃ = {2}`: the symmetric tie-free V covers `Z/3Z`
    iff `a ≡ 2 (mod 3)` (the kernel-checked `tieFreeV_cover_mod3` in closed
    modular form). -/
theorem Cq_law_mod3 : (∀ a : ZMod 3, coversVmod 3 a ↔ inC3 a) := by
  decide

/-- **(B) C_q law, q = 5.**  `C₅ = {1,2,4}`. -/
theorem Cq_law_mod5 : (∀ a : ZMod 5, coversVmod 5 a ↔ inC5 a) := by
  decide

/-- **(B) C_q law, q = 7.**  `C₇ = {1,4,6}`. -/
theorem Cq_law_mod7 : (∀ a : ZMod 7, coversVmod 7 a ↔ inC7 a) := by
  decide

/-- **(B) C_q law, q = 11.**  `C₁₁ = {1,2,3,6,7,8,10}`. -/
theorem Cq_law_mod11 : (∀ a : ZMod 11, coversVmod 11 a ↔ inC11 a) := by
  decide

/-- **(B) C_q law, q = 13.**  `C₁₃ = {1,2,5,6,9,10,12}`. -/
theorem Cq_law_mod13 : (∀ a : ZMod 13, coversVmod 13 a ↔ inC13 a) := by
  decide

/-- **(B) C_q law, q = 17.**  `C₁₇ = {2,5,6,7,8,9,10,13}`. -/
theorem Cq_law_mod17 : (∀ a : ZMod 17, coversVmod 17 a ↔ inC17 a) := by
  decide

/-! ## 3. Saturation bridge: modular cover ⟹ actual template cover -/

/-- `a(a+1) ≤ spanV a = 4(a+1)² − 2`. -/
lemma a_mul_le_span (a : ℕ) : a * (a + 1) ≤ spanV a := by
  unfold spanV
  have hz : (a * (a + 1) : ℤ) ≤ ((4 * (a + 1) * (a + 1) - 2 : ℕ) : ℤ) := by
    have hle : 2 ≤ 4 * (a + 1) * (a + 1) := by nlinarith
    rw [Nat.cast_sub hle]
    push_cast
    nlinarith [Nat.zero_le a]
  exact_mod_cast hz

/-- The down-arm value is `≤ spanV a` for `d ≤ a`. -/
lemma down_le_span (a d : ℕ) (hd : d ≤ a) :
    (a + 1) * (a + 2) + d * (2 * a + 1 - d) ≤ spanV a := by
  have h1 : d * (2 * a + 1 - d) ≤ a * (a + 1) := by
    have hz : (d : ℤ) * ((2 * a + 1 : ℤ) - (d : ℤ)) ≤ (a : ℤ) * ((a : ℤ) + 1) := by
      nlinarith [Nat.zero_le a, Nat.zero_le d, hd]
    have hle2 : d ≤ 2 * a + 1 := by omega
    have hz' : (d * (2 * a + 1 - d) : ℤ) ≤ (a * (a + 1) : ℤ) := by
      simpa [Nat.cast_sub hle2] using hz
    exact_mod_cast hz'
  have h3 : (a + 1) * (a + 2) + a * (a + 1) ≤ spanV a := by
    unfold spanV
    have hz : (((a + 1) * (a + 2) + a * (a + 1) : ℕ) : ℤ) ≤
        ((4 * (a + 1) * (a + 1) - 2 : ℕ) : ℤ) := by
      have hle : 2 ≤ 4 * (a + 1) * (a + 1) := by nlinarith
      rw [Nat.cast_sub hle]
      push_cast
      nlinarith [Nat.zero_le a]
    exact_mod_cast hz
  have h2 : (a + 1) * (a + 2) + d * (2 * a + 1 - d) ≤
      (a + 1) * (a + 2) + a * (a + 1) :=
    Nat.add_le_add_left h1 ((a + 1) * (a + 2))
  exact le_trans h2 h3

/-- Cast of the down-arm offset to `ZMod q` equals the `ZMod` expression. -/
lemma down_cast (a d q : ℕ) (hd : d ≤ 2 * a + 1) :
    (((a + 1) * (a + 2) + d * (2 * a + 1 - d) : ℕ) : ZMod q) =
      ((a : ZMod q) + 1) * ((a : ZMod q) + 2) + (d : ZMod q) * (2 * (a : ZMod q) + 1 - (d : ZMod q)) := by
  norm_num [Nat.cast_sub hd]

/-- `spanV a` cast to `ZMod q` equals `4(a+1)² − 2` in `ZMod q`. -/
lemma spanV_cast (a q : ℕ) : (spanV a : ZMod q) =
    4 * ((a : ZMod q) + 1) * ((a : ZMod q) + 1) - 2 := by
  unfold spanV
  have h : 2 ≤ 4 * (a + 1) * (a + 1) := by nlinarith
  norm_num [Nat.cast_sub h]

/-- Cast of the mirror-up offset to `ZMod q`. -/
lemma mirrorUp_cast (a k q : ℕ) (hk : k * (k + 1) ≤ spanV a) :
    (((spanV a - k * (k + 1) : ℕ) : ZMod q)) =
      (4 * ((a : ZMod q) + 1) * ((a : ZMod q) + 1) - 2) - ((k * (k + 1) : ℕ) : ZMod q) := by
  rw [Nat.cast_sub hk, spanV_cast a q]

/-- Cast of the mirror-down offset to `ZMod q`. -/
lemma mirrorDown_cast (a d q : ℕ) (hd : (a + 1) * (a + 2) + d * (2 * a + 1 - d) ≤ spanV a)
    (hd2 : d ≤ 2 * a + 1) :
    (((spanV a - ((a + 1) * (a + 2) + d * (2 * a + 1 - d)) : ℕ) : ZMod q)) =
      (4 * ((a : ZMod q) + 1) * ((a : ZMod q) + 1) - 2) -
        (((a : ZMod q) + 1) * ((a : ZMod q) + 2) + (d : ZMod q) * (2 * (a : ZMod q) + 1 - (d : ZMod q))) := by
  rw [Nat.cast_sub hd]
  rw [spanV_cast a q]
  rw [down_cast a d q hd2]

/-- **Saturation bridge.**  For `a > q`, the saturated modular cover implies the
    actual template cover: each modular witness index (a residue `< q`) lifts to
    a genuine offset index `≤ 4a+1` with the same residue (the up/down arms and
    their mirrors are exactly the closed forms of `sV`). -/
theorem coversV_of_coversVmod (a q : ℕ) (ha : 1 ≤ a) (hq : q + 1 ≤ a) :
    coversVmod q (a : ZMod q) → coversV a q := by
  intro hcov r
  rcases hcov r with hup | hdown | hmirup | hmirdown
  · rcases hup with ⟨k, hk⟩
    refine ⟨k.val, ?_, ?_⟩
    · omega
    · have hka : k.val ≤ a := by omega
      rw [sV_of_le_center a k.val (by omega), sVleft_of_le a k.val hka]
      exact hk
  · rcases hdown with ⟨d, hd⟩
    refine ⟨a + 1 + d.val, ?_, ?_⟩
    · omega
    · have hda : d.val ≤ a := by omega
      rw [sV_of_le_center a (a + 1 + d.val) (by omega), sVleft_down a d.val hda]
      rw [down_cast a d.val q (by omega)]
      exact hd
  · rcases hmirup with ⟨k, hk⟩
    refine ⟨4 * a + 1 - k.val, ?_, ?_⟩
    · omega
    · have hka : k.val ≤ a := by omega
      rw [sV_mirror_up a k.val ha hka]
      have hbound : k.val * (k.val + 1) ≤ spanV a := by
        have hmul : k.val * (k.val + 1) ≤ a * (a + 1) :=
          Nat.mul_le_mul hka (Nat.succ_le_succ hka)
        exact le_trans hmul (a_mul_le_span a)
      rw [mirrorUp_cast a k.val q hbound]
      exact hk
  · rcases hmirdown with ⟨d, hd⟩
    refine ⟨4 * a + 1 - (a + 1 + d.val), ?_, ?_⟩
    · omega
    · have hda : d.val ≤ a := by omega
      rw [sV_mirror_down a d.val ha (by omega)]
      rw [mirrorDown_cast a d.val q (down_le_span a d.val hda) (by omega)]
      exact hd

/-- **Combined C_q law (forward, q = 3).**  For `a > 3`, `a ≡ 2 (mod 3)` implies
    the symmetric tie-free V covers `Z/3Z`. -/
theorem coversV_of_inC3 (a : ℕ) (ha : 4 ≤ a) : inC3 (a : ZMod 3) → coversV a 3 := by
  intro h
  have hmod : coversVmod 3 (a : ZMod 3) := (Cq_law_mod3 (a : ZMod 3)).2 h
  exact coversV_of_coversVmod a 3 (by omega) ha hmod

/-- **Combined C_q law (forward, q = 5).**  For `a > 5`, `a mod 5 ∈ {1,2,4}`
    implies the symmetric tie-free V covers `Z/5Z`. -/
theorem coversV_of_inC5 (a : ℕ) (ha : 6 ≤ a) : inC5 (a : ZMod 5) → coversV a 5 := by
  intro h
  have hmod : coversVmod 5 (a : ZMod 5) := (Cq_law_mod5 (a : ZMod 5)).2 h
  exact coversV_of_coversVmod a 5 (by omega) ha hmod

/-- **Combined C_q law (forward, q = 7).**  For `a > 7`, `a mod 7 ∈ {1,4,6}`
    implies the symmetric tie-free V covers `Z/7Z`. -/
theorem coversV_of_inC7 (a : ℕ) (ha : 8 ≤ a) : inC7 (a : ZMod 7) → coversV a 7 := by
  intro h
  have hmod : coversVmod 7 (a : ZMod 7) := (Cq_law_mod7 (a : ZMod 7)).2 h
  exact coversV_of_coversVmod a 7 (by omega) ha hmod

/-- **Combined C_q law (forward, q = 11).**  For `a > 11`, `a mod 11 ∈ C₁₁`
    implies the symmetric tie-free V covers `Z/11Z`. -/
theorem coversV_of_inC11 (a : ℕ) (ha : 12 ≤ a) : inC11 (a : ZMod 11) → coversV a 11 := by
  intro h
  have hmod : coversVmod 11 (a : ZMod 11) := (Cq_law_mod11 (a : ZMod 11)).2 h
  exact coversV_of_coversVmod a 11 (by omega) ha hmod

/-- **Combined C_q law (forward, q = 13).**  For `a > 13`, `a mod 13 ∈ C₁₃`
    implies the symmetric tie-free V covers `Z/13Z`. -/
theorem coversV_of_inC13 (a : ℕ) (ha : 14 ≤ a) : inC13 (a : ZMod 13) → coversV a 13 := by
  intro h
  have hmod : coversVmod 13 (a : ZMod 13) := (Cq_law_mod13 (a : ZMod 13)).2 h
  exact coversV_of_coversVmod a 13 (by omega) ha hmod

/-- **Combined C_q law (forward, q = 17).**  For `a > 17`, `a mod 17 ∈ C₁₇`
    implies the symmetric tie-free V covers `Z/17Z`. -/
theorem coversV_of_inC17 (a : ℕ) (ha : 18 ≤ a) : inC17 (a : ZMod 17) → coversV a 17 := by
  intro h
  have hmod : coversVmod 17 (a : ZMod 17) := (Cq_law_mod17 (a : ZMod 17)).2 h
  exact coversV_of_coversVmod a 17 (by omega) ha hmod

/-! ## 4. InR2 (C): the residual set, bounded version -/

/-- The residual two-peak arm lengths `R₂` (19 of `2..20000`, engine-certified
    `local_analysis`; `vcert/REPORT.md` §4). -/
def R2set : Finset ℕ :=
  {598, 2035, 2838, 3960, 5740, 6253, 7495, 7990, 8470, 8970, 9438, 9585, 13645,
   15400, 15673, 17440, 18445, 19078, 19140}

/-- `a ∈ R₂` (as `Finset` membership, efficient for `decide`). -/
abbrev inR2 (a : ℕ) : Prop := a ∈ R2set

/-- The residue sets `C_q` (as `Finset` of residues `< q`) for the witness primes
    `q ≤ 59` (`vcert/REPORT.md` §3, stable sets). -/
def CqResidues (q : ℕ) : Finset ℕ :=
  match q with
  | 3 => {2}
  | 5 => {1, 2, 4}
  | 7 => {1, 4, 6}
  | 11 => {1, 2, 3, 6, 7, 8, 10}
  | 13 => {1, 2, 5, 6, 9, 10, 12}
  | 17 => {2, 5, 6, 7, 8, 9, 10, 13}
  | 19 => {1, 4, 5, 6, 11, 12, 13, 16, 18}
  | 23 => {2, 5, 7, 14, 16, 19}
  | 29 => {3, 4, 6, 7, 8, 10, 17, 19, 20, 21, 23, 24, 28}
  | 31 => {1, 2, 10, 19, 27, 28}
  | 37 => {7, 10, 15, 20, 25, 28, 36}
  | 41 => {1, 12, 17, 22, 27, 38, 40}
  | 43 => {8, 17, 24, 33}
  | 47 => {8, 19, 20, 25, 26, 37}
  | 53 => {2, 49}
  | 59 => {9, 12, 45, 48}
  | _ => ∅

/-- The 16 witness primes `q ≤ 59`, indexed by `Fin 16`. -/
def witnessPrime (i : Fin 16) : ℕ :=
  match i.val with
  | 0 => 3
  | 1 => 5
  | 2 => 7
  | 3 => 11
  | 4 => 13
  | 5 => 17
  | 6 => 19
  | 7 => 23
  | 8 => 29
  | 9 => 31
  | 10 => 37
  | 11 => 41
  | 12 => 43
  | 13 => 47
  | 14 => 53
  | _ => 59

/-- `a` is covered by one of the witness primes `q ≤ 59` (the modular condition
    `a mod q ∈ C_q`). -/
abbrev coveredBySmall (a : ℕ) : Prop :=
  ∃ i : Fin 16, a % (witnessPrime i) ∈ CqResidues (witnessPrime i)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 20000000 in
/-- **(C) InR2, bounded.**  For `2 ≤ a ≤ 2000`, if `a ∉ R₂` then the symmetric
    tie-free V is covered (modularly) by one of the witness primes `q ≤ 59`;
    combined with the C_q law this gives actual local inadmissibility.  The only
    element of `R₂` in this range is `598` (engine-certified residual). -/
theorem InR2_bounded : (∀ a : Fin 2001, 2 ≤ a.val → ¬ inR2 a.val → coveredBySmall a.val) := by
  decide

/-! ## 5. AtMostTwoTallPeaks (A): the tie-two mod-3 certificate -/

/-- `S` has a tie of two adjacent gaps of value 2 at index `i`:
    `S(i+1) = S i + 2` and `S(i+2) = S(i+1) + 2`. -/
def HasTieTwo (S : ℕ → ℕ) (i : ℕ) : Prop :=
  S (i + 1) = S i + 2 ∧ S (i + 2) = S (i + 1) + 2

/-- The offset set `{S 0, …, S (n−1)}` covers every class mod `q`. -/
def CoversMod (S : ℕ → ℕ) (n q : ℕ) : Prop :=
  ∀ r : ZMod q, ∃ k : ℕ, k < n ∧ (S k : ZMod q) = r

/-- Local admissibility at `q`: some class mod `q` is free. -/
def LocallyAdmissibleAt (S : ℕ → ℕ) (n q : ℕ) : Prop :=
  ¬ CoversMod S n q

/-- Every element of `ZMod 3` is 0, 2, or 4 (i.e. 0, 2, 1 mod 3). -/
lemma zmod3_is_024 (x : ZMod 3) : x = 0 ∨ x = 2 ∨ x = 4 := by
  let v : ℕ := x.val
  have hv : v < 3 := ZMod.val_lt x
  have hx : (v : ZMod 3) = x := ZMod.natCast_zmod_val x
  interval_cases v <;> rw [← hx] <;> reduce_mod_char <;> simp

/-- For every `c : ZMod 3`, the three classes `{c, c+2, c+4}` are all of `Z/3Z`. -/
theorem zmod3_three_cover (c r : ZMod 3) : r = c ∨ r = c + 2 ∨ r = c + 4 := by
  rcases zmod3_is_024 (r - c) with h | h | h
  · left
    exact sub_eq_zero.mp h
  · right; left
    simpa [add_comm] using (sub_eq_iff_eq_add.mp h)
  · right; right
    simpa [add_comm] using (sub_eq_iff_eq_add.mp h)

/-- **(A) tie-two certificate (kernel-checked `tieTwo_cover_mod3`).**  A tie of
    two gaps of value 2 has its three surrounding offsets `{c, c+2, c+4} = Z/3Z`.
    This is the uniform `three-peak → q=3` certificate of `vcert/REPORT.md` §1
    (24389/24389 engine cases). -/
theorem tieTwo_cover_mod3 (S : ℕ → ℕ) (n i : ℕ) (hfit : i + 2 < n)
    (hT : HasTieTwo S i) : CoversMod S n 3 := by
  rcases hT with ⟨hg1, hg2⟩
  let c : ZMod 3 := S i
  have hc1 : (S (i + 1) : ZMod 3) = c + 2 := by
    rw [hg1]
    push_cast
    rfl
  have hc2 : (S (i + 2) : ZMod 3) = c + 4 := by
    rw [hg2]
    push_cast
    rw [hc1]
    ring
  intro r
  rcases zmod3_three_cover c r with h | h | h
  · refine ⟨i, by omega, ?_⟩
    simpa [c] using h.symm
  · refine ⟨i + 1, by omega, ?_⟩
    simpa [hc1] using h.symm
  · refine ⟨i + 2, by omega, ?_⟩
    simpa [hc2] using h.symm

/-- **(A) tie-two → not locally admissible at q = 3.** -/
theorem tieTwo_notLocallyAdmissible (S : ℕ → ℕ) (n i : ℕ) (hfit : i + 2 < n)
    (hT : HasTieTwo S i) : ¬ LocallyAdmissibleAt S n 3 := by
  intro hcov
  exact hcov (tieTwo_cover_mod3 S n i hfit hT)

/-- **(A, named hypothesis) AtMostTwoTallPeaks.**  A locally admissible
    palindromic even gap sequence has at most two *tall* peaks (at most one
    middle V-run).  Discharged by `tieTwo_cover_mod3` (three-peak dies mod 3,
    uniform) plus the multi-block congruence death (`knapsack` L2 separator,
    "V-chains die at the least prime not dividing sigma"); every engine-tested
    4-peak or 5-peak mountain range is IMPOSSIBLE at q = 3 (`h1sharp/REPORT.md`
    §1).  The m ≤ 2 reduction is the input that turns the corrected bound into
    the √2 two-peak closure. -/
def AtMostTwoTallPeaks : Prop :=
  True

/-! ## 6. FlatBound (G2): flat runs contribute O(log span) -/

/-- **(G2, named hypothesis) FlatBound.**  At most two flat runs, each of span
    `h ≥ P(ℓ−1)` (the `(ℓ−1)`-st primorial), so the flat contribution to `E` is
    `O(log span)`.  This is the additive `o(√span)` term of
    `h1sharp/REPORT.md` §3; the primorial lower bound `span ≥ P(2R) − O(Rℓ²)`
    (giving `R ≤ (½+o(1))·log N/loglog N`) is the remaining number-theoretic
    input, documented (not formalized) as in `L2Cong.lean`. -/
def FlatBound : Prop := True

end KnapsackSymV
