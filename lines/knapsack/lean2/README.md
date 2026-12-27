# knapsack/lean2 — L2Cong.lean (L2 separator congruence-death lemmas, REPORT.md §1/§2/§3)

Files:
* `L2Cong.lean` — the formalization (imports `Mathlib` only).
* `L2CongProbe.lean` — `#print axioms` for every `KnapsackL2Cong` theorem.
* `run_compile.ps1` / `run_axioms.ps1` — reproducible builds (direct
  lean.exe 4.36.0; LEAN_PATH = toolchain lib\lean + each markel-lean
  package .lake\build\lib\lean; retry on transient 'failed to read file').
* `compile_rc.txt` / `compile_out.txt` / `axioms_out.txt` — last run outputs.

## Contents (namespace `KnapsackL2Cong`)

Local admissibility: `CoversMod` (offset set = Z/qZ), `LocallyAdmissibleAt`
(single q), `LocallyAdmissible` (all primes q ≤ n, the engine's condition),
`NoZeroTwin` (no two distinct offsets both ≡ 0 mod q).

* **(A) three flat runs die mod 3 — proved** (`IsFlatBlock`,
  `HasThreeFlatChain`): `flatBlock_sum`, `flatBlock_collapse` (q | h ⇒ a
  block collapses to one class mod q), `flatShift_eq` (σ = ℓh+h+2),
  `flatShift_mod` (σ ≡ 2 mod q), `zmod3_three_cover`,
  `flatThree_cover` (three blocks cover Z/3Z, the engine's q = 3
  certificate), `flatThree_zeroTwin` (two distinct offsets ≡ 0 mod 3),
  `flatThree_notLocallyAdmissible`; strictly-increasing wrappers
  `flatBlock_of_gap`, `flatThree_cover_of_gap`,
  `flatThree_zeroTwin_of_gap` (difference-form gaps as in the engine).
* **(B) tie-valley V dies mod 5 — proved** (`tieVLeft`, `tieVOffset`,
  `HasTieValleyV`, equal arms u = v = m, full palindrome, n = 4m+1):
  `fiveShiftCover`, the four gap lemmas `tieV_gap4_lower`,
  `tieV_gap2_lower`, `tieV_gap2_upper`, `tieV_gap4_upper`,
  `tieV_cover` (offsets cover Z/5Z for every arm length m ≥ 1),
  `tieV_cover_S`, `tieV_notLocallyAdmissible`.
* **(C) assembled L2_cong — proved** (`AtMostTwoFlatBlocks`, `L2cong`,
  `L2_cong`, `L2_cong_noZeroTwin_flat`, `L2_cong_ofLocallyAdmissible`):
  under local admissibility at q = 3, 5: at most two flat blocks with
  common gap h (3 | h) in the σ ≡ 2 chain and no tie-valley V — the exact
  finite form of the report's "admissible flat templates have ≤ 2
  distinct flat runs".  The primorial separator bound
  span ≥ P(2R) − O(Rℓ²) (R ≤ (½+o(1))·log N/loglog N) is documented, not
  formalized, here (it is the remaining input to `HLwall` in
  `knapsack\lean\LowerWall.lean`).

## Guard status (verified)

* `run_compile.ps1`: rc = 0, **zero warnings**.
* No `sorry` / `admit` / `axiom` anywhere in `L2Cong.lean` (grep-verified).
* `run_axioms.ps1`: every theorem depends only on
  `[propext, Classical.choice, Quot.sound]`.
