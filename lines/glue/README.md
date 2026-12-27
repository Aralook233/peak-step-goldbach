# glue: conditional reduction HpeInput → L-goldbach-hpe18v-peaks

Work dir: `F:\GoldBach\hpe_work\glue`. **No submission.**

| File | Content |
|---|---|
| `HpeGlue.lean` | The conditional reduction module. Defines `HpeInput` (the explicit number-theoretic input), `hpeStatement` (the frozen statement, verbatim), and proves `hpe18vPeaks_of_HpeInput : HpeInput → hpeStatement`. No `sorry`/`admit`/`axiom`. |
| `PeakReduce.lean` / `PeakReductions.lean` | Byte-identical (SHA256-verified) copies of the kernel-checked modules from prove_a / prove_c, placed here because this toolchain's module system (`lean -R <root> -o <name>.olean`) requires sources under the module root. |
| `AxiomsProbe.lean` / `axioms_out.txt` | `#print axioms` for all headline theorems |
| `propagation_probe.py` | Evidence that per-iterate hypotheses are necessary (counterexample search) |
| `run_compile.ps1` | Compile script (lead's recipe: direct `lean.exe` 4.36.0 + LEAN_PATH) |

## 1. Compile status

```
lean -R F:\GoldBach\hpe_work\glue -DautoImplicit=false -DrelaxedAutoImplicit=false -o HpeGlue.olean HpeGlue.lean
  -> RC = 0, 0 errors, 0 warnings        (compile_rc.txt = 0, output LINES = 0)
```

LEAN_PATH = glue dir + the 8 markel-lean package build dirs (mathlib, aesop,
batteries, Qq, plausible, proofwidgets, importGraph, LeanSearchClient), same
recipe as prove_a/prove_c. The only deviation: this toolchain emits no olean
for module-less files, so the two kernel files are rebuilt here with
`-R <root> -o <name>.olean` (which also fixes their `PeakReduce.corU` name
clash — both declare it, so only PeakReductions is imported; this reduction
needs only its `upper_sufficient`/`lower_sufficient`).

`#print axioms` on `hpe18vPeaks_of_HpeInput, step_card_eq, mOfGaps_eq_card_filter,
sortedSeq_of_mem, sortedSeq_lt_iff_lt, getD_gapListAux, gapListOf_nOf`:

```
depends on axioms: [propext, Classical.choice, Quot.sound]
```

— exactly the three Mathlib foundations, no `sorryAx`. Guard scan over
HpeGlue.lean: 0 occurrences of sorry/admit/axiom.

## 2. The statement

`HpeInput : Prop` — for some N₀ ≥ 32, for every even N ≥ N₀ and every
t < (1 + log₂ N)/5, at the iterate S_t = step^[t] G(N):

1. `0 < |S_t|` — Goldbach pairs survive t rounds of peak coarsening;
2. `15 · b(S_t) ≤ |S_t|` (U-condition, exact ℕ form of b ≤ n/15);
3. `5 · E(S_t) + 30 ≤ |S_t|` (L-condition, exact ℕ form of E ≤ n/5 − 6);

where b, E are the PeakReductions invariants of `gapListOf S_t :=
PeakReduce.gapList (sortedSeq S_t) |S_t|` (b = # pairs of strict peaks at
distance 2, E = Σ(ℓ−3)₊ over maximal runs of consecutive non-peak interior
gaps). The optional D(N) ≤ C·(log N)² input is not needed for this
conditional proof.

`hpeStatement : Prop` is the frozen statement of L-goldbach-hpe18v-peaks,
copied verbatim from prepare_hpe.json (same step operator: consecutive
quadruples, one-shot per round, kept element = left endpoint of the interior
gap strictly exceeding both neighbours; t range t < k/5 with
k = 1 + Nat.log 2 N).

## 3. The theorem

`HpeGlue.hpe18vPeaks_of_HpeInput : HpeInput → hpeStatement`.

Glue lemmas (all kernel-checked):

* `sortedSeq S i` = i-th smallest element of S via `Finset.orderEmbOfFin`
  (strictly monotone, `sortedSeq_lt_iff_lt` / `sortedSeq_le_iff_le`,
  bijective onto S via `sortedSeq_of_mem`).
* `gapListOf_getD` / `gapListOf_nOf` — gap access and nOf = |S|.
* `gapPeakIdx g j` — strict interior peak at 0-based gap index j;
  `mOfGaps_eq_card_filter : mOfGaps g = |{j | gapPeakIdx g j}|` (induction
  on g, position shift `p ↦ p+1`).
* `step_eq_image : step S = {sortedSeq S j | gapPeakIdx (gapListOf S) j}` —
  the step's kept elements are exactly the left endpoints of strict peak
  gaps (double inclusion; `adj` forces immediate predecessor/successor).
* `step_card_eq : |step S| = mOfGaps (gapListOf S)` (image cardinality).

Then per round: `upper_sufficient` turns 15b ≤ n into 5|S_{t+1}| ≤ 2|S_t|,
`lower_sufficient` turns 5E+30 ≤ n into |S_t| ≤ 5|S_{t+1}|, and clause 1
gives 0 < |S_t|.

## 4. Why the input is per-iterate (not just at G(N))

The U/L conditions do **not** propagate under one step. Witness (also in
propagation_probe.py): the even gap list

  [2,4,2, 2,12,2, 2,4,2, 2,12,2, 2,4,2, 2,12,2, 2,4,2, 2,4,2, 2,4,2, 2,4,2]

has n = 31, m = 10, b = 0, E = 0 — round-0 conditions 15b=0 ≤ 31,
5E+30 = 30 ≤ 31 and 31 ≤ 50 ≤ 62 all hold. Its step gaps are
[8,16,8,16,8,16,8,8,8] with n' = 10, m' = 3, b' = 2: the U-condition
fails at round 1 (15·2 = 30 ≰ 10). A randomized scan (200 000 even gap
lists over {2,4,6,8,10}, lengths 10–40) found 603 round-0-valid lists whose
round-1 conditions fail. So any HpeInput that only constrains G(N) cannot
prove the t-range unless a genuine propagation theorem is proved first —
that is research, not glue, and a future propagation theorem can replace
clauses 2–3 at t > 0 without touching this file.

## 5. How the lead can use it

The remaining work is exactly: prove HpeInput (or refute it). Clause 1 for
t = 0 is large-even Goldbach; clauses 2–3 for t = 0 are the "generic
Goldbach gap list" statements (b ≤ n/15, E ≤ n/5 − 6), which
PeakReductions shows are equivalent to the round-0 inequalities
5m ≤ 2n, n ≤ 5m; the t > 0 clauses are the stability statements this module
leaves as explicit assumptions (candidates for future propagation or
D(N)-based discharge, cf. the witness above).
