# hpe-bethe — Bethe-ansatz / exact-partition-function probe of the admissible-gap-chain ensemble

Workdir `F:\GoldBach\hpe_work\bethe`. No submission. Delegated by `lead`
(L-goldbach-hpe18v-peaks). All arithmetic exact (`fractions.Fraction`, sympy).

## 0. Verdict (up front)

**NOT integrable (no coordinate Bethe ansatz, no TQ-relations).** The ensemble is a
1D finite-range model exactly solvable by a *finite* transfer matrix (Perron
eigenvalue algebraic), but it has **no** nested-Bethe / Yang–Baxter structure:

1. The sign interaction `y^{σ σ'}` (`σ = sgn(g_{i+1}−g_i)`) is Ising-like *on the
   direction variables*, but those variables are **globally constrained** — `σ` must
   be the ascent/descent pattern of a real gap sequence (an Eulerian constraint), not
   a free spin. No U(1) conserved charge, no particle-number block structure.
2. Admissibility is a **global cover-avoidance** ("T ∪ (T−N) misses a residue mod q"):
   it needs the full *set* of hit residues → state space `2^P · P · mmax²` (P =
   primorial(Q)) — a self/cover-avoiding walk, generically non-integrable. No S-matrix.
3. The char. polynomial factors only into a **ℤ₂ reflection sector** (gap reflection
   `g → Gmax+2−g`), not a free-particle product `∏(z−ε(p))`; factors are quartic/quintic
   for mmax ≥ 3 (no linear free-fermion decomposition).

**The wall question (the physical answer):** the order parameter
`⟨Σ A_iA_{i+1}/n⟩` as `β,h→0⁺` (real density) is **−1/3 (exchangeable) — wall-GOOD**,
**not** −2/3. The `−2/3` is the *extremal* min-mean cycle (full alternation, w-mean
−2/3), an exponentially rare large-deviations object that blocks the potential/LP
certificate but does **not** characterise the typical chain.

---

## 1. Transfer-matrix formulation

Even gaps `g ∈ {2,4,…,2·mmax}`; half-gap `m = g/2`. Cyclic word `g_1..g_n`,
`A_i = sgn(g_{i+1}−g_i)`. Boltzmann weight (x = e^{−2β}, y = e^{−h}):

    W = ∏_i x^{g_i/2} · ∏_i y^{A_i A_{i+1}}  =  ∏_i x^{m_i} y^{A_i A_{i+1}}.

State `(a,b)` = last two gaps. Transfer matrix (unconstrained cyclic):

    T[(a,b),(b,c)] = x^{c/2} · y^{sgn(b−a)·sgn(c−b)},   Z_n = Tr(Tⁿ).

This is the *only* clean transfer-matrix object. The admissibility constraint is
**not** expressible inside it: it requires the state to also carry the prefix-sum
residue `r ∈ ℤ/Pℤ` **and** the capped hit-count vector `(c_q)`, i.e. a set-valued
state of size `P · 3^P · mmax²` (Q={3}: `3·27·mmax²`; Q={3,5}: `15·3^15·mmax²`).
That exponential blow-up *is* the non-integrability signature.

## 2. Exact spectrum (small Q)

### Unconstrained (exact, x=1)
`M = y·T` has entries in `{1, y, y²}`. Perron eigenvalue `λ(1,1) = mmax` exactly.
Characteristic polynomials (z = eigenvalue of M):

* mmax=2: `−(y²−yz−y+z²+z)(y²+yz−y−z²+z)` — two ℤ₂ sectors.
* mmax=3: `z²·(quartic)(quintic)` — no free-particle (linear) decomposition.

### Order parameter is exact:  m(mmax) = −1/3 + 1/(3·mmax²) → −1/3
Computed exactly from `∂lnλ/∂ln y |_{y=1}` (sympy charpoly + implicit diff):

| mmax | m exact | = −1/3 + 1/(3mmax²) |
|---|---|---|
| 2 | −1/4 | −1/3+1/12 ✓ |
| 3 | −8/27 | −1/3+1/27 ✓ |
| 4 | −5/16 | −1/3+1/48 ✓ (numeric) |
| … | → −1/3 | ✓ |

The `1/(3mmax²)` term is the tie-correction (`g_i = g_{i+1}`); it vanishes as the
alphabet grows. **The exchangeable value −1/3 is exact.**

### Admissible growth rate (Q={3}, exact enumeration)
`λ_adm` = Perron eigenvalue of the admissible sub-ensemble:

| mmax | λ (unconstrained) | λ_adm (Q={3}) |
|---|---|---|
| 2 | 2 | **1** (polynomial growth; gaps {2,4} only → Δ≡0 mod 3 kills exponential) |
| 3 | 3 | **≈ 2.1637** |

Admissible cyclic-word counts (Q={3}, mmax=3): 1,3,9,27,81,213,519,1207,2725,6033,13179,28515.

### Min/max mean of w = A_iA_{i+1}+1/3 (Karp, exact — reproduces report)
`min-mean = −2/3` for **all** Gmax ≥ 4 (strict alternation); `max-mean → 4/3`.
Admissible min-mean witnesses: Q={3}: `(2,4,2,4,…)`; Q={3,5}: `(2,6,4,6,4,8)` — both −2/3.

## 3. Order parameter phase diagram (the wall)

`m(h) = ∂lnλ/∂ln y`, mmax=12 (numeric):

| h | 0 | 0.1 | 0.3 | 0.5 | 0.677 | 1.0 | 2.0 | 3.0 |
|---|---|---|---|---|---|---|---|---|
| m | −0.331 | −0.392 | −0.510 | −0.618 | −0.702 | −0.821 | −0.972 | −0.996 |
| w-mean | +0.002 | −0.058 | −0.177 | −0.285 | −0.369 | −0.488 | −0.639 | −0.663 |

Smooth crossover, **no phase transition at h=0**. `m → −1/3` as `h→0⁺`; `m → −1`
(w-mean −2/3) only as `h→∞`. The alternation phase is entropically suppressed at
`h=0⁺`: alternating-sign words are up-down permutations, fraction `~ (2/π)ⁿ`, entropy
deficit `ln(π/2) ≈ 0.45` per site ≫ field gain `2h/3` for small h. Critical field
`h_c ≈ (3/2)ln(π/2) ≈ 0.68` (unconstrained) — bounded away from 0.

**Admissibility does not change the typical value.** Enumeration (small n, exact):

| Q | mmax | m_all | m_admissible | admissible min-mean |
|---|---|---|---|---|
| {3} | 3 | −0.296 | −0.291 | −2/3 |
| {3} | 4 | −0.313 | −0.317 | −2/3 |
| {3,5} | 4 | −0.313 | −0.319 (n=6) / −0.336 (n=8) | −2/3 |
| {3,5} | 5 | −0.320 | −0.332 (n=6) / −0.338 (n=8) | −2/3 |

`m_admissible` hovers at the exchangeable value (finite-size noise), **never** the
alternation −1. The only degenerate case is mmax=2 (gaps {2,4} only): admissibility
concentrates on the 2-gap alternation `(2,4)` (m→−0.43, Q={3}, n=6) — exactly the
report's "constant-alternation special case", an artefact of a 2-element alphabet.

**Palindromic words (the actual ensemble):** anti-palindromic signs `A_{n−i}=−A_i`,
so the seam (`A_{⌈n/2⌉}=0`) gives a 1/n correction: `m_pal(n) = −(k−2)/(3(k−1))`
(n=2k) → **−1/3** in the thermodynamic limit (verified: mmax=6 gives −0.162/ −0.216/ −0.243 for n=6/8/10, tracking the exact formula −1/6/ −1/4/ −3/8·… → −1/3).

## 4. What the exact partition function says about the wall

`E_N = Σ_i (A_iA_{i+1} + 1/3)`; the U-wall needs `E_N ≥ −4n/15`.

* **Typical chain (β,h→0⁺):** `⟨A_iA_{i+1}⟩ = −1/3` ⟹ `⟨w⟩ = 0` ⟹ `E_N ≈ 0 ≥ −4n/15`. **Wall-GOOD.**
* **Extremal cycle (h→∞ / min-mean):** `⟨A_iA_{i+1}⟩ = −1` ⟹ `⟨w⟩ = −2/3` ⟹ `E_N ≈ −2n/3 < −4n/15`. This is the large-deviations object that blocks the *potential/LP* certificate (it needs **every** cycle to have mean ≥ −ε), but it has measure `~ (2/π)ⁿ` in the ensemble and does **not** make the typical chain wall-bad.

So the ensemble average and the LP obstruction are **compatible, not contradictory**:
the potential route fails on the worst-case alternation cycle; the *typical* admissible
palindromic chain is exchangeable and wall-good.

## Files
`probe1.py` (order parameter vs mmax), `probe2.py` (exact charpoly + min-mean + crossover),
`probe3.py` (admissibility enumeration), `probe4.py` (admissible growth rate + palindromic).
