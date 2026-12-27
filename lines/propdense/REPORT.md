# propdense report — density-gated propagation theorem: REFUTED

Workdir `F:\GoldBach\hpe_work\propdense`. **No submission.**

## Question (lead)

For palindromic even gap sequences with `span ≤ N` and `n ≥ C·log N`, does
round-0 S-validity (`5m ≤ 2n ∧ n ≤ 5m`) imply round-1 S-validity
(`5m' ≤ 2n' ∧ n' ≤ 5m'`)?  Does it iterate?

## Verdict — REFUTED, in two independent ways

1. **Unconditionally (no admissibility): for *every* constant C.** The family
   `[2,4,2]^k` is a palindrome, round-0 **fully** valid, round-1 S-lower
   failing, with `n/log₂(span) → ∞`.  No density gate exists.

2. **Admissibly (real Goldbach data): C = 10 fails.** G(8656) is a genuine
   Goldbach sequence, round-0 S-valid, round-1 S-lower failing, with
   `n/log₂(span) = 13.31 > 10`.

So the "density gate" is a phantom: round-1 S-failure is *not* confined to
the primorial-scale (n ≈ log span) regime.  The lead's motivating dichotomy
(F4/F46 need `h ≥ primorial(n) ⇒ n ≲ log span`) captures **only** the
flat-merged admissible sub-case, not round-1 failure in general.

---

## 1. Setup (exact)

Step operator (left-endpoint, `attack.step_analysis`): strict peaks at 0-based
gap indices, kept = left endpoints, `n' = m`, merged gaps = sums
`Σ g[pᵢ:pᵢ₊₁]`.  Conditions: `U:15b≤n`, `L:5E+30≤n`, `Sup:5m≤2n`, `Slo:n≤5m`;
`U⇒Sup` (U4), `L⇒Slo` (L3).  S-valid = `Sup ∧ Slo`.  Local admissibility =
`template/core.py` `local_analysis` (ADMISSIBLE/PINNED/IMPOSSIBLE with witness
prime).  All engine checks below reproduce the propagation report's self-test
(witness `[2,4,2,2,12,2]×3…`, G(24), flat-210) exactly.

## 2. Refutation 1 — unconditional, every C  (`[2,4,2]^k`)

Gaps `[2,4,2]` repeated `k` times (a palindrome: each block is its own mirror).
One peak per block at the `4`; merged gaps are all `4+2+2 = 8` (flat), so
`m' = 0`.

| k | n=3k+1 | m=k | span=8k | n/log₂span | round-0 | round-1 |
|---|---|---|---|---|---|---|
| 10 | 31 | 10 | 80 | 4.90 | all 5 ✓ | Slo' ✗ (m'=0) |
| 26 | 79 | 26 | 208 | 10.26 | all 5 ✓ | Slo' ✗ |
| 40 | 121 | 40 | 320 | 14.54 | all 5 ✓ | Slo' ✗ |

Round-0 all-valid for `k ≥ 10` (`E=0`, `b=0`).  `n/log₂(span) = (3k+1)/log₂(8k)
→ ∞`, and round-1 S-lower fails for every `k ≥ 1`.  **Hence no C works**:
for any C, `k ≈ C·(log₂C + 3)` makes `n ≥ C log₂ span` while round-1 fails.
First gate violator at the lead's `C=10`: **k = 26 (n = 79, span = 208)**.
(The sequence is locally IMPOSSIBLE — cover q=3 — so this refutes the
*unconditional* form.)

This also **refutes the "combinatorial gate"** (task 1): `[2,4,2]^k` is
round-0-valid with a round-1 failure and contains no gap `≥ primorial(const·n)`
(all gaps ∈ {2,4}).  The primorial mechanism is *not* a general combinatorial
consequence of round-1 failure.

## 3. Refutation 2 — admissible (real G(N)), C=10

Exact Goldbach sets (full symmetric `{p ≤ N/2 : p, N−p prime} ∪ {N−p}`), gap
sequence, one step.  The worst ratio `n/log₂span` among round-0-S-valid
round-1-S-invalid G(N), N ≤ 2×10⁵:

| N | n | m | m' | span | n/log₂span | round-0 | round-1 |
|---|---|---|---|---|---|---|---|
| 5000 | 152 | 41 | 8 | 4986 | 12.37 | S-valid ✓ | Slo' ✗ (5m'=40 < n'=41) |
| **8656** | **174** | **53** | **9** | **8598** | **13.31** | S-valid ✓ | Slo' ✗ (5m'=45 < n'=53) |

G(8656) is a **genuine prime-gap sequence** (engine verdict PINNED at the
realizing shift), hence admissible in the strongest sense.  It satisfies
`n = 174 ≥ 10·log₂(8598) = 130.7` yet round-1 S-lower fails.  **The admissible
gate at C=10 is false.**

Real-data failure census (round-0 S-valid ⇒ round-1 S-invalid), N ≤ 2×10⁵:
- S-upper' fails: **9** values, largest N = 4814 (matches propupper).
- S-lower' fails: **250** values, largest N = 8656.
- For every N > 8656 (and N > 4814 for S-upper), round-0 S-valid ⟹ round-1
  S-valid *on real data* — but this is an empirical vanishing of round-1
  failures at `m'/m ≈ 0.32`, **not** a consequence of a density gate.

## 4. Where the primorial story actually lives

Flat-merged (`m'=0`) admissible round-1-S-lower failures **do** need large h.
For the F4 block `[h+2,h,h−2,h]` (merged gap 4h, offsets ∈ {0,2} mod q for all
`q | h`), admissibility forces `h` to be divisible by every odd prime
`q ≤ n/2 − O(1)` (verified for k=3..6: h=primorial(13) fails mod 3; the minimal
admissible h grows like primorial(n/2)).  With `h = primorial(n/2)`:

| k | n | span (log₂) | n/log₂span |
|---|---|---|---|
| 4 | 34 | 24.0 | 1.416 |
| 10 | 82 | 54.5 | 1.506 |
| 20 | 162 | 108.7 | 1.491 |

i.e. `n/log₂span → 1/ln2 · (2/ln2)^{-1} = 1/ln2 · 1/1.4427 … ≈ 1.39`.
F4/F46 (lead's "boundary") sit at ratio ≈ 1.4–1.5, far **below** the real-data
extreme 13.3.  So the primorial forcing bounds only the *flat-merged*
sub-family; real round-1 S-lower failures (m' ≈ 9, a "mostly-monotone" merged
list) evade it entirely.

## 5. Iteration note (task 4)

`n_{t+1} = m_t`, and round-0 S-validity gives `n/5 ≤ n₁ ≤ 2n/5`, so
`n_t ≤ (2/5)^t n` and `n_t ≥ n/5^t`.  `span_{t+1} ≤ span_t`, so
`log₂ span_t ≤ log₂ N`.  The density hypothesis `n_t ≥ C log₂ span_t` therefore
degrades at a rate between 1/5 and 2/5 per round (the span barely shrinks) and
is guaranteed only while `n/5^t ≥ C log₂ N`, i.e. `t ≲ log₅(n/(C log₂ N)) ≈
ln N/ln 5 ≈ 0.62 ln N` for real density — comfortably beyond the lead's
`(1+log₂N)/5 ≈ 0.29 ln N`.  But the gate **itself** is false (refutations
above), so the iteration statement is vacuous: round-0 S-validity does not
imply round-1 S-validity even under the density hypothesis.

## 6. Bottom line

- **No density-gated propagation theorem.**  `[2,4,2]^k` (k≥26) refutes it for
  every C unconditionally; G(8656) refutes it at C=10 on admissible (real)
  data.
- Sharpest unconditional family: `[2,4,2]^k`, n=3k+1, span=8k, ratio → ∞.
- Sharpest admissible counterexample: **G(8656)**, n=174, span=8598,
  n/log₂span = 13.31.
- The "combinatorial gate" (round-0-valid + round-1-fail ⟹ h ≥ primorial(const·n))
  is **false**; primorial forcing is specific to the flat-merged admissible
  sub-case (F4/F46, ratio ≈ 1.4–1.5).

## Files

- `verify.py` — engine self-test + `[2,4,2]^k` gate table.
- `search_flat.py` — flat-merged `[2,h,2]^k` admissibility (all mod-3 cover).
- `search_primorial.py` / `search_primorial2.py` / `confirm_scale.py` —
  primorial-forcing tests, F4/F46 boundary, iteration.
- `census_real.py` / `census_correct.py` — real-G(N) failure census (note:
  `census_real.py`'s half-set `goldbach_fast` was buggy; `census_correct.py`
  is authoritative).
- `verify_gate.py` / `final_verify.py` — airtight verification of both refutations.
