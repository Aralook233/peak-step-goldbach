# H2.3_Fq — the complete theorem for large fixed q (function-field analogue of L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\fqpaper` · assembled 2026-12-22 from
`fq/REPORT.md` (setup, transfer principle, Thm 4/5 collapse) and
`fqsharp/REPORT.md` (sharp fixed-q inputs: Gou–Wang–Xu 2611.18825, Sawin–Shusterman 1808.04001).

**VERDICT (one line).** The **single-round (t = 0)** H2.3_Fq is provable today for every
q in the two covered regimes — GWX (q odd, q > 10²⁰⁰, including prime fields) and SS
(q = p^k odd, q > 685090 p²) — **modulo assembling the k-point correlation input**, with
SS supplying the input literally (all-k Chowla) and GWX supplying only the 2-point input
(the k ≥ 3 correlation must be derived from their method). The **full frozen statement
(all rounds t < (1+n)/5) is NOT proven** in either world: the per-round propagation problem
reappears in F_q[t] verbatim and is **not** given for free by function-field arithmetic.
Small q (≤ 10²⁰⁰, incl. the experimental q = 3, 5) is **not covered** and is the exact
function-field mirror of the open ℤ binary Goldbach / Hardy–Littlewood / twin-prime wall.

---

## 0. Setup (SYM convention, verbatim from fq/REPORT §1)

Fix **q odd**, a finite field F_q. Let N ∈ F_q[t] be of degree n with **leading coefficient
lc(N) = 2** (the symmetric convention; A ↦ N − A is then a genuine involution). Define

  G(N) := { A monic irreducible, deg A = n : N − A is irreducible (deg n) },  R := |G(N)|.

Order G(N) by the base-q **value** v(A) = Σ_i a_i q^i (degree, then lex). Write
A_1 < … < A_R, gaps **g_i = v(A_{i+1}) − v(A_i)** (1 ≤ i ≤ R−1), curvature
**d_i = g_i − g_{i−1}** (2 ≤ i ≤ R−1), sign **A_i = sign(d_i)**, and

  m  = # strict peaks = #{i ∈ [2,R−2] : d_i > 0 > d_{i+1}},
  m_v = # valleys,  C = m + m_v = # turning points,
  **S = Σ_{i=2}^{R−2} A_i A_{i+1}**  (sign autocorrelation),
  B = A_2 − A_{R−1},  T1/T0/D0 = tie-adjacency counts,  **W = 3 − B + 2T1 + T0 = O(1 + #ties)**.

The **step operator** is defined verbatim (pure finite-set combinatorics):
step(S) = { s_i : i ∈ [2, n−2], g_i > g_{i−1} and g_i > g_{i+1} };  |step(G(N))| = m.

> **Notation clash resolved.** The field size is **q**; the Fourier modulus in the cot-collapse
> below is **Q := 2D + 1**, D = max|d_i| (the "information modulus"). They are unrelated;
> D is a *value*-space quantity of size ≈ q·n², so Q ≫ q.

---

## 1. Combinatorial layer — transfers **verbatim** (zero number theory)

This is the entire content of Thm 4 / Thm 5 of the ℤ proof (FINAL_STATUS §2.5–2.6,
newtool/REPORT); it is pure finite-set + Fourier on an abstract gap list and transfers to
F_q[t] with the **same constants 1/5, 2/5, 4/15, 8/15**.

**Theorem 4 (walls ⟺ sign autocorrelation; exact, ties included).**
  5m ≤ 2R  ⟺  S ≥ −3R/5 − W   (U-wall)
  5m ≥ R   ⟺  S ≤  R/5 − W    (L-wall).
In centered form, **E_N := S + (R−3)/3 = (4/3)(R−3) − 2C − D0**, and the single-round
(t=0) desk assertion is exactly
  **−(4R/15 + 1 + W) ≤ E_N ≤ 8R/15 − 1 − W.**

**Theorem 5 (cot-collapse; exact at every Q).** With D_Q(x) := (1/(2Q))Σ_{a=1}^{Q−1}
cot(πa/Q) sin(2πax/Q) = sign(x)/2 − x/Q for |x| < Q, and the level-3 exponential sum
  **L3(k,l) := Σ_{i=2}^{R−2} ζ^{k d_i + l d_{i+1}}**,  ζ = e^{2πi/Q},
one has the exact identity
  S = 4·SDD + X,  SDD = Σ_i D_Q(d_i)D_Q(d_{i+1}) = −(1/4Q²)Σ_{a,b=1}^{Q−1} cot(πa/Q)cot(πb/Q)·L3(a,b),
  X = (2/Q)Σ_i[d_i sign(d_{i+1}) + d_{i+1} sign(d_i)] − (4/Q²)Σ_i d_i d_{i+1}.
Equivalently  **S = Σ_{k,l} c_{k,l} L3(k,l) + X**,  c_{k,l} = −(1/Q²) cot(πk/Q) cot(πl/Q),
with L¹-norm  **‖c‖₁ = Σ|c_{k,l}| = 4 L_Q²**,  L_Q := (1/2Q)Σ|cot(πa/Q)| = (1/π)ln Q + O(1).

**The exchangeable-model centering is exact** (sign exchangeability, no number theory):
  S_model := −(R−3)/3,  with E[m] = (R−3)/3 and Var[m] = 2(R+1)/45 on the model
  (kernel-checked in the ℤ project; the count of the U-wall is √(R/10) standard deviations
  above the model mean).

Consequence: the **only** non-combinatorial input needed to close both walls at t = 0 is
  |S − S_model| ≤ ε R  with ε < 4/15  (U-wall, the binding side; the L-wall needs only ε < 8/15).
The L-wall margin is 8R/15 ≈ 0.533R; the **U-wall margin is 4R/15 ≈ 0.2667R** and is binding.

---

## 2. What L3 needs — the precise correlation order (the crux)

**2.1 The window.** Telescoping d_i = s_{i+1} − 2s_i + s_{i−1} gives
  k d_i + l d_{i+1} = c₁ s_{i−1} + c₂ s_i + c₃ s_{i+1} + c₄ s_{i+2},
  (c₁,c₂,c₃,c₄) = (k, l−2k, k−2l, l),  c₁+c₂+c₃+c₄ = 0,
so
  **L3(k,l) = Σ_{i=2}^{R−2} ζ^{c₁ s_{i−1} + c₂ s_i + c₃ s_{i+1} + c₄ s_{i+2}}**
is a sum over **4 consecutive elements** of G(N). Each s_j ∈ G(N) carries **two**
irreducibility conditions (s_j irreducible *and* N − s_j irreducible); hence one window is a
**4-element, 8-irreducibility** statistic.

**2.2 "8-point" is neither necessary nor sufficient — the decoupling wall.** The
*decoupled* object (sum over **all** 4-tuples, no consecutiveness) is
  U3(k,l) = Σ_{x₁,…,x₄ ∈ G⁴ distinct} ζ^{c₁x₁+…+c₄x₄} = Π_j F_G(c_j) + O(coincidences),
a **product of 4 twisted binary-Goldbach (level-1) sums**. It is exactly the "8-point"
Hardy–Littlewood correlation of the 8 polynomials {s_j, N−s_j}. It **does not** determine
L3: in ℤ the decoupling factor |F_G(1)F_G(−2)F_G(1)|/|L2(1)| ≈ 988 ≈ n/8.6 at 2²⁰, and the
F_q[t] analogue is larger still. The **consecutiveness restriction is the entire gap-process
content**; it is the constraint "no other element of G(N) has value strictly between s_{i−1}
and s_{i+2}".

**2.3 The correct order = the full k-point hierarchy (all k).** The consecutive-window sum
is a *nearest-neighbour / order-statistic* observable. By the standard gap-statistics ↔
correlation-hierarchy bijection (Montgomery / Gallagher / Bateman–Horn in function fields),
its distribution is determined by the **full sequence of k-point correlation functions
ρ_k for all k ≥ 1** — the exclusion "no point in between" is recovered by inclusion–
exclusion over all possible intervening points, which converges only under uniform-in-shift
bounds on the correlations of **every** order. No finite k (in particular not k = 8)
suffices in general.

**Conclusion.** L3 needs **all-k-point correlations of the Goldbach chain with uniform
shifts**, not the 8-point correlation. "8 irreducible conditions" is the correct *local*
count of one window; the *arithmetic* requirement is the whole hierarchy.

---

## 3. The correlation inputs — what each regime provides

**R(N;q) asymptotic (both regimes need it; gives the normalization R ≈ 𝔖_q(N) q^{n−1}/(n(n−1))
and the level-1/2 model Ĝ).**

  𝔖_q(N) = Π_{P|N}(1−|P|^{-1})^{-1} Π_{P∤N}(1−1/(|P|−1)²)  ≫ 1  **uniformly in N**
  (the infinite product Π_P(1−1/(|P|−1)²) converges to a positive constant and the P|N factors are ≥ 1).

**(A) Gou–Wang–Xu, arXiv:2611.18825 (Nov 2026).**
- **Thm 1.5 (Polynomial Goldbach), q odd, q > 10²⁰⁰** (incl. prime fields q = p):
  R(N;q) = 𝔖_q(N)·q^{n−1}/(n(n−1))·(1 + O_q(q^{−(1/24−ε)n})),  **δ = 1/24**.
- **Thm 1.6 (prime pairs), q odd, q > 10²⁰⁰, uniform in h (deg h < n)**:
  #{F monic deg n : F, F+h both irreducible} = 𝔖_q(h)·q^{n}/n²·(1 + O_q(q^{−(1/24−ε)n})).
- **k-point input provided: k = 2 only.** GWX do **not** state the k ≥ 3 (hence not the
  all-k hierarchy) correlation. The L3 input is **not** written down; their
  ratios-of-L-functions framework is reported to generalize, so the higher correlations are
  "provable by their method, to be assembled."

**(B) Sawin–Shusterman, arXiv:1808.04001 (Annals 196 (2022) 457–506).**
- **Thm 1.1 (twin primes), q = p^k odd, q > 685090 p²**: power saving δ_SS(q) > 0.
- **Remark 1.2 (Goldbach)**: same method, power saving.
- **Thm 1.3 (Chowla = all k-point correlations), q = p^k, q > p²k²e²**: the k-point
  correlation of the Möbius function over F_q[t] is resolved **for all k, with large
  uniformity in the shifts**, power saving ∝ 1/p. **This is exactly the full hierarchy that
  §2.3 shows L3 needs.**
- **k-point input provided: all k** (the binding condition is the twin-prime threshold
  q > 685090 p², which dominates q > p²k²e² over the covered range; minimal covered q = 3¹⁵
  = 14,348,907, then 5¹¹ = 48,828,125, 7⁹ = 40,353,607, …).

**Net k-point accounting.**

| regime | R(N) asympt. | 2-pt (twin/uniform-h) | k ≥ 3 (all-k) | L3 input |
|---|---|---|---|---|
| GWX (q > 10²⁰⁰) | ✔ Thm 1.5, δ=1/24 | ✔ Thm 1.6, uniform h | ✗ **not stated** | **to be assembled** |
| SS (q = p^k, q > 685090 p²) | ✔ Remark 1.2 | ✔ Thm 1.1 | ✔ **Thm 1.3** | **provided** |

The remaining "assembly" step in **both** regimes is the quantitative passage
all-k-tuples → consecutive-window (the §2.3 bijection) plus Λ-weight → unweighted
irreducibility; this is routine-but-nontrivial for SS and requires the k ≥ 3 theorem first
for GWX.

---

## 4. Error budget (the requested cot-collapse form)

Under the correlation input  L3(k,l) = R·μ(k,l)·(1 + O(ε)),  μ(k,l) = Ĝ(−k)Ĝ(k−l)Ĝ(l),
Ĝ(t) = (1/R)Σ_j ζ^{t g_j},  with **relative** error ε, Thm 5 gives
  |S − S_model| ≤ ε·R·‖c‖₁ + ε·R·‖x‖₁,
where ‖c‖₁ = 4 L_Q² (cot piece) and ‖x‖₁ is the L¹-norm of the X-functional (a level-2
consecutive statistic, controlled by the *same* joint-law convergence that controls L3).
The U-wall (binding, margin 4R/15) closes once
  **ε < 4/(15 ‖c‖₁)**  (dropping the O(W)/R and ‖x‖₁ tail, absorbed in the constant).

**Threshold.** With ε = q^{−δn} (power saving δ > 0),
  q^{−δn} < 4/(15·4 L_Q²) ⟺ **n ≥ n₀ = ln(15‖c‖₁/4)/(δ ln q)**.

**Verification (GWX, δ = 1/24, q = 10²⁰⁰).** ln q = 200 ln 10 = 460.52; the modulus
Q = 2D+1 has D ≈ q·n², so at the threshold ln Q ≈ ln q = 460.52 (the +2 ln n correction is
negligible there). Then L_Q = 460.52/π = 146.59, ‖c‖₁ = 4 L_Q² = 8.60×10⁴,
  n₀ = ln(15·8.60×10⁴/4) / ((1/24)·460.52) = 12.683 / 19.188 = **0.661 < 1**.
Since binary Goldbach over F_q[t] needs n ≥ 3, **the error requirement is met for all
n ≥ 3 with enormous margin**; the required relative error is 4/(15‖c‖₁) = **3.1×10⁻⁶**,
which q^{−n/24} at n = 3 is ≈ 10⁻⁵⁷ ≪ 3.1×10⁻⁶.

**Correction.** fqsharp/REPORT §2 quotes n₀ ≈ 0.07 for GWX; that undercounts by ~9× because
its ‖c‖₁ normalization dropped the (ln q)² factor. The correct value is n₀ ≈ 0.66; the
conclusion (n₀ < 3, trivially satisfied) is unchanged.

**Verification (SS, δ = δ_SS(q) > 0).** At the minimal covered q = 3¹⁵ = 1.43×10⁷:
ln q = 15 ln 3 = 16.48, ‖c‖₁ = 4·(16.48/π)² = 110, so n₀ = ln(15·110/4)/(δ_SS·16.48)
= 6.02/(16.48·δ_SS) = **0.365/δ_SS(q)**. Since δ_SS(q) is an explicit (unstated-as-constant)
power saving, n₀ is a finite, effectively O(1) threshold. (The SS exponent ∝ 1/p is not a
clean constant; the *existence* of δ_SS(q) > 0 is what matters.)

---

## 5. Final theorem

**Notation.** q odd; n = deg N; R = |G(N)|; m = #strict peaks of G(N); E_N = S + (R−3)/3.
Round count: **k_{F_q}(N) := 1 + n = 1 + log_q(q^n)** (the base-q log-size of N), and the
F_q frozen budget is **t < (1 + n)/5**. (Using n+1 coefficients instead of degree n shifts
the budget by O(1), immaterial. The budget is comfortably inside the survival horizon
≈ n ln q / ln 3 ≫ n/5 rounds for every q ≥ 3, so non-emptiness is not the obstacle.)

**Theorem A (H2.3_Fq, single round t = 0 — provable in the covered regime).**
Let q be odd and satisfy **either** (A) q > 10²⁰⁰, **or** (B) q = p^k with q > 685090 p².
Assume the k-point correlation input of §3 is assembled (stated for SS; to be assembled for
GWX). Then there is n₀(q) — explicitly n₀ = ⌈ln(15‖c‖₁/4)/(δ ln q)⌉, with
δ = 1/24 (GWX) resp. δ = δ_SS(q) (SS) — such that for all n ≥ n₀(q) and all N ∈ F_q[t]
of degree n with lc(N) = 2:
  **5m ≥ R  and  5m ≤ 2R**,  i.e.  −(4R/15 + 1 + W) ≤ E_N ≤ 8R/15 − 1 − W,
  equivalently  **4·SDD ≥ −0.348 R**,
with the **same constants 1/5, 2/5, 4/15, 8/15 as the ℤ statement.** In particular
  **0 < R,  R ≤ 5m,  5m ≤ 2R**  (the t = 0 lines of the frozen statement).

*Proof sketch.* Thm 4 reduces the two walls to |E_N| ≤ 4R/15 + O(W); the correlation input
gives L3 = R·μ(1+O(q^{−δn})) and the matching level-2 concentration for X, hence
|S − S_model| = O(εR‖c‖₁) with ε = q^{−δn}; the exchangeable centering S_model = −(R−3)/3
is exact; by §4, ε‖c‖₁ < 4/15 for n ≥ n₀(q). ∎

**Theorem B (frozen statement, all rounds — target, NOT proven).**
  For all t < (1 + n)/5, with S_t = stepᵗ G(N):
  **0 < |S_t|,  |S_t| ≤ 5|S_{t+1}|,  5|S_{t+1}| ≤ 2|S_t|.**
This is exactly the F_q mirror of the ℤ frozen proposition (FINAL_STATUS §1). It is
**conditional on a per-round propagation theorem (§6), which is open.**

---

## 6. What is NOT covered (exact scope)

**6.1 Small q.** For q ≤ 10²⁰⁰ — in particular the experimental range q = 3, 5 and every
prime field q = p below 10²⁰⁰ — there is **no** published fixed-q binary-Goldbach or k ≥ 2
correlation with power-saving (or even o(1)-relative) error. Bender–Pollack's n!²-type error
only gives q ≫ n (super-exponentially in n); Deligne/Weil/Chebotarev give square-root
cancellation in q only with super-polynomial-in-n constants (the genus of the Chebotarev
cover grows ~ n!/2^{n²}), so the fixed-q asymptotic does **not** follow. SS's geometric
Burgess needs q > 685090 p²; GWX's ratios need q > 10²⁰⁰. This is the function-field mirror
of the open ℤ binary Goldbach — **not covered**, "needs new work".

**6.2 The t-iteration — the per-round propagation problem REAPPEARS in F_q[t] and is NOT
given for free.** The combinatorial layer (Thm 4) holds for **every** iterate S_t, so the
round-t walls are *equivalent* to round-t S-bounds — but the **arithmetic input (the
correlation theorem) is about G(N) only**. The set S_1 = step(G(N)) is a set of *value
gaps* of G(N), not of polynomials; it has no irreducibility characterization, so the
k-point correlation of Λ_F says nothing about S_1, S_2, …. The ℤ witness
[2,4,2,2,12,2,…] (round-0 valid, round-1 upper-fail, FINAL_STATUS §3.3) is a pure gap
sequence and transfers to F_q[t] **verbatim** (step is the same operation), so
round-0-valid ⇒ round-1-invalid is possible over F_q[t] too, and no round-0 arithmetic
input can rule it out. Therefore Theorem A does **not** imply Theorem B; closing it needs a
genuine **propagation theorem** (control of the level-3 correlation of stepᵗ G(N) for t ≥ 1,
a 2ᵗ-fold iterated statistic), which is **open in both worlds** and is not supplied by
GWX/SS/Bender–Pollack. The function-field arithmetic does **not** give it for free.

**Named result X that would close the gap** (function-field form): a fixed-q binary-Goldbach
asymptotic R(N;q) = 𝔖_q(N) q^{n−1}/(n(n−1))·(1 + O(q^{−δn})) for some fixed q ≤ 10²⁰⁰ with
δ > 0, together with the all-k-point correlation hierarchy at relative error < 4/(15‖c‖₁);
and, independently, a per-round propagation theorem for step on the gap chain of G(N).
The former is at least as hard as ℤ binary Goldbach; the latter is at least as hard as the
ℤ per-round propagation (open).

---

## 7. Verdict (summary)

- **q > 10²⁰⁰ (GWX): Theorem A provable-today, modulo assembling the k ≥ 3 correlation**
  (2-point done by Thm 1.5/1.6 with δ = 1/24; the L3 hierarchy must be derived from the
  ratios method). n₀ = 0.66 < 3: the error budget is satisfied with enormous margin.
- **q = p^k, q > 685090 p² (SS): Theorem A provable-today, input complete**
  (Goldbach + twin + all-k Chowla, Thm 1.1/1.3 + Remark 1.2); only the standard
  all-tuples → consecutive-window passage must be carried out quantitatively.
- **All rounds (Theorem B): NOT proven in either regime** — per-round propagation is open
  and is an extra input beyond the concentration argument.
- **Small q ≤ 10²⁰⁰: NOT proven** — open, mirror of ℤ binary Goldbach.

The transfer principle's content, sharpened: the **one** non-combinatorial step of the ℤ
proof (control of the level-3 consecutive-gap correlation L3) is a **proven square-root /
power-saving theorem over F_q[t] in the large-q regime**, whereas over ℤ it is the open
conjecture H2.3/S-FLUC/GCH; the ℤ *elementary* symmetries (palindrome, even gaps,
two-orientation doubling) break in F_q[t] — but so does the *elementary* hope of getting the
iteration for free: the per-round propagation is a shared open wall in both worlds.

## References

1. W. Sawin, M. Shusterman, *On the Chowla and twin primes conjectures over F_q[T]*,
   arXiv:1808.04001; Annals of Math. **196** (2022) 457–506.
2. H. Gou, V. Y. Wang, M. W. Xu, *Landau's problems through ratios of L-functions*,
   arXiv:2611.18825 (2026), Thm 1.5/1.6 (function-field Goldbach / prime pairs, q > 10²⁰⁰).
3. A. O. Bender, P. Pollack, *On quantitative analogues of the Goldbach and twin prime
   conjectures over F_q[t]*, arXiv:0912.1702 (2009).
4. FINAL_STATUS.md §1–§2.7, §3.3, §5.13 (combinatorial layer, Thm 4/5, propagation witness);
   fq/REPORT.md; fqsharp/REPORT.md.
