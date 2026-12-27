# hpe-sat — heavy SAT/SMT attack on the U-wall (5m ≤ 2n) — REPORT

Workdir `F:\GoldBach\hpe_work\sat`. **No submission.** Delegated by `lead`.

Reads `MISSION.md`, `census3/failures_full_census.txt`, `weakU/*` (hpe-weaku),
`multiround/REPORT.md`, `mvbridge/REPORT.md`. All arithmetic exact.

**Solvers used (three independent, cross-checked):**
1. **z3 SMT** (5.5.0) — `smt2.py`: reflected-admissibility encoded by residue
   tracking with bounded Int + `If` (no `%` on sums). SAT/UNSAT + `unsat_core`.
2. **CNF + CDCL** — `cnf_attack.py`: one-hot gap alphabet, comparator/cardinality/
   hand-rolled binary adder for span, modular transition system for admissibility;
   solved by pysat `Mergesat3` (a modern CDCL solver, clause-learning).
3. **Exact brute force** — `verify.py`: palindromic even words enumerated by span,
   for ground truth on small cases.

All three agree wherever they overlap.

---

## 0. Objects (fixed conventions)

Gap word `g` (L even-positive gaps, palindromic), `n = L+1` elements, `span = Σg`,
`m = #` strict interior peaks, `U-bad ⇔ 5m > 2n`, `L-bad ⇔ 5m < n`,
`boundary ⇔ 5m = 2n`. Reflected-admissible mod `q ⇔ |T ∪ (T−N)| < q` (T = offset
prefix sums, N = fixed even mirror). Step operator = left-endpoint peak coarsening
(matches `weakU`/`multiround`/`mvbridge`).

Two admissibility strengths are distinguished and both reported:
- **plain** (`N ≡ 0 mod q`, the most permissive reflection → `|T| < q`),
- **reflected** (fixed N, `N mod q` matters).

---

## 1. GOAL 1 — sharpest admissible U-bad words, and the UNSAT threshold

### 1a. Min-span (plain-admissible) U-bad words — exact

| Q | n=12 | n=16 | n=20 | n=24 | n=28 | n=32 |
|---|---|---|---|---|---|---|
| ∅ | 32 | 44 | 56 | — | — | — |
| {3} | 32 | 44 | 56 | — | — | — |
| {3,5} | 50 | 68 | 92 | 98 | 122 | 128 |
| {3,5,7} | 56 | 82 | 112 | 118 | — | — |
| {3,5,7,11} | 56 | 82 | 116 | — | — | — |

(span; rate = span/n grows slowly: 2.7 → ~4 → ~5 → ~6 as |Q| goes 0→4.)

**Sharpest words (the extremizers):**
- Q=∅, {3}: constant alternation `[2,4,2,4,…]` — rate → **14/5 = 2.8** (closed form).
- Q={3,5}: **varying alternation** `[2,6,4,6,2,10,2,6,4,6,2]` (n=12, span **50**).
- Q={3,5,7}: `[2,10,2,10,2,4,2,10,2,10,2]` (n=12, span **56**) — this is **exactly the
  MISSION's own "minimal admissible violator"** (`上界墙不关`, span 56).

**Key quantitative finding.** The min span-rate of an admissible U-bad word grows
**slowly and sub-primorially** with |Q| (~2.8 → ~4.2 → ~4.7 → ~5.8), *not* like
`primorial(Q)/2` (= 15, 52.5, 577.5, …). The reason: the extremizer is a *varying*
alternation (peaks at distance 2, peak gaps chosen so the offset walk stays in
≤ q−1 residue classes mod each q). A *constant* alternation `[a,b,…]` would need
`a+b ≡ 0 mod lcm(Q)` (rate `primorial(Q)/2`), but the varying alternation evades
this at a small constant rate. This is a finite-state mean-payoff statement,
consistent with (but distinct from) the `automaton`/`srate` line, whose
`S_free = 2P/φ(P)` concerns the *mean*, a different optimization.

### 1b. UNSAT — the only combinatorial certificate is the span-density bound

**Theorem (proved, closed form).** Any U-bad palindromic even-gap word has
`m ≥ ⌊2n/5⌋+1` peaks, each peak gap ≥ 4 and every gap ≥ 2, hence

> **`span ≥ 2n + 2⌊2n/5⌋`**,  sharp (attained by the [2,4]-type sparse alternation).

Consequently `span ≤ N` forces `n ≤ (5N−10)/14 + O(1)`: for fixed budget N the
length of an admissible U-bad chain is **bounded**, and any `n₀` beyond it is
**UNSAT with a finite certificate**. z3 `unsat_core` for `Q={3,5,7}, N≡1 mod 3,
span≤55` isolates the binding set: the mod-3 reflected-admissibility clauses + the
peak/U-bad structure + the span bound (mod 5 and 7 clauses are **not needed**).

**Reflected (fixed-N) vs plain.** For `N ≢ 0 mod q`, reflected admissibility is
strictly stronger: the offset walk must stay inside a `q−1`-residue set that is
closed under `s ↦ s−N`; the cheapest escape is all gaps `≡ 0 mod q` (gaps ≥ 2q).
So the fixed-N minimum can jump (e.g. `Q={3}, n=12`: plain min span 32, but for
`N≡1 mod 3` the min is 66). This is the arithmetic bite of the reflection.

**Verdict.** No combinatorial/admissibility UNSAT exists beyond the span-density
bound: the **relaxed (CRT-admissible) class is OPEN** — admissible U-bad words
exist at every length up to the span limit. This re-confirms (from the solver
side) `weakU`/`beurling`/`srefl`: the U-wall's content is the **realization
obstacle (level-2 / k-tuple / GCH)**, not a combinatorial cascade.

---

## 2. GOAL 2 — boundary (贴墙) chains 5m = 2n (exact min span)

| Q | n=10 | n=15 | n=20 |
|---|---|---|---|
| ∅ | 26 | 40 | 54 |
| {3} | 26 | 120 | 58 |
| {3,5} | 38 | 180 | 82 |
| {3,5,7} | 38 | 180 | 82 |

Words (plain-admissible): Q=∅ `[2,4,…]`; Q={3} n=15 `[6,12,6,12,…]` (span 120);
Q={3,5} n=10 `[2,4,2,10,2,10,2,4,2]` (span 38).

**Observation.** Boundary span is *non-monotone in n* for a fixed Q (e.g. Q={3}:
n=15→120 but n=20→58). Cause: for **odd n** (even L) the palindrome center is a
two-gap "seam" `[v,v]` that forces the offset walk to cover a residue mod 3, so
the admissible boundary word must jump to the all-gaps-≡0-mod-3 form; for **even n**
(odd L) the single center gap avoids the seam. The U-wall extremizers therefore
sensitive to the parity of n.

---

## 3. GOAL 3 — cascade lemma constants (machine-verified)

The cascade claim `U-bad(t) ⇒ L-bad(t+1)`, i.e. `m' ≤ m/5`, is **FALSE**; the true
one-step bound is sharp:

> **`m' ≤ ⌊(m−2)/2⌋`**  (sharp; `m'/m → 1/2`),   **not** `m' ≤ m/5`.

Exact exhaustive verification (alphabet 2..12) for `m = 2,…,8` confirms
`max m' = ⌊(m−2)/2⌋` with an explicit achiever at every m (e.g. m=4 →
`[2,4,2,6,4,6,2,4,2]`, image `[6,10,8]`). Counterexample family to `m' ≤ m/5`:
`[2,10,4,10]^j + [2]` with `m' = m/2 − 1`, so `m' > m/5` for all `j ≥ 4`
(`m'/m → 1/2`). This machine-confirms `weakU §2` and kills the cascade reduction.

---

## 4. Bottom line for the desk

* **The cascade door is closed** (GOAL 3): `m' ≤ ⌊(m−2)/2⌋`, ratio 1/2, not 1/5.
* **The relaxed class is open** (GOAL 1): admissible U-bad words exist for all
  lengths up to the span limit; the only UNSAT is the sharp, closed-form span bound
  `span ≥ 2n + 2⌊2n/5⌋` (a real finite certificate, but purely span-density).
* **New quantitative datum** (GOAL 1): the U-wall's relaxed extremizers are
  *varying alternations* with sub-primorial span-rate (~2.8 → ~6 for |Q| ≤ 4),
  distinct from the mean story `S_free = 2P/φ(P)`. This is a finite-state
  mean-payoff object worth a clean statement (min mean gap of an offset walk
  staying in ≤ q−1 residues mod each q, subject to U-bad).
* The wall at real density therefore lives, as before, in **level-2 gap
  independence (GCH / k-tuple)**, unreachable from combinatorics/admissibility.

## 5. Files

* `defs.py` — exact core objects (step, walls, offsets, reflected admissibility).
* `smt2.py` — fast z3 SMT encoding (residue tracking).  `run_all.py` — GOAL 1/2/3 driver.
* `cnf_attack.py` — CNF encoder + CDCL (pysat Mergesat3) + UNSAT.
* `minspan_cnf.py` — min-span via CNF binary search.  `verify.py` — exact ground truth.
* `unsat_cert.py` — closed-form span theorem + z3 unsat core.
* `results/` — JSON dumps (smt_results.json, goals23.json).
