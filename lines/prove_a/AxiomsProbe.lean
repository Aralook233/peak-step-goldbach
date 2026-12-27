import Mathlib

open scoped Classical

noncomputable section

/-!
PeakReduce: pure combinatorial lemmas behind the hpe18v-peaks claim.

Setting: g : Nat -> Nat is a gap sequence of length n (indices 0 .. n-1).
In the Goldbach application g i = S(i+1) - S i for a strictly increasing
sorted set of odd primes, so every gap is a positive even number.

Contents:
1. peak distance bound: adjacent strict peaks are impossible
2. tie-break identity: M = m + W with W <= T and m <= M <= m + T,
   plus the weak-max variant Wb <= T and Wb <= W + 1
3. CorU: 5m > 2n forces two peaks at distance 2 with a strictly
   alternating 5-gap window
4. CorL: 5m < n and 30 <= n forces a run of at least 4 consecutive
   non-peak interior gaps; tie-free runs are V-shaped; a strictly
   monotone run of s even gaps has span >= s(s+1), hence
   s <= Nat.sqrt span
-/

namespace PeakReduce

open Finset

-- an interior index i (1 <= i <= n-2) whose gap strictly exceeds both neighbors
def IsStrictPeak (g : ℕ → ℕ) (n i : ℕ) : Prop :=
  0 < i ∧ i + 1 < n ∧ g (i - 1) < g i ∧ g (i + 1) < g i

def strictPeaks (g : ℕ → ℕ) (n : ℕ) : Finset ℕ :=
  (range n).filter (fun i => IsStrictPeak g n i)

def m (g : ℕ → ℕ) (n : ℕ) : ℕ := (strictPeaks g n).card

-- adjacent equal gaps
def IsTie (g : ℕ → ℕ) (n j : ℕ) : Prop :=
  j + 1 < n ∧ g j = g (j + 1)

def ties (g : ℕ → ℕ) (n : ℕ) : Finset ℕ :=
  (range n).filter (fun j => IsTie g n j)

def T (g : ℕ → ℕ) (n : ℕ) : ℕ := (ties g n).card

-- left endpoint a of a maximal tie-run of size >= 2 with a left rise
def IsLeftRiseRunStart (g : ℕ → ℕ) (n a : ℕ) : Prop :=
  0 < a ∧ a + 1 < n ∧ g (a - 1) < g a ∧ g a = g (a + 1)

def leftRiseRuns (g : ℕ → ℕ) (n : ℕ) : Finset ℕ :=
  (range n).filter (fun a => IsLeftRiseRunStart g n a)

def W (g : ℕ → ℕ) (n : ℕ) : ℕ := (leftRiseRuns g n).card

-- canonical tie-break: smaller index wins ties; realized by comparing
-- the pairs (g i, n - i) lexicographically
def brLt (g : ℕ → ℕ) (n i j : ℕ) : Prop :=
  g i < g j ∨ (g i = g j ∧ n - i < n - j)

def IsBrPeak (g : ℕ → ℕ) (n i : ℕ) : Prop :=
  0 < i ∧ i + 1 < n ∧ brLt g n (i - 1) i ∧ brLt g n (i + 1) i

def brPeaks (g : ℕ → ℕ) (n : ℕ) : Finset ℕ :=
  (range n).filter (fun i => IsBrPeak g n i)

def M (g : ℕ → ℕ) (n : ℕ) : ℕ := (brPeaks g n).card

-- maximal constant run [a, b]
def IsMaxConstRun (g : ℕ → ℕ) (n a b : ℕ) : Prop :=
  a ≤ b ∧ b < n ∧ (∀ x : ℕ, a ≤ x → x ≤ b → g x = g a) ∧
    (a = 0 ∨ g (a - 1) ≠ g a) ∧ (b + 1 = n ∨ g (b + 1) ≠ g a)

-- weak-max tie-run: a maximal constant run of size >= 2 whose existing
-- neighbors are strictly smaller; boundary contact is allowed
def IsWeakMaxRunStart (g : ℕ → ℕ) (n a : ℕ) : Prop :=
  ∃ b : ℕ, a < b ∧ IsMaxConstRun g n a b ∧
    (a = 0 ∨ g (a - 1) < g a) ∧ (b + 1 = n ∨ g (b + 1) < g a)

def weakMaxRuns (g : ℕ → ℕ) (n : ℕ) : Finset ℕ :=
  (range n).filter (fun a => IsWeakMaxRunStart g n a)

def Wb (g : ℕ → ℕ) (n : ℕ) : ℕ := (weakMaxRuns g n).card

/- 1. peak distance bound -/

theorem not_adjacent_peaks (g : ℕ → ℕ) (n p : ℕ) :
    ¬ (IsStrictPeak g n p ∧ IsStrictPeak g n (p + 1)) := by
  intro hp
  rcases hp with ⟨h1, h2⟩
  have ha : g (p + 1) < g p := h1.2.2.2
  have hb : g p < g (p + 1) := h2.2.2.1
  omega

/- 2. tie-break identity -/

lemma brLt_pred_iff (g : ℕ → ℕ) {n i : ℕ} (hi0 : 0 < i) (hin : i ≤ n) :
    brLt g n (i - 1) i ↔ g (i - 1) < g i := by
  unfold brLt
  constructor
  · intro h
    rcases h with h | h
    · exact h
    · rcases h with ⟨heq, hlt⟩
      have hsub : n - (i - 1) = n - i + 1 := by omega
      omega
  · intro h
    exact Or.inl h

lemma brLt_succ_iff (g : ℕ → ℕ) {n i : ℕ} (hin : i + 1 < n) :
    brLt g n (i + 1) i ↔ g (i + 1) < g i ∨ g (i + 1) = g i := by
  unfold brLt
  constructor
  · intro h
    rcases h with h | h
    · exact Or.inl h
    · exact Or.inr h.1
  · intro h
    rcases h with h | h
    · exact Or.inl h
    · refine Or.inr ⟨h, ?_⟩
      omega

lemma brPeak_iff (g : ℕ → ℕ) {n i : ℕ} :
    IsBrPeak g n i ↔ 0 < i ∧ i + 1 < n ∧ g (i - 1) < g i ∧
      (g (i + 1) < g i ∨ g (i + 1) = g i) := by
  unfold IsBrPeak
  constructor
  · intro h
    exact ⟨h.1, h.2.1, (brLt_pred_iff g h.1 (by omega)).mp h.2.2.1,
      (brLt_succ_iff g h.2.1).mp h.2.2.2⟩
  · intro h
    exact ⟨h.1, h.2.1, (brLt_pred_iff g h.1 (by omega)).mpr h.2.2.1,
      (brLt_succ_iff g h.2.1).mpr h.2.2.2⟩

theorem brPeaks_eq (g : ℕ → ℕ) (n : ℕ) :
    brPeaks g n = strictPeaks g n ∪ leftRiseRuns g n := by
  ext i
  constructor
  · intro hi
    have h := (brPeak_iff g).mp ((mem_filter.mp hi).2)
    rcases h with ⟨hi0, hi1, hl, hr⟩
    rcases hr with hr | hr
    · apply mem_union.mpr
      left
      apply mem_filter.mpr
      exact ⟨(mem_filter.mp hi).1, ⟨hi0, hi1, hl, hr⟩⟩
    · apply mem_union.mpr
      right
      apply mem_filter.mpr
      exact ⟨(mem_filter.mp hi).1, ⟨hi0, hi1, hl, hr.symm⟩⟩
  · intro hi
    rcases mem_union.mp hi with hi | hi
    · have h := (mem_filter.mp hi).2
      exact mem_filter.mpr ⟨(mem_filter.mp hi).1, (brPeak_iff g).mpr ⟨h.1, h.2.1, h.2.2.1, Or.inl h.2.2.2⟩⟩
    · have h := (mem_filter.mp hi).2
      exact mem_filter.mpr ⟨(mem_filter.mp hi).1, (brPeak_iff g).mpr ⟨h.1, h.2.1, h.2.2.1, Or.inr h.2.2.2.symm⟩⟩

theorem strict_leftRise_disjoint (g : ℕ → ℕ) (n : ℕ) :
    Disjoint (strictPeaks g n) (leftRiseRuns g n) := by
  rw [Finset.disjoint_left]
  intro i hi1 hineg
  have hp := (mem_filter.mp hi1).2
  have hr := (mem_filter.mp hineg).2
  have h1 : g (i + 1) < g i := hp.2.2.2
  have h2 : g i = g (i + 1) := hr.2.2.2
  omega

theorem tiebreak_peak_identity (g : ℕ → ℕ) (n : ℕ) :
    M g n = m g n + W g n := by
  have hEq : brPeaks g n = strictPeaks g n ∪ leftRiseRuns g n := brPeaks_eq g n
  calc
    M g n = (brPeaks g n).card := rfl
    _ = (strictPeaks g n ∪ leftRiseRuns g n).card := by rw [hEq]
    _ = (strictPeaks g n).card + (leftRiseRuns g n).card :=
      Finset.card_union_of_disjoint (strict_leftRise_disjoint g n)
    _ = m g n + W g n := rfl

theorem peaks_le_tiebreak (g : ℕ → ℕ) (n : ℕ) : m g n ≤ M g n := by
  have h := tiebreak_peak_identity g n
  omega

theorem leftRiseRuns_le_ties (g : ℕ → ℕ) (n : ℕ) : W g n ≤ T g n := by
  unfold W T
  exact Finset.card_le_card (by
    intro a ha
    have h := (mem_filter.mp ha).2
    exact mem_filter.mpr ⟨(mem_filter.mp ha).1, ⟨h.2.1, h.2.2.2⟩⟩)

theorem tiebreak_le_peaks_add_ties (g : ℕ → ℕ) (n : ℕ) :
    M g n ≤ m g n + T g n := by
  have h1 := tiebreak_peak_identity g n
  have h2 := leftRiseRuns_le_ties g n
  omega

theorem weakMaxRuns_le_ties (g : ℕ → ℕ) (n : ℕ) : Wb g n ≤ T g n := by
  unfold Wb T
  exact Finset.card_le_card (by
    intro a ha
    have h := (mem_filter.mp ha).2
    rcases h with ⟨b, hab, hrun, hleft, hright⟩
    have hblt : b < n := hrun.2.1
    have haeq : g a = g (a + 1) := by
      have hle : a + 1 ≤ b := by omega
      exact (hrun.2.2.1 (a + 1) (by omega) hle).symm
    exact mem_filter.mpr ⟨(mem_filter.mp ha).1, ⟨by omega, haeq⟩⟩)

theorem weakMaxRuns_le_leftRise_plus_one (g : ℕ → ℕ) (n : ℕ) :
    Wb g n ≤ W g n + 1 := by
  unfold Wb W
  have hsub : weakMaxRuns g n ⊆ insert 0 (leftRiseRuns g n) := by
    intro a ha
    have h := (mem_filter.mp ha).2
    rcases h with ⟨b, hab, hrun, hleft, hright⟩
    by_cases ha0 : a = 0
    · exact mem_insert.mpr (Or.inl ha0)
    · have hblt : b < n := hrun.2.1
      apply mem_insert.mpr
      right
      apply mem_filter.mpr
      constructor
      · exact (mem_filter.mp ha).1
      · have hpos : 0 < a := by omega
        have hl : g (a - 1) < g a := by
          rcases hleft with h | h
          · omega
          · exact h
        have haeq : g a = g (a + 1) := by
          have hle : a + 1 ≤ b := by omega
          exact (hrun.2.2.1 (a + 1) (by omega) hle).symm
        exact ⟨hpos, by omega, hl, haeq⟩
  calc
    Wb g n = (weakMaxRuns g n).card := rfl
    _ ≤ (insert 0 (leftRiseRuns g n)).card := Finset.card_le_card hsub
    _ ≤ (leftRiseRuns g n).card + 1 := Finset.card_insert_le 0 (leftRiseRuns g n)
    _ = W g n + 1 := rfl

theorem peaks_le_peaks_add_weakmax (g : ℕ → ℕ) (n : ℕ) :
    m g n ≤ m g n + Wb g n := by omega

theorem peaks_add_weakmax_le_peaks_add_ties (g : ℕ → ℕ) (n : ℕ) :
    m g n + Wb g n ≤ m g n + T g n := by
  have h := weakMaxRuns_le_ties g n
  omega

/- 3. CorU: many peaks force a distance-2 peak pair -/

theorem corU (g : ℕ → ℕ) (n : ℕ) (hm : 2 * n < 5 * m g n) :
    ∃ p : ℕ, 1 ≤ p ∧ p + 4 ≤ n ∧ g (p - 1) < g p ∧ g (p + 1) < g p ∧
      g (p + 1) < g (p + 2) ∧ g (p + 3) < g (p + 2) := by
  classical
  by_contra h
  have hnone : ∀ p : ℕ, 1 ≤ p → p + 4 ≤ n →
      ¬ (g (p - 1) < g p ∧ g (p + 1) < g p ∧
        g (p + 1) < g (p + 2) ∧ g (p + 3) < g (p + 2)) := by
    intro p hp1 hp4 hpat
    rcases hpat with ⟨ha, hb, hc, hd⟩
    exact h ⟨p, hp1, hp4, ⟨ha, hb, hc, hd⟩⟩
  have hnotd2 : ∀ p : ℕ, ¬ (IsStrictPeak g n p ∧ IsStrictPeak g n (p + 2)) := by
    intro p hp
    rcases hp with ⟨h1, h2⟩
    rcases h1 with ⟨hp0, hp1, hpl, hpr⟩
    rcases h2 with ⟨hq0, hq1, hql, hqr⟩
    have h0 : 1 ≤ p := by omega
    have h4 : p + 4 ≤ n := by omega
    have ha : g (p - 1) < g p := hpl
    have hb : g (p + 1) < g p := hpr
    have hc : g (p + 1) < g (p + 2) := hql
    have hd : g (p + 3) < g (p + 2) := hqr
    exact hnone p h0 h4 ⟨ha, hb, hc, hd⟩
  have hdist : Set.PairwiseDisjoint (↑(strictPeaks g n)) (fun p => Icc p (p + 2)) := by
    intro p hp q hq hpq
    change Disjoint (Icc p (p + 2)) (Icc q (q + 2))
    rw [Finset.disjoint_left]
    intro x hx1 hx2
    have hx1' := mem_Icc.mp hx1
    have hx2' := mem_Icc.mp hx2
    have hord : p < q ∨ q < p := by omega
    rcases hord with hpq1 | hpq2
    · have hqne1 : q ≠ p + 1 := by
        intro hqe
        have hpair : IsStrictPeak g n p ∧ IsStrictPeak g n (p + 1) := by
          constructor
          · exact (mem_filter.mp hp).2
          · subst hqe
            exact (mem_filter.mp hq).2
        exact not_adjacent_peaks g n p hpair
      have hqne2 : q ≠ p + 2 := by
        intro hqe
        have hpair : IsStrictPeak g n p ∧ IsStrictPeak g n (p + 2) := by
          constructor
          · exact (mem_filter.mp hp).2
          · subst hqe
            exact (mem_filter.mp hq).2
        exact hnotd2 p hpair
      have hqge : p + 3 ≤ q := by omega
      omega
    · have hpnq1 : p ≠ q + 1 := by
        intro hpe
        have hpair : IsStrictPeak g n q ∧ IsStrictPeak g n (q + 1) := by
          constructor
          · exact (mem_filter.mp hq).2
          · subst hpe
            exact (mem_filter.mp hp).2
        exact not_adjacent_peaks g n q hpair
      have hpnq2 : p ≠ q + 2 := by
        intro hpe
        have hpair : IsStrictPeak g n q ∧ IsStrictPeak g n (q + 2) := by
          constructor
          · exact (mem_filter.mp hq).2
          · subst hpe
            exact (mem_filter.mp hp).2
        exact hnotd2 q hpair
      have hqge : q + 3 ≤ p := by omega
      omega
  have hbuni : (strictPeaks g n).biUnion (fun p => Icc p (p + 2)) ⊆ Icc 1 n := by
    rw [Finset.biUnion_subset]
    intro p hp
    have hpk : IsStrictPeak g n p := (mem_filter.mp hp).2
    rcases hpk with ⟨hp0, hp1, hpl, hpr⟩
    intro x hx
    have hx' := mem_Icc.mp hx
    exact mem_Icc.mpr ⟨by omega, by omega⟩
  have hcount : 3 * m g n ≤ n := by
    have hf : ∀ u ∈ strictPeaks g n, (Icc u (u + 2)).card = 3 := by
      intro u hu
      rw [Nat.card_Icc]
      omega
    have hcard2 : ((strictPeaks g n).biUnion (fun p => Icc p (p + 2))).card =
        3 * (strictPeaks g n).card := by
      rw [Finset.card_biUnion hdist]
      rw [Finset.sum_congr rfl hf]
      simp
      omega
    have hle : ((strictPeaks g n).biUnion (fun p => Icc p (p + 2))).card ≤
        (Icc 1 n).card := Finset.card_le_card hbuni
    have hcardn : (Icc 1 n).card = n := by
      rw [Nat.card_Icc]
      omega
    calc
      3 * m g n = 3 * (strictPeaks g n).card := rfl
      _ = ((strictPeaks g n).biUnion (fun p => Icc p (p + 2))).card := hcard2.symm
      _ ≤ (Icc 1 n).card := hle
      _ = n := hcardn
  omega

theorem corU_distance_two_peaks (g : ℕ → ℕ) (n : ℕ) (hm : 2 * n < 5 * m g n) :
    ∃ p : ℕ, IsStrictPeak g n p ∧ IsStrictPeak g n (p + 2) := by
  rcases corU g n hm with ⟨p, hp1, hp4, h1, h2, h3, h4⟩
  refine ⟨p, ?_, ?_⟩
  · exact ⟨by omega, by omega, h1, h2⟩
  · exact ⟨by omega, by omega, h3, h4⟩

/- 4. CorL: few peaks force a long peak-free run -/

def interiorPos (n : ℕ) : Finset ℕ := Icc 1 (n - 2)

def nonPeakInterior (g : ℕ → ℕ) (n : ℕ) : Finset ℕ :=
  (interiorPos n) \ (strictPeaks g n)

def runStarts (g : ℕ → ℕ) (n : ℕ) : Finset ℕ :=
  (nonPeakInterior g n).filter (fun i => i = 1 ∨ i - 1 ∉ nonPeakInterior g n)

lemma strictPeaks_subset_interior (g : ℕ → ℕ) (n : ℕ) :
    strictPeaks g n ⊆ interiorPos n := by
  intro i hi
  have h := (mem_filter.mp hi).2
  rcases h with ⟨hi0, hi1, hpl, hpr⟩
  exact mem_Icc.mpr ⟨by omega, by omega⟩

theorem corL (g : ℕ → ℕ) (n : ℕ) (hn : 30 ≤ n) (hm : 5 * m g n < n) :
    ∃ i : ℕ, 1 ≤ i ∧ i + 5 ≤ n ∧
      ∀ j : ℕ, i ≤ j → j ≤ i + 3 → ¬ IsStrictPeak g n j := by
  classical
  by_contra h
  have hblock : ∀ i : ℕ, 1 ≤ i → i + 5 ≤ n →
      ∃ j : ℕ, i ≤ j ∧ j ≤ i + 3 ∧ IsStrictPeak g n j := by
    intro i hi1 hi5
    by_contra hnb
    have hnb' : ∀ j : ℕ, i ≤ j → j ≤ i + 3 → ¬ IsStrictPeak g n j := by
      intro j hj1 hj2 hpk
      exact hnb ⟨j, hj1, hj2, hpk⟩
    exact h ⟨i, hi1, hi5, hnb'⟩
  have hcover : nonPeakInterior g n ⊆
      (runStarts g n).biUnion (fun i => Icc i (i + 2)) := by
    intro j hj
    have hjInt : j ∈ interiorPos n := (mem_sdiff.mp hj).1
    have hjNon : j ∉ strictPeaks g n := (mem_sdiff.mp hj).2
    let P : ℕ → Prop := fun k => 1 ≤ k ∧ k ≤ j ∧
      ∀ x : ℕ, k ≤ x → x ≤ j → x ∈ nonPeakInterior g n
    have hjle1 : 1 ≤ j := (mem_Icc.mp hjInt).1
    have hPj : P j := ⟨hjle1, le_refl j, by
      intro x hx1 hx2
      have hxeq : x = j := by omega
      subst hxeq
      exact hj⟩
    let i := Nat.find ⟨j, hPj⟩
    have hPi : P i := Nat.find_spec ⟨j, hPj⟩
    have hiL : i ∈ runStarts g n := by
      apply mem_filter.mpr
      constructor
      · exact hPi.2.2 i (le_refl i) hPi.2.1
      · by_cases hi1 : i = 1
        · exact Or.inl hi1
        · right
          intro him
          have hPm : P (i - 1) := by
            constructor
            · omega
            constructor
            · omega
            · intro x hx1 hx2
              by_cases hxeq : x = i - 1
              · subst hxeq
                exact him
              · have hxi : i ≤ x := by omega
                exact hPi.2.2 x hxi hx2
          have hmin : ¬ P (i - 1) :=
            Nat.find_min ⟨j, hPj⟩ (m := i - 1) (by omega)
          exact hmin hPm
    exact mem_biUnion.mpr ⟨i, hiL, by
      apply mem_Icc.mpr
      constructor
      · exact hPi.2.1
      · by_contra hgt
        have hjle : j ≤ n - 2 := (mem_Icc.mp hjInt).2
        have h3 : i + 3 ≤ j := by omega
        have h4 : i + 5 ≤ n := by omega
        rcases hblock i hPi.1 h4 with ⟨x, hx1, hx2, hpx⟩
        have hxNP : x ∈ nonPeakInterior g n := hPi.2.2 x hx1 (by omega)
        have hxNon : x ∉ strictPeaks g n := (mem_sdiff.mp hxNP).2
        have hxj : x ≤ j := by omega
        have hxle : x ≤ n - 2 := by omega
        have hxlt : x < n := by omega
        exact hxNon (mem_filter.mpr ⟨Finset.mem_range.mpr hxlt, hpx⟩)⟩
  have hcardNP : (nonPeakInterior g n).card = n - 2 - m g n := by
    unfold nonPeakInterior
    rw [Finset.card_sdiff]
    have hsub : strictPeaks g n ⊆ interiorPos n := strictPeaks_subset_interior g n
    have hInter : strictPeaks g n ∩ interiorPos n = strictPeaks g n := by
      ext x
      constructor
      · intro hx
        exact (mem_inter.mp hx).1
      · intro hx
        exact mem_inter.mpr ⟨hx, hsub hx⟩
    rw [hInter]
    unfold interiorPos
    rw [Nat.card_Icc]
    unfold m
    omega
  have hLcard : (runStarts g n).card ≤ m g n + 1 := by
    let f : ℕ → ℕ := fun x => x - 1
    have hmaps : Set.MapsTo f ↑(runStarts g n) ↑(insert 0 (strictPeaks g n)) := by
      intro x hx
      rcases mem_filter.mp hx with ⟨hxNP, hxLR⟩
      by_cases hx1 : x = 1
      · have hf : f x = 0 := by unfold f; omega
        rw [hf]
        exact mem_insert_self 0 (strictPeaks g n)
      · have hxInt : x ∈ interiorPos n := (mem_sdiff.mp hxNP).1
        have hxLR' : x - 1 ∉ nonPeakInterior g n := by
          rcases hxLR with h | h
          · omega
          · exact h
        have hxInt' : x - 1 ∈ interiorPos n := by
          have hxa : 1 ≤ x := (mem_Icc.mp hxInt).1
          have hxb : x ≤ n - 2 := (mem_Icc.mp hxInt).2
          exact mem_Icc.mpr ⟨by omega, by omega⟩
        have hxPeak : x - 1 ∈ strictPeaks g n := by
          by_contra hnp
          exact hxLR' (mem_sdiff.mpr ⟨hxInt', hnp⟩)
        have hf : f x = x - 1 := rfl
        rw [hf]
        exact mem_insert.mpr (Or.inr hxPeak)
    have hinj : Set.InjOn f ↑(runStarts g n) := by
      intro a ha b hb hab
      unfold f at hab
      have hage : 1 ≤ a := by
        have ha' := (mem_filter.mp ha).1
        exact (mem_Icc.mp (mem_sdiff.mp ha').1).1
      have hbge : 1 ≤ b := by
        have hb' := (mem_filter.mp hb).1
        exact (mem_Icc.mp (mem_sdiff.mp hb').1).1
      omega
    have hcard := Finset.card_le_card_of_injOn f hmaps hinj
    calc
      (runStarts g n).card ≤ (insert 0 (strictPeaks g n)).card := hcard
      _ ≤ (strictPeaks g n).card + 1 := Finset.card_insert_le 0 (strictPeaks g n)
      _ = m g n + 1 := rfl
  have hchain : n - 2 - m g n ≤ 3 * (m g n + 1) := by
    calc
      n - 2 - m g n = (nonPeakInterior g n).card := hcardNP.symm
      _ ≤ ((runStarts g n).biUnion (fun i => Icc i (i + 2))).card :=
        Finset.card_le_card hcover
      _ ≤ (runStarts g n).card * 3 :=
        Finset.card_biUnion_le_card_mul (runStarts g n) (fun i => Icc i (i + 2)) 3 (by
          intro i hi
          rw [Nat.card_Icc]
          omega)
      _ ≤ (m g n + 1) * 3 := Nat.mul_le_mul_right 3 hLcard
      _ = 3 * (m g n + 1) := by omega
  have hmsmall : m g n + 2 ≤ n := by
    have hsub := strictPeaks_subset_interior g n
    have hc := Finset.card_le_card hsub
    unfold interiorPos at hc
    rw [Nat.card_Icc] at hc
    unfold m
    omega
  omega

/- shape of a tie-free peak-free run: strictly decreasing then strictly
   increasing, with the unique valley at position d -/

theorem tieFree_vshape (v : ℕ → ℕ) (s : ℕ)
    (htie : ∀ j : ℕ, j + 1 < s → v j ≠ v (j + 1))
    (hnp : ∀ j : ℕ, 0 < j → j + 1 < s → ¬ (v (j - 1) < v j ∧ v (j + 1) < v j)) :
    ∃ d : ℕ, d ≤ s ∧
      (∀ j : ℕ, j + 1 < s → j + 1 ≤ d → v (j + 1) < v j) ∧
      (∀ j : ℕ, d ≤ j → j + 1 < s → v j < v (j + 1)) := by
  let P : ℕ → Prop := fun k => (k < s ∧ v k < v (k + 1)) ∨ s ≤ k
  have hPs : P s := Or.inr (le_refl s)
  let d := Nat.find ⟨s, hPs⟩
  have hd_spec : P d := Nat.find_spec ⟨s, hPs⟩
  have hdle : d ≤ s := by
    by_contra hds
    have hmin := Nat.find_min ⟨s, hPs⟩ (m := s)
    exact hmin (by omega) hPs
  refine ⟨d, hdle, ?_, ?_⟩
  · intro j hjs hjd
    have hjlt : j < s := by omega
    have hjd' : j < d := by omega
    have hnpj : ¬ P j := by
      intro hPj
      have hmin := Nat.find_min ⟨s, hPs⟩ (m := j)
      exact hmin hjd' hPj
    have hnotup : ¬ (v j < v (j + 1)) := by
      intro hup
      exact hnpj (Or.inl ⟨hjlt, hup⟩)
    have hne : v j ≠ v (j + 1) := htie j hjs
    omega
  · intro j hdj hjs
    let Q : ℕ → Prop := fun j => d ≤ j → j + 1 < s → v j < v (j + 1)
    have hQd : Q d := by
      intro hd' hds
      have hds' : d < s := by omega
      rcases hd_spec with hd | hd
      · exact hd.2
      · omega
    have hQstep : ∀ k : ℕ, d ≤ k → Q k → Q (k + 1) := by
      intro k hdk hQk hdk' hks
      have hupk : v k < v (k + 1) := hQk hdk (by omega)
      have hnpk : ¬ (v k < v (k + 1) ∧ v (k + 2) < v (k + 1)) :=
        hnp (k + 1) (by omega) (by omega)
      have hnotdown : ¬ (v (k + 2) < v (k + 1)) := by
        intro hdown
        exact hnpk ⟨hupk, hdown⟩
      have hne : v (k + 1) ≠ v (k + 2) := htie (k + 1) hks
      change v (k + 1) < v (k + 2)
      omega
    exact (Nat.le_induction (motive := fun j _ => Q j) hQd
      (fun k hdk => hQstep k hdk) j hdj) hdj hjs

theorem corL_run_shape (g : ℕ → ℕ) (n : ℕ) (hn : 30 ≤ n) (hm : 5 * m g n < n) :
    ∃ i : ℕ, 1 ≤ i ∧ i + 5 ≤ n ∧
      ((∃ j : ℕ, i ≤ j ∧ j + 1 ≤ i + 3 ∧ g j = g (j + 1)) ∨
       (∃ d : ℕ, i ≤ d ∧ d ≤ i + 4 ∧
        (∀ j : ℕ, i ≤ j → j + 1 < i + 4 → j + 1 ≤ d → g (j + 1) < g j) ∧
        (∀ j : ℕ, d ≤ j → j + 1 < i + 4 → g j < g (j + 1)))) := by
  classical
  rcases corL g n hn hm with ⟨i, hi1, hi5, hnp⟩
  refine ⟨i, hi1, hi5, ?_⟩
  by_cases ht : ∃ j : ℕ, i ≤ j ∧ j + 1 ≤ i + 3 ∧ g j = g (j + 1)
  · exact Or.inl ht
  · right
    let v : ℕ → ℕ := fun j => g (i + j)
    have htie' : ∀ j : ℕ, j + 1 < 4 → v j ≠ v (j + 1) := by
      intro j hj heq
      have ht2 : i ≤ i + j ∧ i + j + 1 ≤ i + 3 ∧ g (i + j) = g (i + j + 1) := by
        constructor
        · omega
        constructor
        · omega
        · have hshift : i + (j + 1) = i + j + 1 := by omega
          simpa [v, hshift] using heq
      exact ht ⟨i + j, ht2⟩
    have hnp' : ∀ j : ℕ, 0 < j → j + 1 < 4 → ¬ (v (j - 1) < v j ∧ v (j + 1) < v j) := by
      intro j hj0 hj1 h
      have hpk : IsStrictPeak g n (i + j) := by
        constructor
        · omega
        constructor
        · omega
        · constructor
          · have hsub : i + (j - 1) = (i + j) - 1 := by omega
            simpa [v, hsub] using h.1
          · have hshift : i + (j + 1) = i + j + 1 := by omega
            simpa [v, hshift] using h.2
      exact hnp (i + j) (by omega) (by omega) hpk
    rcases tieFree_vshape v 4 htie' hnp' with ⟨d, hd4, hleft, hright⟩
    refine ⟨i + d, ?_, ?_, ?_, ?_⟩
    · omega
    · omega
    · intro j hij hjrange hjd
      have h' := hleft (j - i) (by omega) (by omega)
      have h1 : i + ((j - i) + 1) = j + 1 := by omega
      have h2 : i + (j - i) = j := by omega
      simpa [v, h1, h2] using h'
    · intro j hdj hjrange
      have h' := hright (j - i) (by omega) (by omega)
      have h1 : i + (j - i) = j := by omega
      have h2 : i + ((j - i) + 1) = j + 1 := by omega
      simpa [v, h1, h2] using h'

/- span bound for strictly monotone runs of even gaps -/

lemma sum_two_mul_succ (s : ℕ) : (∑ j ∈ Finset.range s, 2 * (j + 1)) = s * (s + 1) := by
  induction s with
  | zero => simp
  | succ s ih =>
    rw [Finset.sum_range_succ, ih]
    ring

lemma two_mul_succ_le_sum (v : ℕ → ℕ) (s : ℕ)
    (h : ∀ j : ℕ, j < s → 2 * (j + 1) ≤ v j) :
    s * (s + 1) ≤ ∑ j ∈ Finset.range s, v j := by
  have hsum := Finset.sum_le_sum (fun j hj => h j (Finset.mem_range.mp hj))
  rw [sum_two_mul_succ s] at hsum
  exact hsum

theorem incr_even_run_span (v : ℕ → ℕ) (s : ℕ)
    (hincr : ∀ j : ℕ, j + 1 < s → v j < v (j + 1))
    (heven : ∀ j : ℕ, j < s → Even (v j))
    (hpos : ∀ j : ℕ, j < s → 0 < v j) :
    s * (s + 1) ≤ ∑ j ∈ Finset.range s, v j := by
  have hlb : ∀ j : ℕ, j < s → 2 * (j + 1) ≤ v j := by
    intro j hj
    induction j with
    | zero =>
      rcases heven 0 hj with ⟨k, hk⟩
      have hpos0 : 0 < v 0 := hpos 0 hj
      rw [hk] at hpos0
      rw [hk]
      omega
    | succ j ih =>
      have hlbj : 2 * (j + 1) ≤ v j := ih (by omega)
      have hinc : v j < v (j + 1) := hincr j (by omega)
      rcases heven (j + 1) hj with ⟨k, hk⟩
      have hkge : j + 2 ≤ k := by
        by_contra hk2
        have hkle : k ≤ j + 1 := by omega
        have h1 : 2 * k ≤ 2 * (j + 1) := by omega
        have h2 : 2 * (j + 1) < v (j + 1) := by omega
        have h3 : v (j + 1) = k + k := hk
        omega
      rw [hk]
      omega
  exact two_mul_succ_le_sum v s hlb

theorem decr_even_run_span (v : ℕ → ℕ) (s : ℕ)
    (hdecr : ∀ j : ℕ, j + 1 < s → v (j + 1) < v j)
    (heven : ∀ j : ℕ, j < s → Even (v j))
    (hpos : ∀ j : ℕ, j < s → 0 < v j) :
    s * (s + 1) ≤ ∑ j ∈ Finset.range s, v j := by
  let w : ℕ → ℕ := fun j => v (s - 1 - j)
  have hwinc : ∀ j : ℕ, j + 1 < s → w j < w (j + 1) := by
    intro j hj
    have h := hdecr (s - 1 - (j + 1)) (by omega)
    have h1 : s - 1 - (j + 1) + 1 = s - 1 - j := by omega
    simpa [w, h1] using h
  have hweven : ∀ j : ℕ, j < s → Even (w j) := by
    intro j hj
    exact heven (s - 1 - j) (by omega)
  have hwpos : ∀ j : ℕ, j < s → 0 < w j := by
    intro j hj
    exact hpos (s - 1 - j) (by omega)
  have h := incr_even_run_span w s hwinc hweven hwpos
  simpa [w, Finset.sum_range_reflect] using h

theorem monotone_even_run_span (v : ℕ → ℕ) (s : ℕ)
    (hmono : (∀ j : ℕ, j + 1 < s → v j < v (j + 1)) ∨
      (∀ j : ℕ, j + 1 < s → v (j + 1) < v j))
    (heven : ∀ j : ℕ, j < s → Even (v j))
    (hpos : ∀ j : ℕ, j < s → 0 < v j) :
    s * (s + 1) ≤ ∑ j ∈ Finset.range s, v j := by
  rcases hmono with h | h
  · exact incr_even_run_span v s h heven hpos
  · exact decr_even_run_span v s h heven hpos

theorem monotone_run_sqrt_bound (v : ℕ → ℕ) (s span : ℕ)
    (hmono : (∀ j : ℕ, j + 1 < s → v j < v (j + 1)) ∨
      (∀ j : ℕ, j + 1 < s → v (j + 1) < v j))
    (heven : ∀ j : ℕ, j < s → Even (v j))
    (hpos : ∀ j : ℕ, j < s → 0 < v j)
    (hspan : (∑ j ∈ Finset.range s, v j) ≤ span) :
    s ≤ Nat.sqrt span := by
  have h1 := monotone_even_run_span v s hmono heven hpos
  have hss : s * s ≤ s * (s + 1) := Nat.mul_le_mul_left s (Nat.le_succ s)
  have hsum : s * s ≤ ∑ j ∈ Finset.range s, v j := le_trans hss h1
  have hsq : s * s ≤ span := le_trans hsum hspan
  exact (Nat.le_sqrt).mpr hsq

end PeakReduce

end

#print axioms PeakReduce.tiebreak_peak_identity
#print axioms PeakReduce.corL
#print axioms PeakReduce.corU
#print axioms PeakReduce.tieFree_vshape
#print axioms PeakReduce.monotone_run_sqrt_bound

