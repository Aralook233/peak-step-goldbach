import Mathlib
import PeakReductions

/-!
# HpeGlue: conditional reduction `HpeInput → L-goldbach-hpe18v-peaks`

Work dir: `F:\GoldBach\hpe_work\glue`. Kernel-checked imports: `PeakReductions`
(prove_c, rc=0; a byte-identical copy sits next to this file for the module
build). `PeakReduce` (prove_a) is not imported: it and `PeakReductions` both
declare `PeakReduce.corU`, so Lean refuses to load both in one environment,
and this reduction only needs the U/L sufficiency theorems
`PeakReduce.upper_sufficient` / `PeakReduce.lower_sufficient`, which live in
`PeakReductions`.

## What is proved

`HpeInput → hpeStatement`, where `hpeStatement` is the frozen statement of
L-goldbach-hpe18v-peaks (prepare_hpe.json, copied verbatim):

  ∃ N₀ ≥ 32, for every even N ≥ N₀, for every t < (1 + log₂N)/5, the iterate
  S_t = step^[t] G(N) satisfies  0 < |S_t|, |S_t| ≤ 5|S_{t+1}|, 5|S_{t+1}| ≤ 2|S_t|,
  where step keeps the left endpoint of every interior gap that strictly
  exceeds its two neighbours (consecutive quadruples, one-shot per round).

`HpeInput` makes the number-theoretic content of the conjecture explicit:
for every even N ≥ N₀ and every t < (1 + log₂N)/5, at the iterate
S_t = step^[t] G(N):

  (i)  0 < |S_t|                                   (Goldbach survives coarsening),
  (ii) 15 · b(S_t) ≤ |S_t|       i.e.  b ≤ n/15    (U-condition, exact ℕ form),
  (iii) 5 · E(S_t) + 30 ≤ |S_t|  i.e.  E ≤ n/5 − 6  (L-condition, exact ℕ form),

where b, E are the PeakReductions invariants of the gap list of S_t
(`gapListOf S_t = PeakReduce.gapList (sortedSeq S_t) |S_t|`):
b = # pairs of strict peaks at distance 2 (alternating 5-gap windows),
E = Σ(ℓ−3)₊ over maximal runs of consecutive non-peak interior gaps.

The proof is then one line of arithmetic per round:
`upper_sufficient : 15b ≤ n → 5m ≤ 2n` and `lower_sufficient : 5E+30 ≤ n → n ≤ 5m`
give 5|S_{t+1}| ≤ 2|S_t| and |S_t| ≤ 5|S_{t+1}| because |S_{t+1}| = m(S_t)
(glue lemma `step_card_eq`).

## Why the per-iterate form (a propagation counterexample)

One might hope that (ii),(iii) at G(N) alone force the whole t-range. They do
not: the even gap list

  [2,4,2, 2,12,2, 2,4,2, 2,12,2, 2,4,2, 2,12,2, 2,4,2, 2,4,2, 2,4,2, 2,4,2]

(n = 31) has m = 10, b = 0, E = 0, so 15b = 0 ≤ 31, 5E+30 = 30 ≤ 31 and
31 ≤ 5·10 ≤ 62: every round-0 condition holds. Its step gaps are
[8,16,8,16,8,16,8,8,8] (n' = 10, m' = 3, b' = 2, E' = 0), and
15·b' = 30 ≰ 10: the U-condition fails at round 1. A randomized scan
(200 000 even gap lists, alphabet {2,4,6,8,10}) found 603 round-0-valid
lists whose round-1 conditions fail. So per-iterate hypotheses are required
for a sound reduction unless someone proves a genuine propagation theorem
(that is future research, not glue).

The optional D(N) ≤ C·(log N)² input mentioned in the mission is NOT needed
for this conditional proof; it belongs to the future discharge of HpeInput
(it controls |G(N)| ≥ N/D(N), hence how long iterates stay large).
-/

set_option autoImplicit false

open scoped Classical

noncomputable section

namespace HpeGlue

/-- The strict-local-peak coarsening step of the hpe18v-peaks statement,
copied verbatim from the frozen statement (prepare_hpe.json). -/
def step (S : Finset ℕ) : Finset ℕ :=
  let adj := fun a b : ℕ => a < b ∧ ∀ x ∈ S, a < x → b ≤ x
  S.filter (fun b => ∃ a ∈ S, ∃ c ∈ S, ∃ d ∈ S,
    adj a b ∧ adj b c ∧ adj c d ∧ b - a < c - b ∧ d - c < c - b)

/-- The Goldbach pair set of `N`, copied verbatim from the frozen statement. -/
def goldbachSet (N : ℕ) : Finset ℕ :=
  (Finset.Icc 3 (N - 3)).filter (fun p => Nat.Prime p ∧ Nat.Prime (N - p))

/-- `sortedSeq S i` is the `i`-th smallest element of `S` (0 out of range),
realized by the canonical order embedding `Fin S.card ↪o ℕ`. -/
def sortedSeq (S : Finset ℕ) : ℕ → ℕ :=
  fun i => if h : i < S.card then S.orderEmbOfFin (rfl : S.card = S.card) ⟨i, h⟩ else 0

/-- The gap list of `S`: `sortedSeq S (i+1) - sortedSeq S i`, length `S.card - 1`. -/
def gapListOf (S : Finset ℕ) : List ℕ :=
  PeakReduce.gapList (sortedSeq S) S.card

/-- Strict interior peak of a gap list at 0-based gap index `j`:
`g(j-1) < g j` and `g(j+1) < g j`. -/
def gapPeakIdx (g : List ℕ) (j : ℕ) : Prop :=
  0 < j ∧ j + 1 < g.length ∧
    g.getD (j - 1) 0 < g.getD j 0 ∧ g.getD (j + 1) 0 < g.getD j 0

/-- The conditional input hypothesis for the hpe18v-peaks statement:
per-iterate survival and U/L conditions, see the module doc. -/
def HpeInput : Prop :=
  ∃ N₀ : ℕ, 32 ≤ N₀ ∧
    ∀ N : ℕ, N₀ ≤ N → Even N →
      ∀ t : ℕ, t < (1 + Nat.log 2 N) / 5 →
        let S := (step^[t]) (goldbachSet N)
        0 < S.card ∧
          15 * PeakReduce.bOfGaps (gapListOf S) ≤ S.card ∧
          5 * PeakReduce.EOfGaps (gapListOf S) + 30 ≤ S.card

/-- The frozen statement of L-goldbach-hpe18v-peaks, copied verbatim. -/
def hpeStatement : Prop :=
  ∃ N₀ : ℕ, 32 ≤ N₀ ∧ ∀ N : ℕ, N₀ ≤ N → Even N →
  let k := 1 + Nat.log 2 N
  let G := (Finset.Icc 3 (N - 3)).filter (fun p => Nat.Prime p ∧ Nat.Prime (N - p))
  let step := fun S : Finset ℕ =>
    let adj := fun a b : ℕ => a < b ∧ ∀ x ∈ S, a < x → b ≤ x
    S.filter (fun b => ∃ a ∈ S, ∃ c ∈ S, ∃ d ∈ S,
      adj a b ∧ adj b c ∧ adj c d ∧ b - a < c - b ∧ d - c < c - b)
  ∀ t : ℕ, t < k / 5 →
  let S := (step^[t]) G
  0 < S.card ∧ S.card ≤ 5 * (step S).card ∧ 5 * (step S).card ≤ 2 * S.card

/-! ## The sorted sequence of a finset -/

lemma sortedSeq_mem {S : Finset ℕ} {i : ℕ} (hi : i < S.card) :
    sortedSeq S i ∈ S := by
  unfold sortedSeq
  simp only [dite_eq_left hi]
  exact Finset.orderEmbOfFin_mem S (rfl : S.card = S.card) ⟨i, hi⟩

lemma sortedSeq_of_mem {S : Finset ℕ} {b : ℕ} (hb : b ∈ S) :
    ∃ j : ℕ, j < S.card ∧ sortedSeq S j = b := by
  let f : Fin S.card ↪o ℕ := S.orderEmbOfFin (rfl : S.card = S.card)
  have hinj : Function.Injective f := by
    intro a b' h
    apply le_antisymm
    · exact (f.le_iff_le).1 (le_of_eq h)
    · exact (f.le_iff_le).1 (le_of_eq h.symm)
  have himg : Finset.image f Finset.univ = S := by
    refine Finset.eq_of_subset_of_card_le ?hsub ?hcard
    · intro x hx
      rcases (Finset.mem_image.mp hx) with ⟨i, _hi, rfl⟩
      exact Finset.orderEmbOfFin_mem S (rfl : S.card = S.card) i
    · rw [Finset.card_image_of_injective (s := Finset.univ) (f := f) hinj,
        Finset.card_univ, Fintype.card_fin]
  have hb' : b ∈ Finset.image f Finset.univ := by
    rw [himg]
    exact hb
  rcases (Finset.mem_image.mp hb') with ⟨i, _hi, hf⟩
  refine ⟨i.1, i.2, ?_⟩
  change (if h : i.1 < S.card then
    (S.orderEmbOfFin (rfl : S.card = S.card)) ⟨i.1, h⟩ else 0) = b
  rw [dite_eq_left i.2]
  simpa [f] using hf

lemma sortedSeq_lt_iff_lt {S : Finset ℕ} {i j : ℕ} (hi : i < S.card) (hj : j < S.card) :
    sortedSeq S i < sortedSeq S j ↔ i < j := by
  unfold sortedSeq
  simp only [dite_eq_left hi, dite_eq_left hj]
  rw [(S.orderEmbOfFin (rfl : S.card = S.card)).lt_iff_lt]
  exact Fin.mk_lt_mk

lemma sortedSeq_le_iff_le {S : Finset ℕ} {i j : ℕ} (hi : i < S.card) (hj : j < S.card) :
    sortedSeq S i ≤ sortedSeq S j ↔ i ≤ j := by
  unfold sortedSeq
  simp only [dite_eq_left hi, dite_eq_left hj]
  rw [(S.orderEmbOfFin (rfl : S.card = S.card)).le_iff_le]
  exact Fin.mk_le_mk

/-! ## Access to the gap list -/

lemma getD_gapListAux {S : ℕ → ℕ} {i k t : ℕ} (ht : t + 1 < k) :
    (PeakReduce.gapListAux S i k).getD t 0 = S (i + t + 1) - S (i + t) := by
  induction k generalizing i t with
  | zero =>
      omega
  | succ k ih =>
      cases k with
      | zero =>
          omega
      | succ k' =>
          cases t with
          | zero =>
              simp [PeakReduce.gapListAux]
          | succ t =>
              simp [PeakReduce.gapListAux]
              have h := ih (i := i + 1) (t := t) (by omega)
              simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using h

lemma getD_gapList {S : ℕ → ℕ} {n t : ℕ} (ht : t + 1 < n) :
    (PeakReduce.gapList S n).getD t 0 = S (t + 1) - S t := by
  unfold PeakReduce.gapList
  have h := getD_gapListAux (S := S) (i := 0) (k := n) (t := t) (by simpa using ht)
  simpa using h

lemma gapListOf_getD {S : Finset ℕ} {j : ℕ} (hj : j + 1 < S.card) :
    (gapListOf S).getD j 0 = sortedSeq S (j + 1) - sortedSeq S j := by
  unfold gapListOf
  simpa using getD_gapList (S := sortedSeq S) (n := S.card) (t := j) hj

lemma gapListOf_length {S : Finset ℕ} :
    (gapListOf S).length = S.card - 1 := by
  unfold gapListOf
  exact PeakReduce.gapList_length (sortedSeq S) S.card

lemma gapListOf_nOf {S : Finset ℕ} (h : 0 < S.card) :
    PeakReduce.nOf (gapListOf S) = S.card := by
  unfold PeakReduce.nOf
  rw [gapListOf_length]
  omega

/-! ## `mOfGaps` as the cardinality of a peak-index finset -/

lemma peakPositionsAux_succ (pos : ℕ) (l : List Bool) :
    PeakReduce.peakPositionsAux (pos + 1) l = (PeakReduce.peakPositionsAux pos l).map (· + 1) := by
  induction l generalizing pos with
  | nil => rfl
  | cons b bs ih =>
      by_cases hb : b = true
      · simp [PeakReduce.peakPositionsAux, hb]
        exact ih (pos + 1)
      · simp [PeakReduce.peakPositionsAux, hb]
        exact ih (pos + 1)

lemma gapPeakIdx_cons_head (a b c : ℕ) (rest : List ℕ) :
    gapPeakIdx (a :: b :: c :: rest) 1 ↔ a < b ∧ c < b := by
  unfold gapPeakIdx
  constructor
  · intro h
    rcases h with ⟨_h0, _h1, h2, h3⟩
    exact ⟨by simpa using h2, by simpa using h3⟩
  · intro h
    rcases h with ⟨hl, hr⟩
    refine ⟨by omega, by simp only [List.length_cons]; omega, ?_, ?_⟩
    · simpa using hl
    · simpa using hr

lemma gapPeakIdx_cons_shift (a b c : ℕ) (rest : List ℕ) (k : ℕ) :
    gapPeakIdx (a :: b :: c :: rest) (k + 2) ↔ gapPeakIdx (b :: c :: rest) (k + 1) := by
  unfold gapPeakIdx
  constructor
  · intro h
    rcases h with ⟨_h0, h1, h2, h3⟩
    refine ⟨by omega, by simp only [List.length_cons] at h1 ⊢; omega, ?_, ?_⟩
    · simpa using h2
    · simpa using h3
  · intro h
    rcases h with ⟨_h0, h1, h2, h3⟩
    refine ⟨by omega, by simp only [List.length_cons] at h1 ⊢; omega, ?_, ?_⟩
    · simpa using h2
    · simpa using h3

lemma filter_gapPeakIdx_eq_empty {g : List ℕ} (h : g.length ≤ 2) :
    ((Finset.range (g.length + 1)).filter (fun j => gapPeakIdx g j)) = ∅ := by
  ext j
  constructor
  · intro hj
    rcases (Finset.mem_filter.mp hj) with ⟨hmem, hpk⟩
    rcases hpk with ⟨h0, h1, _h2, _h3⟩
    have hjlt : j < g.length + 1 := Finset.mem_range.mp hmem
    omega
  · intro hj
    simp at hj

lemma mOfGaps_eq_card_filter (g : List ℕ) :
    PeakReduce.mOfGaps g =
      ((Finset.range (g.length + 1)).filter (fun j => gapPeakIdx g j)).card := by
  induction g with
  | nil =>
      have hF : ((Finset.range (([].length) + 1)).filter (fun j => gapPeakIdx [] j)) = ∅ :=
        filter_gapPeakIdx_eq_empty (by decide)
      rw [hF]
      simp [PeakReduce.mOfGaps, PeakReduce.peakPositionsOf, PeakReduce.peakPositions,
        PeakReduce.peaksBool, PeakReduce.peakPositionsAux]
  | cons a gs ih =>
      cases gs with
      | nil =>
          have hF : ((Finset.range (([a].length) + 1)).filter (fun j => gapPeakIdx [a] j)) = ∅ :=
            filter_gapPeakIdx_eq_empty (by simp)
          rw [hF]
          simp [PeakReduce.mOfGaps, PeakReduce.peakPositionsOf, PeakReduce.peakPositions,
            PeakReduce.peaksBool, PeakReduce.peakPositionsAux]
      | cons b gs2 =>
          cases gs2 with
          | nil =>
              have hF : ((Finset.range (([a, b].length) + 1)).filter (fun j => gapPeakIdx [a, b] j)) = ∅ :=
                filter_gapPeakIdx_eq_empty (by simp)
              rw [hF]
              simp [PeakReduce.mOfGaps, PeakReduce.peakPositionsOf, PeakReduce.peakPositions,
                PeakReduce.peaksBool, PeakReduce.peakPositionsAux]
          | cons c rest =>
              have hpp : PeakReduce.peakPositions (PeakReduce.peaksBool (a :: b :: c :: rest)) =
                  (if a < b ∧ c < b then [0] else []) ++
                    ((PeakReduce.peakPositions (PeakReduce.peaksBool (b :: c :: rest))).map (· + 1)) := by
                by_cases hc : a < b ∧ c < b
                · simp [PeakReduce.peaksBool, PeakReduce.peakPositions, PeakReduce.peakPositionsAux,
                    peakPositionsAux_succ, hc]
                · simp [PeakReduce.peaksBool, PeakReduce.peakPositions, PeakReduce.peakPositionsAux,
                    peakPositionsAux_succ, hc]
              have hlen : (PeakReduce.peakPositionsOf (a :: b :: c :: rest)).length =
                  (if a < b ∧ c < b then 1 else 0) +
                    (PeakReduce.peakPositionsOf (b :: c :: rest)).length := by
                unfold PeakReduce.peakPositionsOf
                rw [hpp]
                rw [List.length_append, List.length_map]
                by_cases hc : a < b ∧ c < b <;> simp [hc]
              have hF : ((Finset.range ((a :: b :: c :: rest).length + 1)).filter
                  (fun j => gapPeakIdx (a :: b :: c :: rest) j)) =
                  (if a < b ∧ c < b then ({1} : Finset ℕ) else ∅) ∪
                    (((Finset.range ((b :: c :: rest).length + 1)).filter
                      (fun j => gapPeakIdx (b :: c :: rest) j)).image (· + 1)) := by
                ext j
                by_cases hc : a < b ∧ c < b
                · rw [ite_eq_left hc]
                  by_cases hj0 : j = 0
                  · subst j
                    constructor
                    · intro h
                      rcases (Finset.mem_filter.mp h) with ⟨_hmem, hpk⟩
                      rcases hpk with ⟨h0, _h1, _h2, _h3⟩
                      omega
                    · intro h
                      rcases (Finset.mem_union.mp h) with h1 | h2
                      · have : (0 : ℕ) = 1 := Finset.mem_singleton.mp h1
                        omega
                      · rcases (Finset.mem_image.mp h2) with ⟨q, _hq, hq1⟩
                        omega
                  · by_cases hj1 : j = 1
                    · subst j
                      constructor
                      · intro h
                        exact Finset.mem_union.mpr (Or.inl (by simp))
                      · intro h
                        refine Finset.mem_filter.mpr ⟨?_, ?_⟩
                        · exact by
                            rw [Finset.mem_range]
                            simp only [List.length_cons]
                            omega
                        · exact (gapPeakIdx_cons_head a b c rest).2 hc
                    · rcases Nat.exists_eq_succ_of_ne_zero (show j ≠ 0 by omega) with ⟨k, rfl⟩
                      cases k with
                      | zero => omega
                      | succ k =>
                          constructor
                          · intro h
                            rcases (Finset.mem_filter.mp h) with ⟨hmem, hpk⟩
                            apply Finset.mem_union.mpr
                            right
                            rw [Finset.mem_image]
                            refine ⟨k + 1, ?_, by omega⟩
                            refine Finset.mem_filter.mpr ⟨?_, ?_⟩
                            · rw [Finset.mem_range]
                              have hk' : k + 2 < (a :: b :: c :: rest).length + 1 := Finset.mem_range.mp hmem
                              simp only [List.length_cons] at hk' ⊢
                              omega
                            · exact (gapPeakIdx_cons_shift a b c rest k).1 hpk
                          · intro h
                            rcases (Finset.mem_union.mp h) with h1 | h2
                            · have : k + 2 = 1 := Finset.mem_singleton.mp h1
                              omega
                            · rcases (Finset.mem_image.mp h2) with ⟨q, hq, hq1⟩
                              have hqq : q = k + 1 := by omega
                              subst hqq
                              rcases (Finset.mem_filter.mp hq) with ⟨hmem, hpk⟩
                              refine Finset.mem_filter.mpr ⟨?_, ?_⟩
                              · rw [Finset.mem_range]
                                have hq' : k + 1 < (b :: c :: rest).length + 1 := Finset.mem_range.mp hmem
                                simp only [List.length_cons] at hq' ⊢
                                omega
                              · exact (gapPeakIdx_cons_shift a b c rest k).2 hpk
                · rw [ite_eq_right hc]
                  by_cases hj0 : j = 0
                  · subst j
                    constructor
                    · intro h
                      rcases (Finset.mem_filter.mp h) with ⟨_hmem, hpk⟩
                      rcases hpk with ⟨h0, _h1, _h2, _h3⟩
                      omega
                    · intro h
                      rcases (Finset.mem_union.mp h) with h1 | h2
                      · simp at h1
                      · rcases (Finset.mem_image.mp h2) with ⟨q, _hq, hq1⟩
                        omega
                  · by_cases hj1 : j = 1
                    · subst j
                      constructor
                      · intro h
                        rcases (Finset.mem_filter.mp h) with ⟨_hmem, hpk⟩
                        have hcond : a < b ∧ c < b := (gapPeakIdx_cons_head a b c rest).1 hpk
                        exact False.elim (hc hcond)
                      · intro h
                        rcases (Finset.mem_union.mp h) with h1 | h2
                        · simp at h1
                        · rcases (Finset.mem_image.mp h2) with ⟨q, hq, hq1⟩
                          have hq0 : q = 0 := by omega
                          subst hq0
                          have hpk : gapPeakIdx (b :: c :: rest) 0 := (Finset.mem_filter.mp hq).2
                          rcases hpk with ⟨h0, _h1, _h2, _h3⟩
                          omega
                    · rcases Nat.exists_eq_succ_of_ne_zero (show j ≠ 0 by omega) with ⟨k, rfl⟩
                      cases k with
                      | zero => omega
                      | succ k =>
                          constructor
                          · intro h
                            rcases (Finset.mem_filter.mp h) with ⟨hmem, hpk⟩
                            apply Finset.mem_union.mpr
                            right
                            rw [Finset.mem_image]
                            refine ⟨k + 1, ?_, by omega⟩
                            refine Finset.mem_filter.mpr ⟨?_, ?_⟩
                            · rw [Finset.mem_range]
                              have hk' : k + 2 < (a :: b :: c :: rest).length + 1 := Finset.mem_range.mp hmem
                              simp only [List.length_cons] at hk' ⊢
                              omega
                            · exact (gapPeakIdx_cons_shift a b c rest k).1 hpk
                          · intro h
                            rcases (Finset.mem_union.mp h) with h1 | h2
                            · simp at h1
                            · rcases (Finset.mem_image.mp h2) with ⟨q, hq, hq1⟩
                              have hqq : q = k + 1 := by omega
                              subst hqq
                              rcases (Finset.mem_filter.mp hq) with ⟨hmem, hpk⟩
                              refine Finset.mem_filter.mpr ⟨?_, ?_⟩
                              · rw [Finset.mem_range]
                                have hq' : k + 1 < (b :: c :: rest).length + 1 := Finset.mem_range.mp hmem
                                simp only [List.length_cons] at hq' ⊢
                                omega
                              · exact (gapPeakIdx_cons_shift a b c rest k).2 hpk
              have hdisj : Disjoint
                  (if a < b ∧ c < b then ({1} : Finset ℕ) else ∅)
                  (((Finset.range ((b :: c :: rest).length + 1)).filter
                    (fun j => gapPeakIdx (b :: c :: rest) j)).image (· + 1)) := by
                rw [Finset.disjoint_left]
                intro x hx1 hx2
                by_cases hc : a < b ∧ c < b
                · rw [ite_eq_left hc] at hx1
                  have hx1' : x = 1 := by simpa using hx1
                  rw [Finset.mem_image] at hx2
                  rcases hx2 with ⟨q, hq, hq1⟩
                  have hq0 : q = 0 := by omega
                  subst hq0
                  have hpk : gapPeakIdx (b :: c :: rest) 0 := (Finset.mem_filter.mp hq).2
                  rcases hpk with ⟨h0, _h1, _h2, _h3⟩
                  omega
                · rw [ite_eq_right hc] at hx1
                  simp at hx1
              have hcardF : ((Finset.range ((a :: b :: c :: rest).length + 1)).filter
                  (fun j => gapPeakIdx (a :: b :: c :: rest) j)).card =
                  (if a < b ∧ c < b then 1 else 0) +
                    ((Finset.range ((b :: c :: rest).length + 1)).filter
                      (fun j => gapPeakIdx (b :: c :: rest) j)).card := by
                rw [hF]
                rw [Finset.card_union_of_disjoint hdisj]
                rw [Finset.card_image_of_injective
                  (s := ((Finset.range ((b :: c :: rest).length + 1)).filter
                    (fun j => gapPeakIdx (b :: c :: rest) j))) (f := (· + 1))]
                · by_cases hc : a < b ∧ c < b <;> simp [hc]
                · intro x y hxy
                  have hxy' : x + 1 = y + 1 := hxy
                  omega
              calc
                PeakReduce.mOfGaps (a :: b :: c :: rest)
                    = (if a < b ∧ c < b then 1 else 0) + PeakReduce.mOfGaps (b :: c :: rest) := by
                        simpa [PeakReduce.mOfGaps, PeakReduce.peakPositionsOf] using hlen
                _ = (if a < b ∧ c < b then 1 else 0) +
                    ((Finset.range ((b :: c :: rest).length + 1)).filter
                      (fun j => gapPeakIdx (b :: c :: rest) j)).card := by
                        rw [ih]
                _ = ((Finset.range ((a :: b :: c :: rest).length + 1)).filter
                    (fun j => gapPeakIdx (a :: b :: c :: rest) j)).card := by
                        rw [hcardF]

/-! ## `step S` is the image of the peak indices -/

lemma step_eq_image {S : Finset ℕ} :
    step S = (((Finset.range ((gapListOf S).length + 1)).filter (fun j => gapPeakIdx (gapListOf S) j)).image
      (sortedSeq S)) := by
  classical
  ext b
  constructor
  · intro hb
    have hbS : b ∈ S := (Finset.mem_filter.mp hb).1
    have hbcond := (Finset.mem_filter.mp hb).2
    rcases hbcond with ⟨a, haS, c, hcS, d, hdS, hab, hbc, hcd, hlt1, hlt2⟩
    rcases sortedSeq_of_mem hbS with ⟨j, hj, hjv⟩
    -- locate a: it is exactly the predecessor of b
    rcases sortedSeq_of_mem haS with ⟨ja, hja, hajv⟩
    have hjal : ja < j := by
      have hlt : sortedSeq S ja < sortedSeq S j := by
        rw [hajv, hjv]
        exact hab.1
      exact (sortedSeq_lt_iff_lt hja hj).1 hlt
    have hjpos : 0 < j := by omega
    have hjp : sortedSeq S (j - 1) ∈ S := sortedSeq_mem (by omega : j - 1 < S.card)
    have hja_eq : ja = j - 1 := by
      by_contra hne
      have hjal' : ja < j - 1 := by omega
      have hlt' : sortedSeq S ja < sortedSeq S (j - 1) :=
        (sortedSeq_lt_iff_lt hja (by omega : j - 1 < S.card)).2 hjal'
      have hlt'' : a < sortedSeq S (j - 1) := by
        rw [← hajv]
        exact hlt'
      have hb_le : b ≤ sortedSeq S (j - 1) := hab.2 (sortedSeq S (j - 1)) hjp hlt''
      have hjlt : sortedSeq S (j - 1) < sortedSeq S j :=
        (sortedSeq_lt_iff_lt (by omega : j - 1 < S.card) hj).2 (by omega : j - 1 < j)
      rw [hjv] at hjlt
      omega
    have haEq : a = sortedSeq S (j - 1) := by
      rw [← hajv, hja_eq]
    -- locate c: exactly the successor of b
    rcases sortedSeq_of_mem hcS with ⟨jc, hjc, hcjv⟩
    have hjcl : j < jc := by
      have hlt : sortedSeq S j < sortedSeq S jc := by
        rw [hjv, hcjv]
        exact hbc.1
      exact (sortedSeq_lt_iff_lt hj hjc).1 hlt
    have hjp1 : sortedSeq S (j + 1) ∈ S := sortedSeq_mem (by omega : j + 1 < S.card)
    have hjc_eq : jc = j + 1 := by
      by_contra hne
      have hjcgt : j + 1 < jc := by omega
      have hlt' : sortedSeq S (j + 1) < sortedSeq S jc :=
        (sortedSeq_lt_iff_lt (by omega : j + 1 < S.card) hjc).2 hjcgt
      have hjl : sortedSeq S j < sortedSeq S (j + 1) :=
        (sortedSeq_lt_iff_lt hj (by omega : j + 1 < S.card)).2 (by omega)
      rw [hjv] at hjl
      have hc_le : c ≤ sortedSeq S (j + 1) := hbc.2 (sortedSeq S (j + 1)) hjp1 hjl
      rw [hcjv] at hlt'
      omega
    have hcEq : c = sortedSeq S (j + 1) := by
      rw [← hcjv, hjc_eq]
    -- locate d: exactly the successor of c
    rcases sortedSeq_of_mem hdS with ⟨jd, hjd, hdjv⟩
    have hjdl : j + 1 < jd := by
      have hlt : sortedSeq S (j + 1) < sortedSeq S jd := by
        rw [← hcEq, hdjv]
        exact hcd.1
      exact (sortedSeq_lt_iff_lt (by omega : j + 1 < S.card) hjd).1 hlt
    have hjp2 : sortedSeq S (j + 2) ∈ S := sortedSeq_mem (by omega : j + 2 < S.card)
    have hjd_eq : jd = j + 2 := by
      by_contra hne
      have hjdgt : j + 2 < jd := by omega
      have hlt' : sortedSeq S (j + 2) < sortedSeq S jd :=
        (sortedSeq_lt_iff_lt (by omega : j + 2 < S.card) hjd).2 hjdgt
      have hjl2 : sortedSeq S (j + 1) < sortedSeq S (j + 2) :=
        (sortedSeq_lt_iff_lt (by omega : j + 1 < S.card) (by omega : j + 2 < S.card)).2 (by omega)
      rw [← hcEq] at hjl2
      have hd_le : d ≤ sortedSeq S (j + 2) := hcd.2 (sortedSeq S (j + 2)) hjp2 hjl2
      rw [hdjv] at hlt'
      omega
    have hdEq : d = sortedSeq S (j + 2) := by
      rw [← hdjv, hjd_eq]
    -- the gap values around b
    have hjd2 : j + 2 < S.card := by omega
    have hba : b - a = (gapListOf S).getD (j - 1) 0 := by
      rw [← hjv, haEq]
      rw [gapListOf_getD (S := S) (j := j - 1) (by omega : j - 1 + 1 < S.card)]
      congr 1
      congr 1
      omega
    have hcb : c - b = (gapListOf S).getD j 0 := by
      rw [hcEq, ← hjv]
      rw [gapListOf_getD (S := S) (j := j) (by omega : j + 1 < S.card)]
    have hdc : d - c = (gapListOf S).getD (j + 1) 0 := by
      rw [hdEq, hcEq]
      rw [gapListOf_getD (S := S) (j := j + 1) (by omega : j + 1 + 1 < S.card)]
    have hpk : gapPeakIdx (gapListOf S) j := by
      refine ⟨hjpos, ?_, ?_, ?_⟩
      · have hgl : (gapListOf S).length = S.card - 1 := gapListOf_length (S := S)
        rw [hgl]
        omega
      · rw [← hba, ← hcb]
        exact hlt1
      · rw [← hdc, ← hcb]
        exact hlt2
    refine Finset.mem_image.mpr ⟨j, ?_, ?_⟩
    · refine Finset.mem_filter.mpr ⟨?_, hpk⟩
      rw [Finset.mem_range]
      have hgl : (gapListOf S).length = S.card - 1 := gapListOf_length (S := S)
      rw [hgl]
      omega
    · exact hjv
  · intro hb
    rcases (Finset.mem_image.mp hb) with ⟨j, hjP, hjv⟩
    have hjmem : j ∈ Finset.range ((gapListOf S).length + 1) := (Finset.mem_filter.mp hjP).1
    have hpk : gapPeakIdx (gapListOf S) j := (Finset.mem_filter.mp hjP).2
    rcases hpk with ⟨hj0, hj1, hltl, hltr⟩
    have hgl : (gapListOf S).length = S.card - 1 := gapListOf_length (S := S)
    have hjcard : j < S.card := by
      have hjgl : j < (gapListOf S).length + 1 := Finset.mem_range.mp hjmem
      rw [hgl] at hjgl
      omega
    have hbS : b ∈ S := by
      rw [← hjv]
      exact sortedSeq_mem (S := S) hjcard
    let a := sortedSeq S (j - 1)
    let c := sortedSeq S (j + 1)
    let d := sortedSeq S (j + 2)
    have haS : a ∈ S := by
      dsimp [a]
      exact sortedSeq_mem (by omega : j - 1 < S.card)
    have hcS : c ∈ S := by
      dsimp [c]
      exact sortedSeq_mem (by omega : j + 1 < S.card)
    have hdS : d ∈ S := by
      dsimp [d]
      exact sortedSeq_mem (by omega : j + 2 < S.card)
    have hab1 : a < b := by
      dsimp [a]
      rw [← hjv]
      exact (sortedSeq_lt_iff_lt (by omega : j - 1 < S.card) hjcard).2 (by omega : j - 1 < j)
    have hab2 : ∀ x ∈ S, a < x → b ≤ x := by
      intro x hxS hltx
      rcases sortedSeq_of_mem hxS with ⟨jx, hjx, hjxv⟩
      have hjlt : j - 1 < jx := by
        have hlt' : sortedSeq S (j - 1) < sortedSeq S jx := by
          dsimp [a] at hltx
          rw [← hjxv] at hltx
          exact hltx
        exact (sortedSeq_lt_iff_lt (by omega : j - 1 < S.card) hjx).1 hlt'
      have hjle : j ≤ jx := by omega
      have hle : sortedSeq S j ≤ sortedSeq S jx :=
        (sortedSeq_le_iff_le hjcard hjx).2 hjle
      rw [hjv] at hle
      rw [hjxv] at hle
      exact hle
    have hbc1 : b < c := by
      dsimp [c]
      rw [← hjv]
      exact (sortedSeq_lt_iff_lt hjcard (by omega : j + 1 < S.card)).2 (by omega)
    have hbc2 : ∀ x ∈ S, b < x → c ≤ x := by
      intro x hxS hltx
      rcases sortedSeq_of_mem hxS with ⟨jx, hjx, hjxv⟩
      have hjlt : j < jx := by
        have hlt' : sortedSeq S j < sortedSeq S jx := by
          rw [← hjv] at hltx
          rw [← hjxv] at hltx
          exact hltx
        exact (sortedSeq_lt_iff_lt hjcard hjx).1 hlt'
      have hjle : j + 1 ≤ jx := by omega
      have hle : sortedSeq S (j + 1) ≤ sortedSeq S jx :=
        (sortedSeq_le_iff_le (by omega : j + 1 < S.card) hjx).2 hjle
      rw [hjxv] at hle
      exact hle
    have hcd1 : c < d := by
      dsimp [c, d]
      exact (sortedSeq_lt_iff_lt (by omega : j + 1 < S.card) (by omega : j + 2 < S.card)).2 (by omega)
    have hcd2 : ∀ x ∈ S, c < x → d ≤ x := by
      intro x hxS hltx
      rcases sortedSeq_of_mem hxS with ⟨jx, hjx, hjxv⟩
      have hjlt : j + 1 < jx := by
        have hlt' : sortedSeq S (j + 1) < sortedSeq S jx := by
          dsimp [c] at hltx
          rw [← hjxv] at hltx
          exact hltx
        exact (sortedSeq_lt_iff_lt (by omega : j + 1 < S.card) hjx).1 hlt'
      have hjle : j + 2 ≤ jx := by omega
      have hle : sortedSeq S (j + 2) ≤ sortedSeq S jx :=
        (sortedSeq_le_iff_le (by omega : j + 2 < S.card) hjx).2 hjle
      rw [hjxv] at hle
      exact hle
    have hlt1' : b - a < c - b := by
      have hba : sortedSeq S j - sortedSeq S (j - 1) = (gapListOf S).getD (j - 1) 0 := by
        rw [gapListOf_getD (S := S) (j := j - 1) (by omega : j - 1 + 1 < S.card)]
        congr 1
        congr 1
        omega
      have hcb : sortedSeq S (j + 1) - sortedSeq S j = (gapListOf S).getD j 0 := by
        rw [gapListOf_getD (S := S) (j := j) (by omega : j + 1 < S.card)]
      dsimp [a, c]
      rw [← hjv]
      rw [hba, hcb]
      exact hltl
    have hlt2' : d - c < c - b := by
      have hdc : sortedSeq S (j + 2) - sortedSeq S (j + 1) = (gapListOf S).getD (j + 1) 0 := by
        rw [gapListOf_getD (S := S) (j := j + 1) (by omega : j + 1 + 1 < S.card)]
      have hcb : sortedSeq S (j + 1) - sortedSeq S j = (gapListOf S).getD j 0 := by
        rw [gapListOf_getD (S := S) (j := j) (by omega : j + 1 < S.card)]
      dsimp [c, d]
      rw [← hjv]
      rw [hdc, hcb]
      exact hltr
    exact Finset.mem_filter.mpr ⟨hbS, ⟨a, haS, ⟨c, hcS, ⟨d, hdS,
      ⟨⟨hab1, hab2⟩, ⟨⟨hbc1, hbc2⟩, ⟨⟨hcd1, hcd2⟩, ⟨hlt1', hlt2'⟩⟩⟩⟩⟩⟩⟩⟩

lemma sortedSeq_injOn {S : Finset ℕ} :
    Set.InjOn (sortedSeq S) ↑((Finset.range ((gapListOf S).length + 1)).filter
      (fun j => gapPeakIdx (gapListOf S) j)) := by
  intro i hi j hj hij
  have hgl : (gapListOf S).length = S.card - 1 := gapListOf_length (S := S)
  have hi' : i < S.card := by
    have hpk : gapPeakIdx (gapListOf S) i := (Finset.mem_filter.mp hi).2
    rcases hpk with ⟨_h0, h1, _h2, _h3⟩
    rw [hgl] at h1
    omega
  have hj' : j < S.card := by
    have hpk : gapPeakIdx (gapListOf S) j := (Finset.mem_filter.mp hj).2
    rcases hpk with ⟨_h0, h1, _h2, _h3⟩
    rw [hgl] at h1
    omega
  by_contra hne
  have hij' : i < j ∨ j < i := lt_or_gt_of_ne hne
  rcases hij' with h1 | h2
  · have hlt : sortedSeq S i < sortedSeq S j := (sortedSeq_lt_iff_lt hi' hj').2 h1
    omega
  · have hlt : sortedSeq S j < sortedSeq S i := (sortedSeq_lt_iff_lt hj' hi').2 h2
    omega

lemma step_card_eq {S : Finset ℕ} :
    (step S).card = PeakReduce.mOfGaps (gapListOf S) := by
  rw [step_eq_image (S := S)]
  rw [Finset.card_image_of_injOn (sortedSeq_injOn (S := S))]
  rw [mOfGaps_eq_card_filter (gapListOf S)]

/-! ## The conditional reduction -/

theorem hpe18vPeaks_of_HpeInput (h : HpeInput) : hpeStatement := by
  classical
  rcases h with ⟨N₀, hN0, hN⟩
  refine ⟨N₀, hN0, ?_⟩
  intro N hN0N hEven
  change ∀ t : ℕ, t < (1 + Nat.log 2 N) / 5 →
    0 < ((step^[t]) (goldbachSet N)).card ∧
      ((step^[t]) (goldbachSet N)).card ≤ 5 * (step ((step^[t]) (goldbachSet N))).card ∧
      5 * (step ((step^[t]) (goldbachSet N))).card ≤ 2 * ((step^[t]) (goldbachSet N)).card
  intro t ht
  let S : Finset ℕ := (step^[t]) (goldbachSet N)
  change 0 < S.card ∧ S.card ≤ 5 * (step S).card ∧ 5 * (step S).card ≤ 2 * S.card
  have hcond := hN N hN0N hEven t ht
  have hnonempty : 0 < S.card := hcond.1
  have hb : 15 * PeakReduce.bOfGaps (gapListOf S) ≤ S.card := hcond.2.1
  have hE : 5 * PeakReduce.EOfGaps (gapListOf S) + 30 ≤ S.card := hcond.2.2
  refine ⟨hnonempty, ?_, ?_⟩
  · rw [step_card_eq (S := S)]
    have hl := (PeakReduce.lower_sufficient (gapListOf S)) (by
      simpa [gapListOf_nOf (S := S) hnonempty] using hE)
    simpa [gapListOf_nOf (S := S) hnonempty] using hl
  · rw [step_card_eq (S := S)]
    have hu := (PeakReduce.upper_sufficient (gapListOf S)) (by
      simpa [gapListOf_nOf (S := S) hnonempty] using hb)
    simpa [gapListOf_nOf (S := S) hnonempty] using hu

end HpeGlue
