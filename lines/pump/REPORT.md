# hpe-pump — aperiodic pumping step — REPORT

Workdir `F:\GoldBach\hpe_work\pump`. **No submission.** Delegated by `lead`
(L-goldbach-hpe18v-peaks). Reads `../altlemma/REPORT.md` (period-sum theorem) and
`../automaton/REPORT.md` (mean(w)<0 ⟺ R/n>2/3; min-mean −2/3). All arithmetic exact
(`Fraction`/int). Scripts: `core.py`, `verify.py`, `minspan.py`, `find_witness.py`,
`search.py`.

---

## 0. Verdict (up front)

**The TARGET theorem is TRUE for bounded gaps, and I prove it directly — no
"long contiguous periodic stretch" is needed (that naive reduction is FALSE, §1).**

> **Main theorem.** Fix `Gmax`. There is **no infinite gap word** (gaps in
> `{2,...,Gmax}`) that is cover-fact admissible for all odd primes `q ≤ n` as
> `n → ∞`. Equivalently (contrapositive): every infinite word with `mean(w) < 0`
> is **inadmissible** for some prime `q` — concretely, for some `q` and some `n`
> every residue class mod `q` occurs ≥ 2 times among the first `n` offsets.

> **Explicit threshold.** Admissible for all `q ∈ Q` forces
> `span = t_m ≥ m·P/φ(P)·(1−o(1))`, i.e. **span-rate ≥ ∏_{q∈Q} q/(q−1) = P/φ(P)
> ~ e^γ·log Q → ∞** (Mertens).  So for `Q` with `P/φ(P) > Gmax` there is a finite
> length bound `m ≤ (φ(P)+|Q|−1)/(1 − Gmax·φ(P)/P)`; no admissible word can cross it.
> The transition is at `Q0(Gmax) ≈ exp(Gmax·e^{−γ}) ≈ exp(0.5615·Gmax)`.

Consequently **cover-admissible (all q ≤ n) ⟹ mean(w) ≥ 0** holds *vacuously*: the
hypothesis is impossible for bounded gaps, so it cannot coexist with `mean(w) < 0`.

The reduction the brief hoped for — "mean(w)<0 ⟹ a long strictly-periodic *stretch*"
— is **false as stated** (aperiodic alternating words exist, §1), but its *correct*
form is the **mean-payoff limit-cycle reduction** (§3): a negative-mean admissible
walk pumps to a **periodic** admissible cycle with `q | Δ` for every `q`. The
period-sum theorem then kills that cycle, giving the same conclusion.

---

## 1. The naive "long contiguous periodic stretch" reduction is FALSE

Over a finite alphabet `{2,...,Gmax}`, strict sign alternation (mean(w) = −2/3) does
**not** force the gap word to be periodic. Example: gaps in `{2,4,6}` with
valleys/peaks chosen from `{(2,4),(2,6),(4,6)}` form a subshift of finite type with
multiple cycles and branch points, so it carries aperiodic points (e.g. encode
Thue–Morse at a branch). Such a word has `mean(w) = −2/3` but no long
strictly-periodic stretch. So "pump to a contiguous periodic stretch" is the wrong
lemma; the correct pump is to a *cycle of the limit SCC* (a periodic word, but not a
contiguous subword of the original).

This is exactly why the altlemma's `(2,4,2,10,2,10)` counterexample (period 6,
mean −2/3, admissible mod {3,5} for every length) does not contradict the main
theorem: it is killed by `q=7` (7∤30), and the theorem's quantifier is *all* `q ≤ n`.

---

## 2. Lemma A — admissibility ⟺ a rare residue

**Lemma A.** For a fixed odd prime `q`, an infinite word is cover-fact admissible
mod `q` for *all* lengths `n ≥ q` iff some residue class mod `q` is hit ≤ 1 time in
the whole offset sequence `(t_i)`:

```
admissible for all n  ⟺  min_r #{ i ≥ 0 : t_i ≡ r (mod q) } ≤ 1.
```

*Proof.* The per-length count `c^{(n)}_r = #{i<n : t_i ≡ r}` is nondecreasing in `n`,
hence `min_r c^{(n)}_r` is nondecreasing, so it stays ≤ 1 for all `n` iff its limit is
≤ 1, i.e. some residue has ≤ 1 occurrence total. ∎

*Verified* (`verify.py`): `(2,4,2,10,2,10)` mod 3/5 has min-mult 0 (admissible), mod 7
has min-mult 10 (inadmissible). Matches the period-sum theorem.

---

## 3. The correct pump — mean-payoff limit-cycle reduction

**Reduction lemma (aperiodic pumping).** Let `W` be an infinite word with gaps in
`{2,...,Gmax}` and `mean(w) < 0`, admissible mod `q` for all `q ∈ Q` (finite set of
odd primes). Then there is a **periodic** word `C` (gaps in `{2,...,Gmax}`) with
`mean(w_C) < 0`, admissible mod every `q ∈ Q`, and with `q | Δ` for every `q ∈ Q`
(`Δ` = sum over `C`'s period).

*Proof.* By Lemma A fix a rare residue `r_q` for each `q ∈ Q`. Build the finite
automaton whose state is `(g_{i−1}, g_i, t_i mod q for each q, flag_q∈{0,1})`, edge
weight `w_i = sgn(g_i−g_{i−1})·sgn(g_{i+1}−g_i)+1/3`, rejecting transitions that set
`flag_q = 2`. `W` is a walk that stays in the safe region forever, hence is eventually
confined to a safe strongly-connected component `S`. Since `mean(w) < 0`, `S` contains
a cycle `C` of negative mean (standard mean-payoff fact: liminf mean < 0 ⟹ a negative
cycle in the limit SCC). `C` is safe, so its period misses every `r_q` (admissible),
and it returns to the same residue state, so `Δ ≡ 0 (mod q)` for each `q`. Its gaps
lie in `{2,...,Gmax}`. ∎

This is the honest replacement for "long periodic stretch": the pump lands on a
**cycle of the limit SCC** (periodic word), not a contiguous subword. `verify.py`
confirms the reduction is consistent with the min-span-rate automaton of `minrate.py`.

**Consequence.** `Δ` is even (even gaps) and `q | Δ` for all `q ∈ Q`, so
`2·primorial(Q) | Δ`, i.e. `span-rate = Δ/ℓ ≥ 2·primorial(Q)/ℓ`.
* If the period `ℓ` is small (constant alternation, `ℓ=2`), this is the fast
  `primorial(Q)/2` bound of the automaton §4 — super-exponential.
* For general `ℓ` (unbounded) this bound is weak; §4 below gives the sharp
  `P/φ(P)` bound that is *independent of ℓ* and already → ∞.

---

## 4. The sharp bound — coprimality / density (mean-free, ℓ-free)

**Counting lemma.** Let gaps ≤ `Gmax`; `t_0=0 < … < t_m`, admissible mod `q` for all
`q ∈ Q`. Write `P = primorial(Q)`, `φ = φ(P)`. Then

```
m ≤ (φ + |Q| − 1) / (1 − Gmax·φ/P)      whenever  P/φ = ∏_{q∈Q} q/(q−1) > Gmax.
```

*Proof.* For each `q` there is a residue `r_q` hit ≤ 1 time, so at most `|Q|` offsets
are "bad" (≡ `r_q` for some `q`). The remaining ≥ `m+1−|Q|` offsets are ≢ `r_q (mod q)`
for every `q`, hence (CRT) lie in `φ` residue classes mod `P`. A length-`t_m` interval
contains ≤ `t_m·φ/P + φ` such integers, so `m+1−|Q| ≤ t_m·φ/P + φ`. With `t_m ≤ m·Gmax`
we get `m(1 − Gmax·φ/P) ≤ φ + |Q| − 1`. ∎

Since `P/φ(P) = ∏_{q≤Q}(1+1/(q−1)) ~ e^γ log Q → ∞` (Mertens), for each `Gmax` there is
a finite `Q0(Gmax)` with `P/φ(P) > Gmax`; past it, admissible words have **bounded
length**. An infinite word admissible for all `q ≤ n` would be admissible for all
`q ≤ Q0` (fixed), hence of bounded length — contradiction. **This proves the main
theorem directly, with no mean(w) hypothesis and no pumping needed.**

*Verified* (`verify.py`): the inequality holds on every admissible word tested (it is
loose at small `Q`, which is fine — finiteness is what the theorem needs).

---

## 5. Quantitative data (min span-rate of admissible alternating words)

Exact via the **units graph** (by translation symmetry of the residue automaton, the
min is attained with the missed residue = 0 mod every `q`, i.e. all positive offsets
coprime to `P` — this is itself a small lemma, verified against the full forbidden-
residue enumeration in `find_witness.py`):

| Q | primorial(Q) | P/φ(P) = ∏ q/(q−1) | min span-rate (exact) | witness Δ/ℓ |
|---|---|---|---|---|
| {3} | 3 | 3/2 = 1.5 | **3** | 6/2 |
| {3,5} | 15 | 15/8 = 1.875 | **5** | 30/6 |
| {3,5,7} | 105 | 105/48 = 2.1875 | **105/17 ≈ 6.176** | 210/34 |

The lower bound `P/φ(P)` and the true min span-rate both → ∞, but **slowly**
(logarithmically). For `Q = {3,5,7}` the min span-rate 105/17 already exceeds
`Gmax = 6`, matching the fact that no admissible *strict-alternation* word exists over
`{2,4,6}` for `Q = {3,5,7}` (while weakly-negative-mean words with ties still do —
`search.py` found length-14 ones).

---

## 6. Honest accounting — proven vs open

**Proven exactly (Lean-ready):**
1. Lemma A (admissibility ⟺ rare residue) — monotonicity of the min-count.
2. Counting lemma / span-rate lower bound `≥ P/φ(P) = ∏ q/(q−1) ~ e^γ log Q`.
3. Main theorem: no infinite bounded-gap word is admissible for all `q ≤ n`
   (`n → ∞`); threshold `Q0(Gmax) ≈ exp(Gmax·e^{−γ})`.
4. Reduction lemma (mean-payoff limit-cycle pump): `mean(w)<0` + admissible (finite Q)
   ⟹ periodic admissible cycle with `q | Δ` ∀ q.
5. Translation symmetry: min span-rate attained at missed residue 0 (units graph).

**The one remaining gap (for the *practical* G(N) regime, not the theorem itself):**
the threshold `Q0(Gmax) ≈ exp(0.5615·Gmax)` is **astronomically large** — for
`Gmax = 60`, `Q0 ≈ 4×10^14`, far above the `Q → 97` the automaton report targets. So
this theorem closes the *asymptotic* "all q ≤ n" statement but does **not** by itself
deliver density-0 at `Q ≈ 97`. That practical conclusion still needs the open bridge
"`mean(w)<0` ⟹ a long **constant**-alternation stretch" (giving the fast
`span-rate ≥ primorial(Q)/2` growth of automaton §4). The reduction here only
guarantees a **varying**-alternation periodic witness, whose `log Q` growth is too slow
for `Q ≈ 97`.

**No counterexample found.** Exhaustive + automaton search found no infinite (nor long
periodic) bounded-gap word admissible for all primes up to any `Q` beyond the
primorial threshold; the period-sum theorem and the counting bound are consistent with
and independently explain this.

---

## 7. Files

* `core.py` — offsets/mean/sign-runs/admissibility (exact).
* `verify.py` — Lemma A, counting bound, min span-rate data (all exact).
* `minspan.py` — exact min span-rate via the units graph (Karp).
* `find_witness.py` — exact min span-rate via full forbidden-residue enumeration
  (confirms the units-graph simplification).
* `search.py` — DFS for longest negative-mean admissible word (small cases).
