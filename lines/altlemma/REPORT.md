# altlemma — varying-gap alternating-stretch cover lemma — REPORT

Workdir `F:\GoldBach\hpe_work\altlemma`. **No submission.** Delegated by `lead`
(L-goldbach-hpe18v-peaks). Reads `../automaton/REPORT.md`, `../automaton/final.py`,
`../automaton/automaton.py`. All arithmetic exact (`Fraction` / integer); no floats
in any machine-checked claim.

---

## 0. Verdict (up front)

**The varying-gap alternating-stretch cover lemma, as stated in the brief, is FALSE.**
The brief's per-prime bootstrap ("admissible ⟹ gap-pairs balanced mod q, i.e.
`g_{2i-1} ≡ g_{2i} mod q`") is wrong, and its conclusion ("all gaps congruent mod
primorial(Q) up to O(1) exceptions ⟹ span ≫ ⟹ density 0") is false at small Q.

**Concrete counterexample.** The periodic alternating word
`w = (2,4,2,10,2,10)` (period ℓ=6, gaps {2,4,10}, mean(w)=−2/3) is cover-fact
admissible mod {3,5} **for every length** (density → ∞, not 0), with span-rate
exactly **5**.  Its period sum Δ=30=2·3·5 is divisible by both 3 and 5, so its
offset set mod 3 is {0,2} (never 1) and mod 5 is {0,1,2,3} (never 4); a single
starting residue `c ≡ 1 (mod 3), c ≡ 4 (mod 5)` (CRT: c=4) is hit 0 times by both.
So **span = 5L is linear, density = L·log²(5L)/(5L) → ∞** — the "span ≫ / density 0"
conclusion fails for Q=5.

**The correct, provable theorem** is a *period-sum* statement (generalizing the
report's §4 constant-alternation lemma), not a per-prime balanced-pairs statement:

> **Period-sum admissible threshold.** Let `w` be a periodic gap word of period ℓ,
> period sum Δ, and `q` an odd prime with `q ∤ Δ`.  Then for every `n ≥ 2qℓ`, every
> residue class mod q occurs ≥ 2 times among the first `n` offsets, so the chain is
> cover-fact-**inadmissible** mod q.  Contrapositive: a periodic word that is
> admissible mod q for arbitrarily large n satisfies `q | Δ`.

Hence an admissible (mod all q ≤ Q) periodic alternating word has
`Δ ≡ 0 mod primorial(Q)`, and its **span-rate is Δ/ℓ ≥ primorial(Q)/ℓ — NOT
primorial(Q)/2**.  `primorial(Q)/2` is only the ℓ=2 (constant-alternation) value.

---

## 1. The brief's claim and why it fails

The brief's approach (2) reads:

> `S_{2j} = Σ (g_{2i−1} − g_{2i})`; to avoid double-visiting 0 mod q the quantities
> `(g_{2i−1} − g_{2i})` must be ≡ 0 mod q, i.e. `g_{2i−1} ≡ g_{2i} (mod q)`.

Two independent errors:

1. **Wrong sign.** The report's own §4 (proven & verified) shows admissible *constant*
   alternation needs `q | (a+b)`, i.e. `a ≡ −b (mod q)`, not `a ≡ b`.  The even offsets
   are `t_{2j} = j(a+b)`, an arithmetic progression of step `(a+b)`; admissibility
   forces this step to be ≡ 0 mod q.  (My `final.py` alternation-return check
   reproduces §4 exactly.)
2. **Wrong quantifier (per-prime is false).** The per-prime statement "admissible mod q
   ⟹ most pairs balanced mod q" is false: `w=(2,4,2,12)` is admissible mod 5 for every
   length (5 | period-sum 20) yet **all** its pair sums are ≢ 0 mod 5 (pairs 6≡1, 14≡4).
   The confinement is carried by the *period sum*, not the pairs.

The naive "all gaps congruent mod primorial(Q)" is also self-contradictory for a
genuinely alternating (non-constant) sequence: an alternating sequence with all gaps
equal is not alternating.

---

## 2. The correct theorem (proven, Lean-ready)

**Definitions.** Gap word `w = (g_1,…,g_ℓ)` (even gaps), period sum `Δ = Σ g_i`,
offsets `t_0 = 0`, `t_i = Σ_{j≤i} g_j`.  Admissible mod q (free starting residue)
iff the multiset `{t_i mod q}` has some residue of multiplicity ≤ 1 (equivalently, the
report's `cover_fact_admissible_len`: `min(cnt) ≤ 1`).

**Theorem (period-sum threshold).** If `q ∤ Δ` then for every `n ≥ 2qℓ` the offsets
`{t_0,…,t_{n−1}}` hit every residue class mod q at least 2 times.

**Proof.** `t_{j+kℓ} = t_j + kΔ` for `0 ≤ j < ℓ`.  Since `gcd(Δ,q)=1`, the map
`k ↦ t_j + kΔ (mod q)` is a bijection `Z/q → Z/q` (its period in k is q).  For
`n ≥ 2qℓ`, the fiber `F_j = {t_{j+kℓ} : j+kℓ < n}` has `m_j ≥ 2q` terms (exactly
`m_j = 2q` at `n = 2qℓ`), hence contains ≥ 2 full cycles of that bijection, so it
contributes ≥ 2 to *every* residue.  Summing over the ℓ ≥ 1 fibers gives each residue
≥ 2.  ∎

*Verified* against `final.py`'s periodic words: for `q∤Δ`, first-inadmissible length
`n0` satisfies `n0 ≤ 2qℓ` (e.g. `[2,4,2,12]`, ℓ=4, q=3 → n0=8 ≤ 24; q=7 → n0=19 ≤ 56).
For the constant case ℓ=2 the sharp value is `n0 = 2q` (the report's §4 lemma), so the
bound is tight for ℓ=2 and loose for ℓ>2.

**Corollary (CRT / span-rate).** A periodic alternating word admissible mod all q ≤ Q
(unbounded) satisfies `primorial(Q) | Δ`, hence

> **span-rate = Δ/ℓ ≥ primorial(Q)/ℓ**  (and ≥ primorial(Q)/2 only when ℓ = 2).

**Lean-readiness.** The proof is a finite `Finset` residue count + one fiber-bijection
argument: `∀ j, Injective (λ k, (t_j + k·Δ) mod q)` on `ZMod q` (from `gcd(Δ,q)=1`),
then a `Finset.card` pigeonhole.  Directly in the same style as the report's §4
`nlinarith`/`Finset` plan; no analysis.

---

## 3. The report's §5 arithmetic error

`../automaton/REPORT.md` §5 asserts:

> "admissible-unbounded ⟹ Δ ≡ 0 mod primorial(Q) ⟹ span-rate ≥ primorial(Q)/L → ∞".

The step `primorial(Q)/L → ∞` is **arithmetically false**: for fixed Q this tends to
**0** as the period L grows.  The report's own §4 table only shows `span-rate → ∞`
because there ℓ=2 (constant alternation) and `primorial(n/2)/2 → ∞`.  For varying-gap
(ℓ > 2) the span-rate is `primorial(Q)/ℓ`, which is O(1) unless the period ℓ is itself
bounded.  Since the automaton has `ℓ ≤ Gmax²` states, the →∞ conclusion **is** salvageable
for *fixed* Gmax as Q→∞, but this needs the explicit hypothesis `primorial(Q) ≫ ℓ` and
is **not** established by §4/§5 as written.  The brief's hoped-for "absolute small Q
(e.g. ≤ 61) with L ≥ C(Q)" is exactly the regime where the lemma is false.

---

## 4. Sharp quantitative data (min span-rate of an *infinite* admissible walk)

Infinite admissible alternating walk = min-mean cycle of the (last-gap, direction,
offset-residue mod P) automaton with residues avoiding the missed classes (exact, via
binary search + negative-cycle detection; cross-checked by exhaustive periodic search
for Q={3,5}).

| Q (odd primes) | primorial(Q) | min span-rate (infinite admissible) | witness (period ℓ) |
|---|---|---|---|
| {3} | 3 | **3** | (2,4), ℓ=2 |
| {3,5} | 15 | **5** | (2,4,2,10,2,10), ℓ=6 |
| {5} | 5 | **5** | (2,8) or (4,6), ℓ=2 |
| {7} | 7 | **3.5** | (2,4,2,6), ℓ=4 |
| {3,5,7} | 105 | **≤ 26.25** (proven lower bound ≥ 210/ℓ) | (14,28,14,28,14,28,14,70), ℓ=8 |

The lifting `w → 7·w` shows min span-rate grows **sub-primorially**: for Q={3,5,7}
it is ≤ 26.25 ≪ primorial/2 = 52.5, and ≪ primorial = 105.  (Each extra prime q
multiplies the period sum by q but can reuse a longer period, so the ratio is far below
primorial(Q)/2.)  All these are cover-fact admissible with a *single* starting residue
(joint-CRT), so they are genuine counterexamples, not free-c artefacts.

**Sharpest counterexample to the brief's lemma:** `w=(2,4,2,10,2,10)` (Q={3,5}),
span-rate 5, admissible for every length, density → ∞.  For Q={3} alone the sharpest
is `(2,4)` (span-rate 3).

---

## 5. What this means for the L-goldbach line

* **The report's §4 (constant alternation) is correct and closed.** span-rate =
  primorial/2 → ∞.
* **The report's §5→§7 "density 0 for all negative-mean" is NOT closed.**  It reduces
  negative-mean to *periodic* alternation-dominated words (correct — that is what the
  automaton's negative-mean cycles are), and the period-sum theorem (§2) is the correct
  closed-form statement for those.  But the report's written bound "primorial(Q)/L → ∞"
  is wrong, and at fixed small Q the density-0 conclusion is **false**
  (counterexample §0).  The density-0 conclusion requires the extra hypothesis
  `primorial(Q) ≫ ℓ` (equivalently `ℓ = o(primorial(Q))`), i.e. Q growing faster than
  log of the period.  With `ℓ ≤ Gmax²` and `Q → 97` this holds, so the report's *goal*
  is likely still true in that regime — but it is an **open step**, not the §7 "closed".

* **The missing bridge** ("negative mean ⟹ long alternating stretch", then cover lemma)
  remains, and the cover half of it is now precisely: an admissible alternating stretch
  has span ≥ (n/ℓ)·primorial(Q), which is o(n) iff primorial(Q) ≫ ℓ.

---

## 6. Files (this workdir)

* `explore.py`, `periodic.py` — reproduce the automaton's cover-fact convention and the
  periodic threshold data (`n0` table).
* `bfs.py` — (abandoned, state-space blow-up) exact BFS for finite admissible length.
* `minspan.py` — min-span admissible alternating stretch for exact length L (found the
  finite 3.2–3.7 witnesses; t0 bug fixed).
* `minrate.py` — **min span-rate of an infinite admissible walk** (min-mean cycle of the
  residue-aware alternating automaton).  Source of the §4 table.
* `periodic_alt.py` — exhaustive periodic alternating words (found (2,4,2,10,2,10)).
* `verify_report.py` — counterexample checked against the report's own
  `cover_fact_admissible_len` / `max_admissible_len_all`.
* `verify_lift.py` — lifting construction for Q={3,5,7}.
