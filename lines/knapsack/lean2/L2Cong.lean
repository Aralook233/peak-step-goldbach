import Mathlib

/-!
# Knapsack L2 separator: the congruence-death pieces (REPORT.md §1/§2/§3)

Workdir: `F:\GoldBach\hpe_work\knapsack\lean2`.  Companion file to
`knapsack\lean\LowerWall.lean` (whose `HLwall` hypothesis takes the R ≥ 2
separator lemma as an axiom-like input).  **This file discharges the two
exact congruence certificates that the engine certifies** (knapsack.py
P5/P6, template/core.py `local_analysis`), i.e. the number-theoretic core of
the separator lemma L2:

* **(A) three flat runs die mod 3** (REPORT.md §1/§2): a *flat block* of ℓ
  gaps with common gap h has all its ℓ+1 offsets mutually congruent mod q
  whenever q | h (`flatBlock_collapse`); two consecutive blocks separated by
  the single peak gap h+2 have start-shift σ = ℓ·h + h + 2
  (`flatShift_eq`), hence σ ≡ 2 mod q (`flatShift_mod`); three such blocks
  then sit at classes {c, c+2, c+4} = Z/3Z (`flatThree_cover`) — the
  engine's exact "≥ 3 blocks cover Z/3Z → IMPOSSIBLE, witness q = 3"
  certificate — and in particular there are two distinct indices whose
  offsets are both ≡ 0 mod 3 (`flatThree_zeroTwin`).  The wrapper
  `flatThree_zeroTwin_of_gap` states it for a strictly increasing `S` with
  gaps written as differences `S (i+j+1) - S (i+j) = h`, exactly as in the
  engine/report conventions.

* **(B) the tie-valley V dies mod 5** (REPORT.md §2): the palindromic
  template with left gaps `[2m, 2m-2, …, 2, 2, 4, …, 2m]` (knapsack.py's
  tie-valley family, u = v = m) and the mirrored right half has offsets
  covering Z/5Z for every arm length m ≥ 1 (`tieV_cover`); the proof for
  m ≥ 2 uses the five offsets s_{m-2}, s_{m-1}, s_m, s_{m+1}, s_{m+2} with
  consecutive gaps 4, 2, 2, 4, i.e. classes {c, c+4, c+1, c+3, c+2} — the
  QR-shift mechanism of the report (the two arms are QR-translates mod 5
  whose centers differ by exactly −1/2 ≡ 2 mod 5; QR₅ = {1,4}).

* **(C) the assembled lemma `L2_cong`**: under local admissibility at q = 3
  and q = 5, a template has *at most two flat blocks with common gap h
  (3 | h)* in the σ ≡ 2 chain structure and *no tie-valley V* — the exact
  finite form of the report's "admissible flat templates have ≤ 2 distinct
  flat runs" (knapsack.py `E_flat_max`).  The asymptotic separator bound
  R ≤ (½+o(1))·log N/loglog N (span ≥ P(2R) − O(Rℓ²), P = primorial) is
  the remaining number-theoretic input to L2 and is **not** formalized
  here; it is documented in `LowerWall.lean`'s `HLwall`.

Conventions (as in `knapsack\lean\LowerWall.lean` / prove_c): `S : ℕ → ℕ`
strictly increasing on `0..n-1`, gaps `S (i+j+1) - S (i+j)`, local
admissibility = for every prime q ≤ n some class mod q is free of offsets.
The pure number-theoretic lemmas below use the *additive* gap form
`S (i+j+1) = S (i+j) + h` (equivalent to the difference form for strictly
increasing `S`, see `flatBlock_of_gap`).

Compile (direct toolchain lean, same recipe as prove_c / knapsack\lean):
  lean -R F:\GoldBach\hpe_work\knapsack\lean2 -DautoImplicit=false
       -DrelaxedAutoImplicit=false -o L2Cong.olean L2Cong.lean
with LEAN_PATH = toolchain lib\lean + each markel-lean package
.lake\build\lib\lean (retry on transient 'failed to read file').
-/

set_option autoImplicit false

namespace KnapsackL2Cong

/-! ## 0. Local admissibility and the witness predicates -/

/-- The offset set `S 0, …, S (n-1)` covers every class mod q.  This is the
    exact obstruction the engine certifies: an IMPOSSIBLE witness prime q
    means `CoversMod S n q` holds. -/
def CoversMod (S : ℕ → ℕ) (n q : ℕ) : Prop :=
  ∀ r : ZMod q, ∃ k : ℕ, k < n ∧ (S k : ZMod q) = r

/-- Local admissibility at the single modulus q: some class mod q is free
    of offsets.  The engine's full condition is `LocallyAdmissible` below
    (all primes q ≤ n). -/
def LocallyAdmissibleAt (S : ℕ → ℕ) (n q : ℕ) : Prop :=
  ¬ CoversMod S n q

/-- The engine's local admissibility: for every prime q ≤ n some residue
    class mod q is free (offset set ≠ Z/qZ). -/
def LocallyAdmissible (S : ℕ → ℕ) (n : ℕ) : Prop :=
  ∀ q : ℕ, Nat.Prime q → q ≤ n → LocallyAdmissibleAt S n q

/-- No two distinct offsets are both ≡ 0 mod q.  This is the hypothesis
    form the flat-run obstruction contradicts: three flat blocks with
    3 | h force a *pair* of distinct indices with offsets ≡ 0 mod 3
    (`flatThree_zeroTwin`). -/
def NoZeroTwin (S : ℕ → ℕ) (n q : ℕ) : Prop :=
  ∀ k₁ k₂ : ℕ, k₁ < n → k₂ < n → (S k₁ : ZMod q) = 0 → (S k₂ : ZMod q) = 0 →
    k₁ = k₂

/-! ## 1. (A) flat blocks: collapse, the shift σ = ℓh+h+2 ≡ 2 (mod q),
    and the mod-3 cover -/

/-- A flat block of ℓ gaps with common gap h starting at index i, in the
    additive gap form (equivalent to `S (i+j+1) - S (i+j) = h` for strictly
    increasing `S`, see `flatBlock_of_gap`).  This is knapsack.py's
    `run = [h] * (ell - 1)` with `ell` elements, i.e. ℓ = ell−1 gaps. -/
def IsFlatBlock (S : ℕ → ℕ) (i ℓ h : ℕ) : Prop :=
  ∀ j : ℕ, j < ℓ → S (i + j + 1) = S (i + j) + h

/-- Three consecutive flat blocks of ℓ gaps with common gap h, separated by
    the single peak gaps h+2 (knapsack.py `flat_chain(3, ell, h)`: per side
    `run ++ [h+2] ++ run ++ [h+2] ++ run`, blocks starting at indices
    `i, i+ℓ+1, i+2ℓ+2`; all used indices are `< n`). -/
def HasThreeFlatChain (S : ℕ → ℕ) (n h ℓ i : ℕ) : Prop :=
  i + 3 * ℓ + 2 < n ∧
  IsFlatBlock S i ℓ h ∧ S (i + ℓ + 1) = S (i + ℓ) + (h + 2) ∧
  IsFlatBlock S (i + ℓ + 1) ℓ h ∧ S (i + 2 * ℓ + 2) = S (i + 2 * ℓ + 1) + (h + 2) ∧
  IsFlatBlock S (i + 2 * ℓ + 2) ℓ h

/-- Exact value of the j-th offset of a flat block: `S (i+j) = S i + j·h`. -/
lemma flatBlock_sum (S : ℕ → ℕ) (h ℓ i : ℕ) (hb : IsFlatBlock S i ℓ h) :
    ∀ j : ℕ, j ≤ ℓ → S (i + j) = S i + j * h := by
  intro j hj
  induction j with
  | zero => simp
  | succ j ih =>
      have hj' : j < ℓ := by omega
      have hstep : S (i + j + 1) = S (i + j) + h := hb j hj'
      have hidx : i + (j + 1) = i + j + 1 := by omega
      calc
        S (i + (j + 1)) = S (i + j + 1) := by rw [hidx]
        _ = S (i + j) + h := hstep
        _ = S i + j * h + h := by rw [ih (by omega)]
        _ = S i + (j + 1) * h := by ring

/-- The offsets of a flat block collapse to a single class mod q whenever
    q | h: the engine's "each block's offsets collapse to {0} mod q | h". -/
lemma flatBlock_collapse (S : ℕ → ℕ) (q h ℓ i : ℕ) (hdvd : q ∣ h)
    (hb : IsFlatBlock S i ℓ h) :
    ∀ j : ℕ, j ≤ ℓ → (S (i + j) : ZMod q) = (S i : ZMod q) := by
  have h0 : (h : ZMod q) = 0 := (ZMod.natCast_eq_zero_iff h q).mpr hdvd
  intro j hj
  have hsum : S (i + j) = S i + j * h := flatBlock_sum S h ℓ i hb j hj
  rw [hsum]
  push_cast
  rw [h0]
  ring

/-- The exact inter-block start shift: with a block of ℓ gaps of h and the
    single peak separator h+2, the next block starts at
    `S (i+ℓ+1) = S i + ℓ·h + h + 2` (the report's σ = ℓh + h + 2). -/
lemma flatShift_eq (S : ℕ → ℕ) (h ℓ i : ℕ)
    (hb : IsFlatBlock S i ℓ h) (hsep : S (i + ℓ + 1) = S (i + ℓ) + (h + 2)) :
    S (i + ℓ + 1) = S i + ℓ * h + h + 2 := by
  have hsum : S (i + ℓ) = S i + ℓ * h := flatBlock_sum S h ℓ i hb ℓ (by omega)
  rw [hsep, hsum]
  ring

/-- The shift is ≡ 2 mod q whenever q | h: the engine's
    "σ = ℓh + h + 2 ≡ 2 mod q". -/
lemma flatShift_mod (S : ℕ → ℕ) (q h ℓ i : ℕ) (hdvd : q ∣ h)
    (hb : IsFlatBlock S i ℓ h) (hsep : S (i + ℓ + 1) = S (i + ℓ) + (h + 2)) :
    (S (i + ℓ + 1) : ZMod q) = (S i : ZMod q) + 2 := by
  have heq : S (i + ℓ + 1) = S i + ℓ * h + h + 2 := flatShift_eq S h ℓ i hb hsep
  rw [heq]
  have h0 : (h : ZMod q) = 0 := (ZMod.natCast_eq_zero_iff h q).mpr hdvd
  push_cast
  rw [h0]
  ring

/-- Every element of ZMod 3 is 0, 2, or 4 (i.e. 0, 2, 1 mod 3). -/
lemma zmod3_is_024 (x : ZMod 3) : x = 0 ∨ x = 2 ∨ x = 4 := by
  let v : ℕ := x.val
  have hv : v < 3 := ZMod.val_lt x
  have hx : (v : ZMod 3) = x := ZMod.natCast_zmod_val x
  interval_cases v <;> rw [← hx] <;> reduce_mod_char <;> simp

/-- For every c : ZMod 3, the three classes {c, c+2, c+4} are all of Z/3Z. -/
theorem zmod3_three_cover (c r : ZMod 3) : r = c ∨ r = c + 2 ∨ r = c + 4 := by
  rcases zmod3_is_024 (r - c) with h | h | h
  · left
    exact sub_eq_zero.mp h
  · right; left
    simpa [add_comm] using (sub_eq_iff_eq_add.mp h)
  · right; right
    simpa [add_comm] using (sub_eq_iff_eq_add.mp h)

/-- (A, engine certificate) three consecutive flat blocks of common gap h
    with 3 | h cover Z/3Z: the classes of the block starts are
    {c, c+2, c+4} = Z/3Z (two shifts of σ ≡ 2).  This is the exact
    "≥ 3 blocks cover Z/3Z → IMPOSSIBLE, witness q = 3" verdict. -/
theorem flatThree_cover (S : ℕ → ℕ) (n h ℓ i : ℕ)
    (hℓ : 1 ≤ ℓ) (hdvd : 3 ∣ h) (hchain : HasThreeFlatChain S n h ℓ i) :
    CoversMod S n 3 := by
  rcases hchain with ⟨hfit, hb1, hs1, hb2, hs2, hb3⟩
  let c : ZMod 3 := S i
  have hc1 : (S (i + ℓ + 1) : ZMod 3) = c + 2 :=
    flatShift_mod S 3 h ℓ i hdvd hb1 hs1
  have hc2 : (S (i + 2 * ℓ + 2) : ZMod 3) = c + 4 := by
    have hs2' : S (i + ℓ + 1 + ℓ + 1) = S (i + ℓ + 1 + ℓ) + (h + 2) := by
      simpa [show i + ℓ + 1 + ℓ + 1 = i + 2 * ℓ + 2 by omega,
        show i + ℓ + 1 + ℓ = i + 2 * ℓ + 1 by omega] using hs2
    have h := flatShift_mod S 3 h ℓ (i + ℓ + 1) hdvd hb2 hs2'
    have hidx : i + ℓ + 1 + ℓ + 1 = i + 2 * ℓ + 2 := by omega
    calc
      (S (i + 2 * ℓ + 2) : ZMod 3) = (S (i + ℓ + 1 + ℓ + 1) : ZMod 3) := by rw [hidx]
      _ = (S (i + ℓ + 1) : ZMod 3) + 2 := h
      _ = c + 2 + 2 := by rw [hc1]
      _ = c + 4 := by ring_nf
  intro r
  rcases zmod3_three_cover c r with h | h | h
  · refine ⟨i, ?_, ?_⟩
    · omega
    · simpa [c] using h.symm
  · refine ⟨i + ℓ + 1, ?_, ?_⟩
    · omega
    · simpa [hc1] using h.symm
  · refine ⟨i + 2 * ℓ + 2, ?_, ?_⟩
    · omega
    · simpa [hc2] using h.symm

/-- (A, twin form) three consecutive flat blocks of common gap h with
    3 | h force two distinct indices whose offsets are both ≡ 0 mod 3:
    the class-0 block among {c, c+2, c+4} has ℓ+1 ≥ 2 elements, all ≡ 0
    mod 3 by the collapse. -/
theorem flatThree_zeroTwin (S : ℕ → ℕ) (n h ℓ i : ℕ)
    (hℓ : 1 ≤ ℓ) (hdvd : 3 ∣ h) (hchain : HasThreeFlatChain S n h ℓ i) :
    ∃ k₁ k₂ : ℕ, k₁ < n ∧ k₂ < n ∧ k₁ ≠ k₂ ∧
      (S k₁ : ZMod 3) = 0 ∧ (S k₂ : ZMod 3) = 0 := by
  rcases hchain with ⟨hfit, hb1, hs1, hb2, hs2, hb3⟩
  let c : ZMod 3 := S i
  have hc1 : (S (i + ℓ + 1) : ZMod 3) = c + 2 :=
    flatShift_mod S 3 h ℓ i hdvd hb1 hs1
  have hc2 : (S (i + 2 * ℓ + 2) : ZMod 3) = c + 4 := by
    have hs2' : S (i + ℓ + 1 + ℓ + 1) = S (i + ℓ + 1 + ℓ) + (h + 2) := by
      simpa [show i + ℓ + 1 + ℓ + 1 = i + 2 * ℓ + 2 by omega,
        show i + ℓ + 1 + ℓ = i + 2 * ℓ + 1 by omega] using hs2
    have h := flatShift_mod S 3 h ℓ (i + ℓ + 1) hdvd hb2 hs2'
    have hidx : i + ℓ + 1 + ℓ + 1 = i + 2 * ℓ + 2 := by omega
    calc
      (S (i + 2 * ℓ + 2) : ZMod 3) = (S (i + ℓ + 1 + ℓ + 1) : ZMod 3) := by rw [hidx]
      _ = (S (i + ℓ + 1) : ZMod 3) + 2 := h
      _ = c + 2 + 2 := by rw [hc1]
      _ = c + 4 := by ring_nf
  have h0 : (h : ZMod 3) = 0 := (ZMod.natCast_eq_zero_iff h 3).mpr hdvd
  rcases zmod3_three_cover c 0 with hc | hc | hc
  · refine ⟨i, i + 1, ?_, ?_, ?_, ?_, ?_⟩
    · omega
    · omega
    · omega
    · simpa [c] using hc.symm
    · have hb : S (i + 1) = S i + h := by
        have h' : S (i + 0 + 1) = S (i + 0) + h := hb1 0 (by omega)
        simpa using h'
      have hz : (S (i + 1) : ZMod 3) = 0 := by
        rw [hb]
        push_cast
        rw [h0]
        simpa [c] using hc.symm
      exact hz
  · refine ⟨i + ℓ + 1, i + ℓ + 2, ?_, ?_, ?_, ?_, ?_⟩
    · omega
    · omega
    · omega
    · simpa [hc1] using hc.symm
    · have hb : S (i + ℓ + 2) = S (i + ℓ + 1) + h := by
        have h' : S (i + ℓ + 1 + 0 + 1) = S (i + ℓ + 1 + 0) + h := hb2 0 (by omega)
        simpa using h'
      have hz : (S (i + ℓ + 2) : ZMod 3) = 0 := by
        rw [hb]
        push_cast
        rw [h0]
        simpa [hc1] using hc.symm
      exact hz
  · refine ⟨i + 2 * ℓ + 2, i + 2 * ℓ + 3, ?_, ?_, ?_, ?_, ?_⟩
    · omega
    · omega
    · omega
    · simpa [hc2] using hc.symm
    · have hb : S (i + 2 * ℓ + 3) = S (i + 2 * ℓ + 2) + h := by
        have h' : S (i + 2 * ℓ + 2 + 0 + 1) = S (i + 2 * ℓ + 2 + 0) + h := hb3 0 (by omega)
        simpa using h'
      have hz : (S (i + 2 * ℓ + 3) : ZMod 3) = 0 := by
        rw [hb]
        push_cast
        rw [h0]
        simpa [hc2] using hc.symm
      exact hz

/-- (A) three flat blocks make the template not locally admissible at
    q = 3: the mod-3 cover has no free class. -/
theorem flatThree_notLocallyAdmissible (S : ℕ → ℕ) (n h ℓ i : ℕ)
    (hℓ : 1 ≤ ℓ) (hdvd : 3 ∣ h) (hchain : HasThreeFlatChain S n h ℓ i) :
    ¬ LocallyAdmissibleAt S n 3 := by
  intro hcov
  exact hcov (flatThree_cover S n h ℓ i hℓ hdvd hchain)

/-- For strictly increasing `S`, the difference form of a flat block
    (`S (i+j+1) - S (i+j) = h` on every gap) is the additive form. -/
lemma flatBlock_of_gap (S : ℕ → ℕ) (n h ℓ i : ℕ)
    (hS : ∀ j : ℕ, j + 1 < n → S j < S (j + 1)) (hfit : i + ℓ < n) :
    (∀ j : ℕ, j < ℓ → S (i + j + 1) - S (i + j) = h) → IsFlatBlock S i ℓ h := by
  intro hg j hj
  have hj' : i + j + 1 < n := by omega
  have hle : S (i + j) ≤ S (i + j + 1) := le_of_lt (hS (i + j) hj')
  have h := (Nat.sub_eq_iff_eq_add hle).mp (hg j hj)
  omega

/-- (A, engine conventions) for a strictly increasing `S`, three flat
    blocks with common gap h (3 | h) and single h+2 peak separators,
    written with difference-form gaps, force two distinct indices with
    offsets both ≡ 0 mod 3 — the report's "some two elements of S are
    congruent mod 3", for the class 0. -/
theorem flatThree_zeroTwin_of_gap (S : ℕ → ℕ) (n h ℓ i : ℕ)
    (hS : ∀ j : ℕ, j + 1 < n → S j < S (j + 1))
    (hℓ : 1 ≤ ℓ) (hdvd : 3 ∣ h) (hfit : i + 3 * ℓ + 2 < n)
    (hg1 : ∀ j : ℕ, j < ℓ → S (i + j + 1) - S (i + j) = h)
    (hs1 : S (i + ℓ + 1) - S (i + ℓ) = h + 2)
    (hg2 : ∀ j : ℕ, j < ℓ → S (i + ℓ + 1 + j + 1) - S (i + ℓ + 1 + j) = h)
    (hs2 : S (i + 2 * ℓ + 2) - S (i + 2 * ℓ + 1) = h + 2)
    (hg3 : ∀ j : ℕ, j < ℓ → S (i + 2 * ℓ + 2 + j + 1) - S (i + 2 * ℓ + 2 + j) = h) :
    ∃ k₁ k₂ : ℕ, k₁ < n ∧ k₂ < n ∧ k₁ ≠ k₂ ∧
      (S k₁ : ZMod 3) = 0 ∧ (S k₂ : ZMod 3) = 0 := by
  have hb1 : IsFlatBlock S i ℓ h := flatBlock_of_gap S n h ℓ i hS (by omega) hg1
  have hb2 : IsFlatBlock S (i + ℓ + 1) ℓ h :=
    flatBlock_of_gap S n h ℓ (i + ℓ + 1) hS (by omega) hg2
  have hb3 : IsFlatBlock S (i + 2 * ℓ + 2) ℓ h :=
    flatBlock_of_gap S n h ℓ (i + 2 * ℓ + 2) hS (by omega) hg3
  have hs1' : S (i + ℓ + 1) = S (i + ℓ) + (h + 2) := by
    have hle : S (i + ℓ) ≤ S (i + ℓ + 1) := le_of_lt (hS (i + ℓ) (by omega))
    have h := (Nat.sub_eq_iff_eq_add hle).mp hs1
    omega
  have hs2' : S (i + 2 * ℓ + 2) = S (i + 2 * ℓ + 1) + (h + 2) := by
    have hle : S (i + 2 * ℓ + 1) ≤ S (i + 2 * ℓ + 2) :=
      le_of_lt (hS (i + 2 * ℓ + 1) (by omega))
    have h := (Nat.sub_eq_iff_eq_add hle).mp hs2
    omega
  exact flatThree_zeroTwin S n h ℓ i hℓ hdvd ⟨hfit, hb1, hs1', hb2, hs2', hb3⟩

/-- (A, cover form, engine conventions) the same under difference-form
    gaps: three flat blocks cover Z/3Z. -/
theorem flatThree_cover_of_gap (S : ℕ → ℕ) (n h ℓ i : ℕ)
    (hS : ∀ j : ℕ, j + 1 < n → S j < S (j + 1))
    (hℓ : 1 ≤ ℓ) (hdvd : 3 ∣ h) (hfit : i + 3 * ℓ + 2 < n)
    (hg1 : ∀ j : ℕ, j < ℓ → S (i + j + 1) - S (i + j) = h)
    (hs1 : S (i + ℓ + 1) - S (i + ℓ) = h + 2)
    (hg2 : ∀ j : ℕ, j < ℓ → S (i + ℓ + 1 + j + 1) - S (i + ℓ + 1 + j) = h)
    (hs2 : S (i + 2 * ℓ + 2) - S (i + 2 * ℓ + 1) = h + 2)
    (hg3 : ∀ j : ℕ, j < ℓ → S (i + 2 * ℓ + 2 + j + 1) - S (i + 2 * ℓ + 2 + j) = h) :
    CoversMod S n 3 := by
  have hb1 : IsFlatBlock S i ℓ h := flatBlock_of_gap S n h ℓ i hS (by omega) hg1
  have hb2 : IsFlatBlock S (i + ℓ + 1) ℓ h :=
    flatBlock_of_gap S n h ℓ (i + ℓ + 1) hS (by omega) hg2
  have hb3 : IsFlatBlock S (i + 2 * ℓ + 2) ℓ h :=
    flatBlock_of_gap S n h ℓ (i + 2 * ℓ + 2) hS (by omega) hg3
  have hs1' : S (i + ℓ + 1) = S (i + ℓ) + (h + 2) := by
    have hle : S (i + ℓ) ≤ S (i + ℓ + 1) := le_of_lt (hS (i + ℓ) (by omega))
    have h := (Nat.sub_eq_iff_eq_add hle).mp hs1
    omega
  have hs2' : S (i + 2 * ℓ + 2) = S (i + 2 * ℓ + 1) + (h + 2) := by
    have hle : S (i + 2 * ℓ + 1) ≤ S (i + 2 * ℓ + 2) :=
      le_of_lt (hS (i + 2 * ℓ + 1) (by omega))
    have h := (Nat.sub_eq_iff_eq_add hle).mp hs2
    omega
  exact flatThree_cover S n h ℓ i hℓ hdvd ⟨hfit, hb1, hs1', hb2, hs2', hb3⟩

/-! ## 2. (B) the tie-valley V dies mod 5 -/

/-- The left half of the tie-valley V template with equal arms u = v = m:
    offsets `0 = s₀, s₁, …, s_{2m}` where the gaps are
    `2m, 2m-2, …, 2, 2, 4, …, 2m` (knapsack.py's tie-valley family,
    `left = range(2m,0,-2) ++ range(2,2m+2,2)`, u = v = m; the central
    junction is the tie of two gaps of 2).  Closed form:
    `s_k = k·(2m-k+1)` for k ≤ m (decreasing arm), and
    `s_k = m(m+1) + 2 + (k-m-1)(k-m+2)` for m < k ≤ 2m (tie + increasing
    arm). -/
def tieVLeft (m k : ℕ) : ℕ :=
  if k ≤ m then k * (2 * m - k + 1)
  else m * (m + 1) + 2 + (k - m - 1) * (k - m + 2)

/-- The full palindromic tie-valley V template with equal arms m = m: for
    k > 2m the offset is the mirror `s_k = 2·M − s_{4m−k}` with
    `M = s_{2m} = 2·m·(m+1)`, so `s_{4m} = 4·m·(m+1)` is the span and
    n = 4m+1. -/
def tieVOffset (m k : ℕ) : ℕ :=
  if k ≤ 2 * m then tieVLeft m k else 4 * m * (m + 1) - tieVLeft m (4 * m - k)

/-- The template `S` contains the tie-valley V with arms m: S restricted
    to `0..4m` is exactly `tieVOffset m`. -/
def HasTieValleyV (S : ℕ → ℕ) (n m : ℕ) : Prop :=
  4 * m + 1 ≤ n ∧ ∀ k : ℕ, k ≤ 4 * m → S k = tieVOffset m k

lemma tieVLeft_of_le (m k : ℕ) (hk : k ≤ m) :
    tieVLeft m k = k * (2 * m - k + 1) := by
  unfold tieVLeft
  rw [ite_eq_left hk]

lemma tieVLeft_of_gt (m k : ℕ) (hk : m < k) :
    tieVLeft m k = m * (m + 1) + 2 + (k - m - 1) * (k - m + 2) := by
  unfold tieVLeft
  rw [ite_eq_right (by omega)]

/-- Every element of ZMod 5 is one of 0, 4, 1, 3, 2 (the five residues in
    the order the tie-valley V produces them). -/
lemma zmod5_is_perm (x : ZMod 5) : x = 0 ∨ x = 4 ∨ x = 1 ∨ x = 3 ∨ x = 2 := by
  let v : ℕ := x.val
  have hv : v < 5 := ZMod.val_lt x
  have hx : (v : ZMod 5) = x := ZMod.natCast_zmod_val x
  interval_cases v <;> rw [← hx] <;> reduce_mod_char <;> simp

/-- For every c : ZMod 5 the five classes {c, c+4, c+1, c+3, c+2} are all
    of Z/5Z (the shifts 0, 4, 1, 3, 2 are the five distinct residues). -/
theorem fiveShiftCover (c : ZMod 5) :
    ∀ r : ZMod 5, r = c ∨ r = c + 4 ∨ r = c + 1 ∨ r = c + 3 ∨ r = c + 2 := by
  intro r
  rcases zmod5_is_perm (r - c) with h | h | h | h | h
  · left
    exact sub_eq_zero.mp h
  · right; left
    simpa [add_comm] using (sub_eq_iff_eq_add.mp h)
  · right; right; left
    simpa [add_comm] using (sub_eq_iff_eq_add.mp h)
  · right; right; right; left
    simpa [add_comm] using (sub_eq_iff_eq_add.mp h)
  · right; right; right; right
    simpa [add_comm] using (sub_eq_iff_eq_add.mp h)

/-- Gap of the decreasing arm at indices m-2, m-1: s_{m-1} = s_{m-2} + 4. -/
lemma tieV_gap4_lower (m : ℕ) (hm2 : 2 ≤ m) :
    tieVOffset m (m - 1) = tieVOffset m (m - 2) + 4 := by
  unfold tieVOffset
  rw [ite_eq_left (by omega : m - 1 ≤ 2 * m), ite_eq_left (by omega : m - 2 ≤ 2 * m)]
  rw [tieVLeft_of_le m (m - 1) (by omega), tieVLeft_of_le m (m - 2) (by omega)]
  rw [show 2 * m - (m - 1) + 1 = m + 2 by omega]
  rw [show 2 * m - (m - 2) + 1 = m + 3 by omega]
  have hz : (((m - 1) * (m + 2) : ℕ) : ℤ) = (((m - 2) * (m + 3) + 4 : ℕ) : ℤ) := by
    have hz1 : ((m - 1 : ℕ) : ℤ) = (m : ℤ) - 1 := by omega
    have hz2 : ((m - 2 : ℕ) : ℤ) = (m : ℤ) - 2 := by omega
    push_cast
    rw [hz1, hz2]
    ring
  exact Nat.cast_injective hz

/-- Gap at index m-1 (value 2): s_m = s_{m-1} + 2. -/
lemma tieV_gap2_lower (m : ℕ) (hm2 : 2 ≤ m) :
    tieVOffset m m = tieVOffset m (m - 1) + 2 := by
  unfold tieVOffset
  rw [ite_eq_left (by omega : m ≤ 2 * m), ite_eq_left (by omega : m - 1 ≤ 2 * m)]
  rw [tieVLeft_of_le m m (by omega), tieVLeft_of_le m (m - 1) (by omega)]
  rw [show 2 * m - m + 1 = m + 1 by omega]
  rw [show 2 * m - (m - 1) + 1 = m + 2 by omega]
  have hz' : ((m * (m + 1) : ℕ) : ℤ) = (((m - 1) * (m + 2) + 2 : ℕ) : ℤ) := by
    have hz1 : ((m - 1 : ℕ) : ℤ) = (m : ℤ) - 1 := by omega
    push_cast
    rw [hz1]
    ring
  exact Nat.cast_injective hz'

/-- The tie gap at index m (value 2): s_{m+1} = s_m + 2. -/
lemma tieV_gap2_upper (m : ℕ) (hm1 : 1 ≤ m) :
    tieVOffset m (m + 1) = tieVOffset m m + 2 := by
  unfold tieVOffset
  rw [ite_eq_left (by omega : m + 1 ≤ 2 * m), ite_eq_left (by omega : m ≤ 2 * m)]
  rw [tieVLeft_of_gt m (m + 1) (by omega), tieVLeft_of_le m m (by omega)]
  rw [show 2 * m - m + 1 = m + 1 by omega]
  have h0 : m + 1 - m - 1 = 0 := by omega
  have h3 : m + 1 - m + 2 = 3 := by omega
  rw [h0, h3]

/-- Gap of the increasing arm at index m+1 (value 4): s_{m+2} = s_{m+1} + 4. -/
lemma tieV_gap4_upper (m : ℕ) (hm2 : 2 ≤ m) :
    tieVOffset m (m + 2) = tieVOffset m (m + 1) + 4 := by
  unfold tieVOffset
  rw [ite_eq_left (by omega : m + 2 ≤ 2 * m), ite_eq_left (by omega : m + 1 ≤ 2 * m)]
  rw [tieVLeft_of_gt m (m + 2) (by omega), tieVLeft_of_gt m (m + 1) (by omega)]
  have h1 : m + 2 - m - 1 = 1 := by omega
  have h4 : m + 2 - m + 2 = 4 := by omega
  have h0 : m + 1 - m - 1 = 0 := by omega
  have h3 : m + 1 - m + 2 = 3 := by omega
  rw [h1, h4, h0, h3]

/-- Cumulative shift from s_{m-2} to s_m: gaps 4 then 2, total 6. -/
lemma tieV_shift_m (m : ℕ) (hm2 : 2 ≤ m) : tieVOffset m m = tieVOffset m (m - 2) + 6 := by
  have h1 := tieV_gap2_lower m hm2
  have h2 := tieV_gap4_lower m hm2
  omega

/-- Cumulative shift from s_{m-2} to s_{m+1}: gaps 4, 2, 2, total 8. -/
lemma tieV_shift_m1 (m : ℕ) (hm2 : 2 ≤ m) : tieVOffset m (m + 1) = tieVOffset m (m - 2) + 8 := by
  have h1 := tieV_gap2_upper m (by omega)
  have h2 := tieV_gap2_lower m hm2
  have h3 := tieV_gap4_lower m hm2
  omega

/-- Cumulative shift from s_{m-2} to s_{m+2}: gaps 4, 2, 2, 4, total 12. -/
lemma tieV_shift_m2 (m : ℕ) (hm2 : 2 ≤ m) : tieVOffset m (m + 2) = tieVOffset m (m - 2) + 12 := by
  have h1 := tieV_gap4_upper m hm2
  have h2 := tieV_gap2_upper m (by omega)
  have h3 := tieV_gap2_lower m hm2
  have h4 := tieV_gap4_lower m hm2
  omega

/-- (B, engine family) the tie-valley V with equal arms u = v = m ≥ 1 is
    universally inadmissible mod 5: its offsets cover Z/5Z for every arm
    length.  For m = 1 the offsets 0, 2, 4, 6, 8 are the five classes; for
    m ≥ 2 the five offsets s_{m-2}, s_{m-1}, s_m, s_{m+1}, s_{m+2} have
    consecutive gaps 4, 2, 2, 4, i.e. classes {c, c+4, c+1, c+3, c+2} — the
    report's QR-translate description: the two arms are translates of
    QR₅ = {1,4} whose centers differ by exactly −1/2 ≡ 2 mod 5, and two
    translates of QR₅ with centers differing by 2 together with the deeper
    classes (c from j = 2 on the decreasing arm, c+2 from t' = 2 on the
    increasing arm) give all of Z/5Z. -/
theorem tieV_cover (m : ℕ) (hm : 1 ≤ m) :
    ∀ r : ZMod 5, ∃ k : ℕ, k < 4 * m + 1 ∧ (tieVOffset m k : ZMod 5) = r := by
  intro r
  by_cases h1 : m = 1
  · subst m
    fin_cases r
    · refine ⟨0, by norm_num, ?_⟩
      norm_num [tieVOffset, tieVLeft]
      reduce_mod_char
      rfl
    · refine ⟨3, by norm_num, ?_⟩
      norm_num [tieVOffset, tieVLeft]
      reduce_mod_char
      rfl
    · refine ⟨1, by norm_num, ?_⟩
      norm_num [tieVOffset, tieVLeft]
      reduce_mod_char
      rfl
    · refine ⟨4, by norm_num, ?_⟩
      norm_num [tieVOffset, tieVLeft]
      reduce_mod_char
      rfl
    · refine ⟨2, by norm_num, ?_⟩
      norm_num [tieVOffset, tieVLeft]
      reduce_mod_char
      rfl
  · have hm2 : 2 ≤ m := by omega
    let c : ZMod 5 := tieVOffset m (m - 2)
    have hc1 : (tieVOffset m (m - 1) : ZMod 5) = c + 4 := by
      rw [tieV_gap4_lower m hm2]
      push_cast
      rfl
    have hc2 : (tieVOffset m m : ZMod 5) = c + 1 := by
      rw [tieV_shift_m m hm2]
      push_cast
      reduce_mod_char
      rfl
    have hc3 : (tieVOffset m (m + 1) : ZMod 5) = c + 3 := by
      rw [tieV_shift_m1 m hm2]
      push_cast
      reduce_mod_char
      rfl
    have hc4 : (tieVOffset m (m + 2) : ZMod 5) = c + 2 := by
      rw [tieV_shift_m2 m hm2]
      push_cast
      reduce_mod_char
      rfl
    rcases fiveShiftCover c r with h | h | h | h | h
    · exact ⟨m - 2, by omega, by simpa [c] using h.symm⟩
    · exact ⟨m - 1, by omega, by simpa [hc1] using h.symm⟩
    · exact ⟨m, by omega, by simpa [hc2] using h.symm⟩
    · exact ⟨m + 1, by omega, by simpa [hc3] using h.symm⟩
    · exact ⟨m + 2, by omega, by simpa [hc4] using h.symm⟩

/-- (B) a template containing the tie-valley V covers Z/5Z. -/
theorem tieV_cover_S (S : ℕ → ℕ) (n m : ℕ) (hm : 1 ≤ m) (hV : HasTieValleyV S n m) :
    CoversMod S n 5 := by
  rcases hV with ⟨hfit, hS⟩
  intro r
  rcases tieV_cover m hm r with ⟨k, hk, hkr⟩
  refine ⟨k, ?_, ?_⟩
  · omega
  · rw [hS k (by omega)]
    exact hkr

/-- (B) a template containing the tie-valley V is not locally admissible
    at q = 5. -/
theorem tieV_notLocallyAdmissible (S : ℕ → ℕ) (n m : ℕ) (hm : 1 ≤ m)
    (hV : HasTieValleyV S n m) : ¬ LocallyAdmissibleAt S n 5 := by
  intro hcov
  exact hcov (tieV_cover_S S n m hm hV)

/-! ## 3. (C) the assembled congruence-death lemma `L2_cong` -/

/-- At most two flat blocks with common gap h (3 | h) in the σ ≡ 2 chain
    structure: the exact finite form of the report's "admissible flat
    templates have ≤ 2 distinct flat runs" (knapsack.py `E_flat_max`;
    REPORT.md §2: "3+ genuine runs die mod 3").  A third block
    (`HasThreeFlatChain`) would cover Z/3Z. -/
def AtMostTwoFlatBlocks (S : ℕ → ℕ) (n : ℕ) : Prop :=
  ∀ h ℓ i : ℕ, 1 ≤ ℓ → 3 ∣ h → ¬ HasThreeFlatChain S n h ℓ i

/-- `L2cong S n` — the congruence-death part of the separator lemma L2,
    packaged HLwall-style (cf. `KnapsackLowerWall.HLwall`): under local
    admissibility at the witness primes q = 3 and q = 5, the template has
    at most two flat blocks with common gap h (3 | h) and no tie-valley V.
    This is the number-theoretic core of REPORT.md §3 (L2); the remaining
    separator input (span ≥ P(2R) − O(Rℓ²), P = primorial, giving
    R ≤ (½+o(1))·log N/loglog N) is documented, not formalized, in
    `LowerWall.lean`'s `HLwall`. -/
def L2cong (S : ℕ → ℕ) (n : ℕ) : Prop :=
  LocallyAdmissibleAt S n 3 → LocallyAdmissibleAt S n 5 →
    AtMostTwoFlatBlocks S n ∧ ¬ ∃ m : ℕ, 1 ≤ m ∧ HasTieValleyV S n m

/-- (C) the L2 congruence-death lemma: under local admissibility at q = 3
    and q = 5, (i) at most two flat blocks with common gap h (3 | h) in
    the chain structure (else the mod-3 cover `flatThree_cover` has no
    free class), and (ii) no tie-valley V (else the mod-5 cover
    `tieV_cover_S` has no free class). -/
theorem L2_cong (S : ℕ → ℕ) (n : ℕ) : L2cong S n := by
  intro h3 h5
  constructor
  · intro hgap ℓ i hℓ hdvd hchain
    exact h3 (flatThree_cover S n hgap ℓ i hℓ hdvd hchain)
  · intro h
    rcases h with ⟨m, hm, hV⟩
    exact h5 (tieV_cover_S S n m hm hV)

/-- (C, flat part under the twin hypothesis) if no two distinct offsets
    are both ≡ 0 mod 3, there are at most two flat blocks with common gap
    h (3 | h): a third block would force such a twin
    (`flatThree_zeroTwin`). -/
theorem L2_cong_noZeroTwin_flat (S : ℕ → ℕ) (n : ℕ) (h3 : NoZeroTwin S n 3) :
    AtMostTwoFlatBlocks S n := by
  intro hgap ℓ i hℓ hdvd hchain
  rcases flatThree_zeroTwin S n hgap ℓ i hℓ hdvd hchain with
    ⟨k₁, k₂, hk₁, hk₂, hne, hz₁, hz₂⟩
  exact hne (h3 k₁ k₂ hk₁ hk₂ hz₁ hz₂)

/-- (C) from the engine's full local admissibility (every prime q ≤ n has
    a free class) the L2 congruence-death closure follows, for n ≥ 5
    (the witness primes 3 and 5 are available). -/
theorem L2_cong_ofLocallyAdmissible (S : ℕ → ℕ) (n : ℕ) (hn : 5 ≤ n)
    (hA : LocallyAdmissible S n) :
    AtMostTwoFlatBlocks S n ∧ ¬ ∃ m : ℕ, 1 ≤ m ∧ HasTieValleyV S n m :=
  L2_cong S n (hA 3 (by norm_num) (by omega)) (hA 5 (by norm_num) hn)

end KnapsackL2Cong
