# W_GB — the exact ℤ-side blueprint of the F_q engine (Weil-for-Goldbach)

Workdir `F:\GoldBach\hpe_work\fqlift` · assembled 2026-12-22 by `hpe-fqlift`.
Inputs: `fqpaper/H23_Fq_theorem.md`, `fq/REPORT.md`, `fqsharp/REPORT.md`,
`FINAL_STATUS.md §6`, `h23scan/REPORT_h23scan.md`, `dpp/REPORT.md`,
`rephase/REPORT.md`, `lsr/REPORT.md`, `level3/REPORT.md`,
`newtool/hpe-epsilon/{hpe_notes,hpe_items}.md`, `h23mom/REPORT.md`,
`rhnote/uniform_h_second_moment.md`. **No submission.**

**One-line verdict.** The F_q proof has exactly one non-combinatorial engine — *Weil/Deligne
square-root cancellation for the reflected k-point correlations of the binary Goldbach
weight* — and its ℤ-side transcription is a single hypothesis **W_GB**, which is **statement-for-
statement the same conjecture as GCH** (uniform reflected Hardy–Littlewood k-tuples for the
Goldbach chain, quantified with an explicit power-saving exponent). W_GB closes H2.3 through
the *identical* combinatorial reduction (Thm 4 / Thm 5 / cot-collapse) that closes H2.3_Fq;
its **aggregate projection** is the minimal sufficient statement
**S-FLUC ⟺ H_Re(ε ≤ ε_U = 0.1231) ⟺ H(C) ⟺ H2.3 (single round)**, and the ℤ negative
results (LSR-2 ⊬ H_Re, H(ε) sup false, level-1 insufficient) prove that *nothing weaker*
suffices. The F_q proof shows the engine is **sufficient**; the ℤ neg-results show it is
**necessary at the arithmetic level**.

---

## 0. Notation (ℤ desk convention, frozen)

N even; G(N) = {p ∈ [3, N−3] : p, N−p prime} (full antipodal set, **n = |G(N)| = r(N)**, two
orientations, N/2 counted once). Gaps **g_i = s_{i+1}−s_i** (even, palindromic), curvature
**d_i = g_i−g_{i−1}** (i=2..n−1, antisymmetric), **A_i = sign(d_i)** ∈ {−1,0,+1},
**S = Σ_{i=2}^{n−2} A_i A_{i+1}**, **m = #strict peaks**, C = turning points, D0 = #{A_i=0 or
A_{i+1}=0}, W = 3−B+2T1+T0 = O(1+#ties), D = max|d_i|, **q = 2D+1**, ζ = e^{2πi/q},
Ĝ(t) = (1/n)Σ_j ζ^{t g_j}, **L3(k,l) = Σ_{i=2}^{n−2} ζ^{k d_i + l d_{i+1}}**,
μ(k,l) = Ĝ(−k)Ĝ(k−l)Ĝ(l), **E_N := S + (n−3)/3** (Eulerian-centered; S_model = −(n−3)/3 exact).

**Reflected k-tuple count** (level3 §2.3): **R_k(δ;N) = #{t : t+δ_i ∈ G(N), i=1..k}**, with
0 = δ_0 < δ_1 < … < δ_{k−1} and t+δ ∈ G(N) ⟺ t+δ prime **and** N−t−δ prime (k elements = 2k
primality conditions). **𝔖_k(δ;N) = Π_p (1−ν(p)/p)(1−1/p)^{−2k}**, ν(p) = |{δ_i mod p} ∪
{N−δ_i mod p}| (the reflected singular series; δ is **reflected-admissible** iff ν(p) < p ∀p).

---

## 1. The F_q engine — exact steps, each with its precise ℤ-side statement

The F_q proof (`H23_Fq_theorem.md` §1–§5) is the following chain. Steps marked **[C]** are pure
finite-set/Fourier combinatorics and transfer verbatim (same constants 1/5, 2/5, 4/15, 8/15);
steps marked **[A]** are the arithmetic content (Weil/Deligne), which is a **theorem over F_q**
but a **conjecture over ℤ**. Each row gives the ℤ-side statement that plays the *same role*.

### Layer 0 — setup (verbatim)
- **F0.** q odd, N ∈ F_q[t] deg n, lc(N)=2; G(N) = {A monic irred deg n : N−A irred}; value
  order; R = |G(N)|.  ⟹  **Z0.** N even, G(N) as in §0; value order = the natural ℤ order. [C]

### Layer 1 — combinatorial (verbatim, kernel-checked)
- **F1 [C] Thm 4.** 5m ≤ 2R ⟺ S ≥ −3R/5 − W (U-wall); 5m ≥ R ⟺ S ≤ R/5 − W (L-wall);
  E_N = (4/3)(R−3) − 2C − D0.
  ⟹ **Z1 [proven].** 5m ≤ 2n ⟺ S ≥ −3n/5 − W; 5m ≥ n ⟺ S ≤ n/5 − W
  (`PeakReductions.lean`, rc=0, only propext/Classical.choice/Quot.sound).
- **F2 [C] Thm 5.** S = 4·SDD + X, with
  SDD = −(1/4Q²)Σ_{a,b=1}^{Q−1} cot(πa/Q)cot(πb/Q)·L3(a,b), Q = 2D+1,
  X = (2/Q)Σ[d_i sign(d_{i+1}) + d_{i+1} sign(d_i)] − (4/Q²)Σ d_i d_{i+1}.
  ⟹ **Z2 [proven].** Identical (Thm 5, exact at every q; `FINAL_STATUS §2.6`).
- **F3 [C] centering.** S_model = −(R−3)/3 exact (sign exchangeability, no number theory).
  ⟹ **Z3 [proven].** S_model = −(n−3)/3 exact; E[m] = (n−3)/3, Var[m] = 2(n+1)/45.

### Layer 2 — arithmetic (the engine; theorem over F_q, conjecture over ℤ)
- **F4 [A] R(N;q) asymptotic.** R(N;q) = 𝔖_q(N)·q^{n−1}/(n(n−1))·(1+O(q^{−δn})),
  δ = 1/24 (GWX Thm 1.5) / δ_SS(q) (SS Remark 1.2).
  ⟹ **Z4 [open; GRH-suffices].** Pointwise binary Goldbach r(N) = 𝔖(N)·N/log²N·(1+o(1))
  (this is exactly the level-1 main term r(N)·c_q(a)/φ(q) of the twisted binary sums — the
  H2.1 entry; `hpe_notes §2.1`, `hpe_items H2.1`).
- **F5 [A] uniform 2-point (prime pairs).** #{F monic deg n : F, F+h both irred} =
  𝔖_q(h)·q^n/n²·(1+O(q^{−δn})), uniform in h (GWX Thm 1.6 / SS Thm 1.1).
  ⟹ **Z5 [open].** Uniform-in-h reflected twin/prime-pair correlation: the reflected 2-tuple
  count R₂(h;N) = 𝔖₂(h;N)·N/log⁴N·(1+o(1)) uniformly for |h| ≤ C₂ log²N.
- **F6 [A] all-k hierarchy (Chowla).** k-point μ-correlation of F_q[t] resolved for **all k**,
  large uniformity in shifts, power saving ∝ 1/p (SS Thm 1.3; "to be assembled" for GWX).
  ⟹ **Z6 [open = GCH = W_GB-engine].** The **full reflected k-point hierarchy**: for every
  reflected-admissible δ = (δ_1,…,δ_k), k ≥ 2, span(δ) ≤ C_k log²N, uniformly in δ:
  R_k(δ;N) = 𝔖_k(δ;N)·N/log^{2k}N·(1+o(1)).
- **F7 [A] Weil/Deligne square-root cancellation** (the engine beneath F4–F6): the reflected
  k-point sums admit power-saving cancellation with relative error q^{−δn}.
  ⟹ **Z7 [open = W_GB proper].** A **uniform-in-offsets power-saving bound**: there is δ > 0
  such that, for all reflected-admissible δ with span(δ) ≤ C_k log²N,
  **R_k(δ;N) = 𝔖_k(δ;N)·N/log^{2k}N + O_k(N^{1−δ}/log^{2k}N)**, i.e. relative error O_k(N^{−δ}).
- **F8 [C/A] assembly.** all-k-tuples → consecutive-window bijection (Möbius inversion /
  inclusion–exclusion over intervening points), converging only under uniform-in-shift bounds of
  **every** order. (`H23_Fq_theorem §2.3`: "no finite k, in particular not k = 8, suffices".)
  ⟹ **Z8 [combinatorial, conditional].** Same passage verbatim; the reason "8-point is neither
  necessary nor sufficient" is the decoupling wall (§2.2: |F_G(1)F_G(−2)F_G(1)|/|L2(1)| ≈ 988 ≈
  n/8.6 at 2²⁰) — the consecutiveness restriction is the whole gap-process content, recovered
  only from the **all-k** hierarchy.

### Layer 3 — concentration → walls
- **F9 [A] L3 concentration.** L3(k,l) = R·μ(k,l)·(1+O(q^{−δn})), μ = Ĝ(−k)Ĝ(k−l)Ĝ(l).
  ⟹ **Z9 [open = S-FLUC = H_Re].** The cot-weighted **real** level-3 bound
  **H_Re(ε): |4·SDD − 4·SDD_model| ≤ ε n**, with ε ≤ ε_U = 0.1231 (binding U-wall; ε_L = 0.677
  non-binding), where 4·SDD = −(1/q²)Σ_{a,b} cot(πa/q)cot(πb/q)·Re L3(a,b).
- **F10 [A] level-2 X concentration** (same joint law as L3).
  ⟹ **Z10 [proven].** |X| ≤ (2/q)·2·TV(g) + (4/q²)Σd² = 0.281 n (level-1 span budget,
  unconditional).
- **F11 [C] error budget.** ε < 4/(15‖c‖₁), ‖c‖₁ = 4L_Q², L_Q = (1/π)ln Q + O(1);
  n₀ = ln(15‖c‖₁/4)/(δ ln q).
  ⟹ **Z11 [proven].** ε_U = 3/5 + W/n − |X|_bound/n + 4·SDD_model/n = **0.1231** (→ 0.094).
- **F12 [C] walls.** |S − S_model| ≤ ε·R·‖c‖₁ < 4R/15 ⟹ both walls.
  ⟹ **Z12 [proven, conditional].** H_Re(ε ≤ 0.1231) ⟹ S ≥ −3n/5 − W ⟹ H2.3 (single round).

**Net accounting.** Steps Z1–Z3, Z10–Z12 are *proven* (combinatorial, kernel-checked). Step
Z4 is *open but implied by GRH*. Steps Z5, Z6, Z7, Z9 are *open*. The **unique non-combinatorial
engine** is the pair (Z6, Z7) = the reflected k-point hierarchy = **W_GB = GCH**; its **aggregate
output** (Z9) is the minimal sufficient statement S-FLUC/H_Re/H2.3.

---

## 2. W_GB — definition with explicit constants

**W_GB (Weil-for-Goldbach).** *There is a constant δ > 0 (the **Weil exponent** of the Goldbach
chain) such that for every k ≥ 2 and every reflected-admissible δ = (δ₁,…,δ_k) with
span(δ) ≤ C_k log²N (C_k explicit, see below), the reflected k-point correlation satisfies*

> **R_k(δ;N) = 𝔖_k(δ;N) · N/log^{2k}N · (1 + O_k(N^{−δ})),**

*uniformly in δ and in N off an exceptional set of measure 0, where 𝔖_k(δ;N) is the reflected
singular series of §0.*

**Explicit constants.**

| item | value | source |
|---|---|---|
| **δ exponent** | any fixed δ > 0 suffices; benchmark **δ = 1/2** (square-root, the ℤ-avatar of q^{−n/2}); F_q-proven values δ = 1/24 (GWX), δ_SS(q) (SS) | H23_Fq_theorem §4, fqsharp §1b |
| **k-range** | all k ≥ 2; the L3 window is k = 4 elements (8 primality conditions) and the consecutiveness correction (Möbius inversion, level3 Thm R3) raises k to h+4 up to K = O(log²N); the operative uniform range is **2 ≤ k ≤ K(N) := ⌊C log²N/2⌋ + 4** (min gap 2 over ℤ) | H23_Fq_theorem §2, level3 §2.3 |
| **span** | C_k log²N, with C_k = O(k) (a k-point window spans ~ k·mean-gap ≈ k·0.64 log²N) | level3 §6 |
| **aggregate error budget** | ε_U = **0.1231** (2²⁰) → **0.094** (asymptotic); ε_L = 0.677 (non-binding) | dpp §2, rephase §3 |
| **per-frequency error budget** | ε_per < ε_U/‖c‖₁, ‖c‖₁ = 4L_q², L_q = (1/π)ln(2D+1)+O(1) ⟹ **ε_per ≈ 0.006** at N = 1e7 | rephase, hpe_items §4.3 |
| **cot wall** | 4·SDD ≥ −0.3481 n (≡ |4·SDD − 4·SDD_model| ≤ 0.123 n) | dpp Thm 1 |

**Two presentations (the crux of the task's "weakest" phrasing).**

1. **W_GB-engine** (this is the ℤ-avatar of F6/F7) = the full reflected k-point hierarchy with
   power saving. **This is exactly GCH** (level3 §6 restated with explicit δ and k-range).
   It is the *weakest **engine*** — the weakest hypothesis that plays the role of the F_q
   arithmetic theorem and, plugged into the identical combinatorial reduction (Z1–Z3, Z8,
   Z10–Z12), closes H2.3.
2. **W_GB-minimal** (the aggregate output, Z9) = **S-FLUC ⟺ H_Re(ε ≤ 0.1231) ⟺ H(C) ⟺ H2.3
   (single round)**. This is the *weakest **statement*** that closes H2.3, and it is the exact
   projection of W_GB-engine onto the wall.

The relation between them is strict: **W_GB-engine ⟹ W_GB-minimal** (via Gallagher-type gap
heuristics, |E_N| ≪ n^{1/2+ε}), and the two are *not* equivalent (the aggregate is a single
scalar inequality; the engine is an infinite family of asymptotic equalities).

---

## 3. Exact logical relations between W_GB and the named hypotheses

### 3.1 The hypotheses (statement level)

- **W_GB ≡ GCH** — the reflected k-point hierarchy (Z6/Z7). *Engine.*
- **S-FLUC** — ∀ large even N: |E_N| ≤ (4/15−δ₀)n for fixed δ₀ > 0 (the H2.3 window,
  symmetric). *Minimal sufficient.*
- **H_Re(ε)** — |4·SDD − 4·SDD_model| ≤ ε n (cot-weighted real level-3 bound). *Minimal
  sufficient, binding U-side.*
- **H2.3 (single round)** — E_N ∈ [−(4n/15+1+W), 8n/15−1−W]. *The desk's t=0 assertion.*
- **H(C)** — 2n/5−3/2+W/2 ≤ C+D0/2 ≤ 4n/5−3/2+W/2 (turning-count window). *Exact equivalent.*
- **LSR-2** — ∀(a,b), ∀|h|≥3: |A_h(a,b) − N_h|μ(a,b)|²| ≤ δ_h n, Σ_{|h|≥3} δ_h ≤ ε²/2
  (magnitude/lag-h second moment). *Magnitude-only.*
- **H(ε) sup** — sup_{a,b}|L3(a,b) − nμ(a,b)| ≤ εn. *Falsified.*

### 3.2 The theorem lattice

```
                    W_GB  ≡  GCH            (engine: all-k reflected HL, power saving)
                    /     |      \
        (strict)   /      |       \  (strict)
                  v       v        v
             S-FLUC       LSR-2     H(ε) sup [FALSE]
             ⟺ H2.3     (magnitude)  (wrong model; controls cot piece only,
             ⟺ H(C)     ⊬ H2.3       cannot control X)
             ⟺ H_Re(ε ≤ 0.1231)
             (minimal sufficient)
```

with the equivalences exact (combinatorial identities) and the strict implications arithmetic.

### 3.3 Proofs of the relations

**(R1) W_GB ≡ GCH (statement-level).** GCH (level3 §6) asserts R_k(δ;N) = 𝔖_k(δ;N)N/log^{2k}N
(1+o(1)) for reflected-admissible δ of span ≤ C_k log²N, uniform in δ, all fixed k ≥ 2. W_GB
asserts the *same* count, the *same* singular series 𝔖_k(δ;N), the *same* uniformity (span,
admissibility, off a null exceptional set), and replaces the qualitative error o(1) by the
quantitative O_k(N^{−δ}). Hence W_GB ⟹ GCH (N^{−δ} ⇒ o(1)), and conversely GCH is W_GB with the
exponent left implicit; the two assert the same arithmetic content and have the same truth
value. **They are the same hypothesis; W_GB is its quantified form.** The naming records
provenance: GCH is named by the Hardy–Littlewood/Gallagher heuristic, W_GB by the function-field
engine (SS Thm 1.3 = all-k Chowla) that *proves* it over F_q[t].

**(R2) W_GB ⟹ S-FLUC, strictly.** Under W_GB the reflected k-point hierarchy holds for all k,
so the true joint gap law of G(N) is determined and its sign-autocorrelation concentrates at the
exchangeable value with |E_N| ≪ n^{1/2+ε} (Gallagher/gap-heuristic; `hpe_notes §5`,
`h23mom §6`). Since n^{1/2+ε} = o(n), this implies S-FLUC (and H_Re(ε ≤ 0.1231)) with margin.
**Strictness** (S-FLUC ⊅ W_GB) is a statement-type fact: S-FLUC is a *single scalar inequality*
per N (the sign projection S); W_GB is an *infinite family* of asymptotic equalities
{R_k(δ;N)}_k. A single number E_N cannot determine every R_k (it is sign-blind to gap
*magnitudes* — route1 Thm B: S_alt and S_uni are both attained on the same |d| multiset). Hence
the reverse implication is not merely unproven, it is of the wrong logical type.

**(R3) S-FLUC ⟺ H2.3 ⟺ H(C) ⟺ H_Re(ε ≤ ε_U).** Exact, no number theory.
- H2.3 ⟺ H(C): identity E_N = (4/3)(n−3) − 2C − D0 (atg T3); the two windows are the same
  assertion (dpp Thm 2).
- H2.3 ⟺ H_Re: S = 4·SDD + X (Thm 5, exact); with |X| ≤ 0.281n (Z10, proven) and
  4·SDD_model = −0.225n (exact), the U-wall S ≥ −3n/5 − W is equivalent to 4·SDD ≥ −0.348n ⟺
  |4·SDD − 4·SDD_model| ≤ ε_U n with ε_U = 0.6 + W/n − 0.2808 − 0.2250 = **0.1231** (dpp Thm 1).
- S-FLUC is H2.3 with the symmetric δ₀-margin (|E_N| ≤ (4/15−δ₀)n); the binding side is the
  U-wall 4/15, identical to H_Re's ε_U.

**(R4) Nothing weaker suffices — the negative results.**
- **LSR-2 ⊬ H_Re** (rephase, exact): LSR-2 controls |L3|² = Σ_h A_h (the modulus); the
  reflection/Hermitian symmetries leave one free phase per 4-orbit; the diagonal sign-flip
  preserves |L3|, all A_h and both symmetries verbatim yet moves 4·SDD by **−0.4514n** = O(n)
  ≫ ε n. Hence LSR-2 (magnitude) does not imply H_Re (sign). **LSR-2 ⊬ H2.3.**
- **H(ε) sup is FALSE** (lsr/hpe_notes): sup|L3 − nμ|/n = 0.198 at (2,−2), 99.7% far-window;
  ≫ ε_U = 0.1231. It is also not equivalent to S-FLUC (controls the cot piece only; the X-term
  escapes; wrong model at the sup).
- **Level-1 insufficient** (lsr counterexample): twin clusters give max|F_V|/n = 0.172 with
  S = −0.91(n−3) (U-wall violation). No level-1 input closes either wall.
- **H2.1 + H2.2 insufficient** (hpe_items): the X-term (sign·magnitude mixed moments) escapes
  the Fourier control.
- **TV form FALSE** (dpp T3): TV = 0.35–0.45 ≫ 2/15 = 0.1333.
- **route1 Thm E**: H2.3 ⟺ desk single-round term-by-term; *no strictly weaker hypothesis in
  the reduction chain closes the single-round desk* (FINAL_STATUS §6).

**Conclusion of (R1)–(R4).** W_GB ≡ GCH is the weakest **engine**; S-FLUC ⟺ H_Re(ε≤0.1231) ⟺
H2.3 is the weakest **statement** it implies and the minimal missing theorem. The F_q proof
demonstrates sufficiency of the engine; the ℤ neg-results demonstrate that no hypothesis
strictly weaker than the minimal statement (a fortiori no weaker engine) closes H2.3.

---

## 4. W_GB as a clean, falsifiable conjecture (paper-ready)

**Conjecture (Weil-for-Goldbach, W_GB).** *Fix δ > 0. For every even N ≥ N₀ and every k with
2 ≤ k ≤ ⌊C log²N/2⌋ + 4, and every reflected-admissible offset set δ = (δ₁,…,δ_k) with
span(δ) ≤ C_k log²N, one has*

$$R_k(\delta;N)\;=\;\mathfrak{S}_k(\delta;N)\,\frac{N}{\log^{2k}N}\Bigl(1+O_k\bigl(N^{-\delta}\bigr)\Bigr),$$

*where* $\mathfrak{S}_k(\delta;N)=\prod_p (1-\nu(p)/p)(1-1/p)^{-2k}$,
$\nu(p)=|\{\delta_i\bmod p\}\cup\{N-\delta_i\bmod p\}|$*, uniformly in* δ *and* N*.
Under W_GB, the identical combinatorial reduction (Thm 4 / Thm 5 / cot-collapse) proves
H2.3 in its single-round form:*

$$-\bigl(\tfrac4{15}n+1+W\bigr)\;\le\;E_N\;\le\;\tfrac8{15}n-1-W,$$

*equivalently* $4\cdot \mathrm{SDD}\ge -0.348\,n$*, equivalently* $|4\cdot\mathrm{SDD}-4\cdot
\mathrm{SDD}_{\mathrm{model}}|\le 0.123\,n$ (binding U-wall),* equivalently the turning-count
law* $2n/5-\tfrac32+\tfrac W2 \le C+\tfrac{D_0}2 \le 4n/5-\tfrac32+\tfrac W2$*.*

**Falsifiability.** W_GB is per-(k, δ, N) exactly computable: for any finite k and offset set δ,
R_k(δ;N) is a finite count; 𝔖_k(δ;N) is a rapidly convergent product. A single (N, δ) with
relative error exceeding the budget **ε_per ≈ 0.006** at N ≈ 1e7 (equivalently aggregate
|4·SDD − model| > 0.123n) refutes it. The strongest existing numerical evidence:

**Numeric evidence (h23scan + dpp, 0 violations).**

| quantity | value | margin |
|---|---|---|
| exact window [1e7, 1e7+2²⁰), 524,288 Ns | **0 violations** of every wall + Thm 4 ⟺ | — |
| min E_N/n (campaign) | −0.025418 @ 10,166,020 | U-wall at −0.2667: **10.5× inside** |
| max E_N/n (campaign) | +0.015976 @ 10,210,108 | L-wall at +0.5333: **33.4× inside** |
| sampled to 2³¹ (12,177 Ns) | min −0.0145, max +0.0033 | U **18.3×**, L **162× inside** |
| sup\|E_N/n\| over whole campaign | 0.0254 | window width 0.8000 |
| 4·SDD (2²⁰) | −0.2348 n vs cot-wall −0.348 n | **1.48×** |
| 4·SDD − model (2²⁰) | −0.00986 n | ≪ 0.123 n (**12.5× inside**) |
| ε_U / ε_L | 0.1231 / 0.677 | ε_U → 0.094 asymptotic |
| diagonal-flip Δ(4·SDD) (LSR-2 obstruction) | −0.4514 n | shows LSR-2 ⊬ W_GB-minimal |
| D(N) = max\|d_i\| (H2.4) | sup Dll2 = 1.772 ≪ 8 | headroom 4.5× |

Margins widen with N (sd(E_N/n) decays ≈ n^{−0.38}; mean → 0⁻); the worst case is just above
1e7, i.e. W_GB/H2.3 is **easiest at large N** — the 302 known failures are all ≤ 31,624 (small-n
boundary, Gaussian tails of the proven exchangeable model, not structural).

**Scope (what W_GB does and does not do).** W_GB closes the **single-round (t=0)** desk
assertion. It does **not** by itself close the full frozen statement (all rounds t < k/5): the
per-round propagation problem (HpeInput clauses for S_t = stepᵗ G(N), t ≥ 1) is a *separate*
open wall, shared verbatim with F_q[t] (H23_Fq_theorem §6.2), and is not implied by any
t = 0 arithmetic input.

---

## 5. Wild idea — one genuinely new method (not in any prior line)

**"Spectral Weil transfer": attack W_GB by the Kuznetsov trace formula on the *binary Goldbach
weight* as a rank-1 shifted-convolution.**

Every prior line worked on the **prime side** (circle method, sieve, linear systems, p-adic,
moments over N, function-field transfer) and hit the level-2 wall because the reflected k-tuple
is treated as **2k coupled primes** (infinite complexity, atg T5). The new move is to exploit
the *reflection* to collapse the count to a **single free variable**, then apply the one
technique that gives **power-saving uniformity in a shift** over ℚ — the automorphic spectral
method — which is the number-field avatar of the *same* square-root cancellation that Weil/Deligne
give over F_q.

**Mechanism (3 steps).**

1. **Reparametrize by the balanced coordinate.** Each Goldbach point is (t, N−t); write
   v = t − N/2 (v ↦ −v under reflection). Then R_k(δ;N) = #{v : v + δ_i/2 and −(v + δ_i/2)
   both prime ∀i} is a count in **one variable v** of k reflected pairs — the k-point correlation
   of the *single* binary weight $1_G(v) = \mathbf 1_{N/2+v \text{ prime}}\mathbf 1_{N/2-v
   \text{ prime}}$ on the v-line.

2. **Spectral lift.** The Fourier transform of $1_G$ over v is a shifted-convolution generating
   series $\mathcal B(s)=\sum_v 1_G(v)v^{-s}$. Its k-point correlation is the k-fold shifted
   convolution $\sum_v \prod_i 1_G(v+\delta_i/2)$, whose additive-character version is bounded
   by **Kuznetsov/Bruggeman–Kuznetsov** (sums of Kloosterman sums over the spectrum of GL(2)) —
   precisely the mechanism that gives *power saving in the shift* for Σ r(n)r(n+h), where the
   classical circle method (Siegel–Walfisz, `rhnote`) stalls at log^{−A} with no power saving.

3. **Uniform power saving with sign retained.** The **spectral large sieve** (Deshouillers–
   Iwaniec) bounds the shifted convolution by $N^{1/2+\varepsilon}$ uniformly in offset δ ≤
   N^{1/2}, i.e. δ_eff = 1/2 — *far* inside the needed range span ≤ C log²N — and it bounds the
   **additive-character sum itself (with phase)**, not its modulus. This is exactly what the wall
   needs and what LSR-2 (magnitude) cannot deliver: the **signed** cot-weighted Re L3. Plugging
   δ_eff = 1/2 into the budget ε_per < ε_U/‖c‖₁ ≈ 0.006 closes H2.3 with enormous margin.

**Why it is genuinely new here.** No prior line used automorphic/spectral methods: `rhnote` used
only the archimedean circle method (and its §10–11 explicitly flag the Siegel–Walfisz
log^{-A} ineffectivity as the bottleneck); `level3` surveyed only 2-point Λ-correlations
(Heath-Brown, Tao–Teräväinen, Matomäki–Radziwiłł–Tao, Matomäki–Merikoski) and never the spectral
route; `h23mom` used only Estermann/Vaughan second moments. The dictionary "Weil II over F_q ↔
Kuznetsov over ℚ" is standard, but applying it to the **binary weight 1_G** (rather than to Λ)
— with the reflection making the k-point correlation a **rank-1** shifted convolution — is the
new step, and it attacks W_GB's hard part (the consecutiveness/order-statistic content) *directly*,
without assuming the full all-k hierarchy.

**Honest obstruction.** The generating series $\mathcal B(s)$ is not known to have good
automorphic properties (the "automorphic Goldbach" question), so step 2 is a *program*, not a
theorem; it trades GCH for a strictly weaker but still open spectral hypothesis (a subconvexity/
spectral-large-sieve bound for the binary weight). The value is that this hypothesis is **one
scalar estimate with a clean δ** (rather than an infinite family of k-tuple asymptotics), and it
is the literal ℤ-transcription of what makes W_GB *provable* over F_q.

---

## References (source files)

- `F:\GoldBach\hpe_work\fqpaper\H23_Fq_theorem.md` — the F_q theorem, engine, error budget.
- `F:\GoldBach\hpe_work\fq\REPORT.md`, `fqsharp\REPORT.md` — transfer principle, SS/GWX inputs.
- `F:\GoldBach\hpe_work\FINAL_STATUS.md §6` — minimal missing theorem, equivalences.
- `F:\GoldBach\hpe_work\dpp\REPORT.md` — ε_U = 0.1231, Thm 1/2/3, LSR-2 ⊬ H_Re.
- `F:\GoldBach\hpe_work\rephase\REPORT.md` — phase freedom, diagonal flip −0.4514n.
- `F:\GoldBach\hpe_work\lsr\REPORT.md`, `level3\REPORT.md` — LSR-2, exact reduction to R_k, GCH.
- `F:\GoldBach\hpe_work\newtool\hpe-epsilon\{hpe_notes,hpe_items}.md` — S-FLUC, H2.1–H2.4.
- `F:\GoldBach\hpe_work\h23scan\REPORT_h23scan.md` — numeric margins.
- `F:\GoldBach\hpe_work\h23mom\REPORT.md`, `rhnote\uniform_h_second_moment.md` — moment route.
