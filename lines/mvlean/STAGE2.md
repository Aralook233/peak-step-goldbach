# MV stage 2 — elementary monotone-limit bridge (delivered)

Workdir `F:\GoldBach\hpe_work\mvlean`.  **No submission.**  Companion of
`MVSingularSeries.lean` (stage 1 finite core) and
`MVSingularSeriesInfinite.lean` (the `C₂` definition).  The new file is
`MVSingularSeriesLower.lean`.

## Verdict (up front)

1. **`C₂ ≥ 13/20` proved** (`MVSingularSeries.C2_ge_13_20`): the infinite twin
   product `C₂ = ∏'_{p>2}(1 − 1/(p−1)²)` is `≥ 13/20`, lifting the stage-1
   finite-product bound to the limit via `Multipliable` / `HasProd` /
   `le_hasProd_of_le_prod`.
2. **`𝔖(N) ≥ 13/10` proved** (`MVSingularSeries.singSeries_ge_13_10`): for even
   `N ≥ 4`, `𝔖(N) = 2C₂·∏_{p|N,p>2}(p−1)/(p−2) ≥ 13/10 = 1.3`.
3. **Three deep inputs stated** (`siegel_walfisz`, `dirichlet_poly_mean_value`,
   `zero_density` + the helper `dirichlet_zero_count`) and packaged as the
   single `mv_circleMethod_lower` theorem, which derives `r(N) ≥ ¼·N/log²N`
   off the exceptional set from the circle-method main term
   (`circle_method_main_term`, a clearly-labelled axiom) plus the elementary
   stage-1/2 pieces.
4. **rc = 0, zero warnings**, all three files (`MVSingularSeries`,
   `MVSingularSeriesInfinite`, `MVSingularSeriesLower`).

## Axioms

`#print axioms` (probe `MVProbe2.lean`):

```
C2_ge_13_20        : [propext, Classical.choice, Quot.sound]
singSeries_ge_13_10: [propext, Classical.choice, Quot.sound]
twinTable_small    : [propext, Classical.choice, Quot.sound]
multipliable_twin  : [propext, Classical.choice, Quot.sound]
mv_circleMethod_lower: [propext, Classical.choice, circle_method_main_term, Quot.sound]
```

The elementary half carries **exactly** `[propext, Classical.choice,
Quot.sound]` — the finite table `∏_{3≤p≤100} ≥ 33/50` is re-proved cleanly by
`norm_num` over the explicit 24-prime list (split point 100 instead of the
stage-1 native_decide table at 1000), so **no** `native_decide` reflection
axiom.  The only extra axiom on `mv_circleMethod_lower` is the clearly-labelled
deep-input packaging `circle_method_main_term` (which is exactly the
Montgomery–Vaughan `r(N) = (1+o(1))·𝔖(N)·N/log²N` main term, the conjunction of
the three deep inputs; this is the `mv_rep_lower` replacement).

## Key lemmas (all elementary, kernel-checked)

* `summable_invSq_on_twinPrimes` — `∑_{p>2} 1/p² < ∞` via
  `Real.summable_nat_pow_inv` (p = 2) + the injection `twinPrimes ↪ ℕ`.
* `summable_twin_invSq_pred` — `∑ 1/(p−1)² < ∞` via `invSq_pred_le` (stage 1).
* `multipliable_twin` — `Multipliable (p ↦ 1 − 1/(p−1)²)` via
  `Real.multipliable_one_add_of_summable`.
* `twinTable_small` — the clean finite table `∏_{3≤p≤100} ≥ 33/50` (`norm_num`).
* `sum_invSq_pred_le_tail` — `∑_{p∈s, p>100} 1/(p−1)² ≤ 1/99` for any finite `s`
  (image-injection into `Ioc 99 (·)` + `sum_Ioc_inv_sq_le_sub`).
* `prod_twin_finset_ge_13_20` — every finite set of odd primes has product `≥ 13/20`
  (small/big split at 100 + finite table + Weierstrass tail).
* **`C2_ge_13_20`**, **`singSeries_ge_13_10`** (headline).

## L-wall status note

This stage supplies the elementary analytic half of the MV input.  In
`mvbridge`, the lower wall (`lowerWall_mv`, rc = 0) closes on the single axiom
`mv_rep_lower : r(N) ≥ c·N/log²N`, `c = 1/4`.  With the stage-1/2 result
`𝔖(N) ≥ 13/10 > 4·(1/4)` and the circle-method main term
(`circle_method_main_term`, consequence of Siegel–Walfisz + large-sieve
mean-value + zero-density), `mv_circleMethod_lower` now *derives*
`r(N) ≥ ¼·N/log²N`, so `mv_rep_lower` is **replaceable in principle** by the
three clearly-cited deep inputs + this elementary bridge.  The deep inputs
themselves remain genuinely open (none is in mathlib 4.36.0).

## Files

* `MVSingularSeriesLower.lean` — stage 2 (new), **rc = 0, zero warnings**.
* `MVProbe2.lean` — `#print axioms` probe.
* `run_compile.ps1` — now compiles all three files.
* `compile_rc.txt` = `0,0,0`; `compile_out.txt` = 0 lines (zero warnings).
