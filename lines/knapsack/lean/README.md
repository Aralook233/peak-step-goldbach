# knapsack/lean — LowerWall.lean (lower-wall closure, REPORT.md §3)

Files:
* `LowerWall.lean` — the formalization (imports `Mathlib`, `PeakReductions`).
* `PeakReductions.lean` — byte-identical copy of
  `F:\GoldBach\hpe_work\prove_c\PeakReductions.lean` for the module build
  (as in the glue/ convention); supplies `PeakReduce.lower_sufficient_S`.
* `LowerWallProbe.lean` — `#print axioms` for every `KnapsackLowerWall` theorem.
* `run_compile.ps1` / `run_axioms.ps1` — reproducible builds (direct
  lean.exe 4.36.0; LEAN_PATH = toolchain lib\lean + each markel-lean package
  .lake\build\lib\lean; retry on transient 'failed to read file').
* `compile_rc.txt` / `compile_out.txt` / `axioms_out.txt` — last run outputs.

## Contents (namespace `KnapsackLowerWall`)

* Span over a strictly increasing `S : ℕ → ℕ` on indices `0..n-1`:
  `spanOfS`, `spanOfS_eq_sub` (`span = S(n-1) - S 0`), `spanOfS_eq_gapSum`,
  `gap_pos_of_strict`.
* **(L1) run-span lemma — proved, pure combinatorics** (`runSpan_two_mul`):
  tie-free + peak-free window of `s` even positive gaps ⇒ `s² + 2s ≤ 2·span`
  (report form `runSpan_lower_half`: `span ≥ s²/2 + s`); V-shape decomposition
  `vshape_decomp`, arm lemmas `incr/decr_even_run_span`, corollaries
  `runSpan_sqrt` / `runSpan_excess` / `runSpan_excessMax` (`(s−3)₊ ≤ √(2·span)`,
  the R ≤ 1 case), and the S-level `runSpan_S` / `runSqrt_S`.  No number
  theory: hypotheses are tie-freeness, peak-freeness, evenness, positivity
  (the local-admissibility discharge is documented, not assumed).
* **(L2) separator lemma — named hypothesis** `HLwall g span C`:
  `E ≤ √(2·span) + C` (exact finite form of REPORT.md's
  `E ≤ √(2·span)·(1+o(1))`); its docstring records the R ≥ 2 justification
  (separators force `span ≥ P(2R) − O(Rℓ²)`, primorial P; multi-block
  congruence death, REPORT.md §1) — number theory not formalized here.
* **(THM) conditional closure — proved**: `lowerWall_list` and
  `wallClosure_conditional` (`5·√(2·span) + (5C+30) ≤ n → n ≤ 5·m`),
  `wallClosure` (C = 0: `5·√(2·span) + 30 ≤ n → n ≤ 5·m`),
  `wallClosure_spanBudget` (`span ≤ N → 5·√(2·N) + 30 ≤ n → n ≤ 5·m`),
  `wallClosure_sub` (span written as `S(n-1) − S 0`).  All combine with
  `PeakReduce.lower_sufficient_S` (`5E+30 ≤ n → n ≤ 5m`).

## Guard status (verified)

* `run_compile.ps1`: rc = 0 for both modules, **zero warnings**.
* No `sorry` / `admit` / `axiom` anywhere in `LowerWall.lean` (grep-verified).
* `run_axioms.ps1`: every theorem depends only on
  `[propext, Classical.choice, Quot.sound]`.
