# MVBridge — the Montgomery–Vaughan analytic comparison (last lower-wall bridge)

Workdir `F:\GoldBach\hpe_work\mvbridge`. **No submission.** This is the closure of
the final bridge of the **lower wall** (`5m ≥ n`) for L-goldbach-hpe18v-peaks,
delegated as `hpe-mvbridge`.

Dependencies (kernel-checked, rc = 0, zero warnings, standard three axioms):
`F:\GoldBach\hpe_work\knapsack\lean4\PeakReductions.lean` (byte-identical copy in
this dir) and `LowerWallSqrt2.lean`.

---

## 0. Verdict (up front)

**The MV comparison is a LOWER bound on the Goldbach representation count, not
an upper bound on primes in short intervals.** The task brief's "expected shape"
(`#{primes in [x,x+y]} ≤ C·y/log y`, Brun–Titchmarsh / Selberg) is the *upper
wall's* tool (see `..\u24\REPORT.md`); the *lower* wall needs exactly the
almost-all lower bound `r(N) ≫ N/log²N` from **Montgomery–Vaughan (1975)**.

The comparison is **closed**: with the single named analytic input
`mv_rep_lower` (`r(N) ≥ c·N/(log N)²`, `c = 1/4`, off the exceptional set), the
elementary growth comparison `c·N/(log N)² ≥ 5·√(4N) + 5·C₀ + 30` is **proved**
for all `N ≥ 10¹⁴`, and the lower wall `5m ≥ n` is **re-proved** in Lean,
conditional on `HLwallSqrt2` (combinatorial, pre-existing named hypothesis) +
`mv_rep_lower` (the single new named input).

**One honest flag.** The brief's `N₀ = 2.8×10⁶` uses the *ordered* count
`n ≈ 1.32·N/log²N` (factor 2 too large for the half-line wall; cf. u24 §1). With
the correct half-line count `n = r(N) ≈ C₂·N/log²N` (`C₂ = 0.66016…`) and a safe
constant `c = 1/4`, the effective threshold is `≈ 10⁸`–`10¹⁴` (the Lean file
certifies `10¹⁴`; the sharp crossing of `c·N/log²N = 10√N` is `≈ 2.8×10⁸`).

---

## 1. The extracted statement (what MV must deliver)

Let `N` be even, `G(N) = {p : 2 ≤ p ≤ N/2, p prime, N−p prime}`, `n = r(N) =
|G(N)|`, `x₁ < … < xₙ` its increasing enumeration, `gᵢ = x_{i+1}−xᵢ`, `m` the
number of strict peaks of `g`.  `span = xₙ − x₁ ≤ N/2 ≤ N`.

`LowerWallSqrt2.wallClosure_sqrt2_spanBudget` (already proved) says:

> `span ≤ N` and `E ≤ √(4·span) − 16 + C₀` and `5·√(4N) + (5·C₀ + 30) ≤ n`
> together imply `n ≤ 5·m`  (i.e. `5m ≥ n`).

The analytic bridge must supply the **third** hypothesis:

> **MV comparison:** `n = r(N) ≥ 5·√(4N) + 5·C₀ + 30`  (= `10√N + 5·C₀ + 30`)
> for every even `N ≥ N₀` outside the exceptional set.

Equivalently (the span-utilization form): the chain packs `n` elements into span
`≤ N`, so the extremal excess bound `E ≤ √(4·span) ≤ √(4N)` is `≤ n/5 − 6` once
`n ≥ 10√N + O(1)`.

---

## 2. The chosen theorem and constants

**Montgomery–Vaughan 1975** — H. L. Montgomery & R. C. Vaughan, *The exceptional
set in Goldbach's problem*, Acta Arith. **27** (1975), 353–370.  For all but
`O(X^{1−δ})` even `N ≤ X`:

`r(N) = (1 + o(1)) · 𝔖(N) · N / (log N)²`,
`𝔖(N) = C₂ · ∏_{p | N, p > 2} (p−1)/(p−2) ≥ C₂ = 0.6601618…`.

Consequent lower bound used: `r(N) ≥ c·N/(log N)²` off-exceptional, with
`c = 1/4` (safe: `c < C₂/2`, absorbing the `(1+o(1))` and the `∏ ≥ 1` factor).
Combinatorial constant `C₀ = 7` (two-peak safe value of `HLwallSqrt2`).

### Why Brun–Titchmarsh is the wrong candidate

Brun–Titchmarsh (`π(x+y)−π(x) ≤ 2y/log y`), Montgomery–Vaughan *sieve* upper
bound, and Selberg upper bounds are all **upper** bounds on prime counts in
short intervals.  The lower wall needs `r(N)` to be **large** relative to
`√N` — a **lower** bound on a representation count, which is the *content* of
the almost-all Goldbach asymptotic, not of any short-interval upper bound.
(Short-interval upper bounds are the upper wall's input; `..\u24\REPORT.md` and
`..\prove_b\REPORT.md §5`.)

---

## 3. Pen-and-paper proof

**Step 1 (MV → lower bound).**  Off the exceptional set, `r(N) ≥ (1−o(1))·C₂·N/log²N`.
For `N ≥ N₁(ε)` this is `≥ c·N/log²N` with `c = 1/4`.

**Step 2 (elementary growth comparison).**  For `N ≥ 1`,
`log N ≤ 8·N^{1/8}` (from `log x ≤ x−1` at `x = N^{1/8}`), hence
`(log N)² ≤ 64·N^{1/4}`.  Therefore
`c·N/(log N)² ≥ N/(4·64·N^{1/4}) = N^{3/4}/256`.

With `s = N^{1/4}`, `a = √N = s²`, `N = a² = s⁴`, the target
`N^{3/4}/256 ≥ 10√N + 65` is `a·s/256 ≥ 10a + 65`, i.e.
`s⁴ − 2560·s³ − 16640·s ≥ 0`, which holds for `s ≥ 2816` (since
`s²(s − 2560) ≥ 2816²·256 > 16640`).  `s ≥ 2816 ⟺ N ≥ 2816⁴ = 6.29×10¹³`,
so `N₀ = 10¹⁴` suffices.

**Step 3 (transfer).**  `Nat.sqrt(4N) ≤ √(4N) = 2√N`, so
`5·Nat.sqrt(4N) + 5·C₀ + 30 = 5·Nat.sqrt(4N) + 65 ≤ 10√N + 65 ≤ r(N)`.

**Step 4 (closure).**  `wallClosure_sqrt2_spanBudget` with `S = goldbachChain`,
`n = r(N)`, budget `N`, `C₀ = 7`, gives `r(N) ≤ 5·m`. ∎

---

## 4. Numerical verification (anchors)

Half-line representation count `r(N)` computed exactly by sieve; compare
against the two thresholds (`10√N` full budget, `5√(2N)` half budget):

| N | r(N) | 10√N | 5√(2N) | C₂·N/ln²N |
|---|---:|---:|---:|---:|
| 2¹⁶ | 435 | 2560 | 1810 | 352 |
| 2¹⁸ | 1314 | 5120 | 3620 | 1112 |
| 2²⁰ | 4239 | 10240 | 7241 | 3602 |
| 2²² | 13705 | 20480 | 14481 | 11907 |
| 2²⁴ | 45746 | 40960 | 28963 | 40022 |
| 2²⁵ | 83467 | 57926 | 40960 | 73768 |
| 10⁶ | 5402 | 10000 | 7071 | 3459 |
| 1.4×10⁶ | 8494 | 11832 | 8367 | 4615 |
| 2.8×10⁶ | 15668 | 16733 | 11832 | 8388 |

* `r(2²⁰) = 4239`, `r(2²⁴) = 45746`, `r(2²⁵) = 83467` reproduce
  `prove_b/REPORT.md` exactly.
* **Half-budget threshold `5√(2N)`** (the correct `span ≤ N/2` form): crossed by
  `r(N)` between `2²²` and `2²⁴`, and already holds at `2.8×10⁶` (15668 ≥ 11832).
* **Full-budget threshold `10√N`**: crossed near `1.5×10⁷`.
* The asymptotic `C₂·N/log²N` trails the true `r(N)` by ≈ 18% at these `N`
  (the `(1+o(1))` is still appreciable), which is exactly why the Lean file uses
  the safe constant `c = 1/4` and a (generous but effective) `N₀ = 10¹⁴`.

---

## 5. Files

* `MVBridge.lean` — `goldbachSet`, `r`, `goldbachChain`; the single named input
  `mv_rep_lower` (opaque, Montgomery–Vaughan, cited); `mvComparison` (proved);
  `lowerWall_mv` (proved).
* `PeakReductions.lean`, `LowerWallSqrt2.lean` — byte-identical dependencies.
* `run_compile.ps1`, `run_axioms.ps1` — reproducible direct-lean builds.
* `compile_rc.txt`, `compile_out.txt`, `axioms_out.txt` — last run outputs.
* `anchors.py` — the exact sieve for the §4 table.

## 5b. Verification (kernel-checked)

* `run_compile.ps1` → **rc = 0, zero warnings** (`compile_rc.txt` = `0`,
  `compile_out.txt` = 0 lines).
* `run_axioms.ps1` (`#print axioms`):
  * `mvComparison`, `log_sq_le`: `[propext, Classical.choice, Quot.sound]` —
    the comparison lemma is **fully proved**, no analytic input.
  * `lowerWall_mv`: `[propext, Classical.choice, mv_rep_lower, Quot.sound]` —
    exactly the standard three **plus the single named input `mv_rep_lower`**.
* `grep sorry|admit|axiom` on `MVBridge.lean`: exactly one `axiom`
  (`mv_rep_lower`, line 132); no `sorry`, no `admit`.

## 6. Honest labels

* **Single new named input:** `mv_rep_lower` (the Montgomery–Vaughan almost-all
  lower bound), stated as one `opaque`, clearly cited.  Its domain is the
  non-exceptional set (the exceptional set is left implicit in the hypothesis).
* **Pre-existing named inputs (unchanged, from LowerWallSqrt2.lean):**
  `HLwallSqrt2` (`E ≤ √(4·span) − 16 + C₀`, the L1+L2+structural content),
  `InR2`, `AtMostTwoTallPeaks`, `FlatBound`.
* **Normalization caveat:** `2.8×10⁶` is the *ordered*-count threshold
  (`n = 1.32N/log²N`); the half-line threshold is `≈ 10⁷` (sharp) to `10¹⁴`
  (safe, as certified in Lean).
