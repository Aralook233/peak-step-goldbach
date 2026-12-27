# hpe-multiround — multi-round door for L-goldbach-hpe18v-peaks — REPORT

Workdir `F:\GoldBach\hpe_work\multiround`. **No submission.** Delegated by `lead`.
Reads `../srefl/REPORT.md`, `../srate/REPORT.md`, `../propagation/REPORT.md`,
`../offgrid/RESULT.md`. All arithmetic exact (`Fraction`/`int`); step operator is the
attack.py / PeakReductions **left-endpoint** convention (strict interior peaks of the
gap word, kept = left endpoints, new gaps = sums of gap-blocks between consecutive
kept elements). The "cyclic step" (below) is the same operator read on the infinite
periodic extension, which is the correct frame for the relaxed-class (cover-fact
admissible) periodic words.

---

## 0. Verdict (up front)

**The multi-round door does NOT close anything beyond the one-round reflected analysis.**
Two exact results pin this down:

1. **Admissibility is MONOTONE under step** (proved, §2): the round-(t+1) offset set is
   a *translate of a subset* of the round-t offset set, so
   `|T_{t+1} ∪ (T_{t+1}−N)| ≤ |T_t ∪ (T_t−N)|`.  Hence round-k reflected-admissibility
   for **all** k ≥ 1 is implied by round-0.  The lead's hypothesized "new multi-round
   CRT sum-set constraint" (observation 4) **does not exist**.  The two-round reflected
   rate cap is **exactly** the one-round `S_refl = 2P/L_max`.

2. **The cascade is a dynamic, not a density constraint** (§3): a constant alternation
   `(a,b)^k` is U-bad (`b_pairs = k−1`, `15b ≤ n` fails iff `k ≥ 2`), maps to a **flat**
   stretch `(a+b)^{k−1}` (L-bad, `m′ = 0`), and dies by round t+2.  But this characterizes
   the *iteration of a fixed word*, not the *span-rate* of the round-0 word; it does not
   move `S_refl`.

**Therefore the multi-round door reduces to the round-0 realization obstacle (level-2 /
k-tuple / GCH), exactly as the one-round analysis concluded.**  It does **not** produce
`E_N = o(n)` unconditionally; the extra rounds impose no new arithmetic constraint.

---

## 1. Lead's observations — verification (each checked, two corrected)

**(1) step preserves mirror symmetry, even gaps, reflected admissibility, span ≤ N.**
All TRUE, and the "reflected admissibility" part is now *proved* (it is the monotonicity
of §2).  Mirror symmetry: mirror of a strict peak is a strict peak (palindrome).  Even
gaps: sums of even gaps.  Span ≤ N: image span = `t_{p_{m−1}} − t_{p_0} ≤ Δ ≤ N`.

**(2) constant alternation `(a,b,a,b,…)` → flat `(a+b)` in the image.**  TRUE and exact:
`(a,b)^k` has k peaks (the b's), each consecutive pair 2 apart, so the k−1 image gaps are
all `b+a` (§3 Lemma 1).  **Correction to the value:** the image of `w*=(2,4,8,6,10)` is
the constant alternation **(14,16)**, not (14,24): `14 = 8+6` (peak 8 → peak 10) and
`16 = 10+2+4` (peak 10 → next peak 8, wrapping the period).  `24 = 10+2+4+8` would skip
the peak at 8.  The *structure* (image is a period-2 constant alternation) is correct.

**(3) a chain passing all rounds (t < k/5) cannot contain a long alternation at round 0.**
TRUE (from the cascade): `(a,b)^k` at round 0 is flat at round 1 and L-dead at round 2,
while the required round count `(1+log₂N)/5 ≥ 3` for `N ≥ 2¹⁴`.  But this is a *dynamic*
fact, not a span-rate fact (§4).

**(4) image offsets are "sums of original offset-pairs" → new CRT constraint.**
**FALSE — refuted.**  Image *gaps* are sums of round-0 gaps (b+a), but image *offsets* are
**differences** `t_{p_i} − t_{p_0}` of round-0 offsets at peak positions, i.e. a translate
of a **subset** of `T_0`.  The reflected union is monotone under subsets, so round-1
admissibility is free.  No sum-set restriction appears (§2).

---

## 2. Monotonicity of reflected admissibility (the key new result)

**Setup.** Round-t word `w^(t) = (g_0,…,g_{L−1})`, offsets `t_i = Σ_{j<i} g_j`,
`T_t = {t_0,…,t_{L−1}}` mod q.  Reflected-admissible mod q (srefl, corrected translation
form) ⟺ `|T_t ∪ (T_t − N)| < q` for every `q ∈ Q`, with **the same N at every round**
(the Goldbach mirror `s ↦ N−s` is fixed through the whole iteration).

**Lemma (monotonicity).** The kept elements are the left endpoints of strict peaks, at
gap indices `p_0 < p_1 < … < p_{m−1}` with `p_i ∈ {1,…,L−2}`.  Their offsets
`t_{p_i}` are a subset of `T_t`, and the round-(t+1) offset set is

```
T_{t+1} = { t_{p_i} − t_{p_0} : i }  =  ( { t_{p_i} } − t_{p_0} ).
```

Hence `T_{t+1} ∪ (T_{t+1} − N) = ({t_{p_i}} ∪ {t_{p_i} − N}) − t_{p_0}`, whose size is
`|{t_{p_i}} ∪ {t_{p_i} − N}| ≤ |T_t ∪ (T_t − N)|` (both parts are subsets).  Therefore

> **`|T_{t+1} ∪ (T_{t+1} − N)| ≤ |T_t ∪ (T_t − N)|`**,  and reflected admissibility is
> **inherited** at every round from round 0.  ∎

(Even simpler: the round-(t+1) *element set* is a subset of the round-t element set, and
both are subsets of G(N); a subset of a valid Goldbach set is valid.)

**Consequence for the two-round cap.** The set of "two-round reflected-admissible" words
equals the set of "round-0 reflected-admissible" words (round 1 adds nothing).  Hence the
two-round reflected rate cap is **exactly** `S_refl = 2P/∏_{q|N}(q−1)∏_{q∤N}(q−2)`, and
the same holds across all `k/5` rounds.  Brute-force sanity check (tiny Q) reproduces the
srefl values exactly: `{3}: 3 (N≡0), 6 (N∤3)`; `{5}: 5/2 (N≡0), 10/3 (N∤5)`.

---

## 3. Cascade theorem (exact, with length/rate accounting)

**Lemma 1 (constant alternation → flat).** A stretch `(a,b)^k` (2k gaps, `a ≠ b`, all
`b`'s strict peaks) has exactly k peaks at distance 2 apart; the k−1 consecutive pairs
give image gaps `b + a`.  So `step` maps it to a **flat** stretch `(a+b)^{k−1}`, whose
peak count is `m′ = 0` (a flat gap word has no strict peaks).  ∎

**Lemma 2 (alternation is U-bad).** For `(a,b)^k`: `n = 2k+1`, `m = k`, and the
distance-2 peak-pair count is `b_pairs = k−1`.  The U-wall `15·b_pairs ≤ n` reads
`15(k−1) ≤ 2k+1 ⟺ 13k ≤ 16`, so **U fails for every `k ≥ 2`**.  ∎

**Lemma 3 (flat is L-bad).** A flat stretch of ℓ gaps contributes ℓ−2 interior non-peak
gaps to a run, hence `E ≥ ℓ−5`; the L-wall `5E + 30 ≤ n` fails whenever `5ℓ + 5 > n`.
For the alternation's image, `ℓ = k−1` and `n′ = m` (total peaks), so **L′ fails iff
`5(k−1) + 5 > m`, i.e. `5k > m`** — the alternation's peaks exceed 1/5 of all peaks.  ∎

**Theorem (cascade).** `(a,b)^k` at round t (`k ≥ 2`) is U-bad at t, maps to the flat
`(a+b)^{k−1}` at t+1 (m′ = 0 in that stretch), and is L-dead by t+2 whenever the
alternation carries more than `m/5` of the peaks (in particular, whenever it is the whole
word).  ∎

*Verified numerically:* `(2,4)^k` → image `(6,…,6)` flat for k = 2..5; `w*=(2,4,8,6,10)`
(mean = −4/15) → `(14,16)` (constant alternation, mean −2/3) → `(30)` flat → dead.

**The turn-dominated dynamic (varying → constant → flat → dead) is real but not a theorem
in general.**  A `mean < 0` word need not flatten in one step; the one-step flattening is
*characteristic of the constant alternation*.  The extremal (box) word — the `S_refl`-attaining
word — does die: `Q={3}` dead at round 2, `{3,5}` at round 3, `{3,5,7}` at round 4, all
after passing through a flat image.  So the `S_refl`-attaining word is a *dying* word, which
is exactly the relaxed class being **open** (admissible words can violate the walls), not
closed.

---

## 4. Two-round reflected rate cap, and why it does not close

The cap `S_refl` and its growth (`min_c ~ e^γ log Q`, `max_c ~ 2.403 log²Q`) are inherited
unchanged by the multi-round constraint (§2).  The only possible new obstruction the lead
envisioned was the "sum-set restriction on round-1 offsets"; it collapses to a subset
monotonicity and vanishes.  Therefore:

* the *two-round* reflected rate cap equals `S_refl` (no improvement), and
* across all `k/5` rounds the cap stays `S_refl` (no accumulation).

The cascade (§3) is the remaining candidate mechanism for a multi-round closure, but it
does not act on the round-0 span-rate: it says *turn-dominated words die under iteration*,
which is a statement that admissible words **can** exhibit the bad (wall-violating)
behavior — the opposite of closure.  It is consistent with, and re-derives, the one-round
conclusion.

---

## 5. Verdict (task 3)

**The multi-round door does NOT close the claim at real density, and it does not yield
`E_N = o(n)` for real G(N) without GCH.**  It collapses to the round-0 realization
obstacle (level-2):

1. The multi-round **admissibility** constraint is a no-op (monotonicity, §2): round-0
   reflected admissibility already implies all later rounds.  No new arithmetic (sum-set)
   condition appears.
2. The multi-round **cascade** (alternation → flat → death) is a *dynamic* fact (§3): it
   confirms that the extremal admissible words die, i.e. that the relaxed class is **open**
   at the level of admissible (CRT-avoiding) words — the same verdict as `srate`/`srefl`,
   reached from a different direction.
3. Consequently `E_N = o(n)` still requires ruling out the *realization* of the bad
   admissible word as an actual Goldbach chain — exactly the level-2 / k-tuple / GCH
   input, not a multi-round combinatorial fact.

**Precise statements delivered:**
* `T_{t+1} ∪ (T_{t+1}−N) ⊆ (T_t ∪ (T_t−N)) − t_{p_0}` (subset up to translation), so
  `|T_{t+1} ∪ (T_{t+1}−N)| ≤ |T_t ∪ (T_t−N)|` for every round t and prime q.  (Proved.)
* Two-round (and `k/5`-round) reflected rate cap `= S_refl = 2P/[∏_{q|N}(q−1)∏_{q∤N}(q−2)]`.
* Cascade: `(a,b)^k` U-bad ⟺ `k ≥ 2`; `→ (a+b)^{k−1}` flat `→` L-dead iff `5k > m`.
* `w*` image corrected to **(14,16)** (not 14,24).

## 6. Files

* `step_explore.py` — step conventions (attack / boundary / cyclic) + reproduction checks.
* `verify_core.py` — cascade (A), monotonicity (B, 0 violations over the test grid),
  `w*` image (C), box-word dynamics (D).
* `cascade_exact.py` — exact cascade accounting + brute-force S_refl cross-check.
* `REPORT.md` — this report.
