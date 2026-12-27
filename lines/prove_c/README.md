# prove_c: exact one-round reductions for L-goldbach-hpe18v-peaks (U/L)

Work dir: `F:\GoldBach\hpe_work\prove_c`. **No submission.**

| File | Content |
|---|---|
| `PeakReductions.lean` | Formalization of the exact U/L reductions (definitions m, b, c, R, E, lam + full statement list), **no `sorry`/`admit`/`axiom`** |
| `compile_rc.txt` / `compile_out.txt` | Result of the exact compile: **RC=0, 0 errors, 0 warnings** |
| `AxiomsProbe.lean` / `axioms_out.txt` | `#print axioms` for the main theorems: each depends only on `[propext, Classical.choice, Quot.sound]` (Mathlib's foundational axioms) — **no `sorryAx`** |
| `verify_reductions_exhaustive.py` / `checker_out.txt` | Standalone Python 3 brute-force checker: **524,593 instances, 0 violations** |
| `run_compile.ps1` | Compile script (lead's recipe: direct `lean.exe` + LEAN_PATH) |
| `run_axioms.ps1` | Rebuilds the axioms probe |

## 1. Compile status (final)

```
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false PeakReductions.lean
  -> RC = 0, 0 errors, 0 warnings        (also via run_compile.ps1: RC=0 LINES=0)
```

`#print axioms` on `upper_m_eq_c_add_b, upper_c_bound, upper_equiv_z,
upper_equiv_rat, upper_sufficient, upper_failure, corU, lower_identity,
lower_equiv_z, lower_equiv_rat, lower_sufficient, lower_failure` and the
`*_S` versions: each reports

```
depends on axioms: [propext, Classical.choice, Quot.sound]
```

— exactly the expected Mathlib foundations (Rat is a quotient; omega/decide
go through classical decidability), and **no `sorryAx`**.

## 2. What is formalized (matching REPORT.md of prove_b)

Convention: `n` = number of elements; gaps `g : List ℕ` of length `n-1`;
interior gap positions `p ∈ [1, n-3]`; strict peak at `p` iff
`g(p-1) < g(p) ∧ g(p+1) < g(p)`. Then `m` = # peaks, `b` = # pairs of peaks
at distance 2 (alternating 5-gap windows), `c` = # components of the peak set
under adjacency `i ~ i+2`, and `R, E, lam` from maximal runs of consecutive
non-peak interior positions (`E = Σ(ℓ-3)₊`, `lam = Σ_{ℓ≤2}(3-ℓ)`).

Theorems (all over an arbitrary gap list `g`; no arithmetic hypotheses needed):

| Lean name | Statement |
|---|---|
| `upper_m_eq_c_add_b` | `m = c + b` |
| `upper_c_bound` | `c ≤ (n-4)/3 + 1` (also `cOfGaps_le3 : 3c ≤ n-1`) |
| `upper_equiv_z` | `5m > 2n ↔ 5b > 2n - 5c` (ℤ; exactly `b > 2n/5 - c`) |
| `upper_equiv_rat` | the ℚ rendering `2n/5 - c < b` |
| `upper_sufficient` | `15b ≤ n → 5m ≤ 2n` (sufficient `b ≤ n/15`) |
| `upper_failure` | `5m > 2n → b ≥ n/15 + 1` (failure, integer floor) |
| `corU` | `5m > 2n → b ≥ 1` |
| `lower_identity` | `n - 3 - m = 3R + E - lam` |
| `lower_equiv_z` | `5m < n ↔ 4n - 15 < 5(3R + E - lam)` (ℤ; exactly `3R+E-lam > 4n/5 - 3`) |
| `lower_equiv_rat` | the ℚ rendering `4n/5 - 3 < 3R + E - lam` |
| `lower_sufficient` | `5E + 30 ≤ n → n ≤ 5m` (sufficient `E ≤ n/5 - 6`) |
| `lower_failure` | `5m < n → n < 5E + 30` (failure `E > n/5 - 6`) |
| `*_S` versions | the same statements at `gapList S n` for an index-parametrized strictly increasing `S : ℕ → ℕ` (plus `gapList_all_pos` and `gapList_length`) |

Notes on exactness: `b > 2n/5 - c ⟺ 5b > 2n - 5c` (multiply by 5; the bare ℕ
form would truncate for `5c > 2n`); `b ≤ n/15 ⟺ 15b ≤ n`; the failure form
`b ≥ ⌊n/15⌋+1` goes via `n < 15b` and `Nat.div_lt_iff_lt_mul`;
`E ≤ n/5 - 6 ⟺ 5E + 30 ≤ n` and `E > n/5 - 6 ⟺ n < 5E + 30` (exact for all n,
avoiding the ℕ truncation of `n - 30`). The lower side uses `lam ≤ 3R` and
`R ≤ m+1` (`lamOfGaps_le`, `ROfGaps_le_m`), giving I7 `E ≥ n - 4m - 6`
(`lower_E_bound`); the ℤ bridge (`lower_bridge`) handles the small-`n` corner
(`n ≤ m + 2`) where `n - 3 - m` truncates.

## 3. Design

* **Part A** (components): merge recursion `comps` with explicit equation
  lemmas `comps_eq_merge` / `comps_eq_sep`; `m = c + b` from
  `sumSizes (comps P) = P.length` and `sumSizes = length + sumPred` (sizes ≥ 1).
* **c-bound**: peaks never adjacent (`peaksBool_noAdj`), so consecutive
  components are ≥ 3 apart; induction gives `3c ≤ N - first + 3`, hence
  `c ≤ (n-4)/3 + 1` via `Nat.div_le_div_right` + `Nat.mul_div_left`.
* **Part B** (runs): one-pass state machine `runsAux` with the invariant
  `3R + E - L + cur = # non-peaks` (maintained under the reachability
  invariant `L ≤ 3R + E`, lemmas `closeRun_weight`, `closeRun_le_inv`,
  `runStep_le_inv`), plus `lam ≤ 3R` and `R ≤ m + 1`.
* **Part C**: `peaksBool` (match-def, length `n-3`), `noAdj`, 0-based
  `peakPositions`, `peakPositionsAux_gap` (consecutive positions ≥ 2 apart),
  position bounds, `countTrue l = (peakPositions l).length`.
* **Part D**: the theorems above, assembled with `omega` (ℕ/ℤ linear
  arithmetic; all products are by constants), `norm_num`, `field_simp`,
  `Int.cast_lt/cast_sub/cast_mul`, `exact_mod_cast` for the ℚ renderings.
* **Part E**: `gapList S n` (length `n-1`), positivity from strict
  monotonicity, `*_S` restatements.

## 4. Checker results

```
exhaustive alphabet {1..4}, L<=8: 87380 sequences done
exhaustive alphabet {1..5}, L<=7: 97655 sequences done
exhaustive even {2,4,6}, L<=8: 9840 sequences done
exhaustive alphabet {1..3}, L<=9: 29523 sequences done
instances checked: 524593
violations: all 18 counters = 0
ALL IDENTITIES VERIFIED (0 violations)
```

The 18 counters cover the Lean-`comps` transcription cross-check
(length/sum/pred), gaps≥2, I1, I3, I4, I5, I5', I6 (truncated interior count
`max(L-2,0)` = Lean's list length `g.length-2`), I7, I7b (`lam≤3R`,
`R≤m+1`), I8, I9b, I9b', I10, I11 — with I4/I8 in exact integer form. Plus
195 directed edge cases and 300,000 random sequences (L 3..100).
