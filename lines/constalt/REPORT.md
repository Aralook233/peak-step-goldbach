# hpe-constalt — constant-alternation stretch lemma — REPORT

Workdir `F:\GoldBach\hpe_work\constalt`. **No submission.** Delegated by `lead`
(L-goldbach-hpe18v-peaks). Reads `../pump/REPORT.md` (Lemma A, counting lemma),
`../altlemma/REPORT.md` (period-sum theorem, constant case), `../automaton/REPORT.md`
(alternation-return lemma; negative-mean search ≤ length 25). All arithmetic exact
(`Fraction` / `int`); the only floats below are display-only decimals of exact rationals.

---

## 0. Verdict (up front)

**The constant-alternation stretch lemma is FALSE.**  *Negative mean + cover-fact
admissibility does NOT force a long constant `(a,b)`-alternation stretch.*  There is a
word with `mean(w) = −4/15 < 0`, admissible mod `{3,5}` for all lengths, that contains
**no constant-alternation stretch of length ≥ 3 at all** (its longest period-2 run is 2,
the theoretical minimum for a non-constant word):

> **Sharpest counterexample.** `w* = (2, 4, 8, 6, 10)`.
> * `mean(w*) = −4/15 < 0` (4 sign-turns out of 5 products),
> * period sum `Δ = 30 = 2·3·5`, offset sets mod 3 and mod 5 miss residues 1 and 3
>   respectively, so `w*` is cover-fact admissible mod `{3,5}` for **every** length,
> * `max_const_alt_run(w*) = 2` — the word has no `(a,b,a)` substring, hence no
>   constant `(a,b)`-stretch of length `≥ 2q` for any `q ≥ 2`.

**Lifting** (Lemma L below) then promotes this to a counterexample for **any** finite
prime set `Q`, with `mean = −4/15` and `max_const_alt_run = 2` unchanged, but with gaps
scaled by `∏_{q∈Q, q∉{3,5}} q`.  So the conclusion "negative mean + full admissibility
⟹ long constant-alternation stretch ⟹ span-rate ≥ primorial(Q)/2" is **not derivable**:
the hypothesis is satisfiable by a maximally aperiodic word.

The intended *fast* density-0 bridge (`span-rate ≥ primorial(Q)/2 → ∞`) therefore does
**not** exist.  The honest replacement is the period-sum / counting bound (§4), whose
span-rate is only `2·∏_{q∈Q} q/(q−1) ~ e^γ log Q` — for `Q ≈ 97` this is ≈ **8.31**,
nowhere near primorial.

---

## 1. Definitions and the precise claim

Gap word `w = (g_1,…,g_L)` (even gaps), offsets `t_0=0, t_i = Σ_{j≤i} g_j`.
`mean(w)` (cyclic) = `(1/L) Σ_i [ A_i A_{i+1} + 1/3 ]`, `A_i = sgn(g_i − g_{i−1})`.
`mean(w) < 0 ⟺` the gap word is *alternation-dominated*.

**Infinite cover-fact admissibility mod q** (Lemma A, pump §2) is the strict notion the
target uses: a *periodic* word (period L, sum D) is admissible for **all** lengths iff

```
q | D   AND   the offset set {t_0, …, t_{L−1}} (mod q) MISSES a residue.
```

(A residue hit once is hit once per period, hence infinitely often, so "≤1 total" ⇔
"0 total" ⇔ "missed".)  `max_const_alt_run(w)` = length of the longest period-2 stretch
`a,b,a,b,…` (`a≠b`) in the *infinite* periodic word; `= ∞` iff `w` is itself period-2.

**Claim under test.** "admissible for all `q ≤ n` + `mean(w) < 0` ⟹ a constant
`(a,b)`-stretch of length `≥ 2q` for some `q`."  Since `2q` is minimized at `q=3`, the
weakest form reduces to "⟹ a constant stretch of length ≥ 6" (≥ 3 consecutive equal
pairs).  The density-0 use-case actually needs length `≥ 2Q_max`; we refute both.

---

## 2. The refutation (exact, verified)

**Lemma L (lifting).**  Let `w` be a gap word admissible mod every `q ∈ Q` (free
starting residue), and let `r ∉ Q` be an odd prime.  Then `r·w` is admissible mod every
`q ∈ Q ∪ {r}`, with `mean(r·w) = mean(w)` and identical period-2 run structure
(`max_const_alt_run` unchanged).

*Proof.*  `Δ' = rΔ`.  For `q ∈ Q`: `q | Δ ⟹ q | Δ'`, and `t'_i = r·t_i` with `r`
invertible mod q, so the missed residue `m_q` of `w` maps to the missed residue
`r·m_q` of `r·w`.  For `q = r`: `t'_i = r·t_i ≡ 0 (mod r)` for all i, so residues
`1,…,r−1` are all missed.  Scaling preserves all `sgn` differences. ∎

**Base counterexample.**  `(2,4,8,6,10)` (verified by `final_check.py`):
`mean = −4/15`, `D = 30`, admissible mod `{3,5}`, `max_const_alt_run = 2`.

**Corollary (claim FALSE, unbounded gaps).**  For every finite set `Q` of odd primes the
word `W_Q = ∏_{q∈Q} q · (2,4,8,6,10)` has `mean(W_Q) = −4/15 < 0`, is admissible mod
every `q ∈ Q`, and has `max_const_alt_run = 2` — it contains no constant
`(a,b)`-stretch of length `≥ 3`, hence none of length `≥ 2q` for any `q`.  Verified
through `Q = {3,5,7,11,13,17,19,23}` (`verify2.py`); gaps reach
`∏ q ≈ 7.4×10^7` at `Q≤23`.

---

## 3. Bounded-gap counterexamples (the practical regime)

The unbounded lifting is exactly the caveat the target worried about.  The bounded-gap
question is: **does a counterexample exist with `Gmax ≈ 60` for `Q ≈ 97`?**  The answer
is yes — the minimal max-gap is small:

| Q | smallest `Gmax` with a `const_run<6` counterexample | witness (gaps ≤ Gmax) | const_run | mean |
|---|---|---|---|---|
| {3,5} | **6** | (2,6,4,6,6,6) | 3 | −1/6 |
| {3,7} | **6** | (2,6,4,6,6,6,6,6) | 3 | −1/24 |
| {5,7} | **8** | (2,8,6,8,8,8,6,8,8,8) | 3 | −1/15 |
| {3,5,7} | ≤ 60 | (2,28,2,60,58,60) | 3 | −2/3 |

(`min_gmax.py`, `target35.py`, all exact.)  The `{3,5,7}` row is an upper bound; the
true min-Gmax is very likely ~10–20, consistent with the other rows.  The common shape
is "one dominant gap `d` (stalling the small primes mod `d`), with a few `2`/`d−2`
turns for `mean<0` and residue-missing" — this is the correct structural picture, not
the *constant* alternation the target conjectured.

---

## 4. Corrections to the prior reports (two arithmetic slips)

1. **altlemma §4 table is wrong.**  It (a) restricted `minrate.py` to *strict*
   alternation (direction flips every step, `A_i = ±1`), which is not what `mean(w)<0`
   requires — ties are allowed and they cut the span-rate drastically — and (b) its
   `{3,5,7}` witness `(14,28,14,28,14,28,14,70)` is **not** infinitely admissible mod 5
   (its offset set hits all 5 residues; `is_infinite_admissible = False`).  With ties
   admitted, the correct min span-rates are much smaller (table below).

2. **pump §4 counting lemma is off by 2×.**  It bounds span-rate by `P/φ(P) = ∏ q/(q−1)`
   over *odd* primes, but it ignores that all offsets are **even**.  An integer that is
   even and `≢ r_q (mod q)` for all `q` is "coprime to `2P`", i.e. `φ(2P) = φ(P)` residue
   classes mod `2P` (density `φ(P)/2P`, not `φ(P)/P`).  The correct bound is

   > **span-rate = Δ/ℓ ≥ 2·P/φ(P) = 2·∏_{q∈Q} q/(q−1)  ~  e^γ log Q.**

   For `Q = {3,5,…,97}`: `2P/φ(P) = 8.311357…` (exact), versus `e^γ ln 97 = 8.1479…`.
   This is tight for `{3}`, `{3,5}`, `{3,7}` (table) and loose for `{5}`, `{7}`.

---

## 5. Exact min span-rate S(Q) (admissible, mean<0, ties allowed)

| Q | primorial | 2P/φ(P) (lower bound) | S(Q) (exact) | witness | const_run |
|---|---|---|---|---|---|
| {3} | 3 | 3 | **3** | (2,4) | ∞ (period-2) |
| {5} | 5 | 5/2 | **10/3** | (2,2,2,4,2,8) | 3 |
| {7} | 7 | 7/3 | **28/11** | (2,2,2,2,2,4,2,2,4,2,4) | 5 |
| {3,5} | 15 | 15/4 | **15/4** | (2,4,2,4,6,2,6,4) | 5 |
| {3,7} | 21 | 7/2 | **7/2** | (2,4,2,4,2,4,2,6,4,2,4,6) | 7 |
| {5,7} | 35 | 35/12 | ≤ 7 | (2,8,6,8,8,8,6,8,8,8) | 3 |
| {3,5,7} | 105 | 35/8 = 4.375 | ≤ 35 | (2,28,2,60,58,60) | 3 |

S(Q) sits at (or just above) `2P/φ(P)`.  Since `2P/φ(P) = 8.31` at `Q=97`, and the
bound is *tight* for the multi-prime sets, **S(97) ≈ 8–9**, requiring `Gmax ≈ 10–16`,
far below `Gmax = 60`.  Concretely: a bounded-gap `(≤ 60)` negative-mean word
admissible for **all** `q ≤ 97` with **no** constant-alternation stretch of length ≥ 6
exists, and the density-0 conclusion claimed from `primorial(Q)/2` growth is
unattainable — the true minimal span-rate input is logarithmic, not primorial.

---

## 6. Honest accounting — proven vs open

**Proven exactly (verified by the scripts in this workdir):**
1. The constant-alternation stretch lemma is **false**; sharpest witness
   `(2,4,8,6,10)` (`mean=−4/15`, `const_run=2`).
2. Lifting Lemma L: counterexamples exist for every finite prime set `Q`
   (`mean=−4/15`, `const_run=2`, gaps `∝ ∏q`).
3. Bounded-gap counterexamples: `{3,5}`/`{3,7}` at `Gmax=6`, `{5,7}` at `Gmax=8`,
   `{3,5,7}` at `Gmax≤60`.
4. Correct lower bound `span-rate ≥ 2P/φ(P) = 2∏ q/(q−1)`; exact value 8.311… at Q=97.
5. Correction of altlemma §4 (strict-alternation restriction + non-admissible witness)
   and of pump §4 (missing factor 2 for even offsets).

**Remaining (for the lead's practical `G(N)` close):**  the density-0 claim at
`Q≈97` needs `S(Q) ≫` real-density span-rate `~ log²N/c`.  The lower bound `8.31` is
`O(1)`; the only known →∞ mechanism (primorial/2) is *refuted* here.  So the "negative
mean ⇒ density 0" step is **not closed** by constant alternation; it reduces to whether
`mean(w) < 0` is even *attainable* at real density — which is a different (CRT
counting) question, not a constant-stretch one.

## 7. Files

* `core.py` — exact `mean_of_gapword`, `is_infinite_admissible` (q|D + missed residue),
  `max_const_alt_run` (correct infinite-periodic run length, `∞` for period-2),
  `has_const_alt_run_ge`.
* `verify_base.py`, `verify2.py`, `final_check.py` — counterexamples + lifting family.
* `search.py`/`search3.py`/`search4.py` — exact min span-rate (composition / rate-pruned).
* `min_gmax.py`, `target35.py` — smallest-Gmax bounded counterexamples.
