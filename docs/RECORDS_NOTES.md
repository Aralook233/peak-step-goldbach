# RECORDS_NOTES — on-disk record hygiene for L-goldbach-hpe18v-peaks

This file reconciles the `[kernel-checked]` / `[engine-certified]` prose labels with the
actual saved artifacts, per the AUDIT2 record-hygiene findings. It documents which
records are stale, which are missing, and where the clean independent rebuild lives.
It changes no Lean proofs and no engine outputs.

---

## 1. Kernel-checked layer — record vs. actual

### prove_a (PeakReduce.lean) — KERNEL-CHECKED, on-disk record was stale

- `prove_a\compile_rc.txt` previously contained `1` (a transient `failed to read olean`
  error). It has been annotated with the clean rebuild evidence and now reads `0`.
- `prove_a\compile_out.txt` is an old error log (`failed to read file ... Measurable.olean.private`),
  and `prove_a\r7_3.out` is empty. Both are stale engine outputs, left untouched.
- Clean independent rebuild: `audit2\lean_check\PeakReduce_rc.txt` = **0** (287.8 s,
  0 stdout lines); `audit2\lean_check\AxPeakReduce.out` rc=0; `#print axioms` on the five
  headline theorems = `[propext, Classical.choice, Quot.sound]` (no `sorryAx`).
- `prove_a\PROVE_A_REPORT.md` §1 and §7 previously said "compile blocked"/"not kernel-checked",
  contradicting its own §2 ("DONE, rc=0"). Those two stale sentences are now corrected.

### prove_c (PeakReductions.lean) — KERNEL-CHECKED, output record stale

- `prove_c\compile_rc.txt` = `0` (correct).
- `prove_c\compile_out.txt` still holds the **old** line-155 type-mismatch error; it is a
  stale log. The README claim "0 errors, 0 warnings" is **true** per the clean rebuild
  (`audit2\lean_check\PeakReductions_rc.txt` = 0, 0 output), but the saved `compile_out.txt`
  does not show it.
- `prove_c\axioms_out.txt` lists only 4 of the 9 `*_S` names (record hygiene). The full
  probe `audit2\lean_check\AxAll.out` covers all 9 `*_S` + the 12 main theorems + glue +
  knapsack, all `[propext, Classical.choice, Quot.sound]`.

### glue (HpeGlue.lean) — KERNEL-CHECKED, consistent

- `glue\compile_rc.txt` = 0, `final_out.txt` empty, `axioms_out.txt` good. The README claim
  that `step_eq_image` is kernel-checked is true; it is not in the saved axioms file but is
  covered by `audit2\lean_check\AxAll.out` (line 35).

### knapsack/lean2 (L2Cong.lean) — NOW KERNEL-CHECKED (supersedes audit's earlier finding)

- Current on-disk state is clean: `compile_rc.txt` = `0`, `compile_out.txt` = 0 lines
  (empty), `axioms_out.txt` present and clean (every theorem a subset of
  `[propext, Classical.choice, Quot.sound]`; some use only `[propext, Quot.sound]`).
- Kernel-checked now: flat-three-blocks death mod 3, tie-valley V death mod 5, and the
  assembled `L2_cong` lemma.
- The **only remaining unformalized L2 piece** is the primorial separator bound
  `span ≥ P(2R) − O(Rℓ²)` (documented, not formalized) — the input to `HLwall` in
  `knapsack\lean\LowerWall.lean`.
- (`README.md` in this directory was already aligned with these artifacts; it was not
  changed by this pass.)

---

## 2. Engine-certified records — gaps

### newtool\f2model_out.txt — FAILED log (no result)

- Contains **five `OpenBLAS ... Memory allocation still failed` errors and no result**.
- Consequence: the Eulerian-law / Monte-Carlo claims tagged `[engine-certified]` in
  `FINAL_STATUS.md` §2.7 (lines ~115–116: `E[m] = (n−3)/3, Var[m] = 2(n+1)/45 精确律 + MC`)
  have **no successful on-disk checker output**. The exact law is analytic and correct; the
  Monte-Carlo confirmation is not saved as a successful log.

### Missing saved stdout logs (reproducible claims, not saved records)

The following directories leave scripts + prose but **no saved stdout log**; their
"0 violations" statements are reproducible claims, not saved records:

- `route1` (59,969-N per-term recheck of the desk equivalence)
- `padic`, `contract`, `lsr`, `level3`, `positive`, `u24`, `knapsack` (Python)

The independent checks in `audit2` (`identity_check.out`, `anchor_check.py`) cover the
central identities but do not substitute for the missing per-directory logs.

---

## 3. Prose label that overstates the Lean file (flagged by audit, noted here)

- `MISSION.md` line 46 says "L1 run-span 已在 knapsack\lean\LowerWall.lean 完全证明".
  The actual `LowerWall.lean` proves the **tie-free, peak-free even-run span law** and the
  conditional `HLwall → wallClosure` (with `HLwall` a named hypothesis). It does **not**
  prove the full local-admissibility/ties L1, nor L2. (L1/L2 are engine-verified hypotheses,
  not kernel theorems.) This MISSION sentence is stronger than the Lean file; it is out of
  the delegated edit scope and is flagged here rather than edited.
