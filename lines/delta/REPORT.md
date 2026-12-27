# hpe-delta — Hooley's Δ-method (divisor-sum) probe against the U-wall

Workdir `F:\GoldBach\hpe_work\delta`. **No submission.**
Briefings read: `MISSION.md`, `level3/REPORT.md`, `gt/REPORT.md`.
Verification: `verify_delta.py`, `verify_delta2.py` (N = 2^16..2^18; plain Λ-box, not a proof).

---

## 0. Verdict (up front)

**Hooley's Δ-method (the divisor-sum expansion Λ = μ∗log, NOT the Duke–Friedlander–Iwaniec
"Δ-symbol" bilinear machine) gives a clean, self-contained, *new-in-language* proof of the
box→binary reduction — but it cannot bound the binary term, and the parallelogram's
"additive relation" provides no saving at all.** Concretely:

1. The divisor-sum expansion makes the diagonal/off-diagonal split **exact and explicit**
   (CRT solvability conditions, lcm cut), reproducing the main term `𝔖·N` of the box.
2. The parallelogram relation `0 + (2a+2b) = 2a + 2b` is a **tautology of the box
   parametrization** `{0,α,β,α+β}` — it is *not* a genuine extra additive constraint, and it
   forces **zero** cancellation in the off-diagonal bilinear forms. Its real content is the
   **balanced condition Σc = 0** (level3's `c=(k,ℓ−2k,k−2ℓ,ℓ)`), which merely *places* the
   object at the U²-box-norm (degree-1) level — one level *below* the U³ degree the peak
   statistic superficially exhibits (exactly gt's finding).
3. The **diagonal of the box is the binary (twin-type) correlation** `ρ_N`. In the *reflected*
   (Goldbach-weight) setting the reflection symmetry `t↔N−t` cancels the odd-order terms, so
   the reflected 4-tuple `R_4` (8 prime conditions) reduces **exactly** to the reflected
   binary correlation (4 conditions): a saving of **log⁴ N**. In the *plain* Λ-box the
   reduction is to **binary (OPEN) + ternary (KNOWN, Vinogradov) + quaternary (o(N))**, with
   the binary term the sole obstruction.
4. **Verdict: the "saving" cashes out precisely at the twin-prime binary correlation = level-2
   = GCH/S-FLUC/H2.3 — OPEN.** Hooley-Δ re-derives level3 Thm R3's carrier in divisor-sum
   language, but gives no new bound. Same wall (level-2), new language; consistent with all
   eleven prior lines.

---

## 1. The exact divisor-sum expansion (Task 1)

Von Mangoldt's exact identity

    Λ(n) = Σ_{d|n} μ(d) log(n/d) = −Σ_{d|n} μ(d) log d   (n > 1).            (1)

For the parallelogram (box) with half-shifts `a,b`, full shifts `α=2a, β=2b`, offsets
`{0, α, β, α+β}`, the 4-prime box sum is

    B(α,β) = Σ_{s≤N} Λ(s) Λ(s+α) Λ(s+β) Λ(s+α+β).                            (2)

Substituting (1) into each factor and expanding,

    B = Σ_{d₁,d₂,d₃,d₄} μ(d₁)μ(d₂)μ(d₃)μ(d₄) · C(d₁,d₂,d₃,d₄),               (3)

    C = Σ_{s≤N : d₁|s, d₂|s+α, d₃|s+β, d₄|s+α+β}
          log(s/d₁) log((s+α)/d₂) log((s+β)/d₃) log((s+α+β)/d₄).              (4)

**CRT solvability (necessary and sufficient, the 6 pairwise conditions):**

    gcd(d₁,d₂)|α,  gcd(d₁,d₃)|β,  gcd(d₁,d₄)|α+β,
    gcd(d₂,d₃)|β−α,  gcd(d₂,d₄)|β,  gcd(d₃,d₄)|α.                            (5)

When solvable, the inner `s`-sum runs over a single residue class mod
`L = lcm(d₁,d₂,d₃,d₄)` and equals

    C = (N/L) · log⁴(N/L) · (1 + O(log L / log N)) + lower-order,              (6)

so (3)–(6) is the *exact* Hooley-Δ expansion of the box.

## 2. Diagonal / off-diagonal split (Task 2)

Fix a cutoff `u = N^θ` (θ<1). Split each divisor variable:

* **Diagonal** (`d₁,d₂,d₃,d₄ ≤ u`, hence `L ≤ u⁴`): all `s` in one residue class mod `L`;
  the log-weight `log(N/L)` is within `(1−4θ)log N` of `log N`; summing the Möbius products
  `μ(d₁)…μ(d₄)/L` over solvable tuples reproduces the singular series
  `𝔖(0,α,β,α+β) = Π_p (1−ν(p)/p)(1−1/p)^{-4}`, giving the **main term `𝔖·N`** (order N; the
  Λ-weights saturate the density, so there is *no* log factor). Verified: at N=2^18, offsets
  `{0,4,6,10}`, `B/N = 8.614` vs `𝔖 = 8.303` (ratio 1.037).
* **Off-diagonal** (`max dᵢ > u`): each Λ factor is a *truncated* divisor sum, i.e. a
  convolution `μ ⊗ log`; the off-diagonal is therefore a **4-fold bilinear form** in `μ` and
  `log`. These are exactly the objects DFI-type bilinear methods were built to handle — and
  exactly the place where the parallelogram geometry was hoped to give cancellation.

## 3. The parallelogram relation — does it save? (the make-or-break)

The "additive relation" is

    0 + (α+β) = α + β,    i.e.   (s) + (s+α+β) = (s+α) + (s+β).               (7)

**Three honest observations.**

**(a) It is a tautology, not a constraint.** Any 4-tuple *written as* `{0,α,β,α+β}` satisfies
(7) identically — it is the *definition* of parametrizing a 4-tuple as a box, not an extra
condition. (A genuinely *structured* tuple, e.g. the 4-AP `{0,d,2d,3d}`, has one free
parameter and non-trivial relations `0+3d = d+2d = 2d`; the box has two free parameters and
only the vacuous (7).) So the exclamation in the brief — "a genuine additive relation!" — is
**not** genuine: `2a+2b = 2a+2b` carries no arithmetic content.

**(b) Its real content is balancedness Σc = 0.** The level-3 telescope writes the peak phase
as `ζ^{c·(x₀,x₁,x₂,x₃)}` with `c = (k, ℓ−2k, k−2ℓ, ℓ)`, `Σc = 0`. The vanishing coefficient
sum is *precisely* the statement that the four offsets sit in a box (degree-1, U²). It is
what makes the object a **U² box norm**, not a U³ (degree-2) object. It buys no cancellation;
it only *labels the level*.

**(c) It gives zero saving in the off-diagonal.** The box norm of Λ is not small: Λ has mean
1, and `‖Λ‖_{U²}` is dominated by that mean, with the **binary correlation as the surviving
content**. The off-diagonal (4-point, quaternary-λ) term is `o(N)` by Green–Tao
`‖Λ−1‖_{U³}=o(1)` (quadratic uniformity kills the degree-2 part), but there is **no bound of
the form `o(N/log²N)`** — no log-power saving — because that is exactly the binary correlation,
which GT's U³ does not touch (it is a degree-1/U² object).

## 4. The diagonal factorization and the exact power of log

### 4.1 Plain Λ-box (Λ = 1+λ, λ = Λ−1)

    B(α,β) = Σ (1+λ_s)(1+λ_{s+α})(1+λ_{s+β})(1+λ_{s+α+β})
           =  N                                    [0-λ: density]
           + 4 · Σλ = o(N)                          [1-λ: PNT]
           + 2ρ(α) + 2ρ(β) + ρ(α+β) + ρ(β−α) − 6N   [2-λ: binary, ORDER N, OPEN]
           + 4 ternary terms                        [3-λ: ORDER N, Vinogradov-KNOWN]
           + 1 quaternary term                      [4-λ: o(N), GT U³].        (8)

The four binary shifts `{α, β, α+β, β−α}` are **exactly the four distinct pairwise
differences of the parallelogram offsets** — the "diagonal" of the box *is* the binary set.
Numerical check (N=2^18, {0,4,6,10}): `B = 2258203`, binary prediction
`2ρ(4)+2ρ(6)+ρ(10)+ρ(2)−3N = 2074960`, residual (ternary+quaternary) `183243 = 0.70 N`.
The residual is order-N because of the **ternary** term — see §4.2.

**Key asymmetry:** 3-prime correlations `ΣΛ(n)Λ(n+a)Λ(n+b) ~ 𝔖·N` are **known**
(classical Vinogradov / ternary-Goldbach), while 2-prime `ρ(h)=ΣΛ(n)Λ(n+h)` (twin-type) is
**OPEN**. The plain box reduces to *binary (OPEN) + ternary (KNOWN)*; the sole obstruction is
the binary term.

### 4.2 Reflected (wall) setting — the reduction is clean to binary only

The wall's object is the **reflected** 4-tuple `R_4(δ) = #{t : t+δᵢ, N−t−δᵢ all prime}` (8
prime conditions) built from the Goldbach weight `1_G(t)=1_{t prime}1_{N−t prime}`.
Reflection `t↔N−t` **cancels the odd-order (1-λ and 3-λ) terms**, so (8) collapses to

    R_4(δ)  =  (density) + (reflected binary ρ_N) + (4-point balanced remainder),   (9)

with `ρ_N(d) = #{t : t, t+d, N−t, N−t−d prime}` (4 conditions, twin-type). Equivalently
(disp2 Prop 4 / gt §1.3), the Fourier square factors

    |Ũ₃|² = Π_{j=1..4} (n + ρ̂_N(c_j)),   ρ̂_N = Fourier of ρ_N.                   (10)

**Exact power of log (the saving):** the reduction 4-prime → 2-prime drops **exactly two
prime conditions**, i.e. a factor **`log²N` in the plain count** (`N/log⁴` → `N/log²`) and
**`log⁴N` in the reflected count** (`N/log⁸` → `N/log⁴`). But the saved object *is* the
twin-prime binary correlation `ρ_N`, and bounding `ρ_N(d)` uniformly at `d ~ log²N` is
**GCH / H2.3 / S-FLUC** — the wall itself. There is **no further saving**: the quaternary
term is `o(N)` but not `o(N/log²)`, so the parallelogram geometry fails to push below the
binary level.

## 5. Verdict

**Hooley-Δ delivers a clean new proof of the box→binary reduction, and nothing more.**
The divisor-sum expansion (3)–(6) is exact; the diagonal is the binary correlation; the
parallelogram relation is a tautology providing zero off-diagonal cancellation. The reduction
lands *exactly* on the twin-prime binary correlation = level-2 (the same wall `W2`/GCH/
H2.3/S-FLUC recorded in `FINAL_STATUS §5.3`), and the 2-prime correlation is OPEN. This is
level3 Thm R3 and gt's U²-box-norm result re-derived in divisor-sum language — a new,
explicit, self-contained route to the *same* wall, not a weakening of it.

Consistent with: gt (U² box norm, binary carrier), level3 (Thm R3 telescoping, `Σc=0`),
disp2 (Fourier-square factorization), chen (twin-prime upper bounds are the wrong direction),
and all eleven prior lines. **No submission.**

## Files
* `verify_delta.py` — exact divisor-expansion sanity + CRT conditions + `B ~ 𝔖N` + `ρ ~ 𝔖N`.
* `verify_delta2.py` — exact Λ=1+λ split of the plain box; confirms binary shifts
  `{α,β,α+β,β−α}` and the order-N ternary residual.
* `REPORT.md` — this report.
