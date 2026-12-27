# hpe-prob — probability-theoretic attack on the L-goldbach-hpe18v-peaks wall

Workdir `F:\GoldBach\hpe_work\prob`. Delegated by `lead`. **No submission.**
Exact numerics (`numpy`, bit-sieve; wheel enumerated exactly to x=19, φ=1.66·10⁶).
Reads `..\MISSION.md`, `..\ot\REPORT.md`, `..\kiln\REPORT.md`, `..\census3\ref.py`
(conventions verbatim).

---

## 0. Verdict up front

**The "infinite language" framing is correct and I can make it fully exact — but
it does not open a new route. The wall is a *compensator* (a predictable drift),
not a fluctuation, and the regeneration framework proves *why* the drift is
Θ(n): the deterministic sieve chain has *no* regeneration times (its order-2
autocorrelation is exactly periodic), so every per-stage coupling error Θ(1)
accumulates coherently. The frontal permutation-test family provably delivers
only the *trivial* bound `E_N ≥ −(2/3)(n−3)` (its sole forced alternation is the
center pair, mass O(1)), 2.5× short of the wall `E_N ≥ −4n/15`. The one clean
structural gain: the mirror is *exactly* the mod-6 lattice (with a precise p=3
exception), and that lattice is a level-1 fact that only sets the stage — the
Θ(n) carrier is the near-origin binary gap correlation, shared by the
unreflected chain, so the mirror is NOT a "sole carrier" that can be isolated
away. Same wall, three new exact operator forms.**

The four claims, each made precise and machine-verified below:

1. **de Finetti / exchangeability.** `E_N = Σ_i (w_i + 1/3)` is *exactly* the
   total deviation of the realized order from the uniform-order (exchangeable)
   null, conditionally on the gap multiset (the order statistic
   `E[w_i | multiset, uniform order] = −1/3` is exact for any 3 distinct gaps).
   `E_N = o(n)` ⟺ the order is asymptotically exchangeable ⟺ (de Finetti) the
   gaps are asymptotically i.i.d. ⟺ level-2. Finite-state certificates are
   "finite language" and were proven insufficient; the wall lives in the
   infinite-dimensional exchangeable limit.

2. **Martingale obstruction.** The Doob decomposition splits `E_N = M_n + A_n`,
   `M_n` a genuine martingale (bounded increments ⟹ `M_n = O(√n)` *unconditionally*,
   Azuma — the fluctuation is free), `A_n = Σ_t [A_{t−1}(2p_t−1) + 1/3]` the
   *predictable compensator* (the drift, `p_t = P(g_{t+1}>g_t | g_1..g_t)`). The
   wall `E_N = o(n)` ⟺ `A_n = o(n)` ⟺ `p_t → 1/2` in the weighted sense ⟺
   conditional exchangeability ⟺ level-2. **Honest answer to "does E_N admit a
   martingale structure without level-2": no — the deviation *is* the
   compensator; Azuma reaches only `M_n`.**

3. **Regeneration / infinite-state chain.** The deterministic sieve is a
   periodic permutation cycle on φ(P_x) states with *exactly periodic* sign-word
   autocorrelation `C(φ(P_x)) = ⟨A_i²⟩ → 1` (verified 0.939–1.0), versus the
   Hawkins (i.i.d.) chain's `C(τ)=0` for τ≥2. No regeneration ⟹ no error reset ⟹
   per-stage coupling errors `Δ(S/φ) = Θ(1)` (stage 3 = −2/3, the largest)
   accumulate to `Θ(n)`. The full-period theorem `S/φ(P_x) → −1/3` is *irrelevant*
   to the wall because the Goldbach chain is the initial segment `[1,N]` of a
   wheel with `P_x ≈ e^{√N} ≫ N`: for fixed x the segment converges to the
   full-period value `−1/3 − δ(x)` (verified: x=19, L=10⁶ → −0.35669), never to
   −1/3.

4. **The mirror and the frontal family.** (i) Mirror ⟺ mod-6 lattice: `N ≢ 0
   mod 3` ⟹ every gap ≡ 0 mod 6 *except* the ≤2 gaps touching `s=3` and `s=N−3`
   (verified: N=2²⁰ has exactly the pair `3→5` and `1048571→1048573`, both = 2).
   (ii) The mirror's *forced* order-2 content is O(1): antisymmetry (ΣAᵢ=0) and
   the center pair `A_{n/2}A_{n/2+1} = −1` (verified). (iii) Frontal bound: the
   test family {(a) antisymmetry, (b) lattice, (c) span, (d) palindrome} provably
   yields only `E_N ≥ −(2/3)(n−3)` — the trivial bound — because the sole forced
   alternation is the center pair. The wall's Θ(n) content is not forced by any
   of (a)–(d).

---

## 1. Setting (recap, exact)

`G(N) = {s : s, N−s odd prime}`, sorted `s_1<…<s_n`, `n` even.
`g_i = s_{i+1}−s_i` (i=1..n−1); `d_i = g_i−g_{i−1}` (i=2..n−1);
`A_i = sgn(d_i) ∈ {−1,0,+1}` (length n−2); `S = Σ_{i=2}^{n−2} A_i A_{i+1}`;
`E_N = S + (n−3)/3`; `m = #{i : d_i>0>d_{i+1}}` (peaks).

Exact structural facts (all machine-verified, §6):

- **Palindrome**: `g_i = g_{n−i}` (reflection `s ↦ N−s`). — *verified True for all N*.
- **Antisymmetry**: `A_i = −A_{n+1−i}` ⟹ `Σ_i A_i = 0`. — *verified True*.
- **Center pair**: `g_{n/2−1} = g_{n/2+1}` ⟹ `d_{n/2+1} = −d_{n/2}` ⟹
  `A_{n/2}A_{n/2+1} = −1` (tie-free center). — *verified `center_prod = −1`*.
- **Mod-6 lattice**: `N ≢ 0 mod 3` ⟹ all gaps ≡ 0 mod 6 *except* the ≤2 gaps
  touching 3 and N−3 (present iff `3 ∈ G(N)`). — *verified, §6*.

Peak–wall dictionary (tie-free): `S = (n−3) − 4m`, so
`m = (n−3−S)/4`; the U-wall `5m ≤ 2n` ⟺ `S ≥ −3n/5 − 3` ⟺ `E_N ≥ −4n/15 − O(1)`
— the final wall is exactly the peak-count upper bound.

---

## 2. Task 1 — the conditional / martingale form (exact)

### 2.1 Order randomization (the "infinite language" identity)

Let `w_i = A_i A_{i+1}` (i=2..n−2). Condition on the gap **multiset**
`M = {g_1,…,g_{n−1}}` (order forgotten). If the realized order is a uniform
random permutation of `M`, then for any triple of consecutive positions the
three gaps are a uniformly-ordered 3-subset of `M`, and the two strict-monotone
orderings are 2 of 3! = 6, hence

> **Order-randomization identity (exact).**
> `E[w_i | M, uniform order] = −1/3` for every i and every M with distinct entries.

Therefore
`E_N = Σ_{i=2}^{n−2} (w_i + 1/3) = Σ_i (w_i − E[w_i | M, uniform order])`
is **exactly** the total deviation of the realized order from the
exchangeable (uniform-order) null, conditionally on the multiset. `E_N` is a
**U-statistic over the order** — an infinite-dimensional object, not a
finite-state certificate. This is the formalization of "only infinite language
describes infinite cycles."

### 2.2 de Finetti / exchangeability form

`E_N = o(n)` ⟺ the relative order of the multiset is asymptotically uniform ⟺
(de Finetti–Ryll-Nardzewski) the gap sequence is asymptotically a mixture of
i.i.d. — and since the mixture collapses on the empirical measure, asymptotically
i.i.d. — ⟺ the empirical order-pattern law converges to the **Eulerian**
(descent-word) law ⟺ `W1^{(k)} → 0` (the OT distance already measured at
0.005–0.012, *plateaued*, not `1/√n`). By the campaign's classification this is
**level-2** (twin-type binary gap correlation). Finite automata, potentials, and
grammars certify only finite-dimensional order statistics; the wall is a
statement about the exchangeable limit, hence "finite language" cannot reach it
(consistent with every closed finite-state line).

### 2.3 Doob decomposition — the martingale obstruction (exact)

Reveal gaps in their real order: `F_t = σ(g_1,…,g_t)`. Set
`w′_t = A_{t−1}A_t` (which is `F_t`-measurable), t=2..n−2. The Doob decomposition:

```
E_N = M_n + A_n,
M_n = Σ_{t=2}^{n−2} (w′_t − E[w′_t | F_{t−1}])      (martingale, |incr| ≤ 2)
A_n = Σ_{t=2}^{n−2} (E[w′_t | F_{t−1}] + 1/3)       (predictable compensator)
```

Write `p_t := P(g_{t+1} > g_t | F_{t−1})` (the conditional cdf of the next gap).
Then `E[A_t | F_{t−1}] = 2p_t − 1` and `E[w′_t|F_{t−1}] = A_{t−1}(2p_t−1)`, so

```
A_n = Σ_t [A_{t−1}(2p_t − 1) + 1/3] .
```

- **`M_n = O(√n)` a.s. (Azuma–Hoeffding), unconditionally** — no level-2 input.
  The fluctuation is always `o(n)` at the wall's scale.
- **`A_n` is not a martingale**: its increments are `F_{t−1}`-measurable drift.
  No Azuma-type bound reaches `A_n`.
- **`E_N = o(n)` ⟺ `A_n = o(n)` ⟺ `p_t → 1/2` (weighted) ⟺ the conditional
  order law is asymptotically exchangeable ⟺ level-2.**

**The obstruction, stated precisely.** `E_N` admits no martingale structure at
scale `o(n)` because its increments have conditional mean
`E[w_i+1/3 | F_{t−1}] = A_{t−1}(2p_t−1)+1/3 ≠ 0`; a martingale bound needs this
to vanish, which is *exactly* exchangeability. The honest answer to the brief's
question is **no**: the deviation is the compensator `A_n`, and `A_n` is the
level-2 content (the drift `A_{t−1}(2p_t−1)` is the predictable non-exchangeability
of the order). Note this is *already* subtle for the null: even i.i.d. gaps give
`E[w′_t|F_{t−1}] = A_{t−1}(1−2F(g_t)) ≠ 0` pointwise (its mean is 0), so the null's
`A_n` is `(n−3)/3 + O(√n)`; the wall is whether the *real* chain's `A_n` deviates
from this by `Θ(n)` — and it does, through `p_t` being systematically ≠ 1/2.

---

## 3. Task 2 — infinite-state Markov chain and regeneration

### 3.1 The two chains

- **Hawkins (random) sieve.** Each integer survives independently w.p.
  `ρ_k = ∏_{p≤p_k}(1−1/p)`; survivor set i.i.d. Bernoulli; gaps i.i.d. geometric.
  The sign word is the descent word of an i.i.d. sequence ⟹ `E[w_i w_{i+1}] =
  −1/3` exactly, `E_N = O(√n)`. The chain is **regenerative with regeneration
  rate 1** (gaps i.i.d. ⟹ every boundary resets): its order-2 autocorrelation is
  `C(1) = −1/3`, `C(τ) = 0` for τ ≥ 2.
- **Deterministic sieve.** Survivor set = units mod `P_x = ∏_{p≤x}p` (periodic
  wheel); gap sequence periodic with period `φ(P_x)`. The chain is a
  **deterministic permutation cycle on φ(P_x) states** — the state (residue mod
  `P_x`) is a deterministic function of position. **There is no randomness and
  no regeneration time.**

### 3.2 Regeneration structure, exact for small stages

Full-period (cyclic) order-2 statistic `S/φ(P_x)`, machine-exact (§6, matches
kiln verbatim):

| x | φ(P_x) | S/φ(P_x) | per-stage Δ(S/φ) |
|---|---|---|---|
| 3 | 2 | −1.000000 (= −2/2) | −2/3 (injection) |
| 5 | 8 | −0.500000 (= −4/8) | +1/2 |
| 7 | 48 | −0.416667 (= −20/48) | +1/12 |
| 11 | 480 | −0.391667 (= −188/480) | +1/40 |
| 13 | 5760 | −0.373611 (= −2152/5760) | +13/720 |
| 17 | 92160 | −0.363585 | +0.010026 |
| 19 | 1658880 | −0.356756 | +0.006829 |

The stage-3 step (mod-3 staircase `(4,2)` cyclic) injects `−2/3` (the maximal
alternation); stages 5+ return `+2/3` in total (positive tail), so the
full-period value telescopes to `−1/3` at rate `δ(x) ≈ 1.4/(x log x)`.

### 3.3 The no-regeneration obstruction (precise, NEW)

The deterministic wheel's **cyclic sign-word autocorrelation**
`C(τ) = ⟨A_i A_{i+τ}⟩` does **not** decay:

| x | φ | C(1) | C(2) | C(3) | C(4) | C(5) | C(6) | C(φ) |
|---|---|---|---|---|---|---|---|---|
| 5 | 8 | −0.143 | −0.143 | −0.143 | −0.143 | −0.143 | −0.143 | **+1.000** |
| 7 | 48 | −0.362 | −0.191 | +0.319 | −0.447 | +0.064 | +0.234 | **+0.957** |
| 11 | 480 | −0.386 | −0.035 | +0.019 | −0.106 | +0.015 | +0.161 | **+0.946** |
| 19 | 1.66·10⁶ | −0.357 | −0.007 | −0.029 | −0.014 | +0.055 | +0.011 | **+0.939** |

`C(φ(P_x)) = ⟨A_i²⟩ = 1 − (tie fraction) → 1` as x→∞. A mixing (regenerative)
chain has `C(τ) → 0`; the deterministic sieve has `C(φ) ≈ 1` — **pure
periodicity, zero mixing**. Hence **there is no regeneration point**, and the
candidate "large-prime event" (offset hitting a prime larger than all remaining
offsets) does *not* decouple the residues: after such an event the state is
still the full residue vector mod `P_x`, a deterministic function of position,
and the future order remains a fixed function of that residue. The residue
constraints do not decouple; they are the *entire* content of the cycle.

**Coupling error accumulation.** Real-vs-Hawkins per-stage coupling error is
`Δ(S/φ) = Θ(1)` normalized (`Θ(m_k)` absolute), stage 3 = −2/3 the dominant
single injection. Because there is no regeneration, these Θ(1) errors **do not
reset**; they accumulate to `Σ_k Δ_k = Θ(n)`. The net
`Σ_k Δ_k + (n−3)/3 = E_N` is a **Θ(n)-level cancellation residue** (≈ −0.007n,
measured; §6). The wall does **not** transfer: transfer would require every
per-stage error to be `o(n)`, but stage 3 is `−Θ(N)`.

### 3.4 The double limit — why the full-period theorem is irrelevant

`S/φ(P_x) → −1/3` is a *full-period* statement in the limit x→∞. The Goldbach
chain is the **initial segment** `[1,N]` of a wheel with `x = π(√N)`, period
`P_x ≈ e^{√N} ≫ N`. For **fixed** x, the initial segment converges (as L→∞) to
the full-period value `−1/3 − δ(x)`, not −1/3 — verified (§6): x=19,
`S(L)/L = −0.350 → −0.35669` for `L = 10² → 10⁶`, versus full period −0.356756
and null −1/3. The Goldbach regime `L = N ≪ P_x` never reaches the x→∞ limit,
so the wall is the **finite-x initial-segment deviation**, not the full-period
error.

---

## 4. Task 3 — the mirror

### 4.1 Mirror ⟺ mod-6 lattice (precise, with the p=3 exception)

For `N ≢ 0 mod 3`, the reflection `s ↦ N−s` together with primality forces every
survivor `s ≥ 5` into a **single** mod-6 residue class (`s ≡ 5 mod 6` if
`N ≡ 4 mod 6`; `s ≡ 1 mod 6` if `N ≡ 2 mod 6`), hence **all gaps ≡ 0 mod 6** —
*except* the ≤2 gaps touching `s=3` and its mirror `s=N−3`, which are present
iff `3 ∈ G(N)` (i.e. `N−3` prime). Machine-verified (§6):

- `N=2¹⁶` (N≡4 mod 6, `3∉G`): all gaps ≡ 0 mod 6.
- `N=2²⁰` (N≡4 mod 6, `3∈G`): all gaps ≡ 0 mod 6 **except** the mirror pair
  `3→5` (=2) and `1048571→1048573` (=2).
- `N=786432` (N≡0 mod 3): gaps ≡ {0,2,4} mod 6 (free mod-6 chain).

The unreflected prime chain has primes ≡ 1,5 mod 6 freely (gaps ≡ {4,2} mod 6,
no lattice). **The reflection is exactly what converts the free mod-6 chain
into the latticed single-class chain.** This lattice is the "only order-sensitive
local fact" (perfectoid), and it is *level-1*: a residue-class statement, provable
elementarily.

### 4.2 The mirror's forced order-2 content is O(1), not Θ(n)

The palindrome forces exactly two things at the order-2 level:
1. **antisymmetry** `A_i = −A_{n+1−i}` ⟹ `Σ A_i = 0` (total ascent = descent);
2. **the center pair** `A_{n/2} A_{n/2+1} = −1` (tie-free), a single forced
   alternation contributing `−2/3` to `E_N`.

Both are O(1). The measured `E_N ≈ −0.007n` is **not** the mirror's forced
content; it is the near-origin binary correlation, spread over Θ(n) positions.

### 4.3 "Sole carrier"? — no, and the reason is structural

The brief's hoped-for isolation ("provable mixing rate for the unreflected chain,
mirror = sole level-2 carrier") **fails**, and §3.4 shows why: the *unreflected*
wheel's initial segment already fails to mix to −1/3 (it converges to
`−1/3 − δ(x)`). The near-origin truncation is itself a Θ(n)-scale carrier,
*independent of the mirror*. So the wall's carrier decomposes as:

1. **O(1)** — the mirror's forced content (antisymmetry + center pair). Provable.
2. **level-1 lattice** — the mirror-induced mod-6 lattice. Provable, but it only
   constrains the *multiset* (all gaps ≡ 0 mod 6), not the *order*.
3. **level-2, Θ(n)** — the near-origin pair correlation (`p_t ≠ 1/2`): the
   initial-segment order of the wheel is systematically non-exchangeable. This
   is the twin-type binary correlation, shared by the unreflected chain, and it
   is *not* attributable to the mirror.

The mirror is the carrier only in the weak sense that it sets the lattice stage
(layer 2); the Θ(n) wall is layer 3, which the mirror's forced O(1) content does
not account for. **No isolation route opens.**

---

## 5. Tasks 5–6 — the frontal permutation-test family and the frontal theorem

### 5.1 The test family

`T` = statistics of the order respecting the only non-sign-blind value
structures: (a) mirror antisymmetry `A_{n+1−i} = −A_i`, (b) mod-6 lattice,
(c) span budget `Σ g_i ≈ N`, (d) palindrome `g_{n−i} = g_i`.

**Which tests the real chain passes provably:**
- (a)+(d) palindrome/antisymmetry — *provable* (elementary). ⟹ `ΣA_i = 0`,
  `m = #valleys = #peaks`, center pair = −1.
- (b) lattice — *provable* (with the p=3 exception of §4.1).
- (c) span — *provable* ⟹ `E ≤ √(2(N−6))(1+o(1))` (existing knapsack/√2 result),
  a *different* route, not the peak-count wall.

**The center-pair test (the only provable non-exchangeable point).**
`A_{n/2}A_{n/2+1} = −1` exactly (tie-free); under the null this product has mean
−1/3, so the center pair is a forced deviation of `−2/3 = O(1)` mass. Verified
`center_prod = −1` for every N tested.

**Is any test bounded provably and non-trivially?** No. The alternating-5-window
count subject to the lattice is *not* bounded by (a)–(d): a perfectly alternating
admissible sequence `6,12,6,12,…` (all ≡ 0 mod 6) has span O(L) and arbitrary
length, so the lattice + span budget do not exclude Θ(n) alternation. The
alternation count is exactly the level-2 pair correlation, invisible to the
family.

### 5.2 Frontal bound — quantitative

The family's provable content is **one** forced alternation (the center pair),
so the "provable bad mass" is `B = 1` and

> **Frontal bound:** `E_N ≥ −(2/3)·B − (2/3)(n−4) = −(2/3)(n−3)` (trivial).

The wall needs `E_N ≥ −4n/15 = −0.2667n`; the family delivers `−0.667n`.
**Gap factor = (2/3)/(4/15) = 5/2 = 2.5×.** The missing 2.5× is precisely the
level-2 pair correlation — the family (a)–(d) is exhausted by its O(1) forced
content and does not close the wall.

### 5.3 The frontal theorem (the single clean target)

> **Frontal theorem (target).** "The reflected sieve process mixes at order 2":
> the order-2 statistic of the reflected chain converges to the exchangeable
> value, i.e. `E_N = o(n)` ⟺ the empirical order-pattern law → Eulerian ⟺
> level-2 gap independence.

This is a clean, well-defined target — and it **is** the wall (`E_N = o(n)`), not
a weakening. The regeneration attack's job is to prove this mixing. The verdict
(§3) is that the reflected chain, like the deterministic sieve, has no
regeneration times (`C(φ) ≈ 1`, pure periodicity), so the coupling error is
Θ(n) and the frontal theorem is not reached by regeneration. The target remains
level-2.

---

## 6. Machine verification (exact, `prob_analysis.py`)

- Palindrome `g_i = g_{n−i}`: **True** for all tested N; antisymmetry
  `A_i = −A_{n+1−i}`: **True**; `Σ A_i = 0`: **0**; center pair `A_{n/2}A_{n/2+1}`:
  **−1** for all tested N.
- Mod-6 lattice: N=2¹⁶ `gapmod6 = {0}`; N=2²⁰ `gapmod6 = {0,2}` with the two
  exceptional gaps `3→5 = 2` and `1048571→1048573 = 2`; N=786432 `gapmod6 = {0,2,4}`.
- Chain stats (N = 2¹⁶…2²⁴): `E_N/n` = −0.0069, −0.0512, −0.0221, −0.0152,
  −0.0125, −0.0214, −0.0050, −0.0066, −0.0060 (persistent negative bias);
  raw `m/n` = 0.3207…0.3312 (tie-diluted); **tie-free `m/n` = 0.3386…0.3544
  (above 1/3, the level-2/mod-3 signal)**; ties 1.0–2.8%. Matches `ot` verbatim.
- Wheel `S/φ(P_x)` and per-stage increments: table in §3.2, matches `kiln`
  verbatim (x=3→−1 … x=19→−0.356756; increments −2/3, +1/2, +1/12, +1/40,
  +13/720, …).
- Initial segment (fixed x=19): `S(L)/L` = −0.350 (L=10²), −0.345 (10³), −0.359
  (10⁴), −0.3569 (10⁵), −0.35669 (10⁶) → **full-period −0.356756, not −1/3**.
- Sign-word autocorrelation `C(φ(P_x))`: +1.000 (x=5), +0.957 (x=7), +0.946
  (x=11), +0.939 (x=19) → **periodic, no decay** (mixing would give → 0).

## 7. Files

- `prob_analysis.py` — all exact computations (mirror/frontal tests, chain
  stats, wheel `S/φ(P)`, initial segment, autocorrelation). Reproducible:
  `python prob_analysis.py`.
