# combo3 — Wild pairings wave 2 (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\combo3`. Delegated by `lead`. **No submission.**
Feasibility stage: combine lines freely, no count limit. All computations are exact
(pure Python, no floating point in identity checks). Inputs: MISSION.md (all-line
summaries) + the referenced line reports (xterm, ot, vcsc, bethe, glue, l2prob,
route1, revmath, padic, census3, cover, kiln, scan2, beurling, rl).

---

## 0. One-line verdict

**All four primary pairings resolve cleanly, and they CONVERGE on one object:** the
wall's carrier is the **sign·magnitude coupling** `M1 = Σ|d_p|·sgn(d_p)sgn(d_{p+1})`
(the magnitude-weighted sign autocorrelation), **not** the pure-sign term and **not**
the finite-alphabet tie artifact. The 7.3σ bias, the sign of the drift, and the
2-adic null all point at the same new measurable target: large gaps are
anti-correlated isolated peaks, `M1/TV ≈ −0.51 ≪ −1/3`.

---

## (F) xterm × ot — the 7.3σ bias lives in X (sign·magnitude), not 4·SDD

**Setup.** `E_N = S + (n−3)/3 = 4·SDD + X + (n−3)/3`, with `S = 4·SDD + X` exact,
`X = (4/q)M1 − (4/q²)P`, `M1 = Σ d_p sgn(d_{p+1})`, `P = Σ d_p d_{p+1}`,
`SDD = Σ D_q(d_i)D_q(d_{i+1})`, `D_q(x) = sgn(x)/2 − x/q`, `q = 2D+1`, `D = max|d_i|`.
Verified exact (`|S − 4SDD − X| < 1e−11`) for 2^16..2^22.

**The decisive computation** — compare the *magnitude-weighted* sign autocorrelation
against the *unweighted* one (both have exchangeable value −1/3):

| N | n | M1/TV (magnitude-weighted) | S/(n−3−D0) (unweighted) | 4·SDD/n | X/n | E_N/n |
|---|---|---|---|---|---|---|
| 2^16 | 870 | **−0.5195** | −0.3602 | −0.1553 | −0.1838 | −0.0069 |
| 2^17 | 1498 | **−0.5388** | −0.3996 | −0.1917 | −0.1922 | −0.0512 |
| 2^18 | 2628 | **−0.5373** | −0.3731 | −0.2024 | −0.1526 | −0.0221 |
| 2^19 | 4734 | **−0.5172** | −0.3677 | −0.2345 | −0.1139 | −0.0152 |
| 2^20 | 8478 | **−0.5144** | −0.3599 | −0.2348 | −0.1109 | −0.0125 |
| 2^21 | 14942 | **−0.5299** | −0.3648 | −0.2660 | −0.0886 | −0.0214 |
| 2^22 | 27410 | **−0.5084** | −0.3482 | −0.2301 | −0.1082 | −0.0050 |

**Pinned down.** The unweighted sign word is only *mildly* non-exchangeable:
`S/(n−3−D0) ≈ −0.36` vs `−1/3` (deviation `≈ −0.03`). The magnitude-weighted
coupling is *strongly* non-exchangeable: `M1/TV ≈ −0.51` vs `−1/3` (deviation
`≈ −0.18`, **~6× larger, persistent across 2^16→2^22**). Since `M1` is the sole
surviving signed term of `X` (xterm I3/I5: `X = (4/q)M1 − (4/q²)P`, `M1 = TV − |d₂| −
2Σ_turn|d_p| − Σ_tie|d_p|`, and P is sign-blind by the energy identity), **the 7.3σ
bias is carried by `X`, specifically by `M1`.**

**Why this is the wall's object.** `M1 = Σ|d_p|·A_pA_{p+1}` is the S-weighted total
variation with *free sign* (xterm §3.2: alternation `M1 = −2n+6`, unimodal `M1 = 2n−10`
on identical |d|-data). The measured `M1/TV = −0.51` is exactly padic's dyadic
signature re-expressed: `S^(b,b)/N^(b,b) ≈ 0` at small scales and `→ −1` at large
scales (large gaps are *isolated anti-correlated peaks*). The magnitude-weighting
concentrates the anti-correlation on the big gaps, which is invisible to the unweighted
sign word (`−0.36`) but dominant in `M1` (`−0.51`). **The wall's new measurable target =
`M1 = Σ|d_p| sgn(d_p) sgn(d_{p+1}) ≈ −0.51·TV`.** A level-2/GCH proof must control this
magnitude-weighted object, not the unweighted `S`.

---

## (L) vcsc × bethe — model-exact tie identity, and it has the WRONG sign

**Re-derivation of bethe (exact).** Order parameter `m(mmax) = E[sgn(b−a)sgn(c−b)]`
over three consecutive gaps uniform in `{1,…,mmax}`. Transfer-matrix derivative at
`y=1` (Perron value `λ = mmax`, left/right vectors = all-ones):

```
∂λ/∂y = Σ_{a,b,c} sgn(b−a)sgn(c−b) / mmax²
      = Σ_b (2b−mmax−1)·(−(2b−mmax−1)) / mmax² = −mmax(mmax²−1)/(3mmax²),
m = (1/mmax)·∂λ/∂y = −(mmax²−1)/(3mmax²) = −1/3 + 1/(3mmax²).   ✓
```

Verified by exact enumeration, `mmax = 2..12`, all match `−1/3+1/(3mmax²)`.

**The tie correction is NOT a pure tie artifact.** Decompose by adjacent tie
(`a=b` or `b=c`): `P(tie) = (2mmax−1)/mmax²`. On the *non-tie* triples (`a≠b≠c`, but
`a=c` allowed) the value is `−(mmax+1)/(3(mmax−1))` — **more negative than −1/3**,
because the V-shapes `a=c` (non-adjacent equality) are genuine alternation, not ties.
Multiplying: `m = ((mmax−1)²/mmax²)·(−(mmax+1)/(3(mmax−1))) = −(mmax²−1)/(3mmax²)`.
So `1/(3mmax²)` is the *finite-alphabet* correction (ties + V-shape overcount), and it
vanishes as `mmax→∞` (exchangeable −1/3).

**Exact `E[D0]` and the model identity.** `D0 = #(A_i=0 or A_{i+1}=0)`,
`P = 2/mmax − 1/mmax²`, hence

> **`E[D0] = (n−3)(2mmax−1)/mmax²`** (exact),  and  **`E_N = S + (n−3)/3 = (n−3)/(3mmax²)`**.

Eliminating `mmax` with `r := D0/(n−3) = x(2−x)`, `x = 1/mmax`:

> **`E_N = (n−3)/3 · (1 − √(1 − D0/(n−3)))²`**  (exact model identity),
> small-`r`:  **`E_N ≈ D0²/(12(n−3))`**.

The task's "expected `E[D0] = 2(n−3)/(3mmax²)`" is off by a factor `~mmax`; the exact
value is `(n−3)(2mmax−1)/mmax² ≈ 2(n−3)/mmax`.

**Decisive sign check (this is the point).** The finite-alphabet correction is
**positive**: it predicts `E_N = +(n−3)/(3mmax²) > 0`. At 2^20 the model predicts
`E_N ≈ +1.1`; the real `E_N = −106`. **Sign mismatch.** The finite-alphabet tie artifact
*cannot* explain the real drift — the real `E_N < 0` (more alternation than exchangeable)
is the sign·magnitude coupling, exactly the (F) result. `mmax` (finite alphabet) is a
red herring for the wall; the wall is the `M1` coupling.

---

## (J) glue × l2prob — the conditional theorem (exchangeability at every round ⟹ claim)

**Exchangeable constants (verified by exact enumeration, M = n−1 up to 10):**

| statistic | exchangeable value | verified |
|---|---|---|
| peaks `m` | `(n−3)/3` | ✓ |
| `Var[m]` | `2n/45` | ✓ |
| distance-2 pairs `b` | `2(n−5)/15` | ✓ |
| components `c = m−b` | `(3n−5)/15 = n/5 − 1/3` | ✓ |
| `S = Σ A_i A_{i+1}` | `−(n−3)/3` | ✓ |

(`b = 2(n−5)/15` rests on the Euler zigzag number `A000111(5) = 16`:
`P(+−+−) = 16/5! = 2/15`, correcting a naive `E₄ = 5` error.)

**Conditional theorem (clean).** *Suppose the gap-order statistic of `S_t` is
exchangeable at order 2 at every round `t < (1+log₂N)/5`. Then `m_t = (n_t−3)/3`
exactly, so the peak ratio `m_t/n_t = 1/3 − 1/n_t ∈ [1/5, 2/5]`, and the desk claim
holds for all `t`, with round-`t` margins*

> **U-margin `2n_t/5 − (n_t−3)/3 = (n_t+15)/15`**,  **L-margin `(n_t−3)/3 − n_t/5 = (2n_t−15)/15`**,
> cascade **`n_t = (n_{t−1}−3)/3`** (so `n_t ≈ n₀/3^t`).

Round 0: `m/n = 1/3−1/n ≈ 0.333` (U-margin ≈ `n/15`, L-margin ≈ `2n/15`; in the
Beurling 5m-form the tight margin is `n/3`). Chebyshev (`Var = 2n/45`) gives
`5m = 5n/3 ± O(n^{3/4}) ∈ [n, 2n]`.

**The real content — a GAP the brief must know about.** The glue module's
`HpeInput` clause 2 is `15b ≤ n` (`b ≤ n/15`), and `upper_sufficient` uses it to get
`5m ≤ 2n`. **But exchangeability gives `b = 2(n−5)/15 ≈ 2n/15`, which VIOLATES
`b ≤ n/15`** (verified: `b ≤ n/15` is FALSE at every `n ≥ 30`; real data `b/n = 0.1366 >
0.0667`). Exchangeability *does* close the desk — but **not** through the glue's
`b ≤ n/15` sufficient condition; it closes through `m = c + b = n/3 ≤ 2n/5` directly
(the slack sits in `c ≈ n/5 ≪ (n−1)/3`, cf. l2prob). **Consequence:** a future
"exchangeability ⟹ claim" propagation theorem must be stated at the level of `m`
(peak ratio), or the glue's clause 2 must be relaxed from `b ≤ n/15` to the
exchangeable `b ≤ 2n/15 + o(n)`; the current clause-2 is *strictly stronger than*
exchangeability and cannot be discharged by it.

---

## (K) route1 × revmath — the fragment-independence (logical separation) theorem

**Statement.** Let `𝓛` be the first-order language of palindromic even gap sequences,
and let `T_sb` be the **sign-blind fragment**: the theory of all `𝓛`-sentences
invariant under the two re-signing maps of route1 Thm B (`g_alt`: `d'_i = |d_i|(−1)^i`;
`g_uni`: `d'_i = +|d_i|` for `i≤k`, `−|d_i|` for `i≥k+1`) — equivalently, all facts
expressible from the value-level data alone (|d|-multiset, parity, mod-q lattice,
span, gap multiset). Then:

> **Theorem (fragment-independence).** *Neither wall is a first-order consequence of
> `T_sb`.* In fact `g ↦ g_alt` and `g ↦ g_uni` are automorphisms of every sign-blind
> fact, while `S(g_alt) = −(n−3)+D0` and `S(g_uni) = n−5−D0+2·1_{d_k=0}` (route1 Thm B)
> realize the two S-extremes `−(n−3)` / `n−5`, crossing the walls. Hence no sign-blind
> sentence `φ` with `φ ⟹ (U-wall)` (resp. L-wall) exists: `φ(g)` and `φ(g_alt)` have
> the same truth value (sign-blind), but `g` satisfies the U-wall while `g_alt`
> violates it.

**Proof sketch.** (i) *Order-invariance of `T_sb`:* each of `g_alt`, `g_uni` preserves
`|d|` pointwise (route1 Thm B), hence preserves every value-level predicate; so any
`T_sb`-sentence `φ` satisfies `φ(g) ⟺ φ(g_alt) ⟺ φ(g_uni)`. (ii) *Order-sensitivity
of the wall:* on the data's own |d|-sequence at 2^20, `S(g_alt) = −8143 < wall_U =
−5332` and `S(g_uni) = +8141 > wall_L = +1451` (route1 §4), so the wall's truth value
flips under re-signing. (iii) *Non-consequence:* if `φ ∈ T_sb` and `φ ⟹ U-wall`, then
`φ(g_alt)` (true) forces `U-wall(g_alt)` (false) — contradiction. ∎

**revmath refinement.** The wall is `Π₁` (`∀N≥N₀ ψ(N)`, `ψ` Δ⁰₀; the desk's `∃N₀`
makes it `Σ₂`, but the frozen claim is Π₁). The separation is *relative* (the wall is
independent of `T_sb`) and **arithmetic-absolute** — `T_sb` and the wall are statements
about finite gap sequences, so GCH/set-theoretic independence is irrelevant (MISSION
§44). The Π₁ lemma ("independence ⟹ truth") does **not** fire here: the *absolute*
independence of the wall from PA/ZFC is not establishable, because the P–H /
Kirby–Paris mechanism needs a fast-growing witness function and the wall has none
(`r_t ~ n/3^t` geometric, total work `O(n)`). **The wall is an analytic open problem,
not a proof-theoretic independence phenomenon; the sign-blind fragment is a proper
subtheory that provably does not contain it.**

---

## Secondary notes

**(E) padic × census3 — 2-adic layers of the 3271 failing chains (computed).**
Decomposed the `d`-values at the failing round of all 3271 failures (`N ≤ 1,661,018`,
39,502 nonzero `d`). `v₂` histogram is **exactly the geometric null**: `v₂=1: 50.9%`,
`v₂=2: 25.2%`, `v₂=3: 12.6%`, … (`P(v₂=k) ≈ 2^{−k}`, the iid-even-integer law); per-round
max-layer fraction decays `0.583 → 0.493` (t=0→4), approaching the null 0.5. Sign is
balanced (49.55%/50.45%). MSB (archimedean magnitude) is spread over `|d| ∈ [256,2048)`
(msb 8–10, ~46%). **No concentration in a bit layer — failures are archimedean
(order/sign), not 2-adic**, confirming padic's "MSB vs low-bit" dichotomy.

**(G) rl × kiln — the `H(ε)` falsifier vs the potential.** The sup-Fourier `H(ε)` is
falsified at the low-frequency pair `(2,−2)` (`ε = 0.198 > 0.1231` needed, lsr §5),
and the potential route fails because the min-mean cycle is `−2/3` for *every*
alternating-sign word (not just 2-gap alternation, rl §2) at `Gmax ≥ 8` for `Q={3,5}`,
so `ε* = 2/3 > 4/15`. The kiln shows why this is *compatible* with the wall holding:
stage 3 injects `−2/3·m₃ = −Θ(N)` and stages 5+ homogenize it back (`S/φ(P) → −1/3`
full-period), leaving the *initial-segment* residue `E_N ≈ −0.007n` — the near-origin
mod-3/6 order. The falsifier is a full-period/large-deviation object; the wall is the
initial-segment net. Both point at the same level-2 carrier as (F).

**(H) cover × kiln — covering system, stage-resolved.** Covering certifies `5m ≤ 2n`
only for `N ≤ 29` (alternation run `span ≥ (k+1)·primorial(k+1)`, residual `R_U → n/5`);
it contributes nothing to the L-side (monotone runs are never q-killed). The kiln's
stage-3 staircase (`(4,2)` cycle, `S/m = −1`) is a *transient*: stages 5+ return `+2/3`,
so the "stage-3 transient as a covering artifact" is the initial-segment-vs-full-period
gap — the same object. No new route; the residual is `H(C): |C−2n/3| ≤ 2n/15 (U) / 4n/15 (L)`.

**(I) scan2 × beurling — small-N-realizable templates.** scan2 exhausts `N ≤ 2^31`:
every wall failure realizes only at `N ≤ 2498` (inside the 31624 census); large-span
templates have `contiguous = 0` (interior always fills). Beurling's planted family
(`PNT + reflection + admissible`, `E_N/n = −0.5`) is *realizable only in the
parity-Beurling+PNT abstraction*, not by any actual prime template ≤ 2^31 — consistent
with the necessary direction of the Beurling classification (the lower wall is held by
span law L1+L2 alone, level-2 only carries the upper wall).

---

## Strongest spark (the one new object)

**The wall's carrier is the magnitude-weighted sign autocorrelation**

> **`M1 = Σ_p |d_p|·sgn(d_p)·sgn(d_{p+1})`,  measured `M1/TV ≈ −0.51` (2^16→2^22),
> versus the exchangeable `−1/3`.**

Three independent lines land on it: (F) the 7.3σ bias lives in `X`, i.e. in `M1`, with
~6× the deviation of the unweighted sign word; (L) the finite-alphabet tie correction
has the *wrong sign*, so the drift is `M1`, not a tie artifact; (E) the 2-adic layers
are exactly null, so the failure is archimedean magnitude/sign — `M1`. **This is the
precise measurable target a level-2 (GCH/H2.3) proof must control: not "S = −n/3", but
"large gaps are isolated anti-correlated peaks" (`M1 = −0.51·TV`), the arithmetic cousin
of padic's `S^(b,b)/N^(b,b) → −1` and the "isolated large gap" structure. It is sign-blind
invisible (route1 Thm B) and 2-adic invisible (padic), which is exactly why every
level-1/finite-state route has failed on it.**

---

## Files

* `f_xterm_ot.py` — (F) 4·SDD vs X vs M1/TV decomposition, 2^16..2^22, `S = 4SDD+X` exact.
* `l_vcsc_bethe.py` — (L) bethe re-derivation, exact `E[D0]`, the model identity, sign check.
* `j_glue_l2prob.py` — (J) exact exchangeable constants + margins + the glue-vs-exchangeability gap.
* `e_padic_census3.py` — (E) 2-adic/MSB/sign decomposition of the 3271 failing chains.
* `REPORT.md` — this report.
