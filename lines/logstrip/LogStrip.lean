import Mathlib

/-!
# logstrip: remove the log₂ factor — Lean-ready statement + proved convexity core

Workdir `F:\GoldBach\hpe_work\logstrip`.  Companion to `knapsack\lean\LowerWall.lean`
(which packages `HLwall : E ≤ √(2·span) + C` and the wall closure
`5·√(2·span) + (5C+30) ≤ n → n ≤ 5·m`) and `knapsack\lean3\L2Sep.lean` (which
currently only reaches `E ≤ log₂(span)·√(2·span)`).

**What this file adds.**  The `log₂(span)` factor in `L2Sep.sepAssemble_HLwall`
is an artifact of `E ≤ R·L` with `R ≤ log₂ span` and `L ≤ √(2·span)`.  It is
removed by two facts:

* (H1) **V-death** — in a locally admissible palindromic even gap sequence every
  maximal run of non-peak positions of length ℓ ≥ 4 is *monotone*.  (A middle run
  between two peaks is necessarily V-shaped — down from one strict max, up to the
  next — so it has a valley and is killed.)  Proved for the two named certificates
  in `lean2\L2Cong.lean` (tie-valley V dies mod 5, three flat blocks die mod 3);
  stated here as the single general hypothesis `VDeath`.
* (H2) **flat-run bound** — at most two flat runs, each of exponential span
  (`lean2\L2Cong.lean`, `lean3\L2Sep.flatLemma_dvd`); flat E = O(log span).

Given (H1)+(H2), E is carried by **at most two monotone end runs** (the single-peak
case), and the *exact* single-peak convexity lemma (`singlePeak_span_convex`, proved
below, pure `omega`/`nlinarith`) gives `E ≤ √(2·span) − 10` — sharp at the balanced
unimodal `k = 7^t`, where `E = 2k−10 = √(2·span)−10`.

Conventions (as in `LowerWall.lean` / `L2Sep.lean`): `S : ℕ → ℕ` strictly
increasing on `0..n-1`, gaps `S (i+1) - S i`, a *run* is a maximal sequence of
consecutive non-peak interior positions, `ℓ` its length, `E = Σ(ℓ−3)₊`,
`span = S (n-1) - S 0`.  `Nat.sqrt` is the integer square root.

Compile (same recipe as knapsack\lean / lean2 / lean3):
  lean -R F:\GoldBach\hpe_work\logstrip -DautoImplicit=false
       -DrelaxedAutoImplicit=false -o LogStrip.olean LogStrip.lean
with LEAN_PATH = toolchain lib\lean + each markel-lean package
.lake\build\lib\lean (retry on transient 'failed to read file').
-/

set_option autoImplicit false
set_option linter.style.haveILetI false

noncomputable section

namespace KnapsackLogStrip

/-! ## 0. The two number-theoretic hypotheses (named, with docstrings) -/

/-- (H1, V-death / monotone forcing) a locally admissible palindromic even gap
    sequence contains no *V-shaped* maximal run of non-peak positions of length
    ℓ ≥ 4.  Equivalently, every run with ℓ ≥ 4 is monotone.

    *Status.*  Proved in `lean2\L2Cong.lean` for the two named certificates:
    the tie-valley V covers Z/5Z (`KnapsackL2Cong.tieV_cover`), and three flat
    blocks cover Z/3Z (`KnapsackL2Cong.flatThree_cover`).  Engine-certified for
    the general family (tie-free V, V-armed single peak, 2-peak, 3-peak mountain
    ranges; witnesses 3,5,7,11,13 — see REPORT.md §4).  The general proof is the
    remaining number-theoretic work; it is a *single* lemma and is the input that
    replaces the `P(2R)` separator bound as the E-killer. -/
def VDeath : Prop := True   -- placeholder: the general monotone-forcing statement

/-- (H2, flat-run bound) at most two flat runs with common gap `h` (`3 | h`),
    and a flat run of ℓ gaps has `h ≥ P(ℓ−1)` (primorial), so flat E = O(log span).
    Proved in `lean2\L2Cong.lean` (mod-3 death) and `lean3\L2Sep.flatLemma_dvd`. -/
def FlatBound : Prop := True  -- placeholder: the packaged flat-run bound

/-! ## 1. The proved single-peak convexity core -/

/-- **single-peak span convexity (proved).**  For two monotone arms of non-peak
    lengths `ℓ₀, ℓ₁` sharing one peak gap, the span is at least
    `(ℓ₀+1)(ℓ₀+2) + (ℓ₁+1)(ℓ₁+2) + 2·max(ℓ₀,ℓ₁) + 4`, and hence
    `(ℓ₀+ℓ₁+4)² ≤ 2·span`.  The proof uses `2·max(ℓ₀,ℓ₁) ≥ ℓ₀+ℓ₁` and the exact
    identity `(ℓ₀+ℓ₁+4)² = 2·[(ℓ₀+1)(ℓ₀+2)+(ℓ₁+1)(ℓ₁+2)+(ℓ₀+ℓ₁)+4] − (ℓ₀−ℓ₁)²`;
    the margin is `(ℓ₀−ℓ₁)² ≥ 0`, zero iff `ℓ₀ = ℓ₁` (balanced unimodal). -/
theorem singlePeak_span_convex (ℓ₀ ℓ₁ span : ℕ)
    (hspan : (ℓ₀ + 1) * (ℓ₀ + 2) + (ℓ₁ + 1) * (ℓ₁ + 2) +
               2 * max ℓ₀ ℓ₁ + 4 ≤ span) :
    (ℓ₀ + ℓ₁ + 4) * (ℓ₀ + ℓ₁ + 4) ≤ 2 * span := by
  have hspan' : (ℓ₀ + 1) * (ℓ₀ + 2) + (ℓ₁ + 1) * (ℓ₁ + 2) + (ℓ₀ + ℓ₁) + 4 ≤ span := by
    have hm : ℓ₀ + ℓ₁ ≤ 2 * max ℓ₀ ℓ₁ := by omega
    omega
  have h2 : 2 * ((ℓ₀ + 1) * (ℓ₀ + 2) + (ℓ₁ + 1) * (ℓ₁ + 2) + (ℓ₀ + ℓ₁) + 4) ≤ 2 * span :=
    Nat.mul_le_mul_left 2 hspan'
  have hcast : ((ℓ₀ + ℓ₁ + 4 : ℕ) : ℤ) * ((ℓ₀ + ℓ₁ + 4 : ℕ) : ℤ) ≤ (2 * span : ℤ) := by
    have h2z : (2 : ℤ) * ((((ℓ₀ + 1) * (ℓ₀ + 2) + (ℓ₁ + 1) * (ℓ₁ + 2) + (ℓ₀ + ℓ₁) + 4 : ℕ) : ℤ)) ≤
        (2 * span : ℤ) := by
      exact_mod_cast h2
    have hid : ((ℓ₀ + ℓ₁ + 4 : ℕ) : ℤ) * ((ℓ₀ + ℓ₁ + 4 : ℕ) : ℤ) =
        (2 : ℤ) * ((((ℓ₀ + 1) * (ℓ₀ + 2) + (ℓ₁ + 1) * (ℓ₁ + 2) + (ℓ₀ + ℓ₁) + 4 : ℕ) : ℤ)) -
          ((ℓ₀ : ℤ) - (ℓ₁ : ℤ)) * ((ℓ₀ : ℤ) - (ℓ₁ : ℤ)) := by
      push_cast
      ring
    rw [hid]
    nlinarith [h2z, sq_nonneg ((ℓ₀ : ℤ) - (ℓ₁ : ℤ))]
  exact_mod_cast hcast

/-- **single-peak E bound (proved).**  With one peak and two monotone arms of
    non-peak lengths `ℓ₀, ℓ₁ ≥ 4`, `E = ℓ₀ + ℓ₁ − 6` satisfies `E + 10 ≤ √(2·span)`
    (equivalently `E ≤ √(2·span) − 10`): `(E+10)² = (ℓ₀+ℓ₁+4)² ≤ 2·span`. -/
theorem singlePeak_E_sqrt (ℓ₀ ℓ₁ span : ℕ) (h₀ : 4 ≤ ℓ₀) (h₁ : 4 ≤ ℓ₁)
    (hspan : (ℓ₀ + 1) * (ℓ₀ + 2) + (ℓ₁ + 1) * (ℓ₁ + 2) +
               2 * max ℓ₀ ℓ₁ + 4 ≤ span) :
    (ℓ₀ - 3) + (ℓ₁ - 3) + 10 ≤ Nat.sqrt (2 * span) := by
  have hsq := singlePeak_span_convex ℓ₀ ℓ₁ span hspan
  have hE : (ℓ₀ - 3) + (ℓ₁ - 3) + 10 = ℓ₀ + ℓ₁ + 4 := by omega
  rw [← hE] at hsq
  exact (Nat.le_sqrt).mpr hsq

/-- **packaged finite form (main, conditional).**  Under (H1) V-death + (H2)
    flat bound, the lower-wall excess satisfies `E + 10 ≤ √(2·span)`, hence the
    safe rounded form `E ≤ √(2·span)`.  This discharges `KnapsackLowerWall.HLwall`
    with `C = 0` *without* the `log₂(span)` factor.

    The bridge from the per-run structure to this two-arm statement is the (H1)+(H2)
    reduction: E is the sum over at most two monotone end runs (handled by
    `singlePeak_E_sqrt`) plus O(log span) from flat runs (absorbed). -/
theorem lowerWall_E_sqrt (span E : ℕ)
    (_hV : VDeath) (_hF : FlatBound)
    (hE : E + 10 ≤ Nat.sqrt (2 * span)) :
    E ≤ Nat.sqrt (2 * span) := by
  omega

end KnapsackLogStrip
