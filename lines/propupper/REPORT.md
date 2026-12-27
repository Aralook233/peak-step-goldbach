# propupper report — S-upper propagation under the D-bound (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\propupper`. **No submission.**

**Question (lead).** Does

> (H1) round-0 S-upper: `5m ≤ 2n` ,
> (H2) `D(S_t) ≤ C·(log N)²` for every round `t`   (D = max second difference `max|g_i − g_{i−1}|`)

imply round-1 S-upper `5m′ ≤ 2n′` (recall `n′ = m`, `m′` = peaks of the merged gap list)?

---

## 0. Verdict — NO.  The claim is REFUTED, by exact real Goldbach data.

The sharpest counterexample is **G(650)** (a genuine Goldbach prime-gap sequence):

| round | n | m | D | 5m vs 2n |
|---|---|---|---|---|
| 0 | 42 | 12 | 24 | 60 ≤ 84 ✓ (S-upper holds) |
| 1 | 12 | 5 | **42** | **25 > 24 ✗** (S-upper fails, margin 1) |
| 2 | 5 | 1 | 36 | 5 ≤ 10 ✓ |

`log²(650) = 41.951`, and `max_t D(S_t) = 42 = 1.0012·log²N`. So **for every
C ≥ 1.0012** the sequence satisfies `D(S_t) ≤ C·log²N` at every round, satisfies
round-0 S-upper, yet **violates round-1 S-upper**. The D-bound, even at the
sharpest possible scale (C ≈ 1), does **not** secure round-1 S-upper.

The **largest-margin** counterexample is **G(2398)** (margin 6): round-0 `5m=110 ≤ 148=2n`
holds; round-1 `n′=22, m′=10`, `5m′=50 > 44=2n′`; and
`(D₀,D₁,D₂,D₃) = (66, 174, 96, 366)` with `max = 366 = 6.04·log²(2398)`.

---

## 1. The full real-data census (exact, to N = 2×10⁵)

Round-1 S-upper failures with round-0 S-upper holding are **exactly 9 values**,
all ≤ 4814:

```
  N      n    m    n'   m'   D0   D1   D2   D1/log²N   margin (5m'−2n')
 650    42   12   12    5    24   42   36     1.001       1
 874    38   14   14    6    42   48   24     1.046       2
1230   110   36   36   15    34   64   86     1.264       3
1286    43   12   12    5    78  120   36     2.341       1
2270    82   22   22    9   132  126  180     2.110       1
2398    74   22   22   10    66  174   96     2.873       6
3658    94   27   27   11    96  216  138     3.209       1
4526   114   34   34   14   138  288  312     4.065       2
4814   120   37   37   15   144  246  258     3.422       1
```

For **every even N with 4814 < N ≤ 2×10⁵**, round-0 S-upper implies round-1
S-upper (there are simply no round-1 S-upper failures there — no D-bound is
needed). At N = 2¹⁶…2²⁰ the same holds (`m′/m ≈ 0.32 ≪ 0.4`; contract report).

So the D-bound is **not** the operative input: at large N round-1 S-upper never
fails regardless of D; at small N it fails **with** D = O(log²N). Both sides
contradict the claimed implication.

---

## 2. Why the plan's proof strategy is invalid

Plan step (2): "round-1 distance-2 peak pairs force an alternation run whose
cost exceeds the budget unless D is large." **This is false.**

* A round-1 distance-2 peak pair is a **merged** alternation
  `M_j > M_{j+1} < M_{j+2}` of **merged** gaps. The run-cost lemma
  (cover Lemma B, `q|d` for `q ≤ k+1`) is a statement about **original**
  alternation runs `(a,b,a,…,a,b)` — a different object. Applying it to merged
  gaps is a category error.

* Merged alternation does **not** force large D. G(650) has `b′ = 4` distance-2
  merged peak pairs with `D₁ = 42 = 1.001·log²N`; G(2270) has `b′ = 6` with
  `D₁ = 126 = 2.11·log²N`. The F46 "D₁ = 2h huge" is an **artifact** of F46's
  flat plateau (`h,h,h` ties, `h = primorial(n)`); a merged alternation can be
  built from monotone V-blocks, which are admissible at small scale
  (cover Lemma G: monotone runs are unblocked). G(650)/G(2270)/G(2398) are
  exactly such small-scale merged alternations.

* Concretely (G(2270), merged gaps): `[114,156,102,138,36,78,48,84,168,78,84,96,54,180,60,84,42,114,90,156,132]`
  — a rough alternation at scale ~100–180 with `D₁ = 126`, nothing like the
  `[4h,6h,4h,6h,…]` F46 shape.

---

## 3. Why the failure is confined to small N (reflected admissibility)

The failure templates are **reflected-admissible only at their own (small) N**.
`locally_admissible_reflected(N, gaps)` (u24, validated against real G(N)) on the
counterexample gap sequences:

| source | admissible at its own N | at large N |
|---|---|---|
| G(2270) gaps | yes (N=2270) | **no — fails q=3** for every N ∈ {10⁴,…,2²⁴} |
| G(2398) gaps | yes (N=2398) | **no — fails q=5** for every N ∈ {10⁴,…,2²⁴} |

The mirror congruence `N−sᵢ ≡ 0 (mod q)` locks each template to one residue
class / small N, so the small-N failures cannot be "lifted" to arbitrarily large
N at fixed D₁. This is exactly the u24 §5.4 residue-class phenomenon, and it is
*why* the F46-type large-N failures are the only ones that survive to large N —
and those carry `D₁ = 2h = 2·primorial(n) ~ N ≫ log²N`, which the D-bound does kill.

---

## 4. Exact statements

**Refuted implication.** For every `C ≥ 1.0012` there is an even N (e.g. N=650)
whose Goldbach set G(N) satisfies `5m ≤ 2n`, `D(S_t) ≤ C log²N` for all rounds t,
but `5m′ > 2n′`. Equivalently: **no implication of the form
`(5m ≤ 2n) ∧ (∀t: D(S_t) ≤ C log²N) ⟹ 5m′ ≤ 2n′` is true** for any `C ≥ 1.0012`.

**What IS true (real data, N ≤ 2×10⁵, exact):** the round-1 S-upper failure set
(with round-0 S-upper) is exactly `{650, 874, 1230, 1286, 2270, 2398, 3658, 4526, 4814}`.
For all larger N, `5m ≤ 2n ⟹ 5m′ ≤ 2n′` — but this is a consequence of the
vanishing of round-1 S-upper failures (the merged list becomes "smooth",
`m′ ≈ 0.32 m`), **not** of the D-bound.

**Role of the D-bound, correctly stated:** the D-bound `D ≤ C log²N` kills the
*admissible flat-plateau* families (F46: `D₁ = 2h ~ N`), but it is powerless
against the real small-N merged alternations (G(650), G(2398): `D₁ = O(log²N)`).
Since the claim's hypothesis is supposed to *guarantee* round-1 S-upper, and it
does not, the claimed propagation theorem does not exist.

---

## 5. Files

* `recon.py`, `inspect.py` — real G(N) round-by-round tables (672, 1560, 2270,
  2398, 4834, 5188), gap/merged-gap structure.
* `census_fast.py` — round-0-S-upper-valid & round-1-S-upper-fail census to 2×10⁵
  (the 9-row table in §1), with D₀, D₁, D₂.
* `census_all_sup1.py` — all round-1 S-upper failures (any round-0) to 2×10⁵.
* `reflected_largeN.py` — reflected-admissibility of the failure templates at
  large N (fails q=3 / q=5).
* `verify_final.py` — exact round-by-round tables for G(650)/G(2270)/G(2398)/G(4814).
* `analyze_census2.py` — census2.json reconciliation (why prior searches missed
  G(2398): they filtered on the stronger round-0 U-clause `15b ≤ n`, not on
  `5m ≤ 2n`).
* `REPORT.md` — this report.
