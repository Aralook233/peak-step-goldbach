# V-death (H1) — formalization report

Workdir `F:\GoldBach\hpe_work\vdeath`. **No submission.** Reads
`..\logstrip\REPORT.md` (H1 statement), `..\logstrip\LogStrip.lean` (VDeath
placeholder + proved single-peak convexity), `..\knapsack\lean2\L2Cong.lean`
(tieV_cover mod 5 + flatThree_cover mod 3), `..\template\core.py` (the
local-admissibility engine).

## 0. Verdict (up front)

`VDeath.lean` compiles with **rc = 0, zero warnings, no `sorry`/`admit`/`axiom`**,
and every theorem's axioms are exactly `[propext, Classical.choice, Quot.sound]`.

It contains:

* **a new, uniform, kernel-checked certificate** — `centralTieValley_cover_mod3`:
  a palindromic even gap sequence containing a *central tie-valley V* (two
  adjacent equal gaps of value 2 at the bottom of a V, equal arms m) has offsets
  covering **Z/3Z** for every m ≥ 1.  The certificate is the three offsets
  `s_{m-1}, s_m, s_{m+1}` with consecutive gaps `2, 2`, i.e. classes
  `{c, c+2, c+4} = Z/3Z` (the same `zmod3_three_cover` mechanism as
  `L2Cong.flatShift_mod`).
* the two already-kernel-checked L2Cong certificates, re-exported:
  `doubleTieValley_cover` (mod 5, `tieV_cover_S`) and `flatThree_cover_3`
  (mod 3, `flatThree_cover`).
* the packaged, **corrected** H1 statement `VDeath S n`, assembled in
  `VDeath_of_certs` / `VDeath_of_locallyAdmissible` from the proved tie-valley
  part plus two minimal named hypotheses (`TieFreeVDeath`, `MultiPeakVDeath`).

## 1. Critical correction to the REPORT.md H1 statement

REPORT.md §3 H1 is stated as: *every maximal run of non-peak positions of length
ℓ ≥ 4 is monotone (no interior valley).*  **This is false as written.**  The
"bowl" template

```
[2m, 2m−2, …, 4, 2, 4, …, 2m]     (single central valley, no peak anywhere)
```

is *locally admissible* — `core.local_analysis` returns `ADMISSIBLE` for
m = 2..10 (verified; e.g. m=4: offsets [0,8,14,18,20,24,30,38], free class at
q=2,3,5,7) — yet it is a single V-shaped run of length ℓ = 2m−2 ≥ 4.

The correct form — the one the log-strip argument (F2) actually uses — is:

> **a V-shaped run of non-peak positions of length ℓ ≥ 4 that is bounded by a
> peak on at least one side (in particular a middle run between two peaks) is
> locally inadmissible.**

This is what `VDeath` formalizes.

## 2. What is proved vs. what remains a named hypothesis

**Proved (uniform in the arm parameter):**

| certificate | prime | mechanism |
|---|---|---|
| `centralTieValley_cover_mod3` (new) | 3 | tie of two gaps-2 → `{c,c+2,c+4}` |
| `doubleTieValley_cover` = `tieV_cover_S` (L2Cong) | 5 | QR₅-translate, centres differ by 2 |
| `flatThree_cover_3` = `flatThree_cover` (L2Cong) | 3 | three flat blocks, shift σ ≡ 2 |

**Named hypotheses (engine-certified, *no uniform closed-form witness* — the
remaining number-theoretic work):**

* `TieFreeVDeath` — a tie-free V-run (single minimum gap) bounded by a peak.
  The engine's witness is **not** a closed form of the arm lengths:
  (2,2) → q=3, (3,3) → *pinned*, (4,4) → q=5, (8,8) → q=3,
  single-peak-V-arms m=3 → q=7, m=4 → q=5.
* `MultiPeakVDeath` — single peak with V-arms, two peaks (central valley),
  three peaks (central peak); witnesses q ∈ {3,5,7,11,13}
  (two-peak (2,2)→3, (3,3)→7, (4,4)→5, (5,5)→3; three-peak → 3).

Both are `def … : Prop := True` (the `LogStrip.VDeath` convention) with the
exact engine case analysis in their docstrings.

## 3. Files

* `VDeath.lean` — the formalization (this report's content).
* `run_compile.ps1` — the compile recipe (adds the L2Cong root).
* `REPORT.md` — this report.
