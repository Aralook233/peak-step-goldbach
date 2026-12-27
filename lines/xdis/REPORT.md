# hpe-xdis REPORT — cross-disciplinary probes A / B / C / D

Workdir `F:\GoldBach\hpe_work\xdis`. Delegated by `lead` (L-goldbach-hpe18v-peaks).
No submission. All numerics are **exact** (`fractions.Fraction` / integer DP).
Reads: `MISSION.md`, `paper/main_en.tex`, `automaton/REPORT.md`.

Notation (verbatim from `main_en.tex`): `G(N)={p : p,N−p prime}` (full antipodal, `n=|G(N)|`
even); gaps `g_i` (palindrome `g_i=g_{n−i}`); curvature `d_i=g_i−g_{i−1}`, `A_i=sgn(d_i)`;
peaks `m=#{i∈[2,n−2]: A_i=+1,A_{i+1}=−1}=|step(G(N))|`; sign autocorrelation
`S=Σ_{i=2}^{n−2}A_iA_{i+1}`; centered wall quantity `E_N=S+(n−3)/3`. The **wall** is
`E_N=o(n)` (equiv. `5m∈[n,2n]`), the single open input = **level-2 gap independence = GCH/H2.3**.

---

## 0. Verdict up front

1. **Probe A (random-matrix bridge) is CONDITIONAL and does NOT reduce.** The chain
   Montgomery-GUE ⟹ Gallagher ⟹ Poisson gaps ⟹ exchangeable order ⟹ Eulerian `E[m]=(n−3)/3`
   ⟹ wall is valid *only for the full prime chain*, and its input is the **level-1**
   (2-prime) pair correlation. The Goldbach chain `G(N)=primes∩(N−primes)` has pair
   correlation = a **level-2 (4-prime)** object, *not* implied by ζ-GUE. The valid
   conditional theorem is **GCH ⟹ wall** (= Beurling Thm A), not "ζ-GUE ⟹ wall".

2. **Probe B (statistical mechanics): the wall is a GENERIC 0-1 property of the
   *exchangeable* palindromic ensemble** (bad chains exponentially rare), but the
   exchangeable ensemble ≠ the *admissible* ensemble, and admissibility does **not** by
   itself restore exchangeability (mod-3 alternation). Hence the wall is **not** a
   convention-free 0-1 law of the admissible class — it carries the level-2 (prime-mechanism)
   load. This re-derives the Beurling classification from the statistical-mechanics side.

3. **Probe C (tool inventory): all six families either (i) need GCH as input (C1,C6),
   (ii) are blocked by known hardness (C2,C3), (iii) reach only level-1 (C4), or (iv) are
   heuristic-only (C5).** No kitchen tool proves the wall without the level-2 input.

4. **Probe D (kitchen-tamper audit): the wall is convention-free.** The `−1/3` per-pair
   exchangeable baseline survives palindrome conditioning up to an **exact O(1)** shift
   (`E[S]=−(n−3)/3−2/3`); tie rules and peak↔valley / full↔half / t-range conventions shift
   the constants by `o(n)` and do **not** flip the wall's truth. No hidden convention is
   load-bearing.

---

## §A. Random-matrix bridge (conditional theorem)

**Claim to audit (the task's chain):**
GUE pair correlation for ζ ⟹ the wall for `G(N)`.

**Step-by-step, with honest labels.**

| # | step | status |
|---|---|---|
| A1 | Montgomery pair correlation: ζ zeros have GUE pair correlation at log-scale (`1−sin²(πu)/(πu)²`) | **conjecture** (Montgomery 1973 proved it under RH for test functions with `supp φ̂ ⊂ (−1,1)`; full conjecture ⇔ a strong prime-gap statement) |
| A2 | Gallagher 1976: Montgomery PC ⟹ prime gaps are Poisson at log-scale: `#{p≤x: p_next−p ≥ λ log x}/π(x) → e^{−λ}` | **theorem** (conditional on A1) |
| A3 | Poisson ⟹ consecutive prime gaps asymptotically i.i.d. exponential(mean log x) ⟹ relative order exchangeable | folklore / standard |
| A4 | exchangeable ⟹ `E[m]=(n−3)/3`, `Var[m]=Θ(n)` (Eulerian law) | **exact**, kernel-checked (Thm A) |
| A5 | Chebyshev ⟹ `m=(n−3)/3±O(√n) ⊂ [n/5,2n/5]` | trivial |

**The Goldbach-pairing gap (the honest finding).** Steps A1–A5 prove the wall for the
*prime chain* (the sequence of all primes ≤ x), not for `G(N)`. `G(N)` is a
reflection-symmetric **subset** of primes; its gap (pair) distribution is governed by the
correlation of the set `{p : p prime, N−p prime}`, which is a **4-prime (level-2)** object
(the "Goldbach" singular-series correlation), **not** the 2-prime (level-1) correlation that
Montgomery PC / Gallagher control. ζ-GUE is a level-1 statement; it does **not** reach
level-2. So the naive reduction "wall ⟸ ζ-GUE" **fails at the pairing step**.

**Valid conditional theorem (what the permutation model actually proves).**

> **Theorem (GCH ⟹ wall, the random-matrix bridge at level-2).** Assume the *Goldbach*
> pair-correlation hypothesis GCH: the gaps of `G(N)` are Poisson at log-scale, i.e. the
> level-2 gap independence (the gap sequence is exchangeable in the local limit). Then the
> palindrome-preserved exchangeable order model gives, exactly (this report §B1):
> `E[m]=(n−3)/3+1/6`, `Var[m]=(4/45)n+O(1)`, hence `E[E_N]=−2/3`, `Var[E_N]=(64/45)n+O(1)`;
> by Chebyshev `E_N=O(√n)=o(n)` and both walls hold with margin `n/3−O(√n)`.

The **permutation-model argument** (why reflection preserves exchangeable order): the
palindrome `g_i=g_{n−i}` makes the sign word antisymmetric, `A_{n+1−i}=−A_i`, so the peak set
is mirror-symmetric (`i` peak ⟺ `n−i` peak). Conditioning a Poisson (exchangeable) gap chain
on palindromic reflection therefore keeps every free-half order pattern equiprobable; the
*only* correction is the center triple `(g_{c−1},g_c,g_{c+1}=g_{c−1})`, whose peak probability
is `1/2` instead of `1/3` — a **single O(1) shift** `E[m]−(n−3)/3=+1/6`, absorbed by the
`O(1)`-mean `E[E_N]=−2/3`. This is precisely Beurling **Thm A** (sufficiency), restated as a
permutation model.

**Honest label:** the input is GCH (level-2), **not** the classical ζ GUE pair correlation
(level-1). The random-matrix bridge reaches level-1; the wall lives at level-2. "wall ⟸ GUE"
is **not** a valid clean reduction; "wall ⟸ GCH" is (and is already the campaign's Thm A).

---

## §B. Statistical-mechanics ensemble probe

### Ensembles

- **B1 (order / exchangeable ensemble):** i.i.d. continuous even gaps (no ties), conditioned
  on the palindrome `g_i=g_{n−i}`. Equivalent to a uniform random permutation of the `h=n/2`
  free half-gaps. This is the **level-2-independent** model (Cramér/Beurling sufficiency).
- **B2 (span-budget microcanonical):** palindromic even-gap chains with gaps in a finite
  alphabet, transfer-matrix over the span budget `Σg_i≤N`, ties included (relaxed class).

### B1 — exact permutation-model laws

Baseline (full exchangeable, **no** palindrome) — confirms the `−1/3` baseline:

| n | E[m] | E[S] | Var[m] |
|---|---|---|---|
| 4 | 1/3 = (n−3)/3 | −1/3 | 2/9 |
| 6 | 1 = (n−3)/3 | −1 | 12/45 |
| 8 | 5/3 = (n−3)/3 | −5/3 | 16/45 |
| 10 | 7/3 = (n−3)/3 | −7/3 | 20/45 |

so `E[m]=(n−3)/3`, `E[S]=−(n−3)/3` (each adjacent sign pair `A_iA_{i+1}` contributes `−1/3`),
`Var[m]=(2/45)n` for `n≥6`. **(This is the "−1/3 baseline" the desk's D1 asks about.)**

Palindromic (reflection-conditioned) — exact:

| n | E[m]−(n−3)/3 | E[S]+(n−3)/3 | E[E_N] | Var[E_N]=Var[S] |
|---|---|---|---|---|
| 4 | +1/6 | −2/3 | −2/3 | 0 |
| 6 | +1/6 | −2/3 | −2/3 | 32/9 |
| 8 | +1/6 | −2/3 | −2/3 | 56/9 |
| 10 | +1/6 | −2/3 | −2/3 | 136/15 |
| 12 | +1/6 | −2/3 | −2/3 | 536/45 |
| 16 | +1/6 | −2/3 | −2/3 | 88/5 |
| 20 | +1/6 | −2/3 | −2/3 | 1048/45 |

**Exact laws (n≥8):**
```
E[m]    = (n−3)/3 + 1/6
E[S]    = −(n−3)/3 − 2/3
E[E_N]  = −2/3                      (O(1), NOT o(n)-violating)
Var[m]  = (4/45) n + O(1)           (palindrome DOUBLES the baseline slope 2/45 → 4/45)
Var[E_N]= (64/45) n − 232/45        (linear; slope 1.4222 = 16 · (4/45); n≥8)
```
Consequently `E_N = −2/3 + O(√n)`, i.e. **`E_N = o(n)` almost surely** in the exchangeable
palindromic ensemble. Chebyshev: `P(|E_N+2/3| ≥ εn) ≤ (64/45)/(ε² n) → 0`; the peak count is
a sum of 1-dependent local indicators, so Hoeffding/Azuma (see §C6) upgrades this to
exponential decay `P(E_N ≤ −εn) ≤ exp(−c ε² n)`. **The bad chains are exponentially rare.**

The exact lower-tail `P(E_N ≤ −εn)` at small n (n ≤ 20) is `O(1)`, *not* small, simply because
`ε√n` is below the fluctuation scale `σ≈1.69√n` there; the distribution is centered at
`−2/3` with spread `1.69√n ≪ εn` once `n ≫ ε^{−2}`. This is the correct (non-Gaussian at small
n, concentrating at large n) picture.

### B2 — span-budget transfer matrix (finite alphabet {2,4,6,8})

| n | Z(N→∞) | Z_bad(ε=4/15)/Z | Z_bad(ε=0.15)/Z |
|---|---|---|---|
| 6 | 64 | 0.438 | 0.438 |
| 8 | 256 | 0.242 | 0.352 |
| 10 | 1024 | 0.197 | 0.258 |

`Z(N)` saturates at `|alphabet|^{n/2}` once `N≥(n−1)G_max`; the span budget is polynomial in
`N` (degree `n/2`) and does not by itself suppress bad chains. **Note:** B2 uses a tie-rich
finite alphabet, so its bad-fraction (~0.2) is the *relaxed-class* (ties + bounded gaps)
answer, **not** the exchangeable answer. The faithful exchangeable answer is B1 (bad chains
exponentially rare).

### Verdict (B)

- **In the exchangeable (level-2-independent) ensemble the wall is generic**: `E[E_N]=−2/3`,
  `Var[E_N]=(64/45)n`, bad chains `E_N≤−εn` are exponentially rare (0-1-law flavor).
- **But the exchangeable ensemble ≠ the admissible ensemble.** The cover-fact admissibility
  is a *set/residue* constraint (orthogonal to order); the automaton's exact span-rate law
  `S_free(Q)=2P/φ(P)=Θ(log Q) ≪ μ(n)=Θ(log²n)` and the mod-3 alternation
  (`S_neg=S_free` on full primorial sets) show that **admissible negative-mean words fit at
  real density** — admissibility does *not* restore exchangeability, so there is **no 0-1 law
  of the admissible class**.
- **Synthesis:** the wall is a generic property *if and only if* the real `G(N)` is
  level-2-independent; the "real chain is atypical" direction is exactly GCH/H2.3. This is
  the Beurling classification (`wall ⟺ level-2 gap independence`) recovered from the
  statistical-mechanics side, with the generic/atypical split made quantitative
  (`E[E_N]=−2/3`, `Var=(64/45)n` vs. the planted CRT system `E_N/n=−0.5`).

---

## §C. Tool inventory ("from the kitchen tools" survey)

For each family: what exact statement it *would* prove, what input it needs, feasibility grade.

**(C1) Random-matrix / Gaudin distributions.** Would prove: `E_N=o(n)` for `G(N)` via the
exchangeable Eulerian law. **Input needed:** GCH (the level-2 pair correlation of `G(N)`),
*not* ζ-GUE. **Grade: CONDITIONAL (via §A); does not reduce.** The ζ-GUE bridge terminates at
level-1 (Gallagher); G(N)'s order statistic is level-2.

**(C2) Ergodic theory + log-averaged correlations (Sarnak/Tao).** Would prove: the level-2
(4-prime) correlation of the binary Goldbach weight has the exchangeable value. **Input:
log-averaged Chowla for a 4-prime (complexity-2) pattern.** This is *strictly* harder than
log-averaged binary Chowla for Liouville, which is **open** and twin-prime-hard
(Matomäki–Radziwiłł–Tao is *unconditionally* only the logarithmic-averaged *Chowla* for
2-point, and even that is delicate; the 4-point/level-2 version is open). **Grade: BLOCKED**
(our `Σ r(n)r(n+h)` is a complexity-2 / U³ object — see MISSION hpe-w2 — one full level above
ΛΛ).

**(C3) 0-1 laws of random structures / FMT extension axioms.** Question: can the wall be
expressed as "almost every admissible palindromic chain satisfies `E_N=o(n)`", provable by
finitely many Gaifman-local extension axioms (Fagin / Compton)? **Assessment:** (i) the cover
fact "for all q≤Q, ≤1 element ≡0 mod q" is **not** Gaifman-local — it is a global CRT/residue
coupling, not expressible by finitely many local extension axioms (the "almost every
admissible structure" measure needs the CRT constraint, which is not a first-order local
property); (ii) even if expressible, the 0-1 law is an *ensemble* statement and the real
`G(N)` is a **single fixed object** — "almost every" does not transfer; (iii) decisively, the
admissible ensemble has **no** 0-1 law: admissible negative-mean words fit at real density
(`S_free=Θ(log Q)≪μ(n)`), so the bad chains are *not* almost-surely absent. **Grade: BLOCKED.**
(The FMT route is the right *shape* for the exchangeable ensemble — it would reprove B1's
`E_N=o(n)` a.s. — but that ensemble is level-2-independent by definition, so it carries no
arithmetic force.)

**(C4) ETH / quantum chaos / Hilbert–Pólya.** Would prove: if primes are the spectrum of a
chaotic operator, level-2 uniformity ⟺ eigenstate thermalization (ETH). **Assessment:** the
matching is **level-1 vs level-2 mismatched** again — Hilbert–Pólya at best yields ζ-GUE
(level-1 pair correlation), and there is no operator whose "Goldbach" (reflected-subset)
correlation is controlled; ETH concerns matrix elements of a *single* operator, not the
2-prime-constrained subset `{p,N−p}`. **Grade: SPECULATIVE — no clean theorem statement, not
even conditional.**

**(C5) Algorithmic randomness / Martin-Löf.** Already used (incompressibility). Certifies
"passes all computable low-complexity tests", i.e. a level-2 *witness* of failure would be
low-complexity and would have been found by the template/automaton search (which found 0 for
large N). **Limitation:** cannot prove the wall for the *one* real chain — non-randomness at
level-2 is not ruled out by any incompressibility statement. **Grade: HEURISTIC ONLY
(already mined).**

**(C6) Concentration / martingale (Azuma).** Concrete construction: reveal the free half-gaps
one at a time and pair positions `i↔n+1−i`; `E_N` is a function of the exchangeable free half,
a sum of 1-dependent local indicators (each peak depends on a 3-window). Bounded-differences
/McDiarmid on the dependency graph gives `P(|E_N−E[E_N]|≥t)≤2exp(−ct²/n)`, i.e.
`E_N=−2/3+O(√n)=o(n)` with exponential tails. **This is exactly B1's `Var[E_N]=(64/45)n`.** **Input needed: exchangeability (level-2 independence) of the free
half = GCH.** **Grade: CONDITIONAL — the cleanest formal version of Beurling Thm A.** Without
the exchangeability input, the martingale has no basis: the real chain's gaps are *not*
i.i.d., and the planted CRT system (Thm B, `E_N/n=−0.5`) is a concrete non-exchangeable chain
that defeats the martingale.

**Synthesis (C):** every family lands in one of four cells — needs GCH (C1, C6), blocked by
known hardness (C2, C3), level-1-only (C4), or heuristic (C5). **No kitchen tool proves the
wall without the level-2 input**, independently confirming the Beurling classification.

---

## §D. Kitchen-tamper audit (convention-bias)

### D1 — baseline invariance (exact)

**Claim:** for i.i.d. continuous even gaps conditioned on the palindrome, `E[S]=−(n−3)/3+O(1)`,
with first-half positions contributing `−1/3` each, the center triple giving `A_cA_{c+1}=−1`
exactly, and the second half mirroring.

**Confirmed, with the precise constant.** Computation (§B1): the baseline (no palindrome) is
`E[A_iA_{i+1}]=−1/3` per adjacent pair (2 of 6 orderings give `+1`, 4 give `−1`), so
`E[S]=−(n−3)/3`. Under the palindrome the sign word is antisymmetric `A_{n+1−i}=−A_i`, so the
center product is **exactly** `A_{k+1}A_{k+2}=A_{k+1}(−A_{k+1})=−1` (not `−1/3`); all other
pairs are free-half-distinct and keep `−1/3`; the second half mirrors the first (products are
reflection-invariant: `A_iA_{i+1}=A_{2k+3−i}A_{2k+2−i}`). Hence

```
E[S] = (2k−2)·(−1/3) + (−1) = −(n−3)/3 − 2/3    (O(1) = −2/3 exactly)
```

The `−1/3` per-pair baseline **survives palindrome conditioning up to the exact O(1) = −2/3**;
equivalently `E[m]=(n−3)/3+1/6`, `E[E_N]=−2/3`. **The wall's target (`E_N=o(n)`) is
convention-free**: the reflection shifts the exchangeable center by a *bounded* amount, never
into the `Θ(n)` wall-window.

### D2 — tie-rule sensitivity

Restated peak/step rules under tie-variants, over a tie-rich finite alphabet `{2,4,6,8}`
(ties occur, avg `#ties = 1.5` at n=8, `2.5` at n=12):

| convention (sign of `d_i=0`) | E[E_N], n=8 | E[E_N], n=12 |
|---|---|---|
| strict (sign(0)=0) | −1/3 | −1/4 |
| sign(0)=+1 | +1/6 | +1/2 |
| sign(0)=−1 | +1/6 | +1/2 |

The convention shifts `E_N` by **O(#ties)** (each tie touches ≤2 products in `S`); the
`sign(0)=+1` and `sign(0)=−1` variants coincide here because `E_N` only sees the products
`A_iA_{i+1}` (insensitive to the orientation of the tie-break). The canonical tie-break
`M=m+W` (kernel-checked, `main_en.tex` Thm 4) already absorbs this exactly: the wall is stated
in `E_N` form with the exact `W=3−B+2T_1+T_0` correction.

**Verdict:** the wall's *truth* (whether `E_N=o(n)`) is **invariant** under tie convention —
the shift is `O(#ties)`. For the real chain `#ties≈0.02 n` (margins table), so the constants
move by `O(0.02n)=o(n)`, far inside the `n/3` Chebyshev margin. **The hardness is NOT
load-bearing on the tie convention**; ties are a cosmetic `o(n)` correction handled exactly.

### D3 — convention invariances (cosmetic)

- **Peak↔valley (sign flip):** cosmetic. `E_N=(4/3)(n−3)−2C−D_0` with `C=m+m_v` (turning
  points), symmetric under `m↔m_v`; the wall is a statement about `C`, not `m` alone. Exact
  (kernel-checked).
- **Full-set vs half-set:** cosmetic. `n` (full antipodal) = 2·(unordered reps); the palindrome
  halves the degrees of freedom and `E_N=2S_half−1_{d_c≠0}+(n−3)/3` (route1 Lemma 1), so the
  wall is identical up to the factor 2. Exact.
- **t-range `t<(1+log₂N)/5`:** cosmetic. Changing `log₂→ln` or `/5→/c` only reparametrizes the
  exponent `α=(1/5)log₂(5/2)≈0.2643856`; the *hardness* (single-round wall + propagation) is
  untouched.

**No convention was found whose change materially shifts the wall's truth.**

---

## Files

- `probe_compute.py` — exact permutation-model enumeration (B1/D1), span-budget transfer
  matrix (B2), tie-rule sensitivity (D2). Reproducible: `python probe_compute.py`.
