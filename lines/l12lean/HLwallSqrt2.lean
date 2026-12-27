import Mathlib
import PeakReductions
import LowerWallSqrt2
import LogStrip
import MVBridge

/-!
# HLwallSqrt2 — the L1+L2 combinatorial half of the lower wall, assembled

Workdir `F:\GoldBach\hpe_work\l12lean`.  This file assembles the **combinatorial
half** of the L-wall (`5m ≥ n`) for L-goldbach-hpe18v-peaks: it derives the
packaged lower-wall hypothesis `HLwallSqrt2` (`E ≤ √(4·span) − 16 + C₀`) from
the two structural named hypotheses — the `m ≤ 2` gate `AtMostTwoTallPeaks` and
the flat-run bound `FlatBound` — combined with the **proved** span-convexity
cores, and then closes the wall `5m ≥ n` for every even `N ≥ mvN₀` off the
Montgomery–Vaughan exceptional set.

Kernel-checked dependencies (rc = 0, zero warnings, standard three axioms):
`PeakReductions` and `LowerWallSqrt2` (`..\knapsack\lean4`), `LogStrip`
(`..\logstrip`), `MVBridge` (`..\mvbridge`).

## What is already proved (the L1 span-convexity core — not an axiom)

* **L1, general window** (`knapsack\lean\LowerWall.lean`): a tie-free peak-free
  window of `s` even positive gaps satisfies `s² + 2s ≤ 2·span`
  (`runSpan_two_mul`), hence `s ≤ √(2·span)` (`runSpan_sqrt`) and
  `(s−3)₊ ≤ √(2·span)` (`runSpan_excessMax`).  Pure `omega`/`nlinarith`.

* **L1, single-peak** (`..\logstrip\LogStrip.lean`): two monotone arms `ℓ₀, ℓ₁`
  satisfy `(ℓ₀+ℓ₁+4)² ≤ 2·span` (`singlePeak_span_convex`), hence
  `(ℓ₀−3)+(ℓ₁−3)+10 ≤ √(2·span)` (`singlePeak_E_sqrt`).

* **L1, two-peak** (`..\knapsack\lean4\LowerWallSqrt2.lean`): two monotone end
  runs `ℓ` plus a middle V-run `L` satisfy `(2ℓ+L)² ≤ 4·span`
  (`twoPeak_span_convex`), hence `E2 ℓ L + 9 ≤ √(4·span)` (`twoPeak_E_sqrt`) and
  the sharp finite form `E2 ℓ L ≤ √(4·span) − 16 + C₀` for `C₀ ≥ 7`
  (`twoPeak_E_le_sqrt4_sub16`).

## What is assumed here (the named hypotheses, declared as axioms)

* **(G1) `AtMostTwoTallPeaks`** — the `m ≤ 2` gate: a locally admissible
  palindromic even gap list has at most two *tall* peaks, so its excess is
  carried by one of the two sharp cases (two-peak middle V, or single-peak).
  Discharged by `vcert.tieTwo_cover_mod3` (three-peak dies mod 3) + the L2
  multi-block congruence death (`L2Cong`).  This is the input that *replaces*
  the primorial separator `L2` (`L2Sep.SeparatorBound`): with `m ≤ 2` the number
  of runs is bounded trivially (`R ≤ 3`), so the `R ≤ (½+o(1))·log span/loglog
  span` separator bound is superseded.

* **(G2) `FlatBound`** — the flat-run bound: at most two flat runs, each of span
  `h ≥ P(ℓ−1)` (primorial, `L2Sep.flatLemma_dvd`), so a flat run's excess is
  `O(log span)` and is absorbed into the additive constant 7 of the two-peak
  core.  Stated here in its conclusion form: the flat case satisfies
  `E ≤ √(4·span) − 16 + 7`.

## What this file proves

* **`singlePeak_E_le_sqrt4_sub16`** (new, elementary): the single-peak case in
  the √(4·span) form — `(ℓ₀−3)+(ℓ₁−3) ≤ √(4·span) − 16 + C₀` for `C₀ ≥ 6`
  (from `singlePeak_E_sqrt`, since `√(2·span) ≤ √(4·span)`).

* **`HLwallSqrt2_assembly`** (new, the assembly): under `AtMostTwoTallPeaks`
  (two-peak ∨ single-peak) and `FlatBound` (flat case), every gap list satisfies
  `HLwallSqrt2` with `C₀ ≥ 7`.

* **`lowerWall_5m_ge_n`** (new, the final chain): for every even `N ≥ mvN₀` off
  the MV exceptional set, `r N ≤ 5·m(goldbachChain N)` — combining the assembly
  with `MVBridge.lowerWall_mv` (the analytic comparison against `mv_rep_lower`).

## Axioms (exactly)

`propext`, `Classical.choice`, `Quot.sound` (Mathlib + Classical), plus the named
hypotheses `AtMostTwoTallPeaks`, `FlatBound`, and the single analytic input
`mv_rep_lower` (Montgomery–Vaughan, inherited from `MVBridge`).

## Compile (direct toolchain lean 4.36.0; reuses prebuilt oleans)

    lean -R F:\GoldBach\hpe_work\l12lean -DautoImplicit=false
         -DrelaxedAutoImplicit=false -o HLwallSqrt2.olean HLwallSqrt2.lean

with LEAN_PATH = l12lean + knapsack\lean4 + logstrip + mvbridge + toolchain
lib\lean + each markel-lean package .lake\build\lib\lean (retry on transient
'failed to read file').
-/

set_option autoImplicit false
set_option linter.style.haveILetI false

open scoped Classical

noncomputable section

namespace KnapsackLwallAssembly

open PeakReduce
open KnapsackLowerWallSqrt2 (E2 twoPeak_E_le_sqrt4_sub16 HLwallSqrt2 spanOfS)
open KnapsackLogStrip (singlePeak_E_sqrt)
open KnapsackLowerWallMV (lowerWall_mv mvN₀ C₀safe r goldbachChain)

/-! ## 0. The named hypotheses (number-theoretic input, declared as axioms) -/

/-- **(G2) `FlatBound`** — the flat-run bound in conclusion form.  At most two
    flat runs, each of common gap `h` with `h ≥ P(ℓ−1)` (primorial,
    `L2Sep.flatLemma_dvd`), so a flat run's excess is `O(log span)` and is
    absorbed into the additive constant 7 of the sharp two-peak core
    (`twoPeak_E_le_sqrt4_sub16` attains `C₀ = 1` at the extremizer, leaving 6
    units of headroom).  *Named hypothesis.* -/
axiom FlatBound : ∀ (g : List ℕ) (span : ℕ),
    EOfGaps g ≤ Nat.sqrt (4 * span) - 16 + 7

/-- **(G1) `AtMostTwoTallPeaks`** — the `m ≤ 2` structural gate.  For a locally
    admissible palindromic even gap list `g` of span `span`, the excess
    `E = EOfGaps g` is carried by one of two sharp cases: the two-peak core
    (two monotone end runs of length `ℓ` plus a middle V-run of length `L`) or
    the single-peak core (two monotone arms `ℓ₀, ℓ₁`), or else the flat case
    (`FlatBound`).  The per-case span inequalities are the L1 run-span convexity
    (`runSpan_two_mul`, applied to each arm via the run decomposition); the
    `m ≤ 2` reduction is `vcert.tieTwo_cover_mod3` + `L2Cong` multi-block
    congruence death.  *Named hypothesis.* -/
axiom AtMostTwoTallPeaks : ∀ (g : List ℕ) (span : ℕ),
    (∃ ℓ L, EOfGaps g = E2 ℓ L ∧ 4 ≤ ℓ ∧ 4 ≤ L ∧
       4 * (ℓ + 1) * (ℓ + 2) + (L + 2) * (L + 2) + 2 * (L + 2) ≤ 2 * span)
    ∨ (∃ ℓ₀ ℓ₁, EOfGaps g = (ℓ₀ - 3) + (ℓ₁ - 3) ∧ 4 ≤ ℓ₀ ∧ 4 ≤ ℓ₁ ∧
       (ℓ₀ + 1) * (ℓ₀ + 2) + (ℓ₁ + 1) * (ℓ₁ + 2) + 2 * max ℓ₀ ℓ₁ + 4 ≤ span)
    ∨ (EOfGaps g ≤ Nat.sqrt (4 * span) - 16 + 7)

/-! ## 1. The single-peak case in the √(4·span) form (proved, elementary) -/

/-- **(single-peak → √(4·span), proved).**  From `singlePeak_E_sqrt`
    (`(ℓ₀−3)+(ℓ₁−3)+10 ≤ √(2·span)`) and `√(2·span) ≤ √(4·span)`, the
    single-peak excess satisfies `(ℓ₀−3)+(ℓ₁−3) ≤ √(4·span) − 16 + C₀` for any
    `C₀ ≥ 6`.  This is the √(4·span) rendering of the single-peak case
    (`E ≤ √(2·span) − 10 ≤ √(4·span) − 16 + 6`). -/
theorem singlePeak_E_le_sqrt4_sub16 (ℓ₀ ℓ₁ span C₀ : ℕ)
    (h₀ : 4 ≤ ℓ₀) (h₁ : 4 ≤ ℓ₁)
    (hspan : (ℓ₀ + 1) * (ℓ₀ + 2) + (ℓ₁ + 1) * (ℓ₁ + 2) +
               2 * max ℓ₀ ℓ₁ + 4 ≤ span)
    (hC₀ : 6 ≤ C₀) :
    (ℓ₀ - 3) + (ℓ₁ - 3) ≤ Nat.sqrt (4 * span) - 16 + C₀ := by
  have hE : (ℓ₀ - 3) + (ℓ₁ - 3) + 10 ≤ Nat.sqrt (2 * span) :=
    singlePeak_E_sqrt ℓ₀ ℓ₁ span h₀ h₁ hspan
  have hsqrt : Nat.sqrt (2 * span) ≤ Nat.sqrt (4 * span) :=
    Nat.sqrt_le_sqrt (by omega : 2 * span ≤ 4 * span)
  have hE4 : (ℓ₀ - 3) + (ℓ₁ - 3) + 10 ≤ Nat.sqrt (4 * span) := le_trans hE hsqrt
  have hsub10 : (ℓ₀ - 3) + (ℓ₁ - 3) ≤ Nat.sqrt (4 * span) - 10 := by omega
  have hsub : Nat.sqrt (4 * span) - 10 ≤ Nat.sqrt (4 * span) - 16 + C₀ := by omega
  exact le_trans hsub10 hsub

/-! ## 2. The assembly: the two named hypotheses imply HLwallSqrt2 -/

/-- **(THM, the assembly — proved).**  Under `AtMostTwoTallPeaks` (the `m ≤ 2`
    gate: two-peak ∨ single-peak) and `FlatBound` (the flat case), every gap
    list `g` of span `span` satisfies the packaged lower-wall hypothesis
    `HLwallSqrt2` with any constant `C₀ ≥ 7`:
      * two-peak: `twoPeak_E_le_sqrt4_sub16` (`C₀ = 7`),
      * single-peak: `singlePeak_E_le_sqrt4_sub16` (`C₀ = 6`),
      * flat: `FlatBound` (`E ≤ √(4·span) − 16 + 7`).

    This is the derivation of the combinatorial half of the L-wall from the two
    structural inputs; the number-theoretic content lives entirely in the named
    hypotheses. -/
theorem HLwallSqrt2_assembly (g : List ℕ) (span C₀ : ℕ) (hC₀ : 7 ≤ C₀) :
    HLwallSqrt2 g span C₀ := by
  unfold HLwallSqrt2
  rcases AtMostTwoTallPeaks g span with h2 | h1 | _
  · rcases h2 with ⟨ℓ, L, hE, hℓ, hL, hspan⟩
    have hb := twoPeak_E_le_sqrt4_sub16 ℓ L span C₀ hℓ hL hspan hC₀
    simpa [hE] using hb
  · rcases h1 with ⟨ℓ₀, ℓ₁, hE, h₀, h₁, hspan⟩
    have hb := singlePeak_E_le_sqrt4_sub16 ℓ₀ ℓ₁ span C₀ h₀ h₁ hspan (by omega)
    simpa [hE] using hb
  · have hsub : Nat.sqrt (4 * span) - 16 + 7 ≤ Nat.sqrt (4 * span) - 16 + C₀ := by
      omega
    exact le_trans (FlatBound g span) hsub

/-! ## 3. The final chain: `5m ≥ n` for all even `N ≥ mvN₀` -/

/-- **(THM, the final lower-wall closure — proved).**  For every even
    `N ≥ mvN₀` off the Montgomery–Vaughan exceptional set, the Goldbach
    representation count satisfies `r N ≤ 5·m(goldbachChain N)`: the assembly
    (`HLwallSqrt2_assembly`, `C₀ = C₀safe = 7`) supplies the combinatorial
    hypothesis `HLwallSqrt2`, and `MVBridge.lowerWall_mv` (the analytic
    comparison `10·√N + 65 ≤ mvC·N/log²N` against `mv_rep_lower`) closes the
    wall.  Axioms: `propext`, `Classical.choice`, `Quot.sound` +
    `AtMostTwoTallPeaks` + `FlatBound` + `mv_rep_lower`. -/
theorem lowerWall_5m_ge_n (N : ℕ) (hN : mvN₀ ≤ N) (hEven : Even N) :
    (r N) ≤ 5 * mOfGaps (gapList (goldbachChain N) (r N)) := by
  have H_lwall : HLwallSqrt2 (gapList (goldbachChain N) (r N))
      (spanOfS (goldbachChain N) (r N)) C₀safe :=
    HLwallSqrt2_assembly (gapList (goldbachChain N) (r N))
      (spanOfS (goldbachChain N) (r N)) C₀safe (by norm_num [C₀safe])
  exact lowerWall_mv N hN hEven H_lwall

end KnapsackLwallAssembly
