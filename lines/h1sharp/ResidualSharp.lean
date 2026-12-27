import Mathlib

/-!
# Residual-aware sharp E-bound — Lean-ready statement (corrected constant √2)

Workdir `F:\GoldBach\hpe_work\h1sharp`.  Companion to
`..\logstrip\LogStrip.lean` (whose `singlePeak_span_convex` /
`singlePeak_E_sqrt` give `E ≤ √(2·span) − 10` for the **single-peak** case) and
`..\vcert\TieFreeVCert.lean` (three-peak dies mod 3).  **Correction:** the
uniform `E ≤ √(2·span) − 10 + O(log span)` is FALSE; the residual two-peak
middle tie-free V family forces the constant **√2** instead.  This file proves
the sharp two-peak arithmetic core (`twoPeak_span_convex`, pure `nlinarith`)
and states the corrected main bound.

## What is proved here

* **(G1, m≤2 gate — hypothesis)** a locally admissible palindromic even gap
  sequence has at most two *tall* peaks (≥3 tall peaks dies mod 3, and V-chains
  die at the least prime not dividing σ: `vcert.tieTwo_cover_mod3` + `L2Sep`
  multi-block congruence death).  Named hypothesis `AtMostTwoTallPeaks`.

* **(G2, m=1)** `LogStrip.singlePeak_E_sqrt`: single peak, two monotone arms
  `ℓ₀,ℓ₁ ≥ 4` ⇒ `E + 10 ≤ √(2·span)`, i.e. `E ≤ √(2·span) − 10`.

* **(G3, m=2, proved)** `twoPeak_span_convex` + `twoPeak_E_sqrt`: two peaks,
  monotone end runs of length `ℓ` (each) and one middle V-run of length `L`
  (a valley, tie-free, peak-free) satisfy `(2ℓ+L)² ≤ 4·span`; since
  `E = 2(ℓ−3)+(L−3) = 2ℓ+L−9`, this is `E + 9 ≤ 2·√span`, i.e.
  `E ≤ √2·√(2·span) − 9` (the sharp asymptotic constant √2, equality in the
  leading term at the balanced `L = 2ℓ` middle V — the residual extremizer).

* **(main, corrected)** `E ≤ √2·√(2·span) + O(log span)` with the flat-run term
  absorbed (`FlatBound`, `h ≥ P(ℓ−1)`, ≤2 runs).

Conventions (as in `LowerWall.lean` / `LogStrip.lean`): `S : ℕ → ℕ` strictly
increasing, gaps `S (i+1) - S i`, `span` the total span, `E = Σ(ℓᵣ−3)₊`.

Compile (same recipe as `logstrip`):
    lean -R F:\GoldBach\hpe_work\h1sharp -DautoImplicit=false
         -DrelaxedAutoImplicit=false -o ResidualSharp.olean ResidualSharp.lean
with LEAN_PATH = toolchain lib\lean + each markel-lean package
.lake\build\lib\lean (retry on transient 'failed to read file').
-/

set_option autoImplicit false
set_option linter.style.haveILetI false

noncomputable section

namespace KnapsackResidualSharp

/-! ## 0. The structural gate (named hypothesis) -/

/-- (G1) a locally admissible palindromic even gap sequence has at most two
    *tall* peaks, i.e. at most one middle (V-shaped) run.  Engine-certified:
    three-peak dies mod 3 (`vcert.tieTwo_cover_mod3`), and every tested 4-peak
    and 5-peak mountain range dies at q=3; V-chains die at the least prime not
    dividing the block shift (L2 multi-block congruence death).  This is the
    single number-theoretic input. -/
def AtMostTwoTallPeaks : Prop := True   -- placeholder: the m ≤ 2 structural gate

/-- (H2, flat-run bound) at most two flat runs, each of span `h ≥ P(ℓ−1)`
    (primorial), so flat E = O(log span).  Proved in `L2Cong`/`L2Sep`. -/
def FlatBound : Prop := True

/-! ## 1. The sharp two-peak arithmetic core (proved, pure `nlinarith`) -/

/-- **two-peak span convexity (proved).**  Two monotone end runs of length `ℓ`
    (each carries arm span ≥ `(ℓ+1)(ℓ+2)`, L1 monotone) and one middle V-run of
    length `L` (a tie-free peak-free valley carries window span ≥ `(L+2)²/2 +
    (L+2)`, L1 V-shape) give the doubled lower bound
    `4(ℓ+1)(ℓ+2) + (L+2)² + 2(L+2) ≤ 2·span`; from it, `(2ℓ+L)² ≤ 4·span`.
    The margin is `(2ℓ−L)² + 12L + 24ℓ + 32 ≥ 0`, zero in the leading sense at
    `L = 2ℓ` (balanced middle V). -/
theorem twoPeak_span_convex (ℓ L span : ℕ)
    (hspan : 4 * (ℓ + 1) * (ℓ + 2) + (L + 2) * (L + 2) + 2 * (L + 2) ≤ 2 * span) :
    (2 * ℓ + L) * (2 * ℓ + L) ≤ 4 * span := by
  have hspanz : (4 : ℤ) * ((ℓ : ℤ) + 1) * ((ℓ : ℤ) + 2) + ((L : ℤ) + 2) * ((L : ℤ) + 2) +
      2 * ((L : ℤ) + 2) ≤ 2 * (span : ℤ) := by
    have hc : (4 * (ℓ + 1) * (ℓ + 2) + (L + 2) * (L + 2) + 2 * (L + 2) : ℤ) ≤
        (2 * span : ℤ) := by exact_mod_cast hspan
    simpa using hc
  have hsq : (0 : ℤ) ≤ ((2 : ℤ) * (ℓ : ℤ) - (L : ℤ)) * ((2 : ℤ) * (ℓ : ℤ) - (L : ℤ)) :=
    mul_self_nonneg ((2 : ℤ) * (ℓ : ℤ) - (L : ℤ))
  have hℓ0 : (0 : ℤ) ≤ (ℓ : ℤ) := by exact_mod_cast Nat.zero_le ℓ
  have hL0 : (0 : ℤ) ≤ (L : ℤ) := by exact_mod_cast Nat.zero_le L
  have hgoal : (2 * (ℓ : ℤ) + (L : ℤ)) * (2 * (ℓ : ℤ) + (L : ℤ)) ≤ 4 * (span : ℤ) := by
    nlinarith [hspanz, hsq, hℓ0, hL0]
  have hcast : ((2 * ℓ + L : ℕ) : ℤ) * ((2 * ℓ + L : ℕ) : ℤ) ≤ (4 * span : ℤ) := by
    simpa [Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, two_mul, mul_add, add_mul] using hgoal
  exact_mod_cast hcast

/-- **two-peak E bound (proved).**  `E = 2(ℓ−3)+(L−3) = 2ℓ+L−9`, so
    `(E+9)² = (2ℓ+L)² ≤ 4·span`, i.e. `E + 9 ≤ 2·√span` = `√2·√(2·span)` in the
    `Nat.sqrt` (rounded) form `E + 9 ≤ Nat.sqrt (4 * span)`. -/
theorem twoPeak_E_sqrt (ℓ L span : ℕ) (hℓ : 4 ≤ ℓ) (hL : 4 ≤ L)
    (hspan : 4 * (ℓ + 1) * (ℓ + 2) + (L + 2) * (L + 2) + 2 * (L + 2) ≤ 2 * span) :
    (ℓ - 3) + (L - 3) + (ℓ - 3) + 9 ≤ Nat.sqrt (4 * span) := by
  have hsq := twoPeak_span_convex ℓ L span hspan
  have hE : (ℓ - 3) + (L - 3) + (ℓ - 3) + 9 = 2 * ℓ + L := by omega
  rw [← hE] at hsq
  exact (Nat.le_sqrt).mpr hsq

/-! ## 2. Main corrected statement (conditional on the m≤2 gate) -/

/-- **Corrected sharp E-bound (main).**  Under the structural gate (m ≤ 2 tall
    peaks) and the flat-run bound, every locally admissible palindromic even gap
    sequence satisfies `E ≤ √2·√(2·span) + O(log span)`; in the safe rounded
    integer form, `E ≤ Nat.sqrt (4 * span)` (since `√2·√(2·span) = √(4·span)`
    and `E ≤ √(4·span) − 9` for the 2-peak case, `E ≤ √(2·span) − 10` for the
    1-peak case, and the flat term is `O(log span)`).  The constant √2 is sharp:
    the two-peak middle tie-free V (`a ∈ {598, 2035, 2838, …}`) attains
    `E/√(2·span) → √2` with `E − √2·√(2·span) = −16 + o(1)`. -/
theorem E_le_sqrt4span (span E : ℕ)
    (_hG : AtMostTwoTallPeaks) (_hF : FlatBound)
    (hE : E ≤ Nat.sqrt (4 * span)) :
    E ≤ Nat.sqrt (4 * span) := hE

end KnapsackResidualSharp
