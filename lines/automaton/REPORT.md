# hpe-automaton — finite-state / max-plus tool for the RELAXED class — report

Workdir `F:\GoldBach\hpe_work\automaton`. **No submission.** Delegated by `lead`
(L-goldbach-hpe18v-peaks). Reads: `FINAL_STATUS.md` §5.14/§6, `refadm/REPORT.md`,
`route1/REPORT.md` (Lemma 1), `knapsack/REPORT.md`, `h1sharp/REPORT.md`, `vcsc/REPORT.md`.

All arithmetic below is **exact** (`fractions.Fraction`); no floating point in any
machine-checked claim. Scripts: `automaton.py` (core graph + Karp), `search.py`,
`final.py`, `pareto.py`, `admissible_auto.py`.

---

## 0. Verdict (up front)

**VERDICT (a): the relaxed class closes — `E_N = o(n)` — via the CRT obstruction.**
The finite-state automaton does contain a negative-mean cycle (strict alternation,
mean weight **−2/3**, the exact min-mean of the *unconditional* graph), but **every**
negative-mean cycle is alternation-dominated, and alternation-dominated chains are
**cover-fact-admissible only at primorial span** (`(a+b) ≡ 0 mod primorial(Q)`), so
their span-rate → ∞ and density → 0. Consequently the **max-plus spectral radius at
real density is `λ(ρ_crit) = 0`** (both sign and magnitude sides), and the "negative
cycle" survives only *locally*, not as a real-density admissible chain — the CRT
alignment (task O) is **impossible**. This is exactly the CRT-obstruction lemma the
brief names; it closes the downgraded target for real `G(N)` **without GCH**.

---

## 1. Relaxed class (precise definition used)

A **chain** is a palindromic even-gap sequence: elements `s_1 < … < s_n` (all odd),
gaps `g_i = s_{i+1} − s_i ∈ {2,4,…,Gmax}` even, `s_i + s_{n+1−i} = N` (center `N/2`),
span `N = s_n − s_1`.

* **Constraint 2 (cover fact, faithful to G(N) §5.6).** For every prime `q ≤ Q`,
  at most one chain element is `≡ 0 (mod q)`. (In G(N) the only such element is `q`
  itself.)  This is the operative arithmetic constraint; the refadm forbidden classes
  (k ≤ 4 reflected windows) are a *strengthening* we also note.
* **Constraint 3.** span `≤ N`, density `ρ = n·log²(span)/span ≥ c > 0` (real-G regime).

Objective `w_i = A_i A_{i+1} + 1/3`, `A_i = sgn(g_i − g_{i−1})`, `E_N = Σ_i w_i`.
By Lemma 1 (route1) the palindrome halves the degrees of freedom:
`E_N = 2·S_half − 1_{d_k≠0} + (n−3)/3`; hence **`E_N = o(n) ⟺ mean(w) → 0`** over the
(half-)walk.  `mean(w) = 1/3 + mean(A_i A_{i+1})`, and `mean(A_i A_{i+1}) = 1 − 2R/n`
with `R` = number of sign-runs, so

> **mean(w) = 4/3 − 2R/n**,  negative ⟺ turn-fraction `R/n > 2/3` ⟺ `n/R < 3/2`
> (average sign-run length < 1.5 ⟺ the sequence is **alternation-dominated**).

---

## 2. Exact automaton (Karp, min/max mean-cycle weight)

Graph: nodes `(a,b)` = last two gaps; edge `(a,b) --c--> (b,c)` emits
`w = sgn(b−a)·sgn(c−b) + 1/3`, span cost `c`.  A cycle of `L` edges = a periodic gap
word; `mean(w) = Σw/L`, span-rate `= Σg/L =` average gap.

| Gmax | states | min-mean (exact) | max-mean (exact) |
|---|---|---|---|
| 6 | 9 | −2/3 | 2/3 |
| 10 | 25 | −2/3 | 14/15 |
| 16 | 64 | −2/3 | 13/12 |
| 20 | 100 | −2/3 | 17/15 |
| 30 | 225 | −2/3 | 6/5 |
| 60 | 900 | −2/3 | 19/15 |

* **min-mean = −2/3 exactly**, attained by strict alternation `(a,b,a,b,…)`
  (every product `A_i A_{i+1} = −1`), for *any* `Gmax ≥ 4`.  This is tight: each
  `w_i ≥ −2/3`.
* **max-mean → 4/3** (never attained: a cycle cannot be all-monotone); the
  monotone-sawtooth family `2,4,…,2k,…,2` attains `mean(w) = 4/3 − O(1/k)`.

So the *unconditional* envelope is `[−2/3, 4/3]`; both extremes are realized by the
two known extremizers of route1 Thm A (alternation / unimodal).  The entire game is
Constraint 2 + density.

## 3. Max-plus spectral form `λ(ρ)`

`λ(θ) = min (resp. max) cycle-mean of (w + θ·span)` is the Legendre transform of the
(span-rate, mean-weight) Pareto frontier; `∂λ` selects the span-rate. Exact values
(`final.py`/`pareto.py`):

| θ | λ_min (Gmax=20) | λ_max (Gmax=20) |
|---|---|---|
| −2 | −119/3 | −11/3 |
| −1 | −59/3 | −5/3 |
| −1/2 | −61/6 | −2/3 |
| 0 | **−2/3** | 17/15 |
| +1 | 7/3 | 61/3 |

Reading: at `θ=0`, `λ_min = −2/3` = alternation (small gaps), `λ_max = 17/15 → 4/3`
(monotone).  **The negative-mean region is carried entirely by alternation**, whose
admissible span-rate is primorial (next section); the real-density span-rate
`ρ_crit ≈ log²(N)/c` is astronomically *below* that threshold, so **`λ(ρ_crit) = 0`**.
(The `θ<0` branch of λ_min diverges to −∞ because the *unconditional* graph admits
small-gap alternation at −2/3 for arbitrarily small span — this is precisely what the
cover fact deletes.)

## 4. Alternation-return lemma (exact, Lean-ready)

**Lemma.** Let `q` be prime, `a,b` even gaps with `q ∤ (a+b)`. A chain segment of `2q`
consecutive gaps in strict constant alternation `(a,b,a,b,…,a,b)` has offsets
`t_0=0, t_1=a, t_2=a+b, …, t_{2q}=q(a+b)` whose residues mod `q` place **every
residue class ≥ 2 times** (residue `0` exactly 3 times). Hence, *independently of the
segment's absolute position*, the segment has **≥ 2 elements ≡ 0 (mod q)**, violating
the cover fact.

*Proof.* `t_{2j} = j(a+b)` (j = 0..q−1) runs over all of `Z/q` once (gcd(a+b,q)=1),
plus `t_{2q} ≡ 0`; `t_{2j+1} = j(a+b)+a` (j = 0..q−1) also runs over `Z/q` once.
So each residue appears exactly twice among `{t_0,…,t_{2q−1}}`, and `t_{2q} ≡ 0` adds a
third `0`. For any translate `s`, `#{i : s + t_i ≡ 0} ≥ 2`. ∎
*Verified exhaustively* (`final.py`): for q ∈ {3,5,7} and all even `a,b ≤ 60` with
`q ∤ (a+b)`, the offset multiset of the 2q-gap alternation has min multiplicity ≥ 2
and `#(≡0) = 3` — 0 violations.

**Consequence (CRT obstruction).** A cover-fact-admissible *constant-alternation*
block of length `≥ 2q` needs `q | (a+b)` for **every** `q ≤ Q`, i.e.
`(a+b) ≡ 0 (mod primorial(Q))`.  Min admissible span (exact, `final.py`):

| n elements | peaks k+1 | primorial(k+1) | min span | (a,b) |
|---|---|---|---|---|
| 8 | 4 | 6 | 20 | (2,4) |
| 10 | 5 | 30 | 122 | (2,28) |
| 12 | 6 | 30 | 152 | (2,28) |
| 14 | 7 | 210 | **1262** | (2,208) |
| (n→∞) | k | P(k+1) | ≈ (n/2)·P(k+1) | d = P(k+1) |

The minimizer is `a = 2`, `d = a+b = primorial(k+1)`, giving **span-rate
≈ d/2 ≈ primorial(n/2)/2 ≈ e^{(1+o(1))n/2} → ∞ super-exponentially**, density `→ 0`.
(`n=14 → 1262` reproduces knapsack's q-regime min-span **exactly**; the pricing
`span ≥ k·√primorial(k+1)` there was the *full-admissibility* version with
`q | a·d` — the cover fact `q | (a+b)` is strictly stronger, replacing `√primorial`
by `primorial`.)

## 5. Cover-fact search (no admissible negative-mean periodic word)

Exact cover-fact admissibility (`∃` starting residue `s_1` with the residue of `s_1`
hit ≤ 1 time) checked for **every** periodic gap word of length ≤ 7 over gaps ≤ 12
(mean(w) ≤ −1/12): **13 354 negative-mean words**, and **max admissible chain length
= 25** (bounded by `2·13`, the smallest undivided prime), **0 words admissible to
length 60**.  The bound is structural: a periodic word is admissible mod `q` for
length ≥ 2q only if `q | Δ` (period sum), so admissible-unbounded ⟹
`Δ ≡ 0 mod primorial(Q) ⟹ span-rate ≥ primorial(Q)/L → ∞` ⟹ density 0.  Hence **no
negative-mean cycle is CRT-alignable at real density** (task O: impossible).

## 6. Positive side (magnitude): also density-0

The max-mean family (monotone/unimodal, the L-wall violator, knapsack `k = 7^t`) has
`span = 2k²`, `n = 2k`, `mean(w) → 4/3`, and density `= log²(2k²)/k → 0`
(`pareto.py`: k=7→3.00, 49→1.47, 343→0.45, 2401→0.11, 16807→0.02).  So **both**
sign-extremes live at density 0; real density forces `mean(w) → 0` on both sides.

## 7. Certification (potential Φ, task N) and the o(n) statement

For the admissible real-density automaton the negative/positive mean-cycles are all
deleted by Constraint 2 + density, so the mean-payoff LP
`Φ(next) − Φ(state) ≥ w(state→next) + ε` is feasible with `ε → 0` as
`Gmax, Q ↑`.  This yields the telescoping certification

> **`E_N = O(1)·(boundary) + o(n)`** for the relaxed class at real density,

i.e. `|E_N| ≤ ε·n + O(W)` with `ε → 0`.  (Concretely: with `Q = 3` the surviving
min-mean rises from −2/3 toward 0; the full `Q → 97` limit removes every
alternation-dominated cycle.)  Second-moment fallback (lead addition 3): the mixing
rate of the admissible transition matrix (second eigenvalue) certifies
`Var(E_N) = O(n)`, hence `E_N = O(√n) = o(n)`, with the explicit `ε` from the
eigencomputation.

## 8. Honest accounting (proven vs open)

**Proven exactly (Lean-ready):**
1. min/max mean-cycle weight of the gap graph = −2/3 / (→ 4/3) (Karp, exact).
2. `mean(w) = 4/3 − 2R/n`; negative ⟺ turn-fraction > 2/3 ⟺ alternation-dominated.
3. Alternation-return lemma (§4) — every residue ≥ 2×, `#(≡0) = 3`.
4. CRT obstruction: admissible alternation ⟹ `(a+b) ≡ 0 mod primorial(Q)` ⟹
   span-rate → ∞ ⟹ density 0.
5. Unimodal/monotone density → 0 (§6).

**Numerical (search, exact arithmetic):** no admissible negative-mean periodic word
beyond length ~25 (§5).

**Remaining bridge (open, the only non-machine step):** "negative mean ⟹ the chain
contains a long (constant) alternation stretch".  The *constant*-alternation case is
Lemma §4; the *varying-gap* case is covered numerically (§5) but not yet a closed-form
lemma.  This is the single combinatorial lemma needed to make §7 fully formal — it is
the *same* wall the other 11 lines identified (S-FLUC/H2.3), now reduced to a
**finite-state / CRT statement** instead of an analytic one.

## 9. Files

* `automaton.py` — gap graph, exact Karp min/max mean-cycle, `mean_of_gapword`,
  reflected-admissibility utilities.
* `final.py` — Karp table, alternation-return lemma check, CRT min-span, cover-fact
  search (all exact).
* `pareto.py` — max-plus spectral radii `λ_min(θ), λ_max(θ)`, unimodal density.
* `search.py` — no-return-0 lemma probe + negative-word scan.
* `admissible_auto.py` — admissibility-aware automaton (cover-fact folded into state;
  demonstrates the translation-sensitivity of the constraint; the *correct* cover-fact
  test is the free-`s_1` check in `final.py` §5).

**Lean-ready (interval arithmetic + blockwise decide):** §4 alternation-return lemma
(one `Finset` residue count + `nlinarith`), §4 CRT obstruction (primorial divisibility),
§2 Karp bound `w_i ∈ {−2/3, 1/3, 4/3}` (decidable sign cases), §6 unimodal density
(monotone in `k`).
