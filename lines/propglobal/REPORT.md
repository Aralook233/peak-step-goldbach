# propglobal — step-propagation under a global second-difference bound

Workdir `F:\GoldBach\hpe_work\propglobal`. **No submission.**

**Question (parent).** Does

> (A) round-0 S-bounds hold: `5m ≤ 2n` AND `n ≤ 5m`,
> (B) `D(S_t) ≤ C·(log N)²` for every round `t`  (global input, `D = max|g_i − g_{i−1}|`)

imply the S-bounds at round `t+1` (`5m′ ≤ 2n′` AND `n′ ≤ 5m′`)?

---

## 1. Verdict — NO.  The propagation theorem is FALSE, at the *minimum possible* D.

The refutation is the **flat-merged-list** mechanism (`F4`), which is compatible with
the smallest nonzero second difference `D = 2` at round 0 and `D = 0` at round 1.
The global D-bound is powerless against it, because a flat merged list has
`D₁ = 0` — the smoothest chain possible — yet still kills the round-1 lower S-bound.

**Exact minimal D for failure: `D = 2`** (round 0).  `D = 0` is impossible for a
round-0-S-valid list (a flat list has `m = 0`, so `n ≤ 5m` fails for `n ≥ 2`), and
second differences of even gaps are even, so `2` is the smallest attainable `D`.

---

## 2. Correction to the premise ("F4/F46 have huge second differences")

The parent's premise is **wrong at round 0**.  F4 and F46 both live in gaps
`{h−2, h, h+2}` with `h = primorial(n)`, so **the gaps are huge (~e^{θ(n)}), but
the second differences are ±2 (tiny)**.  Concretely:

| family | gaps | `D₀` (round 0) | `D₁` (round 1) |
|---|---|---|---|
| F4 | `h+2, h, h−2, h` (blocks) | **2** | **0** (flat `4h`) |
| F46 | `h+2, h, h, h, h−2, h` (B6) | **2** | **2h** (huge) |

The *huge* second difference appears **only at round 1 for F46** (`D₁ = 2h =
2·primorial(n)`), because the merged `[4h,6h]`-alternation jumps by `2h` per step.
F4 never develops a huge second difference — its merged list is flat (`4h, 4h, 4h, …`).

So: **the D-bound kills F46 (round 1), but does NOT kill F4 (any round).**

---

## 3. The sharpest counterexample — `F4(k)`

`F4(k)`: gaps `[h+2, h, h−2, h]^k · [h+2] · mirror`, `h = primorial(8k+2)`.

* `n = 8k+2`, `m = 2k−1`, `b = 0`, `E = 0`.
* `D₀ = 2`, `D₁ = 0` (merged list = flat `4h`, `n′ = m`, `m′ = 0`).
* Round 0 (all four conditions) hold for every `k ≥ 4` (`n ≥ 34`).
* Round 1: `n′ = m = 2k−1`, `m′ = 0` ⇒ **`S-lower′` (`n′ ≤ 5m′`) fails**: `2k−1 ≤ 0` is false.
* **Locally ADMISSIBLE** (engine-verified): offsets stay in ≤ 2 residue classes
  mod every `q ≤ n` (each `+2` is cancelled inside a block), so no pin is needed.

The smallest serious instance is **`F4(4)`, `n = 34`** (`m = 7`, `D₀ = 2`, `D₁ = 0`,
round-0 all-valid, round-1 `S-lower′` fails).  For the S-bounds-only reading the
absolute minimum is **`[2,4,2]` at `n = 4`** (`m = 1`, `D₀ = 2`, `D₁ = 0`,
ADMISSIBLE, round-0 S-bounds hold, round-1 `n′ = 1, m′ = 0` fails).

The D-bound is satisfied *trivially* by F4: `D₀ = 2`, `D₁ = 0` are constants, so
`D(S_t) ≤ C·log²N` for every fixed `C > 0` and all large `N`.  The bound adds
nothing on the S-lower side.

---

## 4. The structural split (what the D-bound does and does not do)

| round-1 S-bound | can it fail with small `D`? | evidence | mechanism |
|---|---|---|---|
| `S-lower′` `n′ ≤ 5m′` | **YES, at `D = 2`** | `F4`, `[2,4,2]`, exhaustive `n≤17/21`, 771+ random hits | flat/near-flat merged list ⇒ `m′ ≤ m/5`; `D₁ = 0` |
| `S-upper′` `5m′ ≤ 2n′` | **not found admissible with small `D`** | exhaustive `{2,4,6,8,10}` `n≤15..21`, 400k random (`D₀≤6`): **0** | alternation `[4h,6h]` needs two merged magnitudes ≡ 0 mod all small primes ⇒ `D₁ = 2h` huge |

* Exhaustive palindromic search (round-0 S-valid, **locally admissible**):
  `{2,4}` `n≤21`, `{2,4,6}` `n≤21`, `{2,4,6,8}` `n≤17`, `{2,4,6,8,10}` `n≤15`
  ⇒ **0** S-upper′ failures; the S-lower′ failures all have `D₀ = 2`.
* Random search (400k trials, `D₀ ≤ 2/4/6`, round-0 S-valid, admissible):
  **0** S-upper′ failures; hundreds of S-lower′ failures.

The only admissible S-upper′ failures (`F46(j=21)`, and the real-data
`N = 2270` from the propagation census) all have `D₁ = 2h` (or the real-data
equivalent) — **huge**, hence killed by `D ≤ C log²N`.

So the global D-bound is a *one-sided* regularity input: it plausibly secures
`S-upper′`, but it is provably powerless for `S-lower′`.  Since the conjunction
needs both, **no propagation theorem exists under (A)+(B).**

---

## 5. The parent's "D-local functional" hint is FALSE

The hint "each merged gap is a sum of ≤ `D/2+2` original gaps" is false.  With
`D = 2` a merged gap can span arbitrarily many original gaps, because a long
strictly-monotone even run (e.g. `2,4,6,…,2k,…,6,4,2`) has second differences `±2`
but the run length is bounded by the **peak height**, not by `D`.  Concrete:

`g = [2,4,6,8,6,4,2,4,6,8,6,4,2]` has `D = 2`, peaks at 0-based gap-indices `3`
and `9`, and the single merged gap `= 8+6+4+2+4+6 = 30` spans **6** original gaps,
whereas `D/2+2 = 3`.  The image is **not** a D-local functional; it is a functional
of the peak *heights*, which are `O(max gap)` and can be arbitrarily large at `D = 2`.

This is exactly *why* the propagation fails: the step operator telescopes over
long monotone runs, and a flat merged list (`m′ = 0`) is compatible with the
smoothest possible chain (`D = 2`, then `0`).

---

## 6. Verified tables (exact, engine-checked)

```
tag                              n    m   b   E  D0  D1     Sup0 Slo0   n1  m1  b1  Sup1 Slo1 verdict
F4(k=4) n=34                    34    7   0   0   2   0       1    1    7   0   0    1    0 ADMISSIBLE
F4(k=5) n=42                    42    9   0   0   2   0       1    1    9   0   0    1    0 ADMISSIBLE
F4(k=6) n=50                    50   11   0   0   2   0       1    1   11   0   0    1    0 ADMISSIBLE
F4(k=7) n=58                    58   13   0   0   2   0       1    1   13   0   0    1    0 ADMISSIBLE
F46(j=4,k=12) n=146            146   31   0  16   2 2h~1e52   1    1   31   6   4    1    0 ADMISSIBLE
F46(j=20,k=28) n=466           466   95   0  80   2 2h~1e133  1    1   95  38  36    1    1 ADMISSIBLE
F46(j=21,k=29) n=486           486   99   0  84   2 2h~1e139  1    1   99  40  38    0    1 ADMISSIBLE
[2,4,2]                           4    1   0   0   2   0       1    1    1   0   0    1    0 ADMISSIBLE
[2,4,2,4,2]                       6    2   1   0   2   0       1    1    2   0   0    1    0 PINNED
```

Columns: `Sup0/Slo0` = round-0 S-bounds; `Sup1/Slo1` = round-1 S-bounds;
`n1 = m`, `m1 = m′`.  `F4` rows: `Slo1 = 0` = the round-1 lower S-bound fails with
`D₀ = 2, D₁ = 0`.  `F46(j=21)` row: `Sup1 = 0` = the round-1 upper S-bound fails,
but only with `D₁ = 2h` (huge).  (`F46` `D₁` printed as `2h~…` for readability;
the exact `D₁ = 2·primorial(n)` is in the verify output.)

---

## 7. Exact statements

**Refuted theorem.** For every `C > 0` there is no implication
`(5m ≤ 2n ∧ n ≤ 5m) ∧ (∀t: D(S_t) ≤ C log²N)  ⇒  (5m′ ≤ 2n′ ∧ n′ ≤ 5m′)`.

**Counterexample (theorem, unconditional).** For each `k ≥ 4`, the gap list
`F4(k)` (palindromic, even, locally admissible) satisfies
`n = 8k+2`, `m = 2k−1`, `b = E = 0`, `D₀ = 2`, `D₁ = 0`,
round-0 `5m ≤ 2n` and `n ≤ 5m`, yet `n′ = 2k−1 > 0 = 5m′` (round-1 `S-lower′` fails).

**Minimal-D statement.** The least second difference at which a round-0-S-valid
list can fail a round-1 S-bound is **`D = 2`**, attained at round 0 by `F4` (and
already by `[2,4,2]`, `n = 4`); at round 1 the failing list has `D₁ = 0`.  `D = 0`
is excluded because it forces `m = 0`.

---

## 8. Files

* `analyze.py` — families + minimal-n examples + exhaustive small-alphabet search.
* `search2.py` — S-upper′ exhaustive (palindromic) + random search.
* `verify.py` — final verified table (this report §6).
* `REPORT.md` — this report.

*(No submission; result delivered to parent.)*
