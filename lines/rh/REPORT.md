# The clean 4-prime binary correlation — uniform in the shift

**Object.** For `r(n) = #{ (p₁,p₂) primes : p₁+p₂ = n }` (ordered pairs), prove
```
Σ_{n≤X} r(n)r(n+h) = 𝔖(h) · X³/log⁴X · (1+o(1)),   uniformly in even h ≤ X^{1−ε}.
```
`r(n)r(n+h)` is a 4-prime object: one linear relation `p₁+p₂ = p₃+p₄+h` plus one
summation over `n ≤ X`. This is the *easy* (unconditional, 4-variable) regime of the
circle method, not the binary Goldbach problem itself.

---

## Verdict

**provable-today-by-standard-circle-method.** Every ingredient is classical
(Vinogradov 1937 minor-arc bound + Siegel–Walfisz on major arcs), and the
uniformity in `h ≤ X^{1−ε}` is free:

* on minor arcs the shift enters only as `e(−βh)`, and `|e(−βh)| = 1` kills it;
* on major arcs it enters only through the singular series, which is **absolutely
  and uniformly convergent** (local factors `1 + O(p⁻³)`), so `𝔖(h) ≍ 1` uniformly.

**Status vs. literature.** The `h = 0` case is Estermann (1938) (used there to prove
"almost all even integers are sums of two primes"); the fixed-`h` case is a standard
circle-method computation in Hua (1965) and Vaughan (1997). The **uniform-in-`h`**
statement is folklore: I did *not* locate a paper that states it verbatim with
`h ≤ X^{1−ε}`, but it is an immediate corollary of the standard proof, with no new
input. It should be written down (a 3–4 page note), not treated as open.

> **Correction to the brief.** "Fujii 1991, *On the correlations of the
> representation of integers as sums of two primes*" is a conflation. The Fujii 1991
> papers are **"An additive problem of prime numbers" I/II/III** (Acta Arith. 58
> (1991) 173–179; Proc. Japan Acad. Ser. A 67 (1991) 248–252 and 278–283), and they
> compute the **level-1 moment** `Σ_{n≤N} ψ₂(n)` (average number of Goldbach
> representations), whose error term couples to the zeta zeros — a *harder*
> first-moment problem, distinct from this second-moment correlation. The shifted
> second moment `Σ r(n)r(n+h)` is the clean 4-prime object.

---

## Theorem (complete statement)

Fix `ε > 0`. Let `S(α) = Σ_{p≤X} e(αp)`, `r(n) = ∫₀¹ S(α)² e(−αn) dα` (ordered
representations). Uniformly for even `h` with `2 ≤ h ≤ X^{1−ε}`,

```
Σ_{n≤X} r(n)r(n+h)  =  𝔖(h) · X³/log⁴X · (1 + O_A(log^{-A} X))     (any fixed A > 0)
                    =  𝔖(h) · X³/log⁴X · (1 + o(1)).
```

The constant is explicit. The **4-prime singular series** is
```
𝔖(h) = (1/3) · 2 · ∏_{p>2, p∤h} (1 − 1/(p−1)⁴) · ∏_{p>2, p|h} (1 + 1/(p−1)³),
```
where the `1/3` is the archimedean singular integral (the `Σ_{n≤X} n(n+h)` box) and
the `2` is the `p = 2` local factor. Equivalently, in Ramanujan-sum form,
```
𝔖(h) = (1/3) · 2 · Σ_{d≥1, d odd, squarefree}  ∏_{p|d} b_p(h),
        b_p(h) = −1/(p−1)⁴  (p∤h),   b_p(h) = +1/(p−1)³  (p|h).
```
In the major-arc normalization this is literally `𝔖⁰(h) = Σ_q (μ(q)/φ(q))⁴ c_q(h)`
up to the archimedean `1/3`, with `c_q(h) = Σ_{(a,q)=1} e(ah/q)` the Ramanujan sum.

**Uniformity of the singular series.** `𝔖⁰(h) = 2·𝔖_∞·g(h)` with `𝔖_∞ =
∏_{p>2}(1−1/(p−1)⁴) > 0` and `g(h) = ∏_{p|h,p>2}(1+O(p⁻³)) = 1+O(Σ_{p|h}p⁻³)`, so
`𝔖(h) ≍ 1` uniformly in `h`, and indeed `𝔖(h)/𝔖(2^k) → 1` as the odd part of `h`
grows. (Contrast the *binary* singular series `𝔖₂(n) = 2C₂∏_{p|n,p>2}(p−1)/(p−2)`,
which grows like `log log n`; the `(p−1)/(p−2)` factors cancel in the correlation.)

---

## Proof sketch

**0. Circle-method identity.** Orthogonality gives `r(n) = ∫₀¹ S(α)² e(−αn)dα`, hence
```
Σ_{n≤X} r(n)r(n+h) = ∬_{[0,1]²} S(α)² S(β)² K(α+β) e(−βh) dα dβ,
                     K(γ) = Σ_{n≤X} e(γn).
```
(The trivial edge case: the cutoff `p₃,p₄ ≤ X` vs. the natural `p₃+p₄ ≤ X+h` costs
only `O(h X²/log³X) = o(X³/log⁴X)`, negligible.)

**1. Major arcs.** `Q = log^A X`, `τ = X log^{-A} X`,
`𝔐 = ∪_{q≤Q} ∪_{(a,q)=1} { |α − a/q| ≤ 1/(qτ) }`, `𝔪 = [0,1]∖𝔐`.

**2. Major-arc approximation.** For `α = a/q + η ∈ 𝔐`, Siegel–Walfisz gives
`S(α) = (μ(q)/φ(q))·T(η) + O(X log^{-A}X)` with `T(η) = Σ_{m≤X} e(ηm)`. Substituting
into the double integral, `K(α+β)` forces `α+β` near an integer, hence `q₁=q₂=q`,
`a₂ ≡ −a₁ (mod q)`; the phase `e(−βh) → e(a₁h/q)`, and summing over `(a₁,q)=1`
produces the Ramanujan sum `c_q(h)`. The `q`-sum is the singular series `𝔖⁰(h)`;
the `T(η)` integrals give the archimedean singular integral `1/3` and the four
`log⁻¹` (one per prime) — i.e. `X³/log⁴X`. **Uniformity in `h`:** only `c_q(h)`
depends on `h`, and the series `Σ_q (μ(q)/φ(q))⁴ c_q(h)` is absolutely convergent
uniformly because `|c_q(h)| ≤ gcd(q,h)` and `gcd(q,h)(μ(q)/φ(q))⁴ ≤ ∏_{p|q} p/(p−1)⁴`,
whose sum over squarefree `q` is `∏_p (1+p/(p−1)⁴) < ∞`. Truncation at `Q=log^A X`
costs `O(log^{-A} X)` uniformly in `h`.

**3. Minor arcs.** Vinogradov: `sup_{α∈𝔪}|S(α)| ≪ X log^{-B} X`, `B = B(A)`.
The phase is inert: `|e(−βh)| = 1`. Then
```
|minor| ≤ sup_𝔪|S| · (∫|S|²)^{1/2} · ( ∫ (∫|S(β)|²|K(α+β)| dβ)² dα )^{1/2}
       ≪ (X log^{-B}X) · (X/log X)^{1/2} · (X³/log²X)^{1/2}
       = O(X³ log^{-A} X),
```
using only Parseval `∫|S|² = π(X) ≪ X/log X` and `∫|K|² = X`. (No Hua `L⁴` bound is
needed — `∫|S|⁴ ≍ X³/log⁴X` is *itself* the main term, not a saving.) All estimates
are independent of `h`.

**4. Combine.** Major arcs give `𝔖(h)X³/log⁴X·(1+O(log^{-A}X))`, minor arcs give
`O(X³log^{-A}X)`; both uniform in `h ≤ X^{1−ε}`. ∎

---

## Best provable error term

`O_A(X³ log^{-A} X)` for any fixed `A > 0`, **uniform in `2 ≤ h ≤ X^{1−ε}`**.
The brief's `O(X³/log⁵X)` is a valid (conservative) special case. The two sources of
the error — the singular-series truncation at `Q = log^A X` and the Vinogradov
minor-arc sup bound — both yield arbitrary powers of `log X`; neither depends on `h`.
There is no genuine `h`-dependent loss anywhere, because (i) `|e(−βh)| = 1` and
(ii) `𝔖(h)` is uniformly absolutely convergent.

---

## Where the argument is standard (exact pointers)

* **Estermann 1938** — T. Estermann, *On Goldbach's problem: proof that almost all
  even positive integers are sums of two primes*, Proc. London Math. Soc. (2) **44**
  (1938) 307–314, [DOI 10.1112/plms/s2-44.4.307](https://doi.org/10.1112/plms/s2-44.4.307).
  Contains the `h = 0` second moment `Σ r(n)² ≍ X³/log⁴X` (via Cauchy–Schwarz against
  the first moment, it yields almost-all Goldbach).
* **Hua 1965** — L. K. Hua, *Additive Theory of Prime Numbers*, Transl. Math. Monogr.
  13, AMS, 1965 (the mean-value / second-moment treatment of `S(α)`).
* **Vaughan 1997** — R. C. Vaughan, *The Hardy–Littlewood Method*, 2nd ed., Cambridge
  Tracts in Math. 125, 1997 (§3: major-arc approximation and the minor-arc
  sup bound for `S(α)` used verbatim above).
* **Fujii 1991** — A. Fujii, *An additive problem of prime numbers* I/II/III, Acta
  Arith. 58 (1991) 173–179; Proc. Japan Acad. Ser. A 67 (1991) 248–252, 278–283.
  (Level-1 moment; adjacent, not the second moment.)
* **Languasco–Perelli 1996** — *A pair correlation hypothesis and the exceptional set
  in Goldbach's problem*, Mathematika 43 (1996) 349–361,
  [DOI 10.1112/S0025579300011827](https://doi.org/10.1112/S0025579300011827).
  (Uses `r(n)` correlation-type sums; closest modern locus of the shifted object.)
* **Goldston–Suriajaya 2021** — *On an average Goldbach representation formula of
  Fujii*, [arXiv:2110.14250](https://arxiv.org/abs/2110.14250). (Confirms the Fujii
  1991 citations; documents the level-1 landscape.)

**Negative finding:** no arXiv / OpenAlex / web hit states the *uniform-in-`h`*
second-moment asymptotic `Σ r(n)r(n+h) = 𝔖(h)X³/log⁴X(1+o(1))` for `h ≤ X^{1−ε}`
as a named theorem. It is a standard corollary; a short self-contained write-up
(sections 0–4 above) is the appropriate deliverable, not a new theory.
