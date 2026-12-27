# STATUS — one-page honest summary

> **L-goldbach-hpe18v-peaks** · campaign record · last consolidated 2026-12-27

## Verdict (read this first)

**OPEN.** This repository is a **campaign record, not a proof**. The desk claim
(strong Goldbach) is **open**; no proof is claimed, no submission was made, and no
unbounded failure family was found. The reduction chain is fully machine-checked
(Lean kernel + exact engines); it terminates at a single minimal missing input that
no independent line could close. **Nothing here should be read as a proof.**

## The frozen statement

For all large even `N`, the full antipodal set `G(N) = {p : p, N−p prime}` under the
peak-picking operator `step` must satisfy, for every round `t < k/5` (`k = 1+⌊log₂ N⌋`):

```
0 < |S_t| ,   |S_t| ≤ 5|S_{t+1}| ,   5|S_{t+1}| ≤ 2|S_t|
```

i.e. `n/5 ≤ m ≤ 2n/5` per round. This statement implies strong Goldbach
(`r(N) ≥ c·N^0.26438…`). The chain step → curvature → tie identity → CorU/CorL →
U/L equivalence → sign autocorrelation S → cot-weighted sum is **kernel-checked
(rc=0, axioms only `propext`/`Classical.choice`/`Quot.sound`)**, and the
U/L/S equivalences are **engine-certified (0 violations)**.

## The two walls

### L-wall (`5m ≥ n`) — formalized to exactly 3 named inputs

The lower wall is a **Lean theorem** `lowerWall_5m_ge_n` conditional on **three named
inputs**:

1. `mv_rep_lower` — Montgomery–Vaughan almost-all lower bound `r(N) ≥ ¼·N/log²N`
   (off an exceptional set); itself in principle replaceable by **three deep inputs**
   (Siegel–Walfisz with saving, Dirichlet polynomial mean-value / large sieve, zero
   density) plus an elementary kernel bridge (`mv_circleMethod_lower`).
2. `AtMostTwoTallPeaks` — the `m ≤ 2` structural gate (discharged by `vcert` + `L2Cong`).
3. `FlatBound` — the flat-run bound (absorbed into the additive constant `C₀ = 7`).

The formerly black-box `HLwallSqrt2` (`E ≤ √(4·span) − 16`) is now an **assembly
theorem** (`l12lean/HLwallSqrt2.lean`), not an assumption. Axiom list:
`[propext, Classical.choice, mv_rep_lower, AtMostTwoTallPeaks, FlatBound, Quot.sound]`.

### U-wall (`5m ≤ 2n`) — exactly level-2, 21-line convergence

The upper wall is **not closed**. Its precise deficit is the **reflected 24-prime
`(2,10)`-alternation pattern** (Dickson level); minimal admissible violation
`n=12, span=56, 5m−2n = +1`. **21 independent lines** converge on the same verdict:
the upper wall **is** level-2 gap-independence. Net: 7 hard deliverables + 2 soft
findings + 1 kernel analytic support + 11 structural deaths (see
`docs/FINAL_STATUS.md` §5.16).

## Computation: N0 = 1,661,020

Exhaustive census (clean C + two independent programs + 4M certificates + byte-exact
regression) over even `N ∈ [32, 1e7]`: exactly **3271 failing N, all ≤ 1,661,018**;
minimal **N0 = 1,661,020**; zero failures in `[1,661,020, 1e7]`, probes clean to `1e8`.
T=5 window ≈ 5.05M and T=6 window ≈ 413k examples: **0 failures**. (By round:
118/255/1094/1785/19; by type: 3175 lower / 96 upper.)

## Beurling classification (capstone)

On the parity-Beurling + PNT class, **wall ⟺ level-2 gap independence** (both
directions). **Thm A (sufficient)**: `E[m]=(n−3)/3`, `Var=2n/45` exactly (Eulerian),
Chebyshev gives `5m = 5n/3 ± O(n^{3/4}) ∈ [n,2n]` with margin `n/3`. **Thm B
(necessary)**: a planted CRT system (PNT + reflection + full admissibility) attains
`E_N/n = −0.5` (the span-56 word) and breaks the upper wall. **Asymmetry**: the lower
wall is protected by the span law L1+L2 alone; level-2 is load-bearing only for the
upper wall (anti-alternation).

## The M2-missing-module blueprint

`docs/toolforge/DESIGN.md` pins the "level-2 tool" as three modules — M1 (input
filter, exists) + M3 (arithmetic evaluator, shape exists) + **M2 (order-sensitive
weight) = MISSING = the crux**. The precise spec requires simultaneously
`W ≥ 1_{alternating window}`, `ΣW ≤ n/15 + o(n)`, and `ΣW = Σ κ(δ)R_k(δ;N)` with
order-blind coefficients; those two requirements are **mutually exclusive** by seven
no-go proofs (hook / gt / level3 / gpy / chen / delta / kiln). The exact gap is a
**7.5× tightening** (`n/2 → n/15`, straddling the exchangeable value `2n/15`). Verdict:
**M2 is the level-2 proof itself; its level-1 component is structurally impossible.**

## The minimal missing theorem

Every surviving line converges on **H2.3 / S-FLUC / GCH**:

```
4·SDD ≥ −0.348n   ⟺   E_N ≥ −(4n/15 + O(W))   ⟺   H(C)   ⟺   δ-window
```

with `E_N = S + (n−3)/3`. It is strictly weaker than the (falsified) sup-Fourier
`H(ε)` and strictly stronger than short-scale GRH; **no strictly weaker statement
closes either wall** (route1 Thm E). GRH — even if fully accepted — does not close the
desk (almost-all ≠ all-N; 2-point ≠ 8-point correlation).

## Status-marker legend

- `[kernel-checked]` — Lean 4 kernel compiled, `rc=0`, zero warnings, axioms ⊆
  `{propext, Classical.choice, Quot.sound}` (+ declared named inputs), no `sorry`.
- `[engine-certified]` — deterministic exact computation / exhaustive search / DP
  certificate / admissibility engine (0 violations or an exact certificate).
- `[numerical]` — finite numerical measurement, **not a proof**.
- `[open]` — an unproved hypothesis/theorem.

## The no-proof statement

This repository does **not** contain, and does **not** claim, a proof of the Goldbach
conjecture, of the frozen statement, or of either wall. It is a reproducible record of
what was proven (the reduction chain and the conditional lower wall), what was falsified,
and where the campaign stopped. See `README.md` and `PUSHING.md` before using or
distributing it.
