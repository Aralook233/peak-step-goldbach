import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Nat.GCD.BigOperators
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic

/-!
# hpe-automaton — Lean formalization (altlean)

Formalizes the four "Lean-ready" pieces of `automaton/REPORT.md` §4–§7 for
`L-goldbach-hpe18v-peaks`:

1. **Alternation-return lemma** (§4): for a prime `q` and even gaps `a,b` with
   `q ∤ (a+b)`, the constant-alternation block `(a,b,a,b,…)` of `2q` gaps has every
   residue class mod `q` represented ≥ 2 times.
2. **Karp weight bound** (§2): the integer form `3w ∈ {−2, 1, 4}` of the
   sign-product weight `w = sgn(x)·sgn(y) + 1/3`.
3. **Mean-value identity** (§1): `3Σw = 4n − 6R`, where `R` is the number of
   sign-turns (adjacent sign changes).
4. **CRT obstruction** (§4): cover-fact-admissible constant alternation of length
   `≥ 2q` for every prime `q ≤ Q` forces `(a+b) ≡ 0 (mod primorial(Q))`.

Conventions follow `knapsack/lean7/InR2Common.lean` (ZMod `natCast_eq_zero_iff`,
`natCast_zmod_val`, `decide`-style blockwise reasoning).  No `sorry`/`admit`/`axiom`;
only the standard `propext`/`Classical.choice`/`Quot.sound`.
-/

set_option autoImplicit false
set_option linter.style.haveILetI false

namespace HpeAutomaton

open scoped BigOperators

/-! ## Setup: the alternation offset sequence -/

/-- Offset of the `i`-th chain element of the constant-alternation gap sequence
`(a, b, a, b, …)`: `t_i = ⌊i/2⌋·(a+b) + (i mod 2)·a`. -/
def offset (a b i : ℕ) : ℕ :=
  (i / 2) * (a + b) + (i % 2) * a

@[simp]
lemma offset_even (a b j : ℕ) : offset a b (2 * j) = j * (a + b) := by
  unfold offset
  have hd : (2 * j) / 2 = j := by omega
  have hm : (2 * j) % 2 = 0 := by omega
  rw [hd, hm]
  simp

@[simp]
lemma offset_odd (a b j : ℕ) : offset a b (2 * j + 1) = j * (a + b) + a := by
  unfold offset
  have hd : (2 * j + 1) / 2 = j := by omega
  have hm : (2 * j + 1) % 2 = 1 := by omega
  rw [hd, hm]
  ring

/-! ## Piece (1): alternation-return lemma -/

/-- Right multiplication by a unit of a monoid is a bijection. -/
lemma mul_right_bijective (M : Type*) [Monoid M] (u : Mˣ) :
    Function.Bijective (fun j : M => j * (u : M)) := by
  simpa using (Units.mulRight u).bijective

/-- The residue of the even offset `t_{2·val(j)}` is `j · (a+b)`. -/
lemma even_offset_residue (q a b : ℕ) [NeZero q] (j : ZMod q) :
    (offset a b (2 * j.val) : ZMod q) = j * ((a : ZMod q) + (b : ZMod q)) := by
  rw [offset_even, Nat.cast_mul, Nat.cast_add, ZMod.natCast_zmod_val]

/-- The residue of the odd offset `t_{2·val(j)+1}` is `j · (a+b) + a`. -/
lemma odd_offset_residue (q a b : ℕ) [NeZero q] (j : ZMod q) :
    (offset a b (2 * j.val + 1) : ZMod q) = j * ((a : ZMod q) + (b : ZMod q)) + (a : ZMod q) := by
  rw [offset_odd, Nat.cast_add, Nat.cast_mul, Nat.cast_add, ZMod.natCast_zmod_val]

/-- **Alternation-return lemma.** For a prime `q` and gaps `a,b` with `q ∤ (a+b)`,
the `2q`-gap constant alternation has every residue class mod `q` represented at
least twice.  (Evenness of `a,b` is the gap context; only `q ∤ (a+b)` is used.) -/
theorem alternation_return (q : ℕ) [Fact q.Prime] (a b : ℕ) (hcop : ¬ q ∣ a + b) :
    ∀ r : ZMod q,
      2 ≤ ((Finset.range (2 * q + 1)).filter (fun i => (offset a b i : ZMod q) = r)).card := by
  classical
  haveI : NeZero q := ⟨(Fact.out (p := q.Prime)).ne_zero⟩
  have hu0 : (a + b : ZMod q) ≠ 0 := by
    intro hz
    rw [← Nat.cast_add] at hz
    exact hcop ((ZMod.natCast_eq_zero_iff (a + b) q).mp hz)
  let u : (ZMod q)ˣ := Units.mk0 (a + b : ZMod q) hu0
  have hsurj : Function.Surjective (fun j : ZMod q => j * (u : ZMod q)) :=
    (mul_right_bijective (ZMod q) u).2
  have hsurj_add : Function.Surjective (fun j : ZMod q => j * (u : ZMod q) + (a : ZMod q)) := by
    intro s
    rcases hsurj (s - (a : ZMod q)) with ⟨j, hj⟩
    refine ⟨j, ?_⟩
    change j * (u : ZMod q) + (a : ZMod q) = s
    have hj' : j * (u : ZMod q) = s - (a : ZMod q) := hj
    rw [hj']
    ring
  intro r
  rcases hsurj r with ⟨je, hje⟩
  rcases hsurj_add r with ⟨jo, hjo⟩
  let ie : ℕ := 2 * je.val
  let io : ℕ := 2 * jo.val + 1
  have hie_res : (offset a b ie : ZMod q) = r := by
    dsimp [ie]
    rw [even_offset_residue]
    simpa [u] using hje
  have hio_res : (offset a b io : ZMod q) = r := by
    dsimp [io]
    rw [odd_offset_residue]
    simpa [u] using hjo
  have hie_lt : ie < 2 * q + 1 := by
    dsimp [ie]
    have : je.val < q := ZMod.val_lt je
    omega
  have hio_lt : io < 2 * q + 1 := by
    dsimp [io]
    have : jo.val < q := ZMod.val_lt jo
    omega
  have hne : ie ≠ io := by
    dsimp [ie, io]
    omega
  have hmem_ie : ie ∈ (Finset.range (2 * q + 1)).filter (fun i => (offset a b i : ZMod q) = r) := by
    simp [hie_lt, hie_res]
  have hmem_io : io ∈ (Finset.range (2 * q + 1)).filter (fun i => (offset a b i : ZMod q) = r) := by
    simp [hio_lt, hio_res]
  have hsub : ({ie, io} : Finset ℕ) ⊆
      (Finset.range (2 * q + 1)).filter (fun i => (offset a b i : ZMod q) = r) := by
    intro x hx
    simp at hx
    rcases hx with hx | hx
    · subst hx; exact hmem_ie
    · subst hx; exact hmem_io
  have hcard2 : ({ie, io} : Finset ℕ).card = 2 := Finset.card_pair hne
  exact calc
    2 = ({ie, io} : Finset ℕ).card := hcard2.symm
    _ ≤ ((Finset.range (2 * q + 1)).filter (fun i => (offset a b i : ZMod q) = r)).card :=
        Finset.card_le_card hsub

/-! ## Piece (2): Karp weight bound (integer form `3w ∈ {−2, 1, 4}`) -/

/-- Sign of an integer: `-1`, `0`, or `1`. -/
def sgn (z : ℤ) : ℤ := if 0 < z then 1 else if z < 0 then -1 else 0

@[simp]
lemma sgn_trichotomy (z : ℤ) : sgn z = -1 ∨ sgn z = 0 ∨ sgn z = 1 := by
  unfold sgn
  by_cases h1 : 0 < z
  · simp [h1]
  · by_cases h2 : z < 0
    · simp [h1, h2]
    · have hz : z = 0 := by omega
      simp [hz]

/-- Integer form `3w` of the Karp weight `w = sgn(x)·sgn(y) + 1/3`. -/
def weight3 (x y : ℤ) : ℤ := 3 * sgn x * sgn y + 1

/-- **Karp weight bound.** The integer form `3w` of the sign-product weight lies in
`{−2, 1, 4}` (equivalently `w ∈ {−2/3, 1/3, 4/3}`). -/
theorem weight3_mem (x y : ℤ) : weight3 x y ∈ ({-2, 1, 4} : Finset ℤ) := by
  rcases sgn_trichotomy x with hx | hx | hx <;> rcases sgn_trichotomy y with hy | hy | hy
  all_goals rw [weight3, hx, hy]; norm_num

/-! ## Piece (3): mean-value identity `3Σw = 4n − 6R` -/

/-- Sum of a `{−1, 1}`-valued sequence equals `n − 2·(# of −1 entries)`. -/
theorem sum_signs (n : ℕ) (c : Fin n → ℤ) (hc : ∀ i, c i = 1 ∨ c i = -1) :
    (Finset.univ : Finset (Fin n)).sum c =
      (n : ℤ) - 2 * ((Finset.univ : Finset (Fin n)).filter (fun i => c i = -1)).card := by
  classical
  let P : Finset (Fin n) := (Finset.univ : Finset (Fin n)).filter (fun i => c i = 1)
  let M : Finset (Fin n) := (Finset.univ : Finset (Fin n)).filter (fun i => c i = -1)
  have hP_mem : ∀ i ∈ P, c i = 1 := by intro i hi; exact (Finset.mem_filter.mp hi).2
  have hM_mem : ∀ i ∈ M, c i = -1 := by intro i hi; exact (Finset.mem_filter.mp hi).2
  have hcover : ∀ i : Fin n, i ∈ P ∨ i ∈ M := by
    intro i
    rcases hc i with h1 | hneg
    · left; exact Finset.mem_filter.mpr ⟨Finset.mem_univ i, h1⟩
    · right; exact Finset.mem_filter.mpr ⟨Finset.mem_univ i, hneg⟩
  have hdisj : Disjoint P M := by
    rw [Finset.disjoint_left]
    intro i hiP hiM
    have h1 : c i = 1 := (Finset.mem_filter.mp hiP).2
    have hneg : c i = -1 := (Finset.mem_filter.mp hiM).2
    omega
  have hU : P ∪ M = (Finset.univ : Finset (Fin n)) := by
    ext i
    constructor
    · intro _; exact Finset.mem_univ i
    · intro _; exact Finset.mem_union.mpr (hcover i)
  have hsum_split : (Finset.univ : Finset (Fin n)).sum c = P.sum c + M.sum c := by
    rw [← hU, Finset.sum_union hdisj]
  have hPsum : P.sum c = (P.card : ℤ) := by
    calc
      P.sum c = P.sum (fun _ => (1 : ℤ)) := by
        apply Finset.sum_congr rfl; intro i hi; exact hP_mem i hi
      _ = (P.card : ℤ) := by simp
  have hMsum : M.sum c = - (M.card : ℤ) := by
    calc
      M.sum c = M.sum (fun _ => (-1 : ℤ)) := by
        apply Finset.sum_congr rfl; intro i hi; exact hM_mem i hi
      _ = - (M.card : ℤ) := by simp
  have hcard : P.card + M.card = n := by
    rw [← Finset.card_union_of_disjoint hdisj, hU]
    simp
  rw [hsum_split, hPsum, hMsum]
  have hMcard_eq : ((Finset.univ : Finset (Fin n)).filter (fun i => c i = -1)).card = M.card := rfl
  rw [hMcard_eq]
  have hcardZ : (P.card : ℤ) + (M.card : ℤ) = (n : ℤ) := by
    exact_mod_cast hcard
  omega

/-- For `x, y ∈ {−1, 1}`, the product is `−1` iff `x ≠ y`. -/
lemma prod_sign_eq_neg_one_iff {x y : ℤ} (hx : x = 1 ∨ x = -1) (hy : y = 1 ∨ y = -1) :
    x * y = -1 ↔ x ≠ y := by
  rcases hx with hx | hx <;> rcases hy with hy | hy <;> subst hx <;> subst hy <;> norm_num

/-- **Sign-run identity.** For a `{−1, 1}`-valued sequence of length `n+1`, the sum of
adjacent products equals `n − 2R`, where `R` is the number of sign-turns. -/
theorem sum_adjacent_signs (n : ℕ) (a : Fin (n + 1) → ℤ) (ha : ∀ i, a i = 1 ∨ a i = -1) :
    (Finset.univ : Finset (Fin n)).sum (fun i => a i.castSucc * a i.succ) =
      (n : ℤ) - 2 * ((Finset.univ : Finset (Fin n)).filter (fun i => a i.castSucc ≠ a i.succ)).card := by
  classical
  let c : Fin n → ℤ := fun i => a i.castSucc * a i.succ
  have hc : ∀ i, c i = 1 ∨ c i = -1 := by
    intro i
    rcases ha i.castSucc with h1 | h1 <;> rcases ha i.succ with h2 | h2 <;> simp [c, h1, h2]
  have hmain := sum_signs n c hc
  have hfilter : (Finset.univ : Finset (Fin n)).filter (fun i => c i = -1) =
      (Finset.univ : Finset (Fin n)).filter (fun i => a i.castSucc ≠ a i.succ) := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, c]
    exact prod_sign_eq_neg_one_iff (ha i.castSucc) (ha i.succ)
  rw [hfilter] at hmain
  simpa [c] using hmain

/-- **Mean-value identity (integer form).** `3Σw = 4n − 6R`, where `w_i = A_i·A_{i+1} + 1/3`
and `R` is the number of sign-turns.  This is the exact form of `mean(w) = 4/3 − 2R/n`. -/
theorem mean_value_identity (n : ℕ) (a : Fin (n + 1) → ℤ) (ha : ∀ i, a i = 1 ∨ a i = -1) :
    (Finset.univ : Finset (Fin n)).sum (fun i => 3 * (a i.castSucc * a i.succ) + 1) =
      4 * (n : ℤ) - 6 * ((Finset.univ : Finset (Fin n)).filter (fun i => a i.castSucc ≠ a i.succ)).card := by
  classical
  let R : ℕ := ((Finset.univ : Finset (Fin n)).filter (fun i => a i.castSucc ≠ a i.succ)).card
  have hsum := sum_adjacent_signs n a ha
  change (Finset.univ : Finset (Fin n)).sum (fun i => 3 * (a i.castSucc * a i.succ) + 1) =
    4 * (n : ℤ) - 6 * (R : ℤ)
  rw [Finset.sum_add_distrib]
  have hmul : (Finset.univ : Finset (Fin n)).sum (fun i => 3 * (a i.castSucc * a i.succ)) =
      3 * (Finset.univ : Finset (Fin n)).sum (fun i => a i.castSucc * a i.succ) := by
    rw [Finset.mul_sum]
  rw [hmul]
  have hone : (Finset.univ : Finset (Fin n)).sum (fun _ => (1 : ℤ)) = (n : ℤ) := by
    simp
  rw [hone]
  dsimp [R] at hsum
  rw [hsum]
  ring

/-! ## Piece (4): CRT obstruction -/

/-- Cover-fact admissibility of the `2q`-gap alternation block modulo `q`:
at most one chain element is `≡ 0 (mod q)`. -/
def coverAdmissible (q a b : ℕ) : Prop :=
  ((Finset.range (2 * q + 1)).filter (fun i => (offset a b i : ZMod q) = 0)).card ≤ 1

/-- A cover-fact-admissible alternation block forces `q ∣ (a+b)`. -/
theorem crt_step (q : ℕ) (hq : q.Prime) (a b : ℕ) :
    coverAdmissible q a b → q ∣ (a + b) := by
  intro hcov
  by_contra hnd
  letI : Fact q.Prime := ⟨hq⟩
  have htwo :
      2 ≤ ((Finset.range (2 * q + 1)).filter (fun i => (offset a b i : ZMod q) = (0 : ZMod q))).card :=
    alternation_return q a b hnd (0 : ZMod q)
  have hle :
      ((Finset.range (2 * q + 1)).filter (fun i => (offset a b i : ZMod q) = (0 : ZMod q))).card ≤ 1 :=
    hcov
  omega

/-- Primorial `Q♯ = ∏_{q ≤ Q, q prime} q`. -/
def primorial (Q : ℕ) : ℕ :=
  ((Finset.range (Q + 1)).filter Nat.Prime).prod id

/-- Product of a pairwise-coprime set of naturals, each dividing `x`, divides `x`. -/
lemma prod_dvd_of_pairwise_coprime (S : Finset ℕ) (x : ℕ)
    (hpair : (S : Set ℕ).Pairwise Nat.Coprime) (hdvd : ∀ q ∈ S, q ∣ x) :
    S.prod id ∣ x := by
  classical
  revert hpair hdvd
  induction S using Finset.induction_on with
  | empty =>
      intro _ _
      simp
  | insert p S' hpnotin ih =>
      intro hpair hdvd
      rw [Finset.prod_insert hpnotin]
      have hp_dvd : p ∣ x := hdvd p (Finset.mem_insert_self p S')
      have hS'_dvd : S'.prod id ∣ x := by
        apply ih
        · intro a ha b hb hab
          exact hpair (Finset.mem_insert_of_mem ha) (Finset.mem_insert_of_mem hb) hab
        · intro q hq
          exact hdvd q (Finset.mem_insert_of_mem hq)
      have hcop : Nat.Coprime p (S'.prod id) := by
        apply Nat.Coprime.prod_right
        intro q hq
        exact hpair (Finset.mem_insert_self p S') (Finset.mem_insert_of_mem hq)
          (fun heq => hpnotin (heq ▸ hq))
      exact Nat.Coprime.mul_dvd_of_dvd_of_dvd hcop hp_dvd hS'_dvd

/-- Each prime `q ≤ Q` dividing `x` forces `primorial Q ∣ x`. -/
lemma primorial_dvd_of_all (Q x : ℕ) (h : ∀ q, q.Prime → q ≤ Q → q ∣ x) :
    ((Finset.range (Q + 1)).filter Nat.Prime).prod id ∣ x := by
  classical
  have hpair : (((Finset.range (Q + 1)).filter Nat.Prime : Finset ℕ) : Set ℕ).Pairwise Nat.Coprime := by
    intro p hp q hq hpq
    have hpp : p.Prime := (Finset.mem_filter.mp hp).2
    have hqp : q.Prime := (Finset.mem_filter.mp hq).2
    exact (Nat.coprime_primes hpp hqp).mpr hpq
  have hdvd : ∀ q ∈ (Finset.range (Q + 1)).filter Nat.Prime, q ∣ x := by
    intro q hq
    exact h q ((Finset.mem_filter.mp hq).2)
      (Nat.lt_succ_iff.mp (Finset.mem_range.mp (Finset.mem_filter.mp hq).1))
  exact prod_dvd_of_pairwise_coprime ((Finset.range (Q + 1)).filter Nat.Prime) x hpair hdvd

/-- **CRT obstruction.** Cover-fact-admissible constant alternation of length `≥ 2q` for
every prime `q ≤ Q` forces `(a+b) ≡ 0 (mod primorial(Q))`. -/
theorem crt_obstruction (Q : ℕ) (a b : ℕ)
    (hadm : ∀ q : ℕ, q.Prime → q ≤ Q → coverAdmissible q a b) :
    primorial Q ∣ (a + b) := by
  classical
  unfold primorial
  have hdvd : ∀ q, q.Prime → q ≤ Q → q ∣ (a + b) := by
    intro q hq hle
    exact crt_step q hq a b (hadm q hq hle)
  exact primorial_dvd_of_all Q (a + b) hdvd

end HpeAutomaton
