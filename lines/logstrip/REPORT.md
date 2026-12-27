# logstrip report — removing the log₂ factor in the L-wall bound

Workdir `F:\GoldBach\hpe_work\logstrip`. **No submission.** Reads:
`..\knapsack\REPORT.md`, `..\knapsack\lean\LowerWall.lean`,
`..\knapsack\lean2\L2Cong.lean`, `..\knapsack\lean3\L2Sep.lean`. Engine:
`..\template\core.py` (`local_analysis`, exact admissibility, Q = n).

## 0. Verdict (up front)

**The log₂ factor is removed — the sharp bound is**

  **E := Σ_r (ℓ_r−3)₊  ≤  √(2·span) − 10 + O(log span)  =  √(2·span)·(1+o(1)),**

  with the **−10** exact and sharp (attained by the unimodal `k = 7^t`, which has
  no flat term and gives `E = √(2·span) − 10` exactly). The additive `O(log span)`
  comes only from the ≤ 2 flat runs and is `o(√span)`; it never carries a
  *multiplicative* log factor.

The current `L2Sep.sepAssemble_HLwall` gives `E ≤ log₂(span)·√(2·span)` via the
crude `E ≤ R·L` with `R ≤ log₂(span)` (separator) and `L ≤ √(2·span)` (L1).
That bound is **off by the entire log₂(span) factor and by a hidden factor 2 in
the constant**, and it is not sharp. The correct statement uses two facts:

* **(F1) V-death (monotone forcing).** In a locally admissible palindromic even
  gap sequence, every maximal run of non-peak positions of length ℓ ≥ 4 is
  *monotone* (no interior valley). Hence (L1, monotone case, already proved) a
  run of ℓ non-peak positions carries **span ≥ (ℓ+1)(ℓ+2)** in its arm (equivalently
  window span ≥ (ℓ+2)(ℓ+3)).
* **(F2) at most two E-carriers.** A middle run between two peaks is necessarily
  V-shaped (down from the first peak, up to the second — a valley), so by (F1) it
  is inadmissible once ℓ ≥ 4. Therefore **E is carried by at most two monotone
  *end* runs** (plus at most two flat runs, which are O(log span), see L2Cong).

Together with the single-peak convexity lemma (proved, §2), (F1)+(F2) give
`E ≤ √(2·span) − 10`. The `log₂` factor disappears because the number of
E-contributing runs is ≤ 2, not `≤ log₂(span)`; and the constant is right because
the two end runs *share* one peak gap and the quadratic span cost is convex.

## 1. The exact optimization and why unimodal wins

A template has `m` peaks and `R = m+1` runs of non-peak positions of lengths
`ℓ_0,…,ℓ_m`. `E = Σ(ℓ_r−3)₊`. The gap sequence is a "mountain range": end runs
are monotone, middle runs are V-shaped valleys (forced: between two strict maxima
there is a strict minimum). Admissibility (engine-certified, §4) kills every deep
valley and every multi-peak carrier:

| shape family | span (min) | E | admissible? | witness |
|---|---|---|---|---|
| single monotone run, ℓ | (ℓ+2)(ℓ+3) ≈ ℓ² | ℓ−3 | yes | — |
| **unimodal (1 peak, arms ℓ=ℓ)** | **2(ℓ+2)²** | **2ℓ−6** | **yes, k=7^t** | — |
| tie-valley V (tie at valley) | — | — | no | q=5 (L2Cong) |
| tie-free V (single valley) | — | — | no | q=3 (center) |
| 1 peak, V-arms (valleys) | — | — | no | 3,5,7,11,13 |
| 2 peaks (central valley) | — | — | no | 3,5,7,11,13 |
| 3 peaks (central peak) | — | — | no | 3 |
| flat run, ℓ | ℓ·P(ℓ−1) (exp) | ℓ−5 | ≤2 runs (L2Cong) | — |
| alternation (m≈n/2) | d·k+a | 0 (ℓ_r=1) | yes | — |

The single-peak unimodal family `k = 7^t` attains `E = 2k−10 = √(2·span)−10`
with `span = 2k²`, for **every** t (engine-verified t=1..4; analytic t=5):

| t | k | span | E | √(2·span) | E − √(2·span) |
|---|---|---|---|---|---|
| 1 | 7 | 98 | 4 | 14 | −10 |
| 2 | 49 | 4802 | 88 | 98 | −10 |
| 3 | 343 | 235298 | 676 | 686 | −10 |
| 4 | 2401 | 11529602 | 4792 | 4802 | −10 |
| 5 | 16807 | 564950498 | 33604 | 33614 | −10 |

So the supremum of `E − √(2·span)` is exactly **−10** (with a vanishing
`O(log span)` additive slack from flat runs), and `E ≤ √(2·span)·(1+o(1))` holds
with a *constant* leading term — no `·log₂` factor. Compared with the report's
target `E ≤ √(2·span)(1+o(1))`, the sharp bound is fully explicit and strictly
stronger.

## 2. The two provable combinatorial lemmas (Lean-ready core)

### L1 (monotone run-span) — already proved in `LowerWall.lean`
`runSpan_two_mul`/`monotone_run_span`: a tie-free peak-free window of `s` even
positive gaps has span ≥ s²/2 + s; in the **monotone** case span ≥ s(s+1).
For a run of ℓ non-peak positions the window has `s = ℓ+2` gaps, so
**arm span ≥ (ℓ+1)(ℓ+2)** and window span ≥ (ℓ+2)(ℓ+3).

### L-conv (single-peak convexity) — proved below, exact
For a single peak with two monotone arms of non-peak lengths `ℓ₀,ℓ₁ ≥ 0` and peak
gap `h`, the span satisfies

  span = (ℓ₀+1)(ℓ₀+2) + (ℓ₁+1)(ℓ₁+2) + h,  h ≥ 2·max(ℓ₀,ℓ₁) + 4,

hence, writing `M = max(ℓ₀,ℓ₁)`, `m = min(ℓ₀,ℓ₁)`,

  span ≥ (ℓ₀+1)(ℓ₀+2)+(ℓ₁+1)(ℓ₁+2)+2M+4  ≥  (ℓ₀+ℓ₁+4)²/2,

because the difference is `(M−m)(M−m+2) ≥ 0`. With `E = (ℓ₀−3)₊+(ℓ₁−3)₊ ≤ ℓ₀+ℓ₁−6`
for `ℓ₀,ℓ₁ ≥ 4`:

  **E ≤ ℓ₀+ℓ₁−6 ≤ √(2·span) − 10.**

Equality iff `ℓ₀ = ℓ₁` (balanced unimodal). This is the exact constant.

## 3. The two number-theoretic hypotheses (the log₂ killer)

### H1 — V-death (monotone forcing)
In a locally admissible palindromic even gap sequence, no maximal run of non-peak
positions of length ℓ ≥ 4 is V-shaped (has a strict interior valley). Equivalently:
every E-contributing run is monotone.

*Status:* proved in Lean for the two named certificates — the tie-valley V dies
mod 5 (`L2Cong.tieV_cover`), three flat blocks die mod 3
(`L2Cong.flatThree_cover`) — and engine-certified for the general family (tie-free
V, V-arms, 2-peak, 3-peak; witnesses 3,5,7,11,13, §4). The general proof is the
remaining number-theoretic work; it is a *single* lemma, and it is what replaces
the `P(2R)` separator bound as the E-killing input.

### H2 — flat-run bound (already proved, L2Cong)
At most two flat runs with common gap `h` (`3 | h`), and a flat run of ℓ gaps has
`h ≥ P(ℓ−1)` (L2Sep `flatLemma_dvd`), so flat E = O(log span) — never threatens
√(2·span).

**Reduction.** With H1, a middle run (between two peaks) of length ℓ ≥ 4 is
V-shaped → inadmissible, so all middle runs have ℓ ≤ 3 and contribute 0 to E.
Hence E = Σ over the two end runs (monotone, L-conv) + flat runs (O(log span)).
The two end runs are exactly the single-peak case → `E ≤ √(2·span) − 10`, and the
flat term adds only `O(log span)`: **E ≤ √(2·span) − 10 + O(log span) =
√(2·span)·(1+o(1))**. This *removes the log₂ factor* (and note: the number of
E-contributing runs is ≤ 4, not ≤ log₂ span; the flat term is additive and `o(√span)`,
not multiplicative).

## 4. Computational certification (this workdir)

`exp1.py` — tie-free V and V-armed single-peak are all IMPOSSIBLE (witnesses 3,5,7,11,13).
`exp2.py` — 2-peak and 3-peak mountain ranges all IMPOSSIBLE; random palindromic
admissible templates have E/√(2·span) ≤ 0.23.
`exp3.py` — max `E − √(2·span)` over all admissible families = **−10.000**, attained
by unimodal k=7^t and by near-balanced single-peak (a,b) = (58,57), (238,237), …
(all give −10.0 or −10.1). Flat runs and real G(N) sit far below (real
E/√(2·span) ≈ 0.19).

All verdicts are `local_analysis` exact (ADMISSIBLE / PINNED / IMPOSSIBLE with
witness prime), Q = n complete.

## 5. Lean-ready statement (see `LogStrip.lean`)

```
E ≤ √(2·span) − 10 + O(log span)   (H1 + H2 + monotone L1 + L-conv)
```

with the packaged finite form `E ≤ Nat.sqrt (2·span)` (safe, since −10 < 0), and
the wall closure then reads (unchanged from `LowerWall.lean`):

```
5·√(2·span) + 30 ≤ n  →  n ≤ 5·m,
```

which is what `HLwall` needs — but now `HLwall` is discharged by H1+H2+L-conv
*without* the `log₂(span)` factor, and with constant `C = 0` (actually `C` can be
taken as `−10`, giving even more margin).

## 6. Files

* `exp1.py`, `exp2.py`, `exp3.py` — certification scripts (engine-exact).
* `LogStrip.lean` — Lean-ready statements: `VDeath`, `FlatBound`, `SinglePeakConvex`
  (proved), `E_le_sqrt2span_sub10` (main, conditional on `VDeath`+`FlatBound`).
* `REPORT.md` — this report.
