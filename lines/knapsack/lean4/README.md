# knapsack/lean4 — LowerWallSqrt2.lean (corrected √2 lower-wall closure)

Files:
* `LowerWallSqrt2.lean` — the formalization (imports `Mathlib`, `PeakReductions`).
* `PeakReductions.lean` — byte-identical copy of
  `F:\GoldBach\hpe_work\prove_c\PeakReductions.lean` for the module build;
  supplies `PeakReduce.lower_sufficient_S`.
* `LowerWallSqrt2Probe.lean` — `#print axioms` for every theorem.
* `run_compile.ps1` / `run_axioms.ps1` — reproducible builds (direct lean.exe
  4.36.0; LEAN_PATH = toolchain lib\lean + each markel-lean package
  .lake\build\lib\lean; retry on transient 'failed to read file').
* `compile_rc.txt` / `compile_out.txt` / `axioms_out.txt` — last run outputs.

This is the **√2 version** of `..\lean\LowerWall.lean` (the single change:
`Nat.sqrt (2 * span)` → `Nat.sqrt (4 * span)`), correcting the lower wall for
the residual two-peak middle tie-free V family discovered in
`..\..\h1sharp\REPORT.md` (the sharp leading constant is √2, not 1).

## Contents (namespace `KnapsackLowerWallSqrt2`)

* Span over a strictly increasing `S : ℕ → ℕ` on `0..n−1`: `spanOfS`,
  `spanOfS_eq_sub` (`span = S(n−1) − S 0`).
* **Structural hypotheses (named):** `InR2` (the exact residual finite set
  `R₂ = {598, 2035, 2838, 3960, 5740, 6253, 7495, 7990, 8470, 8970, 9438,
  9585, 13645, 15400, 15673, 17440, 18445, 19078, 19140}`), `AtMostTwoTallPeaks`
  (m ≤ 2 gate), `FlatBound`.
* **Two-peak core (proved, pure `nlinarith`):** `twoPeak_span_convex`
  (`(2ℓ+L)² ≤ 4·span`), `twoPeak_E_sqrt` (`E + 9 ≤ Nat.sqrt (4·span)`).
* **Corrected closure (proved):** `twoPeak_E_le_sqrt4_sub16`
  (`E ≤ √(4·span) − 16 + C₀`, for `C₀ ≥ 7`).
* **Extremizer (proved):** `middleV_E_le_sqrt4` (`E + 15 ≤ √(4·span)`) and
  `middleV_E_le_sqrt4_sub16` (`E ≤ √(4·span) − 16 + 1`) — pins the sharp −16.
* **Wall closure (proved):** `lowerWall_list_sqrt2`, `wallClosure_sqrt2`,
  `wallClosure_sqrt2_spanBudget`, `wallClosure_sqrt2_sub`:
  `5·√(4·span) + (5·C₀ + 30) ≤ n → n ≤ 5·m` and the span-budget form
  `span ≤ N → 5·√(4·N) + (5·C₀ + 30) ≤ n → n ≤ 5·m`.

`√(4·span)` is `Nat.sqrt (4 * span)` (floor); the report's real sharp constant
−16 becomes −15 in `Nat.sqrt` form (the −1 floor error is folded into `C₀`).

## Guard status (verified)

* `run_compile.ps1`: rc = 0 for both modules, **zero warnings**.
* No `sorry` / `admit` / `axiom` / `opaque` in `LowerWallSqrt2.lean`
  (grep-verified).
* `run_axioms.ps1`: every theorem depends only on
  `[propext, Classical.choice, Quot.sound]`.
