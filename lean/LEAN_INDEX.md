# LEAN_INDEX — every Lean kernel file, its theorem, and its rc/axioms status

This index lists every `.lean` file under `lean/`, grouped by the source directory it came
from. "rc" is the exit code of the Lean 4.36.0 kernel compile recorded in the campaign
(`compile_rc.txt` / clean rebuild logs). The authoritative prose is
`docs/FINAL_STATUS.md` §3, §5.15, §5.17 and `docs/RECORDS_NOTES.md`.

## Legend

- **rc=0** — kernel compiled with zero warnings; axioms ⊆ `{propext, Classical.choice,
  Quot.sound}` plus any *declared named inputs* shown in brackets; no `sorry/admit/axiom`.
- **probe** — a `#print axioms` / calibration / import probe, not a theorem file.
- **test** — throwaway scaffolding, not a theorem file.
- **copy** — a byte-identical (SHA256-checked) copy of a canonical theorem file, kept for a
  specific build or the clean independent rebuild (`audit2`).

---

## prove_a — combinatorial core

| File | Theorem(s) | Status |
|---|---|---|
| `prove_a/PeakReduce.lean` | `tiebreak_peak_identity`, `peaks_le_tiebreak`, `tiebreak_le_peaks_add_ties`, `leftRiseRuns_le_ties`, `weakMaxRuns_le_ties`, `weakMaxRuns_le_leftRise_plus_one`, `corU`, `corL`, `corL_run_shape`, `tieFree_vshape`, `monotone_run_sqrt_bound` | **rc=0**, axioms `[propext, Classical.choice, Quot.sound]`, 0 sorry |
| `prove_a/AxiomsProbe.lean` | (probe) | probe |
| `prove_a/test0.lean`, `test1.lean`, `test2.lean` | — | test |

## prove_c — U/L exact reduction

| File | Theorem(s) | Status |
|---|---|---|
| `prove_c/PeakReductions.lean` | `upper_m_eq_c_add_b`, `upper_c_bound`, `upper_equiv_z`, `upper_equiv_rat`, `upper_sufficient`, `upper_failure`, `corU`, `lower_identity`, `lower_equiv_z`, `lower_equiv_rat`, `lower_sufficient`, `lower_failure` + all `*_S` variants | **rc=0**, axioms `[propext, Classical.choice, Quot.sound]` |
| `prove_c/AxiomsProbe.lean` | (probe) | probe |

## glue — conditional reduction HpeInput → desk statement

| File | Theorem(s) | Status |
|---|---|---|
| `glue/HpeGlue.lean` | `hpe18vPeaks_of_HpeInput : HpeInput → hpeStatement`, `step_eq_image`, `step_card_eq`, `mOfGaps_eq_card_filter`, `sortedSeq_of_mem` | **rc=0**, axioms `[propext, Classical.choice, Quot.sound]` |
| `glue/PeakReduce.lean`, `glue/PeakReductions.lean` | (copies) | copy |
| `glue/AxiomsProbe.lean` | (probe) | probe |

## audit2/lean_check — clean independent rebuild (authoritative)

| File | Theorem(s) | Status |
|---|---|---|
| `audit2/lean_check/PeakReduce.lean` | (copy) | clean rebuild **rc=0** (287.8 s) |
| `audit2/lean_check/PeakReductions.lean` | (copy) | clean rebuild **rc=0** |
| `audit2/lean_check/HpeGlue.lean` | (copy) | clean rebuild **rc=0** |
| `audit2/lean_check/LowerWall.lean` | (copy) | clean rebuild |
| `audit2/lean_check/AxAll.lean` | (probe: all 9 `*_S` + 12 main + glue + knapsack) | probe — all `[propext, Classical.choice, Quot.sound]` |
| `audit2/lean_check/AxPeakReduce.lean` | (probe: 5 headline PeakReduce theorems) | probe |

## knapsack/lean — lower-wall conditional chain (L1)

| File | Theorem(s) | Status |
|---|---|---|
| `knapsack/lean/LowerWall.lean` | `runSpan_*` (tie-free peak-free even-run span law `s²+2s ≤ 2·span`), `wallClosure`; `HLwallSqrt2` declared named | **rc=0** |
| `knapsack/lean/LowerWallProbe.lean` | (probe) | probe |
| `knapsack/lean/PeakReductions.lean` | (copy) | copy |

## knapsack/lean2 — L2Cong (mod-3 / mod-5 death)

| File | Theorem(s) | Status |
|---|---|---|
| `knapsack/lean2/L2Cong.lean` | flat-three-blocks death mod 3, tie-valley V death mod 5, `L2_cong` | **rc=0**, axioms ⊆ `[propext, Classical.choice, Quot.sound]` |
| `knapsack/lean2/L2CongProbe.lean` | (probe) | probe |

## knapsack/lean3 — L2Sep (primorial separator)

| File | Theorem(s) | Status |
|---|---|---|
| `knapsack/lean3/L2Sep.lean` | `arith_prog_cover`, `flatChain_cover`, `separatorFlatPricing`, `sepBound_R_le_log2` (`R ≤ log₂ span`), `sepAssemble_HLwall` (`E ≤ log₂(span)·√(2·span)`) | **rc=0** |
| `knapsack/lean3/L2SepProbe.lean` | (probe) | probe |

## knapsack/lean4 — LowerWallSqrt2 (√2 bound + named inputs)

| File | Theorem(s) | Status |
|---|---|---|
| `knapsack/lean4/LowerWallSqrt2.lean` | `twoPeak_span_convex` (`(2ℓ+L)² ≤ 4·span`), `twoPeak_E_sqrt`, `E ≤ Nat.sqrt(4·span)−16+C₀`, `wallClosure_sqrt2` | **rc=0**; named inputs `InR2`, `AtMostTwoTallPeaks`, `FlatBound` |
| `knapsack/lean4/LowerWallSqrt2Probe.lean` | (probe) | probe |
| `knapsack/lean4/PeakReductions.lean` | (copy) | copy |

## knapsack/lean5 — SymV (C_q law ⟺ module layer)

| File | Theorem(s) | Status |
|---|---|---|
| `knapsack/lean5/SymV.lean` | `coversVmod q a ↔ a ∈ C_q` for `q ∈ {3,5,7,11,13,17}`, `coversV_of_coversVmod`, `AtMostTwoTallPeaks`/`tieTwo_cover_mod3`, bounded `InR2` (a ≤ 2000, q ≤ 59) | **rc=0** |
| `knapsack/lean5/SymVProbe.lean`, `knapsack/lean5/AxiomsProbe.lean` | (probe) | probe |

## knapsack/lean6 — SymVReverse (reverse bridge)

| File | Theorem(s) | Status |
|---|---|---|
| `knapsack/lean6/SymVReverse.lean` | reverse bridge (actual ⟹ saturated period reduction), `coversV_decidable` | **rc=0** |
| `knapsack/lean6/SymVReverseProbe.lean` | (probe) | probe |

## knapsack/lean7 — InR2 kernelization

| File | Theorem(s) | Status |
|---|---|---|
| `knapsack/lean7/InR2Full.lean` | `InR2_full` (a ≤ 20000) | **rc=0**, 3 axioms (40 blocks `Fin 500` decide + explicit big-prime witnesses) |
| `knapsack/lean7/InR2Assembly.lean`, `InR2Common.lean`, `InR2Chunk_*.lean` (40 files) | (chunks / assembly) | part of `InR2_full` |
| `knapsack/lean7/AxiomsProbe.lean`, `Probe.lean`, `_calib.lean`, `_calib2.lean`, `_noimport.lean`, `_t0.lean`, `_t3.lean`, `_test1.lean`, `_test2.lean`, `_tmath.lean`, `_w19.lean`, `_wlarge.lean`, `_wtest.lean`, `_wtest2.lean` | — | probe / test |

## l12lean — final L1+L2 assembly (lowerWall_5m_ge_n)

| File | Theorem(s) | Status |
|---|---|---|
| `l12lean/HLwallSqrt2.lean` | `singlePeak_E_le_sqrt4_sub16`, `HLwallSqrt2_assembly`, `lowerWall_5m_ge_n` | **rc=0**, axioms `[propext, Classical.choice, mv_rep_lower, AtMostTwoTallPeaks, FlatBound, Quot.sound]` |
| `l12lean/HLwallSqrt2Probe.lean` | (probe) | probe |

## mvbridge — MV bridge (lower wall, one analytic input)

| File | Theorem(s) | Status |
|---|---|---|
| `mvbridge/MVBridge.lean` | `lowerWall_mv` (`5m ≥ n` conditional on `HLwallSqrt2` + `mv_rep_lower`) | **rc=0**, axioms `[propext, Classical.choice, mv_rep_lower, Quot.sound]` |
| `mvbridge/MVBridgeProbe.lean` | (probe) | probe |

## mvlean — MV singular series (stage 2)

| File | Theorem(s) | Status |
|---|---|---|
| `mvlean/MVS*.lean` (`MVSingularSeries.lean`, `MVSingularSeriesInfinite.lean`, `MVSingularSeriesLower.lean`) | `C₂ ≥ 13/20`, `𝔖(N) ≥ 13/10`, `mv_circleMethod_lower` (`r(N) ≥ ¼·N/log²N` off exceptional set) | **rc=0**, axioms `[propext, Classical.choice, circle_method_main_term, Quot.sound]`; 3 named deep inputs `siegel_walfisz`, `dirichlet_poly_mean_value`, `zero_density` |
| `mvlean/MVProbe2.lean`, `mvlean/MVSProbe.lean` | (probe) | probe |

## h1sharp — residual sharpness

| File | Theorem(s) | Status |
|---|---|---|
| `h1sharp/ResidualSharp.lean` | `(2ℓ+L)² ≤ 4·span` | **rc=0** |
| `h1sharp/AxiomsProbe.lean` | (probe) | probe |

## logstrip — log₂ factor removal

| File | Theorem(s) | Status |
|---|---|---|
| `logstrip/LogStrip.lean` | `singlePeak_span_convex`, `singlePeak_E_sqrt` (`E ≤ √(2·span) − 10`) | **rc=0** |
| `logstrip/AxiomsProbe.lean` | (probe) | probe |

## vcert — V-death certificates

| File | Theorem(s) | Status |
|---|---|---|
| `vcert/TieFreeVCert.lean` | `tieFreeV_cover_mod3`, `tieTwo_cover_mod3` | **rc=0** |
| `vcert/AxiomsProbe.lean` | (probe) | probe |

## vdeath — V-death (corrected form)

| File | Theorem(s) | Status |
|---|---|---|
| `vdeath/VDeath.lean` | `centralTieValley_cover_mod3`, `doubleTieValley` mod 5, `flatThree` mod 3 | **rc=0**; + 2 named assumptions `TieFreeVDeath`, `MultiPeakVDeath` |
| `vdeath/AxiomsProbe.lean` | (probe) | probe |

## altlean — automaton layer (Lean-ready)

| File | Theorem(s) | Status |
|---|---|---|
| `altlean/HpeAutomaton.lean` | alternation-return / weight / mean / CRT lemmas | Lean-ready (exact arithmetic; not a full kernel theorem file) |
| `altlean/Axioms.lean`, `_probe.lean`, `_probe2.lean`, `_test.lean`, `_test2.lean` | — | probe / test |

## ladder — ladder construction

| File | Theorem(s) | Status |
|---|---|---|
| `ladder/HpeLadder.lean` | ladder construction | (line-local) |
| `ladder/HpeGlue.lean`, `PeakReduce.lean`, `PeakReductions.lean` | (copies) | copy |
| `ladder/ImportProbe.lean`, `Probe1.lean` | (probe) | probe |

## audit — evaluation scaffolding

| File | Theorem(s) | Status |
|---|---|---|
| `audit/PeaksEval.lean` | (evaluation scaffolding) | test |

## sratelean — probes

| File | Theorem(s) | Status |
|---|---|---|
| `sratelean/_probe_crt.lean`, `_probe_min.lean` | (probe) | probe |

---

## Summary

- **Kernel theorem files (rc=0, zero warnings, standard axioms + declared named inputs):**
  `PeakReduce.lean`, `PeakReductions.lean`, `HpeGlue.lean`, `LowerWall.lean`, `L2Cong.lean`,
  `L2Sep.lean`, `LowerWallSqrt2.lean`, `SymV.lean`, `SymVReverse.lean`, `InR2Full.lean`,
  `HLwallSqrt2.lean` (final assembly), `MVBridge.lean`, `MVS*.lean`, `ResidualSharp.lean`,
  `LogStrip.lean`, `TieFreeVCert.lean`, `VDeath.lean`.
- **Named (analytic/number-theory) inputs still open in mathlib 4.36.0:**
  `mv_rep_lower` (or equivalently `circle_method_main_term` = `siegel_walfisz` +
  `dirichlet_poly_mean_value` + `zero_density`), `AtMostTwoTallPeaks`, `FlatBound`,
  `InR2`, `TieFreeVDeath`, `MultiPeakVDeath`.
- The lower wall is the theorem `lowerWall_5m_ge_n` conditional on exactly the three named
  inputs `mv_rep_lower`, `AtMostTwoTallPeaks`, `FlatBound`.
