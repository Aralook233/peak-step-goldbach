# knapsack/lean3 — L2Sep.lean (the primorial separator bound, REPORT.md §1/§3)

Files:
* `L2Sep.lean` — the formalization (imports `Mathlib` only).
* `L2SepProbe.lean` — `#print axioms` for every `KnapsackL2Sep` theorem.
* `run_compile.ps1` / `run_axioms.ps1` — reproducible builds (direct
  lean.exe 4.36.0; LEAN_PATH = toolchain lib\lean + each markel-lean package
  .lake\build\lib\lean; retry on transient 'failed to read file').
* `compile_rc.txt` / `compile_out.txt` / `axioms_out.txt` — last run outputs.

## Contents (namespace `KnapsackL2Sep`)

Primorial separator hypotheses (Mathlib `NumberTheory.Primorial`):
* `SeparatorBound span R` = `primorial (2R) ≤ span` (L2's `span ≥ P(2R) − O(Rℓ²)`
  in clean finite form).
* `PrimorialExponential R` = `2^R ≤ primorial (2R)` (Chebyshev's lower bound;
  named hypothesis, discharged by `Chebyshev.theta_ge` / PNT — not formalized).

* **(flat lemma, generalized certificate)** `arith_prog_cover` (q prime, s a
  unit ⇒ `{c + t·s : t < R}` covers Z/qZ for `q ≤ R`), `flatBlock_cover_of_coprime`,
  `flatBlock_cover`, `flatLemma_dvd` (admissible at prime q ≤ ℓ ⇒ q ∣ h) — the
  report's "flat run needs q | h for all primes q ≤ m−1", proved for every q.
* **(a, flat-run pricing)** `spanOfS`, `flatBlock_gapSum` (block span = ℓ·h),
  `FlatRunsSpan` (disjoint runs fit: `Σ ℓ_r·h_r ≤ span`), `flatRunsPricing`,
  `separatorFlatPricing` (`Σ q_r·ℓ_r ≤ span`, correction 0 — the −O(Rℓ²)
  correction lives in `SeparatorBound`, not here).
* **(multi-block cover, generalized `flatThree_cover`)** `HasFlatChain`
  (R blocks, common h, peak separators h+2), `flatChain_blockStart_mod`
  (σ ≡ 2 mod q), `flatChain_cover` (q ≤ R, 2 < q, q ∣ h ⇒ covers Z/qZ).
* **(b, separator corollary)** `sepBound_two_pow` (`2^R ≤ span`),
  `sepBound_R_le_log2` (`R ≤ log₂ span`) — the exact finite form of
  "R = O(log span)" (the report's "log N/loglog N" is the ω-transcription;
  the sharp form is `R ≤ (½+o(1))·log N` from `P(2R) ≈ e^{2R}`).
* **(c, assembly)** `sepAssemble_HLwall`: (b) + L1's `L ≤ √(2·span)` +
  `E ≤ R·L` gives `E ≤ log₂(span)·√(2·span)`; the remaining gap to
  `KnapsackLowerWall.HLwall` (`E ≤ √(2·span) + C`) is the single `log₂(span)`
  factor, closed only by the sharper per-run pricing + P(2R) refinement.

## Guard status (to verify after compile)

* `run_compile.ps1`: rc = 0, **zero warnings**.
* No `sorry` / `admit` / `axiom` anywhere in `L2Sep.lean` (grep-verified).
* `run_axioms.ps1`: every theorem depends only on
  `[propext, Classical.choice, Quot.sound]`.
