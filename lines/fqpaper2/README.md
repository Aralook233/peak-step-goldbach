# H2.3 over function fields — paper (`main.tex`)

A publication-quality LaTeX draft (arXiv style, self-contained, **no submission**) on the
function-field analogue of the local-maxima ("H2.3") problem for Goldbach representations.

**Title:** *Local maxima of gaps between Goldbach representations over $\mathbb F_q[t]$*

**File:** [`main.tex`](main.tex) — a single self-contained, buildable file.

---

## Build

```
pdflatex main.tex
pdflatex main.tex      # second pass for TOC/reference resolution
```

Requires only standard packages: `amsmath`, `amssymb`, `amsthm`, `mathtools`,
`geometry`, `booktabs`, `hyperref`. No custom `.sty`, no bibliography tool (the
bibliography is inline `thebibliography`). Compiles with TeX Live / MiKTeX.

---

## What the paper proves (and what it does not)

### Theorem A (single round, t = 0) — provable in two regimes

For **q odd**, with `G(N) = {A monic irred. deg n : N − A irred.}`, `lc(N)=2`,
`R = |G(N)|`, `m = # local maxima` of the value-gap sequence:

```
5m ≥ R   and   5m ≤ 2R
```

for all `n ≥ n₀(q)`, with the **same constants 1/5, 2/5, 4/15, 8/15** as the integer
statement. The two regimes and their inputs:

| regime | q-range | arithmetic input | k-point input | status of L3 input |
|---|---|---|---|---|
| **GWX** (Gou–Wang–Xu, arXiv:2611.18825) | q odd, q > 10²⁰⁰ (incl. q=p) | Thm 1.5 Goldbach, Thm 1.6 prime pairs, δ=1/24 | k=2 only | **to be assembled** (ratios method) |
| **SS** (Sawin–Shusterman, arXiv:1808.04001) | q=p^k odd, q > 685090·p² | Thm 1.1 twin, Rem. 1.2 Goldbach | **all k** (Thm 1.3 Chowla) | **provided** |

Error budget (binding upper-wall margin 4R/15 ≈ 0.2667R):

```
n₀ = ⌈ ln(15‖c‖₁/4) / (δ ln q) ⌉ ,   ‖c‖₁ = 4 L_Q² ,  L_Q = (1/π) ln Q + O(1)
```

* GWX, q=10²⁰⁰, δ=1/24: **n₀ ≈ 0.66 < 3** → holds for all n ≥ 3 with enormous margin
  (q^{−n/24}‖c‖₁ ≈ 1.4×10⁻¹⁹ at n=3).
* SS, q=3¹⁵, δ=δ_SS(q): n₀ = 0.365 / δ_SS(q) (finite, effectively O(1) per covered q).

### Not proven (open, explicitly scoped)

* **Theorem B (frozen, all rounds t < (1+n)/5):** open in *both* regimes. The per-round
  propagation problem reappears in 𝔽_q[t] verbatim; the arithmetic input concerns G(N)
  only, not stepᵗ(G(N)). Witness [2,4,2,2,12,2,…] transfers verbatim (round-0 valid,
  round-1 upper-fail).
* **Small q (q ≤ 10²⁰⁰, incl. q=3,5, all prime q=p<10²⁰⁰):** open. Bender–Pollack
  (arXiv:0912.1702) only reaches q ≫ n (super-exponential); Deligne/Weil/Chebotarev give
  square-root cancellation in q only with super-polynomial-in-n constants (cover genus
  ~ n!/2^{n²}). This is the function-field mirror of open ℤ binary Goldbach.

---

## Structure of `main.tex`

| § | content |
|---|---|
| Abstract + TOC | |
| 1 | Introduction: Goldbach over 𝔽_q[t], the local-maxima problem, transfer principle (3 layers), main results (Thm A provable / Thm B target / small-q open) |
| 2 | Setup: SYM convention, value order, gaps/curvature/signs, m, m_v, C, S, B, T₀/T₁/D₀, W, step operator, frozen statement |
| 3 | **Combinatorial layer, self-contained**: exact identities (Lemma 3.1 balance, Lemma 3.2 S), Thm 3.3 (walls ⟺ S-autocorrelation, exact W-form), Lemma 3.4 (exchangeable centering S_model = −(R−3)/3), Lemma 3.5 (discrete sawtooth kernel, full proof), Thm 3.6 (cot-collapse S = Σ c_{k,l} L3(k,l) + X), Lemma 3.7 (‖c‖₁ = 4L_Q²) |
| 4 | Arithmetic engine: L3 as a 4-consecutive / 8-irreducibility window; the all-k requirement (not k=8); GWX / SS / Bender–Pollack inputs; singular series; Hypothesis A (all-k correlation input) + status |
| 5 | Concentration: error propagation (Prop 5.1), exact budget (Thm 5.2, n₀ formula), verification in both regimes |
| 6 | Theorem A (single round) + proof; Theorem B (frozen, target) |
| 7 | Numerics: exhaustive q=3 table (degrees 5–9), q=5; convergence S/R→−1/3, m/R→1/3; q=3 "gaps divisible by 3" |
| 8 | Discussion: small-q gap, t-iteration propagation, summary |
| Ref | Sawin–Shusterman, Gou–Wang–Xu, Bender–Pollack, Bary-Soroker, Entin, Carmon, Effinger–Hayes, H2.3 project |

---

## Sources (inputs to this writeup)

* `..\fqpaper\H23_Fq_theorem.md` — the assembled theorem (single-round provable in both
  regimes; constants; n₀≈0.66; k-point input split; t-iteration open).
* `..\fq\REPORT.md` — setup, transfer principle, q=3 exhaustive numerics.
* `..\fqsharp\REPORT.md` — sharp fixed-q inputs (GWX 2611.18825, SS 1808.04001,
  Bender–Pollack 0912.1702).
* `..\FINAL_STATUS.md` §2.5–2.6, §3.3 — the ℤ kernel combinatorial layer (Thm 4/5 exact
  identities, W-form, propagation witness), from which the self-contained proofs here are
  re-derived in the 𝔽_q[t] setting.

---

*No submission. This is a working draft assembled from internal reports; all combinatorial
identities are re-proved from scratch in §3, and all arithmetic inputs are quoted from the
cited arXiv preprints.*
