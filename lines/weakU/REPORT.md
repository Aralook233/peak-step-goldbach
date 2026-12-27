# hpe-weaku — the cascade reduction for the U-wall (5m ≤ 2n) — REPORT

Workdir `F:\GoldBach\hpe_work\weakU`. **No submission.** Delegated by `lead`.

Reads `MISSION.md`, `multiround/REPORT.md`, `mvbridge/REPORT.md + MVBridge.lean`,
`glue/HpeGlue.lean`, `prove_c/PeakReductions.lean`, `knapsack/lean4/LowerWallSqrt2.lean`,
`propagation/REPORT.md`.  All arithmetic exact; step operator is the
`HpeGlue.step_eq_image` / `PeakReductions` / `attack.py` **left-endpoint**
convention (strict interior peaks of the gap word, kept = left endpoints, new
gaps = sums of gap-blocks between consecutive kept elements).

---

## 0. Verdict (up front)

**The cascade lemma is FALSE — combinatorially, and even restricted to
reflected-admissible chains.  The reduction that rests on it is unsound.**
Three exact facts:

1. **The correct one-step bound is `m' ≤ ⌊(m−2)/2⌋` (sharp), not `m' ≤ m/5`.**
   The image of an `m`-peak word has `m−1` gaps, hence at most `⌊(m−2)/2⌋`
   strict peaks (no two adjacent).  This is **2.5× larger** than `m/5`.
   Exhaustive small search confirms it is **sharp** (attained for `m=2,3,4,5`).

2. **A U-bad word need not flatten: the varying alternation maps U-bad → U-bad.**
   `w_j = [2,10,4,10]^j + [2]` has `n = 4j+2`, `m = 2j`, `5m > 2n` (`j ≥ 3`);
   its image `[14,12]^{j-1}·[14]` has `m'/n' = (j−2)/(2j) → 1/2 > 2/5`.  The
   image is **U-bad again**, not L-bad.  Only the *constant* alternation
   `(a,b)^k` flattens (`m' = 0`); the wall condition carries only the sign
   structure, not the values.

3. **Reflected-admissibility does NOT rescue it.**  A bounded exhaustive search
   (alphabet `{2,4,6,8,10,12}`, palindromic even-gap, gap-list length `≤ 17`)
   found **308 reflected-admissible U-bad words, of which 157 (≈51%) have a
   non-L-bad image**.  Cleanest witness:

   `g = [2,10,2,10,8,10,2,10,8,10,2,10,2]`,  `n=14`, `m=6`, `5m=30 > 28=2n`,
   `span=84`, **reflected-admissible mod `{3,5,7,11}`** (offsets mod 3 = `{0,2}`,
   mod 5 = `{0,2,4}`, mod 7 = `{0,2,3,4,5,6}`, mod 11 = `{0,1,2,3,6,7,8,9,10}`;
   `N ≡ 0 (mod 210)` works, e.g. `N = 210`).  Image `[12,18,12,18,12]`,
   `n'=6`, `m'=2`, `m'/n'=1/3 > 1/5` — **not L-bad**.

**Therefore the U-wall does not reduce to the L-wall.**  The cascade the lead
identified is the constant-alternation flattening (already `multiround` §3), a
special dynamic, not the theorem `m ≥ 2n/5 ⇒ m' ≤ n'/5`.

---

## 1. The lead's observation — verification (false)

**Claim: `m_t ≥ (2/5+ε)n_t ⇒ m_{t+1} ≤ (1/5−ε')n_{t+1}`.**  The proposed proof is

> extreme case: full alternation `(a,b,a,b,…)` → image all gaps `= a+b` → `m=0`;
> interpolate to `m_t ≥ 2n_t/5+ε`.

The interpolation is the error.  `m ≥ 2n/5` forces the **positions** of peaks to
be nearly alternating (total "extra" distance `Σ((p_{i+1}−p_i)−2) ≤ n/5−2`), but
the **values** are free up to the local `peak > neighbours` inequalities.  A
*constant* alternation `(a,b)^k` maps to the flat `(a+b)^{k−1}` (`m'=0`, true);
a *varying* alternation `(a_i,b_i)` maps to `(b_i+a_{i+1})`, an alternation again,
with `≈ m/2` peaks.  The "flattening" is special to constant values; the wall
condition only constrains the sign tree.

---

## 2. Task 1 — the cascade lemma, exact constants

### 2a. The true one-step bound (proved, sharp)

**Theorem.**  For any gap word `g` with `n` elements and `m ≥ 1` peaks, the image
`g' = step(g)` has `n' = m` elements and `m' ≤ ⌊(m−2)/2⌋` peaks.

**Proof.**  The image has `m−1` gaps, so `m−3` interior positions; strict local
maxima are never adjacent, so `m' ≤ ⌊(m−3)/2⌋ = ⌊(m−2)/2⌋`.  ∎

**Sharpness** (exhaustive, palindromic even-gap, alphabet `{2,4,6,8}`, length ≤ 11):

| m | max m' | ⌊(m−2)/2⌋ | achiever | image |
|---|---|---|---|---|
| 2 | 0 | 0 | `[2,4,2,4,2]` | `[6]` |
| 3 | 0 | 0 | `[2,4,2,4,2,4,2]` | `[6,6]` |
| 4 | 1 | 1 | `[2,4,2,6,4,6,2,4,2]` | `[6,10,8]` |
| 5 | 1 | 1 | `[2,4,2,4,2,6,2,4,2,4,2]` | `[6,6,8,6]` |

**Consequence.**  `m' ≈ m/2`, so the cascade's `m' ≤ m/5` fails for every `m ≥ 4`
(`⌊(m−2)/2⌋ > m/5`).  The cascade is off by a factor 2.5.

### 2b. Counterexample family (U-bad → U-bad)

`w_j = [2,10,4,10]^j + [2]` (palindromic, even, `2j` peaks all distance-2, single
alternating component `b = 2j−1`):

| j | n | m | m/n | U-bad | image | n' | m' | m'/n' |
|---|---|---|---|---|---|---|---|---|
| 3 | 14 | 6 | 3/7 | yes | `[14,12,14,12,14]` | 6 | 1 | 1/6 |
| 5 | 22 | 10 | 5/11 | yes | `[14,12]^4·[14]` | 10 | 3 | 3/10 |
| 10 | 42 | 20 | 10/21 | yes | `[14,12]^9·[14]` | 20 | 8 | 2/5 |
| 25 | 102 | 50 | 25/51 | yes | `[14,12]^24·[14]` | 50 | 23 | 23/50 |

`m'/n' → 1/2`: the image reaches the same full-alternation ceiling, and is
**U-bad again** (`m'/n' > 2/5` for `j ≥ 11`).

### 2c. Reflected-admissibility does not rescue the cascade (search result)

Bounded exhaustive search over palindromic even-gap words (alphabet `{2,…,12}`,
gap-list length `≤ 17`), reflected-admissibility tested mod `{3,5,7}` over a
window of even `N`:

* U-bad words scanned: **141 772**;
* reflected-admissible U-bad words: **308**;
* of these, image **not** L-bad: **157** (≈ 51 %).

Cleanest witness (admissible mod `{3,5,7,11}` at `N = 210`):

```
g     = [2,10,2,10,8,10,2,10,8,10,2,10,2]      (n=14, m=6, span=84)
image = [12,18,12,18,12]                        (n'=6, m'=2, m'/n'=1/3)
5m = 30 > 28 = 2n (U-bad) ;  5m' = 10 >= 6 = n' (NOT L-bad)
```

So the cascade fails **inside** the reflected-admissible class at the CRT level.

**Density caveat (the only surviving line of defense).**  These witnesses are
small-`n`.  A large-`n` admissible family is the primorial-scaled varying
alternation `P·[2,10,4,10,…]`, `P = primorial(n+2)`: fully reflected-admissible
(every gap `≡ 0 (mod q)` for `q ≤ n+2`, so offsets `≡ 0`, `|T∪(T−N)| ≤ 2 < q`),
still U-bad with `m' ≈ m/2`.  But it has `span/n = Θ(e^{(1+o(1))n})`, the
Beurling planted object — admissible but not realizable at Goldbach density
(`span ≤ N`, `n ~ C₂N/log²N`).  Hence: the cascade is refuted combinatorially
and at CRT-admissibility; closing it at real density is exactly the
**realization / level-2 / GCH** wall.

---

## 3. Task 2 — the reduction theorem (state it, then mark it unsound)

**Intended reduction.**  L-wall `n ≤ 5m` established for every reflected-admissible
palindromic even-gap chain (`mvbridge`: `HLwallSqrt2` + `mv_rep_lower`); cascade
contrapositive `¬L-bad(t+1) ⇒ ¬U-bad(t)` would then give `5m ≤ 2n` at every round
`t` with `t+1` in range, leaving one round free.

**The cascade is false (§2), so the contrapositive is unavailable and the
reduction is unsound.**  A U-bad round-`t` chain can have a U-bad (or at least
non-L-bad) round-`(t+1)` image (§2b, §2c), so the L-wall at `t+1` (which holds
with enormous slack for a half-dense chain) imposes **no** constraint on the
round-`t` U-wall.  The per-round U-condition `15b ≤ n` remains genuinely
per-round — consistent with `propagation` (admissible F46 kills `U'` alone at
`n = 466`).

**Correct t-range** (for the record): `k = 1 + ⌊log₂N⌋`, rounds `t = 0,…,t_max`,
`t_max = ⌈(1+log₂N)/5⌉−1`.  Had the cascade held it would cover `t ≤ t_max−1`,
leaving **U-wall at `t = t_max`** free (the plan wrote `t_max−1`).  Moot.

---

## 4. Task 3 — last-round U-wall: pullback rigidity (and why it fails)

A round-`(t_max−1)` chain with `m > 2n/5` is nearly fully alternating (all but
`< n/5` consecutive peak distances are 2, §1).  Pulling back `t_max−1` steps
gives a `k`-level hierarchy: level `k` an alternation, level `k−1` an alternation
*of alternations*, etc.

**No CRT/reflection kill is available**, because the hierarchy fixes only the
**sign tree**, while the **values** at every level are free (§1).  The rank-1
witness `[2,10,4,10,…]` is 2-periodic at level 1 (all peaks distance-2) yet its
image stays 2-periodic with a different value alternation; a rank-`k` version is
built identically, and is CRT-admissible after primorial scaling (§2c).

The precise obstruction, refined:

* **Admissibility confines, but does not pin, the values.**  For a word to be
  reflected-admissible mod `q`, its offsets must miss a class; a long alternation
  achieves this only when its gaps lie in `{0, ±r} (mod q)` (e.g. the witness has
  gaps `{2,8,10}`, i.e. `{±1, 0} (mod 3)`, offsets `{0,2}`).  This lets the
  *image* gaps (peak + following valley) vary by multiples of `q` — e.g. `12`
  vs `18` — so the image can stay peak-dense.  Admissibility is therefore
  **compatible with value alternation**, not orthogonal-but-pinning: it bounds
  residues, not values.
* **Span alone does not kill it:** a near-alternation has `E = O(1)`, so the
  L-wall hypothesis `E ≤ √(4·span)` holds with huge slack — the L-wall does not
  see the U-wall's content.
* **What would kill it is realization:** ruling out long alternations of *actual*
  Goldbach gaps `(p_{i+1}−p_i)` is the `(2,10)`-type level-2 / Dickson / GCH
  content (`prove_b §5`, `beurling`).  The cascade contributes nothing new.

---

## 5. Task 4 — the weak form `m ≤ (1/2−c)·n` (fallback)

**Combinatorial truth.**  `m ≤ (n−2)/2` always (peaks non-adjacent among the
`n−3` interior positions), i.e. `m < n/2` with **no** uniform `c > 0`: full
alternation attains `m/n → 1/2`.  So the combinatorial weak form is `c = 0`
(trivial), and **any** `c > 0` is exactly equivalent to ruling out near-full
alternation in the *real* `G(N)`.

**What `c > 0` needs.**  `m ≥ (1/2−c)n` forces a `Θ(cn)`-long near-constant
alternation of actual prime gaps, i.e. a `(a,b)`-periodic gap pattern — the
`(2,10)` 24-prime Dickson-level configuration of `MISSION` §「上界墙不关」.
Hence:

* **admissibility-level proof impossible** (Beurling planted counterexample and
  the primorial-scaled family, §2c);
* **real `G(N)` needs** level-2 independence / k-tuple / GCH (or a direct proof
  that long `(a,b)`-alternations of Goldbach gaps are impossible), the open upper
  wall.  **No progress; the obstacle is sharp** (same wall, re-derived).

---

## 6. Bottom line for the desk

* **Task 1 (cascade lemma): refuted.**  `m' ≤ ⌊(m−2)/2⌋` (sharp), not `m' ≤ m/5`;
  varying alternation gives U-bad → U-bad, and 157 admissible witnesses show even
  reflected-admissibility does not close it.
* **Task 2 (reduction): unsound** (rests on the false cascade).  The U-wall is
  not reducible to the L-wall.
* **Task 3 (pullback rigidity): positional, values free** — no CRT/reflection
  kill follows; the content is realization (level-2).
* **Task 4 (weak form):** combinatorial `c = 0` (trivial); `c > 0` = the open
  level-2/Dickson upper wall; no new handle.

The cascade direction **confirms** (does not advance) the existing verdict: the
U-wall at real density is level-2 gap independence, unreachable from
combinatorics, admissibility, or the single-step peak coarsening.

## 7. Files

* `cascade.py` — step operator, U/L wall checks, varying-alternation family table.
* `bounds.py` — sharpness of `m' ≤ ⌊(m−2)/2⌋` + admissible search (slow full).
* `fast.py` — sharpness table + MISSION-violator image + primorial-scaled witness.
* `admcheck.py` — full reflected-admissibility of the primorial-scaled word.
* `search2.py` — the 141 772-word admissible-cascade search (308 admissible,
  157 non-L-bad image).
* `verify_ex.py`, `findN.py` — detail verification of the clean witnesses.
* `REPORT.md` — this report.
