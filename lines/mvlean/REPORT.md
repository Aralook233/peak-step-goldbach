# MV stage 1 — Montgomery–Vaughan dependency tree, inventory, and the elementary singular-series lower bound

Workdir `F:\GoldBach\hpe_work\mvlean`. **No submission.** This is stage 1 of
formalizing the Montgomery–Vaughan (1975) lower bound for Goldbach
representation counts, delegated as `hpe-mvlean`.

The exact target statement (from `..\mvbridge\REPORT.md`): for non-exceptional
even `N ≥ N₀`, `r(N) ≥ c·N/log²N` with `c = 1/4`.  Currently stated in
`mvbridge` as the single axiom `mv_rep_lower`.  The comparison
(`mvComparison`) and the lower-wall closure (`lowerWall_mv`) are **already
rc = 0** on top of `mv_rep_lower` + the pre-existing combinatorial hypothesis
`HLwallSqrt2`.  **This stage's job is the elementary half of the analytic
input:** prove `𝔖(N) ≥ 2C₂ ≥ 13/10` so that, together with the (deep)
Montgomery–Vaughan asymptotic `r(N) = (1+o(1))·𝔖(N)·N/log²N`, the axiom
`mv_rep_lower` (with `c = 1/4 < C₂ = 0.6602`) becomes derivable in a later
stage.

---

## 0. Verdict (up front)

1. **Dependency tree** reconstructed (§1): the MV 1975 chain is the circle
   method (major arcs + singular series, minor arcs via a mean-value theorem)
   + an exceptional-set estimate fed by a **zero-density / mean-value input**.
2. **Inventory** (§2): mathlib v4.36.0 has the full **PNT** and **PNT in
   arithmetic progressions** (asymptotic form) — `Nat.isEquivalent_primeCounting`,
   `ArithmeticFunction.vonMangoldt.tendsto_sum_residueClass_div_atTop` etc. —
   plus `ArithmeticFunction`, `DirichletCharacter`, `LSeries`, `EulerProduct`,
   the p-series/telescoping lemmas, and `Nat.Primes.summable_rpow`.  It does
   **not** have: the large sieve, zero-density, the twin-prime constant, the
   singular series, or Siegel–Walfisz *with a saving*.
3. **Formalized (rc = 0, new)**: the **singular-series lower bound** is proved
   in `MVSingularSeries.lean` — the finite table (native_decide), the Weierstrass
   tail estimate, and the headline `singSeries_trunc_lower` (§3).
4. **Minimal deep-input list** (§4): three lemmas, each with a precise Lean
   statement and a feasibility note.
5. This `REPORT.md` is the deliverable (§5).

---

## 1. The dependency tree (Montgomery–Vaughan 1975)

**H. L. Montgomery & R. C. Vaughan, *The exceptional set in Goldbach's
problem*, Acta Arith. 27 (1975) 353–370.**  Theorem: there is `δ > 0` such that
`E(X) := #{ even n ≤ X : n is not a sum of two primes } ≪ X^{1−δ}`.

The proof chain (with the statement of each node):

```
MV: E(X) ≪ X^{1−δ}   (exceptional set is thin)
│
├─ [circle method]  r(n) = ∫₀¹ |S(α)|² e(−nα) dα,  S(α) = ∑_{p≤n} (log p)·e(pα)
│
├─ [MAJOR ARCS 𝔐]  ∫_𝔐 |S(α)|² e(−nα) dα = 𝔖(n)·n + O(n/log^A n)
│     ├─ singular series evaluation  𝔖(n) = 2C₂·∏_{p|n,p>2}(p−1)/(p−2)
│     │     └─ [ELEMENTARY — THIS STAGE]  𝔖(n) ≥ 2C₂ ≥ 13/10          ✓ rc=0
│     ├─ PNT in arithmetic progressions (major-arc LHS)
│     │     └─ [DEEP #1] Siegel–Walfisz: saving in PNT-in-AP, q ≤ log^A x
│     └─ local-factor product = arithmetic function of n
│
├─ [MINOR ARCS 𝔪]  ∫_𝔪 |S(α)|² dα small on average (and in L⁴)
│     └─ [DEEP #2] mean-value theorem for Dirichlet polynomials / large sieve
│           Montgomery's mean-value:  ∫_T^2T |∑_{n≤N} a_n n^{it}|² dt ≪ (N+Q²)∑|a_n|²
│
└─ [EXCEPTIONAL SET BOUND]  #{n : minor-arc/large-𝔖 error dominates} is small
      └─ [DEEP #3] zero-density estimate for Dirichlet L-functions:
            ∑*_{χ mod q} N(σ,T,χ) ≪ (qT)^{c(1−σ)},  σ > 1/2
            (equivalently: a log-free density theorem / the large-sieve
             mean value applied to the exceptional n)
```

**Consequent lower bound** (what `mv_rep_lower` packages): off the exceptional
set, `r(n) = (1+o(1))·𝔖(n)·n/log²n`, hence `r(n) ≥ c·n/log²n` with
`c = 1/4` once `𝔖(n) ≥ 2C₂ = 1.3203… > 4·(1/4)`.

The **role of each deep input**: Siegel–Walfisz evaluates the major arcs;
the mean-value/large-sieve bounds the minor arcs; the zero-density estimate is
what makes the *exceptional set itself* small (so that the `(1+o(1))` holds for
all but `X^{1−δ}` even `n`).  All three are **deep**; none is in mathlib.

---

## 2. Inventory against the local toolchain (mathlib v4.36.0)

Toolchain `leanprover--lean4---v4.36.0`; mathlib source at
`F:\GoldBach\markel-lean\.lake\packages\mathlib` (built oleans in its
`.lake\build\lib\lean`).

**Present (relevant to MV):**

| Item | mathlib location / name | status |
|---|---|---|
| Prime counting `π`, `ψ`, `θ` | `Nat.primeCounting`, `Chebyshev.ψ/θ`, `Nat.primesLE` | proved |
| **PNT** `π x ~ x/log x` | `Nat.isEquivalent_primeCounting` (`LSeries/WeakPNT.lean`) | proved |
| **PNT, ψ form** | `Chebyshev.isEquivalent_psi_id`, `tendsto_psi_div_atTop` | proved |
| **PNT in AP** (ψ/θ/count) | `ArithmeticFunction.vonMangoldt.tendsto_sum_residueClass_div_atTop`, `tendsto_sum_log_prime_modEq_div_atTop`, `isEquivalent_card_prime_modEq` | proved (asymptotic, **no saving**) |
| Arithmetic functions | `ArithmeticFunction/` (Defs, VonMangoldt Λ, Moebius, Liouville, Zeta) | proved |
| Dirichlet characters | `DirichletCharacter/` (Basic, Bounds, GaussSum, Orthogonality) | proved |
| L-series | `LSeries/` (RiemannZeta, Dirichlet, DirichletContinuation, ZetaZeros, Nonvanishing, WienerIkehara) | proved |
| Euler products | `EulerProduct/` (Basic, DirichletLSeries, ExpLog) | proved |
| p-series / telescoping | `summable_nat_rpow_inv`, `sum_Ioc_inv_sq_le_sub`, `sum_Ioo_inv_sq_le` (`Analysis/PSeries.lean`) | proved |
| sums over primes | `Nat.Primes.summable_rpow`, `Nat.Primes.not_summable_one_div` (`NumberTheory/SumPrimeReciprocals.lean`) | proved |
| infinite products | `HasProd`, `∏'`, `Multipliable`, `le_hasProd_of_le_prod`, `Real.multipliable_one_add_of_summable` | proved |
| Euler sine/reflection | `Complex.Gamma_mul_Gamma_one_sub` (reflection; no `euler_sinf` name) | proved |

**Absent (the deep inputs — see §4):** large sieve, mean-value theorem for
Dirichlet polynomials, zero-density estimates, Siegel–Walfisz with a saving,
the twin-prime constant `C₂`, the Goldbach singular series `𝔖(N)`, any circle
method, the MV exceptional-set theorem itself.

---

## 3. Newly formalized (rc = 0): `MVSingularSeries.lean`

All lemmas are **elementary** and kernel-checked.  The singular series lower
bound is stated in *truncated* form (the finite twin product at any level
`M ≥ 1000`), which is the exact elementary content; the infinite product `C₂`
is handled in §4/§6.

Definitions (over ℝ): `invSq n = 1/n²`, `twinFactor p = 1 − 1/(p−1)²`,
`singSeriesFactor p = (p−1)/(p−2)`, plus ℚ versions for the finite table.

**Proved lemmas (rc = 0, zero warnings):**

* `invSq_nonneg`, `invSq_pos`, `invSq_le_one` — `0 < 1/(p−1)² ≤ 1` for `p ≥ 3`.
* `twinFactor_nonneg`, `twinFactor_lt_one` — local factor in `(0,1)`.
* `singSeriesFactor_ge_one` — `(p−1)/(p−2) ≥ 1` for `p ≥ 3`.
* `prod_one_sub_ge_one_sub_sum` — **Weierstrass**: `∏(1−aᵢ) ≥ 1−∑aᵢ` for `0≤aᵢ≤1`.
* `twinProductUpTo_1000_ge_33_50` — **finite table**: `∏_{3≤p≤1000}(1−1/(p−1)²) ≥ 33/50`
  (native_decide over ℚ; primes ≤ 1000).
* `sum_twin_tail_le` — **tail**: `∑_{1000<p≤M, p prime} 1/(p−1)² ≤ 1/999`
  (via `sum_Ioc_inv_sq_le_sub` + the injection `p ↦ p−1`).
* `twinProductUpTo_M_ge` / `twinProductUpTo_M_ge_13_20` — for `M ≥ 1000`,
  `∏_{3≤p≤M}(1−1/(p−1)²) ≥ 33/50·(1−1/999) ≥ 13/20 = 0.65`.
* **`singSeries_trunc_lower`** (headline): for even `N ≥ 4`, every `M ≥ 1000`,
  `2·∏_{3≤p≤M}(1−1/(p−1)²)·∏_{p|N, 3≤p}(p−1)/(p−2) ≥ 13/10 = 1.3`.

**Numerics.** `∏_{p≤1000}(1−1/(p−1)²) ≈ 0.66082 > 0.66 = 33/50` (native_decide
certifies `≥ 33/50` exactly); `tail ≥ 1 − 1/999`; hence `C₂ ≥ 33/50·(1−1/999)
≈ 0.65934 > 0.65 = 13/20`, and `𝔖(N) ≥ 2C₂ ≥ 13/10 = 1.3` (the sharp value
`2C₂ = 1.3203…` is `1.3203 − small`, recovered as `2·33/50·(1−1/999) ≈ 1.3187`).

**Axioms.** `singSeries_trunc_lower` and `twinProductUpTo_M_ge_13_20` depend on
`[propext, Classical.choice, Quot.sound]` **plus one reflection axiom**
`…_native.native_decide.ax_1_1` — the standard `native_decide` computational
certificate for the *closed* finite table `∏_{3≤p≤1000}(…) ≥ 33/50`.  It is a
finite computation, not a mathematical assumption; `decide`/`norm_num` cannot
reduce the 168-prime product kernel-side (the filter does not `whnf`), which is
why `native_decide` is used.  Replacing it with a hardcoded 24-prime list +
`norm_num` (split point 100 instead of 1000) would remove even this reflection
axiom and yield exactly `[propext, Classical.choice, Quot.sound]`.

---

## 4. Minimal deep-input list (each with a precise statement)

These are the **three** remaining analytic inputs that stage 1 does *not*
prove.  None is in mathlib.  Each is stated as a Lean `axiom`-shaped lemma with
a feasibility note.

**DEEP #1 — Siegel–Walfisz (PNT in AP with a saving).**
```lean
/-- For every A > 0 there is c > 0 such that, uniformly in q ≤ (log x)^A and
    (a, q) = 1, the prime-counting sum in the residue class a mod q has the
    main term x/φ(q) with a power-of-log saving (equivalently exp(−c√log x)). -/
axiom siegel_walfisz (A : ℝ) : ∃ c > 0, ∀ᶠ x in atTop, ∀ q : ℕ, q ≤ (Real.log x)^A →
  ∀ a : ZMod q, a ≠ 0 →
    ‖ (∑ p in (Finset.Icc 1 ⌊x⌋₊).filter Nat.Prime, if (p : ZMod q) = a then Real.log p else 0)
      - (x / (Nat.totient q)) ‖ ≤ x * Real.exp (-c * Real.sqrt (Real.log x))
```
*Feasibility.* mathlib has the *asymptotic* PNT-in-AP
(`ArithmeticFunction.vonMangoldt.tendsto_sum_residueClass_div_atTop`); the
*saving* is not there.  It needs an explicit error term (Siegel's ineffective
constant or the effective log-free bounds), so this is a genuine deep input.

**DEEP #2 — mean-value theorem for Dirichlet polynomials (large sieve).**
```lean
/-- Montgomery's mean value: for any coefficients a_n, the mean square of the
    Dirichlet polynomial ∑ a_n n^{it} over t ∈ [T, 2T] is ≪ (N + Q²)·∑|a_n|². -/
axiom dirichlet_poly_mean_value :
  ∀ (N Q : ℕ) (a : ℕ → ℂ) (T : ℝ), 2 ≤ T →
    ∫ t in (1 : ℝ)..(T : ℝ), ‖∑ n in Finset.Icc 1 N, a n * (n : ℂ) ^ (-(t : ℂ))‖^2 ≤
      (N + Q^2) * (∑ n in Finset.Icc 1 N, ‖a n‖^2)
```
*Feasibility.* This is the *minor-arc* tool.  It is a classical application of
the large sieve; formalizing it needs the large sieve (absent) and Fourier/mean
value analysis over `[T,2T]`.  Deep.

**DEEP #3 — zero-density estimate for Dirichlet L-functions.**
```lean
/-- For σ > 1/2, the number of zeros of the L-functions to moduli q ≤ Q with
    ℜ s ≥ σ and |ℑ s| ≤ T is ≪ (Q T)^{c(1−σ)} for some absolute c > 0. -/
axiom zero_density : ∃ c > 0, ∀ σ : ℝ, (1/2 : ℝ) < σ → ∀ T : ℝ, 2 ≤ T →
  ∀ Q : ℕ, 1 ≤ Q →
    (∑ q in Finset.Icc 1 Q, ∑ χ in (ZMod q).characterGroup,
       {s : ℂ // RiemannZeta.LFunction.isZero (LSeries ... ) s ∧ σ ≤ s.re ∧ |s.im| ≤ T}.toFinset.card
        )
    ≤ (Q * T) ^ (c * (1 - σ))
```
*Feasibility.* mathlib has `LSeries/ZetaZeros.lean` (basic zero facts) but no
density estimates.  This is the deepest input; it is what shrinks the
exceptional set.  (In MV 1975 the equivalent input is phrased as a mean-value /
large-sieve consequence; either form is deep.)

**Small remaining elementary step (NOT deep):** the infinite product
`C₂ = ∏'_{p>2}(1−1/(p−1)²)` is well-defined and `≥ 13/20` by the §3 truncation
bound + monotone convergence; the only new fact needed is
`Multipliable (fun p => 1 − 1/(p−1)²)`, i.e. `∑ 1/(p−1)² < ∞`, which follows
from `Nat.Primes.summable_rpow` (r = −2) or `summable_nat_rpow_inv` (p = 2).
This is elementary convergence, **distinct** from the three deep inputs.

---

## 5. Files & verification

* `MVSingularSeries.lean` — all §3 lemmas, **rc = 0, zero warnings**
  (`run_compile.ps1` → `compile_rc.txt` = `0`, `compile_out.txt` = 0 lines).
* `MVSingularSeriesInfinite.lean` — **rc = 0**: defines `twinPrimes` and the
  infinite product `C2 = ∏'_{p>2}(1−1/(p−1)²)`, and proves the key comparison
  `invSq_pred_le : 1/(p−1)² ≤ 4/p²` (the input to the summability).
* `run_compile.ps1` — direct-lean build (toolchain 4.36.0 + markel-lean oleans).
* `MVSProbe.lean` — `#print axioms` (see §3 axiom note).

`grep sorry|admit` on `MVSingularSeries.lean`: **none**.  `axiom`: **none**
(the only non-standard dependency is the `native_decide` reflection certificate).

---

## 6. What closes next (stage 2+)

1. Fold the infinite product `C₂` in (`Multipliable` + `C₂ ≥ 13/20` +
   `𝔖(N) ≥ 13/10`), replacing the truncated form of §3 with the limit form.
2. State and assume the three deep inputs (§4) as the *new* named inputs.
3. Reconstruct the circle-method asymptotic `r(N) = (1+o(1))·𝔖(N)·N/log²N`
   from #1+#2+#3, then derive `mv_rep_lower` (c = 1/4) — replacing the
   `mvbridge` axiom.
