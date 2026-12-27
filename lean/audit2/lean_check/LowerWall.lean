import Mathlib
import PeakReductions

/-!
# Knapsack lower-wall closure (REPORT.md §3): L1 + L2 + the conditional wall theorem

Workdir: `F:\GoldBach\hpe_work\knapsack\lean`.  Kernel-checked dependency:
`PeakReductions` (prove_c, rc=0, zero warnings) supplies the exact round
reduction `PeakReduce.lower_sufficient_S` (`5·E + 30 ≤ n → n ≤ 5·m`).

## What is formalized here

* **(L1) run-span lemma — proved** (`runSpan_two_mul`, `runSpan_lower_half`,
  `runSpan_sqrt`, `runSpan_excess`, `runSpan_excessMax`, S-level `runSpan_S`,
  `runSqrt_S`): a *tie-free*, *peak-free* window of `s` gaps, every gap a
  positive even number, has span ≥ s²/2 + s (exact doubled form
  `s·s + 2·s ≤ 2·span`); the extremal shape is the balanced V (strictly
  decreasing arm, then strictly increasing arm — `vshape_decomp`; the
  balanced V 2k,2k-2,…,2,4,…,2k attains span = s²/2 + O(s)).  Purely
  combinatorial: the only hypotheses are tie-freeness, absence of interior
  strict peaks, evenness and positivity; *local admissibility is not used*
  (it is the number-theoretic input that discharges these four hypotheses
  on real templates: a tie `S(i+1) − S i = S(i+2) − S(i+1)` is a 3-term
  arithmetic progression of primes; the gaps of a prime template are even
  and positive).  Palindromicity of the Goldbach template is likewise used
  only in that discharge, not in L1 itself.

* **(L2) separator lemma — hypothesis** (REPORT.md §1/§3): in a locally
  admissible template with R ≥ 2 maximal non-peak runs the inter-run
  separators force span ≥ P(2R) − O(Rℓ²) (P = primorial).  Its proof is the
  multi-block congruence-death argument of REPORT.md §1 (exact IMPOSSIBLE
  witnesses), i.e. number theory, and is not formalized in this file.

* **(THM) conditional lower-wall closure — proved** (`lowerWall_list`,
  `wallClosure_conditional`, `wallClosure`, `wallClosure_spanBudget`,
  `wallClosure_sub`): `HLwall` is the packaged L1+L2 closure in exact finite
  form `E ≤ √(2·span) + C` (the report's `E ≤ √(2·span)·(1+o(1))`).  From
  it and `PeakReduce.lower_sufficient_S`:
    `5·√(2·span) + (5C + 30) ≤ n  →  n ≤ 5·m`,
  and the report form with C = 0:
    `5·√(2·span) + 30 ≤ n  →  n ≤ 5·m`,
  plus the span-budget form `span ≤ N  →  5·√(2·N) + 30 ≤ n  →  n ≤ 5·m`.

## Conventions (as in PeakReductions / prove_c)

`S : ℕ → ℕ` strictly increasing on indices `0..n-1`; gaps
`g i = S (i+1) - S i`; `n = |S|`; the template's span is
`spanOfS S n = Σᵢ g i = S (n-1) - S 0` (`spanOfS_eq_sub`); `m`, `E`, `R`
are the PeakReductions invariants of `PeakReduce.gapList S n`.

Compile (direct toolchain lean, same recipe as prove_c):
  lean -R F:\GoldBach\hpe_work\knapsack\lean -DautoImplicit=false
       -DrelaxedAutoImplicit=false -o LowerWall.olean LowerWall.lean
with LEAN_PATH = toolchain lib\lean + each markel-lean package
.lake\build\lib\lean (retry on transient 'failed to read file').
-/

set_option autoImplicit false

open scoped Classical

noncomputable section

namespace KnapsackLowerWall

open Finset

/-! ## 0. The span of a template over an index-parametrized strictly increasing S -/

/-- Combinatorial span of the template `S` of size `n`: the sum of its `n-1`
    gaps.  For strictly increasing `S` this equals `S (n-1) - S 0`
    (`spanOfS_eq_sub`). -/
def spanOfS (S : ℕ → ℕ) (n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range (n - 1), (S (i + 1) - S i)

/-- If `S` is nondecreasing at every step below `m`, then `S 0 ≤ S m`. -/
lemma chain_le_of_step (S : ℕ → ℕ) :
    ∀ m : ℕ, (∀ i : ℕ, i < m → S i ≤ S (i + 1)) → S 0 ≤ S m := by
  intro m
  induction m with
  | zero => intro _; rfl
  | succ m ih =>
      intro hle
      exact le_trans (ih (fun i hi => hle i (by omega))) (hle m (by omega))

/-- Telescoping: the sum of the first `m` gaps is `S m - S 0` when `S` is
    nondecreasing at every step below `m`. -/
lemma sum_range_sub_telescope (S : ℕ → ℕ) :
    ∀ m : ℕ, (∀ i : ℕ, i < m → S i ≤ S (i + 1)) →
      (∑ i ∈ Finset.range m, (S (i + 1) - S i)) = S m - S 0 := by
  intro m
  induction m with
  | zero =>
      intro _
      simp
  | succ m ih =>
      intro hle
      rw [Finset.sum_range_succ]
      have him : (∑ i ∈ Finset.range m, (S (i + 1) - S i)) = S m - S 0 :=
        ih (fun i hi => hle i (by omega))
      rw [him]
      have h0m : S 0 ≤ S m := chain_le_of_step S m (fun i hi => hle i (by omega))
      have hmm : S m ≤ S (m + 1) := hle m (by omega)
      omega

/-- For strictly increasing `S`, the span is `S (n-1) - S 0`. -/
lemma spanOfS_eq_sub (S : ℕ → ℕ) (n : ℕ)
    (hS : ∀ i : ℕ, i + 1 < n → S i < S (i + 1)) :
    spanOfS S n = S (n - 1) - S 0 := by
  unfold spanOfS
  have hle : ∀ i : ℕ, i < n - 1 → S i ≤ S (i + 1) := by
    intro i hi
    have h : i + 1 < n := by omega
    exact le_of_lt (hS i h)
  simpa using sum_range_sub_telescope S (n - 1) hle

/-- Sum of `gapListAux`: the list sum equals the index-form sum over the
    gaps `S (i+t+1) - S (i+t)`. -/
lemma gapListAux_sum (S : ℕ → ℕ) :
    ∀ i k : ℕ, (PeakReduce.gapListAux S i k).sum =
      ∑ t ∈ Finset.range (k - 1), (S (i + t + 1) - S (i + t)) := by
  intro i k
  induction k generalizing i with
  | zero => simp [PeakReduce.gapListAux]
  | succ k ih =>
      cases k with
      | zero => simp [PeakReduce.gapListAux]
      | succ k' =>
          simp only [PeakReduce.gapListAux, List.sum_cons]
          rw [ih (i + 1)]
          rw [show (k' + 1) - 1 = k' by omega]
          change S (i + 1) - S i +
              (∑ t ∈ Finset.range k', (S (i + 1 + t + 1) - S (i + 1 + t))) =
            (∑ t ∈ Finset.range (k' + 1), (S (i + t + 1) - S (i + t)))
          rw [Finset.sum_range_succ']
          have htail : (∑ t ∈ Finset.range k', (S (i + 1 + t + 1) - S (i + 1 + t))) =
              (∑ t ∈ Finset.range k', (S (i + (t + 1) + 1) - S (i + (t + 1)))) := by
            apply Finset.sum_congr rfl
            intro t ht
            have h1 : i + 1 + t + 1 = i + (t + 1) + 1 := by omega
            have h2 : i + 1 + t = i + (t + 1) := by omega
            rw [h1, h2]
          calc
            S (i + 1) - S i + (∑ t ∈ Finset.range k', (S (i + 1 + t + 1) - S (i + 1 + t))) =
                S (i + 1) - S i +
                  (∑ t ∈ Finset.range k', (S (i + (t + 1) + 1) - S (i + (t + 1)))) :=
                  congrArg (fun x => S (i + 1) - S i + x) htail
            _ = (∑ t ∈ Finset.range k', (S (i + (t + 1) + 1) - S (i + (t + 1)))) +
                  (S (i + 0 + 1) - S (i + 0)) := by
              rw [Nat.add_comm (S (i + 1) - S i)
                (∑ t ∈ Finset.range k', (S (i + (t + 1) + 1) - S (i + (t + 1))))]
              rfl

/-- The span equals the sum of the gap list of the template. -/
lemma spanOfS_eq_gapSum (S : ℕ → ℕ) (n : ℕ) :
    spanOfS S n = (PeakReduce.gapList S n).sum := by
  unfold spanOfS PeakReduce.gapList
  rw [gapListAux_sum S 0 n]
  apply Finset.sum_congr rfl
  intro i hi
  simp only [zero_add]

/-- Strictly increasing `S` makes every gap positive. -/
lemma gap_pos_of_strict (S : ℕ → ℕ) (n i : ℕ)
    (hS : ∀ j : ℕ, j + 1 < n → S j < S (j + 1)) (hi : i < n - 1) :
    0 < S (i + 1) - S i := by
  have h : i + 1 < n := by omega
  have hs : S i < S (i + 1) := hS i h
  omega

/-! ## 1. (L1) the run-span lemma — proved, pure combinatorics -/

/-- The window `v` of `s` gaps is tie-free: consecutive gaps differ.
    (On real templates this is discharged by local admissibility: a tie
    `S(i+1) - S i = S(i+2) - S(i+1)` is a 3-term arithmetic progression
    of primes.) -/
def IsTieFree (v : ℕ → ℕ) (s : ℕ) : Prop :=
  ∀ j : ℕ, j + 1 < s → v j ≠ v (j + 1)

/-- No interior strict peak in the window: for every interior index `j`,
    `v j` does not strictly exceed both neighbours. -/
def NoStrictPeak (v : ℕ → ℕ) (s : ℕ) : Prop :=
  ∀ j : ℕ, 0 < j → j + 1 < s → ¬ (v (j - 1) < v j ∧ v (j + 1) < v j)

/-- Every gap of the window is even. -/
def AllEven (v : ℕ → ℕ) (s : ℕ) : Prop :=
  ∀ j : ℕ, j < s → Even (v j)

/-- Every gap of the window is positive. -/
def AllPos (v : ℕ → ℕ) (s : ℕ) : Prop :=
  ∀ j : ℕ, j < s → 0 < v j

/-- V-shape decomposition: a tie-free peak-free window is strictly
    decreasing up to a valley `d` and strictly increasing after it. -/
theorem vshape_decomp (v : ℕ → ℕ) (s : ℕ)
    (htie : IsTieFree v s) (hnp : NoStrictPeak v s) :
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

/-- `∑_{j<s} 2(j+1) = s(s+1)`. -/
lemma sum_two_mul_succ (s : ℕ) :
    (∑ j ∈ Finset.range s, 2 * (j + 1)) = s * (s + 1) := by
  induction s with
  | zero => simp
  | succ s ih =>
    rw [Finset.sum_range_succ, ih]
    ring

/-- A pointwise lower bound transfers to sums. -/
lemma two_mul_succ_le_sum (v : ℕ → ℕ) (s : ℕ)
    (h : ∀ j : ℕ, j < s → 2 * (j + 1) ≤ v j) :
    s * (s + 1) ≤ ∑ j ∈ Finset.range s, v j := by
  have hsum := Finset.sum_le_sum (fun j hj => h j (Finset.mem_range.mp hj))
  rw [sum_two_mul_succ s] at hsum
  exact hsum

/-- A strictly increasing run of `s` even positive gaps has sum ≥ s(s+1). -/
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

/-- A strictly decreasing run of `s` even positive gaps has sum ≥ s(s+1). -/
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

/-- A strictly monotone (either direction) run of `s` even positive gaps
    has span ≥ s(s+1) ≥ s²/2 + s: the monotone case of L1. -/
theorem monotone_run_span (v : ℕ → ℕ) (s : ℕ)
    (hmono : (∀ j : ℕ, j + 1 < s → v j < v (j + 1)) ∨
      (∀ j : ℕ, j + 1 < s → v (j + 1) < v j))
    (heven : ∀ j : ℕ, j < s → Even (v j))
    (hpos : ∀ j : ℕ, j < s → 0 < v j) :
    s * (s + 1) ≤ ∑ j ∈ Finset.range s, v j := by
  rcases hmono with h | h
  · exact incr_even_run_span v s h heven hpos
  · exact decr_even_run_span v s h heven hpos

/-- (L1, exact finite form) a tie-free peak-free window of `s` even
    positive gaps satisfies `s² + 2s ≤ 2·span`, i.e. span ≥ s²/2 + s;
    the bound comes from the V-shape decomposition (`vshape_decomp`) into
    two monotone arms, each carrying a distinct set of even positive gaps,
    and the balanced V attains the shape. -/
theorem runSpan_two_mul (v : ℕ → ℕ) (s : ℕ)
    (htie : IsTieFree v s) (hnp : NoStrictPeak v s)
    (heven : AllEven v s) (hpos : AllPos v s) :
    s * s + 2 * s ≤ 2 * (∑ j ∈ Finset.range s, v j) := by
  rcases vshape_decomp v s htie hnp with ⟨d, hdle, hdecr, hincr⟩
  have hleft : d * (d + 1) ≤ ∑ j ∈ Finset.range d, v j := by
    have hdecr' : ∀ j : ℕ, j + 1 < d → v (j + 1) < v j := by
      intro j hj
      exact hdecr j (by omega) (by omega)
    have heven' : ∀ j : ℕ, j < d → Even (v j) := fun j hj => heven j (by omega)
    have hpos' : ∀ j : ℕ, j < d → 0 < v j := fun j hj => hpos j (by omega)
    exact decr_even_run_span v d hdecr' heven' hpos'
  have hright : (s - d) * ((s - d) + 1) ≤ ∑ j ∈ Finset.range (s - d), v (d + j) := by
    have hincr' : ∀ j : ℕ, j + 1 < s - d → v (d + j) < v (d + (j + 1)) := by
      intro j hj
      have h := hincr (d + j) (by omega) (by omega)
      have hshift : d + (j + 1) = d + j + 1 := by omega
      simpa [hshift] using h
    have heven' : ∀ j : ℕ, j < s - d → Even (v (d + j)) := fun j hj =>
      heven (d + j) (by omega)
    have hpos' : ∀ j : ℕ, j < s - d → 0 < v (d + j) := fun j hj =>
      hpos (d + j) (by omega)
    exact incr_even_run_span (fun j => v (d + j)) (s - d) hincr' heven' hpos'
  have hsplit : (∑ j ∈ Finset.range s, v j) =
      (∑ j ∈ Finset.range d, v j) + (∑ j ∈ Finset.range (s - d), v (d + j)) := by
    have h := (Finset.sum_range_add (fun i => v i) d (s - d)).symm
    have hsd : d + (s - d) = s := by omega
    rw [hsd] at h
    exact h.symm
  have hsum : d * (d + 1) + (s - d) * ((s - d) + 1) ≤ ∑ j ∈ Finset.range s, v j := by
    rw [hsplit]
    omega
  have hf : s * s + 2 * s ≤ 2 * (d * (d + 1) + (s - d) * ((s - d) + 1)) := by
    have hz : (s : ℤ) * (s : ℤ) + 2 * (s : ℤ) ≤
        2 * ((d : ℤ) * ((d : ℤ) + 1) + ((s : ℤ) - (d : ℤ)) * (((s : ℤ) - (d : ℤ)) + 1)) := by
      have hsd : (s : ℤ) = (d : ℤ) + ((s : ℤ) - (d : ℤ)) := by omega
      nlinarith [hsd, sq_nonneg ((d : ℤ) - ((s : ℤ) - (d : ℤ)))]
    have hcast : ((s * s + 2 * s : ℕ) : ℤ) ≤
        ((2 * (d * (d + 1) + (s - d) * ((s - d) + 1)) : ℕ) : ℤ) := by
      have hsubz : ((s - d : ℕ) : ℤ) = (s : ℤ) - (d : ℤ) :=
        Nat.cast_sub (R := ℤ) hdle
      simpa [Nat.cast_add, Nat.cast_mul, hsubz] using hz
    exact_mod_cast hcast
  have hmul : 2 * (d * (d + 1) + (s - d) * ((s - d) + 1)) ≤
      2 * (∑ j ∈ Finset.range s, v j) := Nat.mul_le_mul_left 2 hsum
  omega

/-- (L1) the run length is bounded by √(2·span). -/
theorem runSpan_sqrt (v : ℕ → ℕ) (s span : ℕ)
    (htie : IsTieFree v s) (hnp : NoStrictPeak v s)
    (heven : AllEven v s) (hpos : AllPos v s)
    (hspan : (∑ j ∈ Finset.range s, v j) ≤ span) :
    s ≤ Nat.sqrt (2 * span) := by
  have h1 := runSpan_two_mul v s htie hnp heven hpos
  have h2 : 2 * (∑ j ∈ Finset.range s, v j) ≤ 2 * span := Nat.mul_le_mul_left 2 hspan
  have hsq : s * s ≤ 2 * span := by
    have h3 : s * s ≤ s * s + 2 * s := by omega
    omega
  exact (Nat.le_sqrt).mpr hsq

/-- (L1) the run's excess `s - 3` is ≤ √(2·span). -/
theorem runSpan_excess (v : ℕ → ℕ) (s span : ℕ)
    (htie : IsTieFree v s) (hnp : NoStrictPeak v s)
    (heven : AllEven v s) (hpos : AllPos v s)
    (hspan : (∑ j ∈ Finset.range s, v j) ≤ span) :
    s - 3 ≤ Nat.sqrt (2 * span) := by
  have h := runSpan_sqrt v s span htie hnp heven hpos hspan
  omega

/-- (L1) the run's contribution to E, namely `(s−3)₊`, is ≤ √(2·span):
    this is the R ≤ 1 case of the lower wall, unconditionally. -/
theorem runSpan_excessMax (v : ℕ → ℕ) (s span : ℕ)
    (htie : IsTieFree v s) (hnp : NoStrictPeak v s)
    (heven : AllEven v s) (hpos : AllPos v s)
    (hspan : (∑ j ∈ Finset.range s, v j) ≤ span) :
    Nat.max (s - 3) 0 ≤ Nat.sqrt (2 * span) := by
  by_cases h3 : 3 ≤ s
  · have h := runSpan_excess v s span htie hnp heven hpos hspan
    have hmax : Nat.max (s - 3) 0 = s - 3 :=
      Nat.max_eq_left (by omega : 0 ≤ s - 3)
    rw [hmax]
    exact h
  · have hmax : Nat.max (s - 3) 0 = 0 :=
      Nat.max_eq_right (by omega : s - 3 ≤ 0)
    rw [hmax]
    exact Nat.zero_le (Nat.sqrt (2 * span))

/-- (L1, report form) span ≥ s²/2 + s. -/
theorem runSpan_lower_half (v : ℕ → ℕ) (s span : ℕ)
    (htie : IsTieFree v s) (hnp : NoStrictPeak v s)
    (heven : AllEven v s) (hpos : AllPos v s)
    (hspan : (∑ j ∈ Finset.range s, v j) ≤ span) :
    s * s / 2 + s ≤ span := by
  have h1 := runSpan_two_mul v s htie hnp heven hpos
  have h2 : 2 * (∑ j ∈ Finset.range s, v j) ≤ 2 * span := Nat.mul_le_mul_left 2 hspan
  have h3 : s * s + 2 * s ≤ 2 * span := by omega
  have h4 : (s * s + 2 * s) / 2 ≤ span := by
    have h4' : (s * s + 2 * s) / 2 ≤ 2 * span / 2 := Nat.div_le_div_right h3
    rw [Nat.mul_div_right span (by norm_num : 0 < 2)] at h4'
    exact h4'
  have h5 : (s * s + 2 * s) / 2 = s * s / 2 + s := by
    simpa [Nat.mul_comm] using
      (Nat.add_mul_div_left (s * s) s (by norm_num : 0 < 2))
  omega

/-- (L1 over S) the same run-span bound for a window of `s` gaps of a
    template `S` starting at gap index `i`; the local hypotheses are stated
    directly in terms of the gaps `S (i+j+1) - S (i+j)`. -/
theorem runSpan_S (S : ℕ → ℕ) (i s span : ℕ)
    (htie : ∀ j : ℕ, j + 1 < s →
      S (i + j + 1) - S (i + j) ≠ S (i + j + 2) - S (i + j + 1))
    (hnp : ∀ j : ℕ, 0 < j → j + 1 < s →
      ¬ ((S (i + j) - S (i + j - 1) < S (i + j + 1) - S (i + j)) ∧
         (S (i + j + 2) - S (i + j + 1) < S (i + j + 1) - S (i + j))))
    (heven : ∀ j : ℕ, j < s → Even (S (i + j + 1) - S (i + j)))
    (hpos : ∀ j : ℕ, j < s → 0 < S (i + j + 1) - S (i + j))
    (hspan : (∑ j ∈ Finset.range s, (S (i + j + 1) - S (i + j))) ≤ span) :
    s * s + 2 * s ≤ 2 * span := by
  let v : ℕ → ℕ := fun j => S (i + j + 1) - S (i + j)
  have htie' : IsTieFree v s := by
    intro j hj h
    have h' := htie j hj
    have h1 : i + (j + 1) + 1 = i + j + 2 := by omega
    have h2 : i + (j + 1) = i + j + 1 := by omega
    exact h' (by simpa [v, h1, h2] using h)
  have hnp' : NoStrictPeak v s := by
    intro j hj0 hj1 h
    have h' := hnp j hj0 hj1
    have hsub1 : i + (j - 1) + 1 = i + j := by omega
    have hsub2 : i + (j - 1) = i + j - 1 := by omega
    have hsub3 : i + (j + 1) + 1 = i + j + 2 := by omega
    have hsub4 : i + (j + 1) = i + j + 1 := by omega
    exact h' (by
      dsimp only [v] at h
      rw [hsub1, hsub2, hsub3, hsub4] at h
      exact h)
  have heven' : AllEven v s := by
    intro j hj
    exact heven j hj
  have hpos' : AllPos v s := by
    intro j hj
    exact hpos j hj
  have h1 := runSpan_two_mul v s htie' hnp' heven' hpos'
  have h2 : 2 * (∑ j ∈ Finset.range s, v j) ≤ 2 * span := by
    have hsum : (∑ j ∈ Finset.range s, v j) ≤ span := by
      simpa [v] using hspan
    exact Nat.mul_le_mul_left 2 hsum
  omega

/-- (L1 over S, sqrt form) the window length is bounded by √(2·span). -/
theorem runSqrt_S (S : ℕ → ℕ) (i s span : ℕ)
    (htie : ∀ j : ℕ, j + 1 < s →
      S (i + j + 1) - S (i + j) ≠ S (i + j + 2) - S (i + j + 1))
    (hnp : ∀ j : ℕ, 0 < j → j + 1 < s →
      ¬ ((S (i + j) - S (i + j - 1) < S (i + j + 1) - S (i + j)) ∧
         (S (i + j + 2) - S (i + j + 1) < S (i + j + 1) - S (i + j))))
    (heven : ∀ j : ℕ, j < s → Even (S (i + j + 1) - S (i + j)))
    (hpos : ∀ j : ℕ, j < s → 0 < S (i + j + 1) - S (i + j))
    (hspan : (∑ j ∈ Finset.range s, (S (i + j + 1) - S (i + j))) ≤ span) :
    s ≤ Nat.sqrt (2 * span) := by
  have h1 := runSpan_S S i s span htie hnp heven hpos hspan
  have hsq : s * s ≤ 2 * span := by omega
  exact (Nat.le_sqrt).mpr hsq

/-! ## 2. (L2) + the packaged lower-wall hypothesis H_lwall -/

/-- `HLwall g span C` — the lower-wall hypothesis (REPORT.md §3), the
    packaged L1+L2 closure of the E-knapsack in exact finite form
      `E ≤ √(2·span) + C`
    (the report's `E ≤ √(2·span)·(1+o(1))` with the additive constant made
    explicit).  Here `g` is the gap list of a template, `span` its span,
    and `E = PeakReduce.EOfGaps g = Σᵣ (ℓᵣ−3)₊` over the maximal runs of
    consecutive non-peak interior positions, of lengths ℓᵣ.

    Justification per REPORT.md §3:
    * R ≤ 1: L1 alone gives it, unconditionally, at the window level —
      `runSpan_excessMax` shows `(s−3)₊ ≤ √(2·w)` for a tie-free peak-free
      window of `s` even positive gaps with window span `w`.
    * R ≥ 2: L2 (the separator lemma) — in a locally admissible template
      the inter-run separators force `span ≥ P(2R) − O(Rℓ²)` (P = primorial;
      the multi-block congruence-death argument of REPORT.md §1 with exact
      IMPOSSIBLE witnesses) — combines with L1's per-run ℓᵣ²/2 into the
      same √(2·span) shape.  L2 is number theory and is not formalized in
      this file; the global bridge from maximal runs of the peak-indicator
      list to tie-free even positive windows is likewise taken as part of
      the hypothesis (on real templates it is discharged by local
      admissibility: ties are 3-term arithmetic progressions of primes,
      gaps are even and positive, and the template is palindromic). -/
def HLwall (g : List ℕ) (span C : ℕ) : Prop :=
  PeakReduce.EOfGaps g ≤ Nat.sqrt (2 * span) + C

/-- (THM, list level) from `HLwall` (`E ≤ √(2·span)+C`) and the margin
    `5·√(2·span) + (5C+30) ≤ n` one gets `n ≤ 5·m`; this is the pure
    combination with `PeakReduce.lower_sufficient`
    (`5·E + 30 ≤ n → n ≤ 5·m`). -/
theorem lowerWall_list (g : List ℕ) (span C : ℕ)
    (H_lwall : PeakReduce.EOfGaps g ≤ Nat.sqrt (2 * span) + C) :
    5 * Nat.sqrt (2 * span) + (5 * C + 30) ≤ PeakReduce.nOf g →
      PeakReduce.nOf g ≤ 5 * PeakReduce.mOfGaps g := by
  intro h
  have hE : 5 * PeakReduce.EOfGaps g + 30 ≤ PeakReduce.nOf g := by
    have h1 : 5 * PeakReduce.EOfGaps g + 30 ≤
        5 * (Nat.sqrt (2 * span) + C) + 30 := by omega
    have h2 : 5 * (Nat.sqrt (2 * span) + C) + 30 =
        5 * Nat.sqrt (2 * span) + (5 * C + 30) := by omega
    omega
  exact PeakReduce.lower_sufficient g hE

/-! ## 3. (THM) conditional lower-wall closure over an index-parametrized S -/

/-- (THM, conditional, general C) the exact finite form of REPORT.md §3:
    under `HLwall` with constant `C`,
    `5·√(2·span) + (5C + 30) ≤ n` implies `n ≤ 5·m`. -/
theorem wallClosure_conditional (S : ℕ → ℕ) (n C : ℕ)
    (hS : ∀ i : ℕ, i + 1 < n → S i < S (i + 1))
    (hn : 4 ≤ n)
    (H_lwall : HLwall (PeakReduce.gapList S n) (spanOfS S n) C) :
    5 * Nat.sqrt (2 * spanOfS S n) + (5 * C + 30) ≤ n →
      n ≤ 5 * PeakReduce.mOfGaps (PeakReduce.gapList S n) := by
  intro hsqrt
  have hE : 5 * PeakReduce.EOfGaps (PeakReduce.gapList S n) + 30 ≤ n := by
    unfold HLwall at H_lwall
    have h1 : 5 * PeakReduce.EOfGaps (PeakReduce.gapList S n) + 30 ≤
        5 * (Nat.sqrt (2 * spanOfS S n) + C) + 30 := by omega
    have h2 : 5 * (Nat.sqrt (2 * spanOfS S n) + C) + 30 =
        5 * Nat.sqrt (2 * spanOfS S n) + (5 * C + 30) := by omega
    omega
  exact PeakReduce.lower_sufficient_S S n hS hn hE

/-- (THM, report form C = 0) `5·√(2·span) + 30 ≤ n → n ≤ 5·m`. -/
theorem wallClosure (S : ℕ → ℕ) (n : ℕ)
    (hS : ∀ i : ℕ, i + 1 < n → S i < S (i + 1))
    (hn : 4 ≤ n)
    (H_lwall : HLwall (PeakReduce.gapList S n) (spanOfS S n) 0) :
    5 * Nat.sqrt (2 * spanOfS S n) + 30 ≤ n →
      n ≤ 5 * PeakReduce.mOfGaps (PeakReduce.gapList S n) := by
  intro h
  have h' : 5 * Nat.sqrt (2 * spanOfS S n) + (5 * 0 + 30) ≤ n := by
    simpa using h
  exact wallClosure_conditional S n 0 hS hn H_lwall h'

/-- (THM, span-budget form) if the template span fits in `N` (in the
    Goldbach application `N` is the even bound with span ≤ N−6), then
    `5·√(2·N) + 30 ≤ n → n ≤ 5·m`. -/
theorem wallClosure_spanBudget (S : ℕ → ℕ) (n N : ℕ)
    (hS : ∀ i : ℕ, i + 1 < n → S i < S (i + 1))
    (hn : 4 ≤ n)
    (hspan : spanOfS S n ≤ N)
    (H_lwall : HLwall (PeakReduce.gapList S n) (spanOfS S n) 0) :
    5 * Nat.sqrt (2 * N) + 30 ≤ n →
      n ≤ 5 * PeakReduce.mOfGaps (PeakReduce.gapList S n) := by
  intro h
  refine (wallClosure S n hS hn H_lwall) ?_
  have hsq : Nat.sqrt (2 * spanOfS S n) ≤ Nat.sqrt (2 * N) :=
    Nat.sqrt_le_sqrt (by omega : 2 * spanOfS S n ≤ 2 * N)
  omega

/-- (THM, S-coordinates) the same closure with the span written as
    `S (n-1) - S 0` (the template's true coordinate span). -/
theorem wallClosure_sub (S : ℕ → ℕ) (n : ℕ)
    (hS : ∀ i : ℕ, i + 1 < n → S i < S (i + 1))
    (hn : 4 ≤ n)
    (H_lwall : HLwall (PeakReduce.gapList S n) (S (n - 1) - S 0) 0) :
    5 * Nat.sqrt (2 * (S (n - 1) - S 0)) + 30 ≤ n →
      n ≤ 5 * PeakReduce.mOfGaps (PeakReduce.gapList S n) := by
  intro h
  have hs : spanOfS S n = S (n - 1) - S 0 := spanOfS_eq_sub S n hS
  have H' : HLwall (PeakReduce.gapList S n) (spanOfS S n) 0 := by
    simpa [HLwall, hs] using H_lwall
  have h' : 5 * Nat.sqrt (2 * spanOfS S n) + 30 ≤ n := by
    simpa [hs] using h
  exact wallClosure S n hS hn H' h'

end KnapsackLowerWall
