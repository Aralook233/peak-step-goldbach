# hpe-atp — ATP hammer on L-goldbach-hpe18v-peaks local lemmas — REPORT

Workdir `F:\GoldBach\hpe_work\atp`. **No submission.** Delegated by `lead`.

**Solvers:** z3 **5.5.0** + cvc5 **1.5.0** (installed via `pip`). vampire/eprover are
**not** pip-installable on this Windows host and are absent; per the brief, z3+cvc5
only was used. All arithmetic exact; z3 `unsat`/`sat` + cvc5 cross-checks + exact
exhaustive enumeration are the machine certificates. Artifacts in `artifacts/`
(standard SMT-LIB2, re-verified from disk).

---

## 0. The open bridge — VERDICT: FALSE (sharp refutation)

Object (faithful to automaton/constalt/pump, ties excluded ⇒ strict ±1 sign word):
a cyclic sign word `s ∈ {±1}^n`, `R` = # runs = # cyclic sign changes,
`mean(w) = 4/3 − 2R/n`, so `mean(w) < 0 ⟺ R/n > 2/3` (turn-fraction > 2/3).
An **alternating-sign stretch** = contiguous cyclic subword that strictly alternates;
`a` = its max length.

**Theorem (sharp, machine-checked).** For a cyclic ±1 word with max alternating
stretch `a ≤ n−1`:

> **`R ≤ n·(a−1)/a`**  (exact; 0 violations over all words `n ≤ 22`).

**Corollary.** `R > 2n/3` forces `(a−1)/a > 2/3 ⟹ a ≥ 4`, and `a = 4` already
achieves `R/n = 3/4 > 2/3`. Hence:

> **"negative mean ⟹ LONG alternating-sign stretch" is REFUTED** — the forced
> stretch is the **constant 4**, not a growing function of n.

**Sharpest counterexample (periodic + bounded-gap):** the gap word
`(2,4,2,4,6,4,6,4)` (period 8, `Gmax=6`, span 32) has sign word `+−++−+−−`,
`R/n = 3/4`, `mean(w) = −1/6 < 0`, and `max alternating stretch = 4`. The periodic
family `(+−++−+−−)^k` keeps `mean = −1/6` and stretch `4` for every `k` — so
**periodicity does not rescue the bridge** either.

z3 pins the boundary exactly: `3R>2n ∧ (no stretch ≥ 4)` is **UNSAT** (stretch ≥ 4
forced); `3R>2n ∧ (no stretch ≥ 5)` is **SAT** for `n ≥ 16` (stretch 4 suffices).
Brute force `min stretch(3R>2n)` is 4 for `n = 8,11,14,16,17,19,20,22` (and
`4–6` for the rest, only parity/integrality artifacts), never growing.

---

## 1. Local lemmas — machine proofs

| lemma | statement | machine proof |
|---|---|---|
| **L1 mean identity** | `3Σw = 4n − 6R` | exhaustive, all cyclic ±1 words `n=4..21`, 0 violations |
| **L2 alternation-return** | const `(a,b)`-alternation, `q∤(a+b)` ⇒ every residue ≥ 2× in first `2q` offsets (0 three times incl `t_{2q}`) | z3+cvc5 UNSAT of the core "no zero divisor mod q" for **every prime q ≤ 19**; exhaustive `a,b ≤ 60` even, `q ∈ {3,5,7}`: 0 violations |
| **L3 period-sum** | periodic word, `q∤Δ` ⇒ inadmissible (some residue ≥ 2×) | same modular core (z3+cvc5 UNSAT); exhaustive `q ∈ {3,5,7}`: 0 violations |
| **L4 S_free counting** | span-rate ≥ `2P/φ(P)` | exhaustive over **all 105 missed-residue triples**: exactly `φ(2P)=48` even offsets per block of `2·105`; ⇒ `L ≤ m·48`, span-rate ≥ `2·105/48 = 35/8` |
| **L5 span closed form** | U-bad palindromic even word ⇒ `span ≥ 2n+2⌊2n/5⌋` | z3 Optimize: min span **=** `2n+2⌊2n/5⌋` for `n=12..28`; z3 UNSAT of `span ≤ bound−1` for each n |
| **L6 cascade** | `m' ≤ ⌊(m−2)/2⌋` | exhaustive over palindromic even words, alphabet `{2..12}`, `L≤13`: 0 violations; sharp achiever `[2,4,2,6,4,6,2,4,2]` (`m=4 → m'=1`) |

**The two "also-hammer" targets both re-proven independently:**
- **S_free lower bound** (`S_free = 2P/φ(P)`) — machine re-proof via the CRT count
  (L4); for `Q={3,5,7}` the count is 48 for **every** residue triple, so the bound
  is 35/8, matching srate exactly.
- **span closed form** (`span ≥ 2n+2⌊2n/5⌋`) — machine re-proof via z3 min-span +
  UNSAT (L5), matching the SAT report.

**Mean identity** (`3Σw = 4n−6R`) re-derived and machine-checked (L1).

---

## 2. Exact failure point of the general bridge

The bridge's general form (task (a)) **fails**, and the failure is not at an
integrality corner: the sharp bound `R ≤ n(a−1)/a` is attained at every `a` by the
"padded alternation" pattern (`a−2` singleton runs + 1 double run, repeated). For
the 2/3 threshold the minimal forced stretch is **4**, realized by `+−++−+−−`
(a constant, not `→∞`). The counterexample model z3 constructs is exactly this
padded-alternation word (see `artifacts/bridge_ctrex_n16.smt2`, SAT).

---

## 3. Interpretation (vs MISSION)

- The **sign-level bridge is dead**: negative mean forces only a length-4
  alternating-sign stretch, and only a *varying*-gap alternation, never a long
  **constant** `(a,b)`-stretch (the stronger bridge was already killed by
  constalt's `w*=(2,4,8,6,10)`).
- The machine proofs of period-sum + alternation-return + `S_free = 2P/φ(P)`
  **re-confirm** that the only unconditional →∞ mechanism is the **logarithmic**
  counting bound (`2P/φ(P) ~ e^γ log Q ≈ 8.31` at `Q=97`), i.e. density-0 at real
  density is **not** derivable from combinatorics/admissibility alone.
- Consistent with srate/constalt/pump/beurling: the wall lives in **level-2 /
  k-tuple (GCH / H2.3)**, not in a finite-state CRT statement. No new closure;
  no contradiction with any prior line.

## 4. Files

- `bridge_sign.py` — sign-bridge refutation (brute force + z3 SAT/UNSAT + periodic family).
- `lemmas.py` — L1–L6 machine proofs (z3 + cvc5 + exhaustive).
- `gen_artifacts.py` — emits `artifacts/*.smt2` and re-verifies from disk.
- `artifacts/units_q11.smt2`, `units_q13.smt2` (QF_BV, UNSAT), `span_n20_unsat.smt2`
  (QF_LIA, UNSAT), `bridge_ctrex_n16.smt2` (QF_LIA, SAT).
