# Sharp fixed-q F_q[t] Goldbach/twin asymptotics — literature + error budget + verdict

Workdir: F:\GoldBach\hpe_work\fqsharp  (subagent hpe-fqsharp, 2026-12-22)
Input: F:\GoldBach\hpe_work\fq\REPORT.md (q odd, N∈F_q[t] deg n, lc(N)=2, G(N)={A monic
irred deg n : N−A irred}, value order, gaps g_i, curvature d_i, S=Σ A_iA_{i+1}, m=#peaks,
H2.3_Fq provable for q≫n via Bender–Pollack arXiv:0912.1702 Thm 1.1/1.3; the open input =
sharp fixed-small-q asymptotics).

## 0. One-line verdict

**H2.3_Fq is provable today ONLY for LARGE fixed q** (q > 685090·p² via Sawin–Shusterman
for q=p^k, k≥3; or q > 10²⁰⁰ via Gou–Wang–Xu, including prime fields). **For fixed small q
(q = 3, 5, 7, …, up to ~10²⁰⁰) it is NOT provable today**: the required arithmetic input
(the binary-Goldbach / twin-prime / k≥2 correlation of Λ over F_q[t] with power-saving or
even just o(1) relative error) is **open**, and is the function-field mirror of the (still
open) binary Goldbach / Hardy–Littlewood / twin-prime conjectures over ℤ. Verdict:
**"needs new work"** for q small; **"provable-today"** only for q large.

This corrects the fq REPORT §2, which claims L3 = R·μ + O(q^{n/2}·poly(n)) is "free" via
Weil/Deligne. That is false for fixed small q: Deligne/Weil/Chebotarev give square-root
cancellation in q but with SUPER-polynomial-in-n constants (genus/degree of the Galois
cover), so the fixed-q asymptotic does NOT follow; the fixed-q power-saving results need
genuinely new ideas and are only known for large q.

---

## 1. The sharpest fixed-q theorems (literature)

The function-field Hardy–Littlewood/Goldbach landscape splits by which parameter tends to ∞.

### 1a. LARGE-q limit (q→∞, n fixed) — "easy", monodromy/Chebotarev
- **Bary-Soroker**, *Hardy–Littlewood tuple conjecture over large finite fields*, arXiv:1206.3930 (2012, IMRN).
  π(q,n;a)=#{f monic deg n : f+a_1,…,f+a_r all irreducible} ~ q^n/n^r as q→∞ (n,r fixed).
- **Entin**, *On the Bateman–Horn conjecture for polynomials over large finite fields*,
  arXiv:1409.0846, Compositio Math. 152 (2016) 2525–2544. Same limit, general F_i(t,f).
- **Carmon**, *Autocorrelation of Möbius & Chowla over F_q[T] in characteristic 2*,
  arXiv:1409.3694 (2014). Chowla in the large-q limit, char 2.

These are NOT the fixed-q regime the H2.3_Fq concentration argument needs.

### 1b. FIXED q, n→∞ — the hard "large degree" limit (the ℤ-analogue)

| Result | q-range | object | error (power saving) |
|---|---|---|---|
| **Bender–Pollack** arXiv:0912.1702 (2009) Thm 1.1 | q odd, effective iff q ≫ n³2^{C(n+2,2)} | Goldbach R(F;q)=q^{n-1}/n(n-1)·(1+o(1)) | O(n!(n-1)!q^{n-3/2}) + O(n·2^{C(n+2,2)}q^{n-2}) |
| Bender–Pollack Thm 1.3 | same | twin π₂(n;A,q)=q^n/n²·(1+o(1)) | O(n!²q^{n-1/2}) + O(n·2^{C(n+2,2)}q^{n-1}) |
| **Sawin–Shusterman** arXiv:1808.04001, *Annals* 196 (2022) 457–506, Thm 1.1 | q=p^k **odd**, q > 685090·p² | twin primes (2-pt HL) | power saving δ(q)>0 |
| Sawin–Shusterman, Remark 1.2 | same | **Goldbach** over F_q[t] | power saving (same method) |
| Sawin–Shusterman, Thm 1.3 (Chowla) | q=p^k, q > p²k²e² | k-point μ-correlation (= all k-pt prime tuples) | power saving ∝ 1/p |
| **Gou–Wang–Xu** arXiv:2611.18825 (Nov 2026), Thm 1.5 | q odd, **q > 10²⁰⁰** (incl. prime fields q=p) | **Goldbach** Σ_{F∈M_{d-1}}Λ(F)Λ(N−F) = q^{d-1}𝔖_q(N) + O_q(q^{23d/24}) | **δ = 1/24** |
| Gou–Wang–Xu Thm 1.6 | q odd, q > 10²⁰⁰, uniform in h | **prime pairs** Σ_{F∈M_n}Λ(F)Λ(F+h) = q^n𝔖_q(h) + O_q(q^{23n/24}) | **δ = 1/24** |

**The sharpest fixed-q statements (explicit δ), restated in the fq REPORT normalization:**

- **(Goldbach, q > 10²⁰⁰ — Gou–Wang–Xu Thm 1.5).** Uniformly over monic N of degree n≥3:
  R(N;q) = 𝔖_q(N) · q^{n-1}/(n(n-1)) · (1 + O_q(q^{-(1/24-ε)n}))  for every ε>0,
  with 𝔖_q(N)=∏_{P|N}(1-|P|^{-1})^{-1}∏_{P∤N}(1-1/(|P|-1)²). (Λ-weight ↔ unweighted count
  differ by O(q^{n/2}) = o(main), so δ=1/24 carries over.)
- **(Twin/prime-pairs, q > 10²⁰⁰ — Gou–Wang–Xu Thm 1.6), uniform in h (deg h < n):**
  #{F monic deg n : F, F+h both irred} = 𝔖_q(h) · q^n/n² · (1 + O_q(q^{-(1/24-ε)n})).
- **(Goldbach + twin + Chowla, q=p^k, q > 685090·p² — Sawin–Shusterman).** Same shape with
  δ = δ_SS(q) > 0 (their explicit exponent is not stated as a clean constant; "power saving
  depending on q"). The Chowla theorem (Thm 1.3) supplies **all** k-point correlations
  (this is exactly what the L3/level-3 input needs).

**Coverage threshold arithmetic** (q must exceed 685090·p²; q=p^k ⇒ k ≥ 2+⌈log_p(685090)⌉):
- p=3: k≥15, smallest covered q = 3^15 = 14,348,907 (≈1.43·10⁷)
- p=5: k≥11, q = 5^11 = 48,828,125
- p=7: k≥9, q = 7^9 = 40,353,607
- prime fields q=p: **never** covered by Sawin–Shusterman; Gou–Wang–Xu needs q=p > 10²⁰⁰.

### 1c. The GAP — fixed small q

For q ∈ {3, 5, 7, 9, 11, …} up to ≈10²⁰⁰ (and in particular the experimental range q=3,5),
there is **no** published fixed-q Goldbach / twin-prime / k≥2 correlation with power-saving
(or even o(1)-relative) error. Bender–Pollack state this explicitly: their results "leave
open the seemingly very hard question of what happens over a fixed finite field F_q", and
"it seems very difficult to prove anything in the direction of (1) when working over a fixed
finite field". The binary Goldbach over a fixed F_q is the function-field analogue of the
open ℤ binary Goldbach.

(For completeness: the TERNARY Goldbach over F_q[t] IS solved for all q — Effinger–Hayes
*Additive number theory of polynomials over a finite field* (1991), Vinogradov circle method.
Bender Thm A gives binary Goldbach over the tower F_{q^s} for s→∞, i.e. large-q again. None
of these is the fixed-small-q binary asymptotic.)

---

## 2. Exact error requirement for the two-wall closure

From Thm 4 (transfers verbatim): 5m ≤ 2R ⟺ S ≥ −3R/5 − W (U-wall); 5m ≥ R ⟺ S ≤ R/5 − W
(L-wall). The exchangeable-gap model (proven-mean) gives S_model = −(R−3)/3 ≈ −R/3.

**Margins** (distance from model value to each wall, in units of R):

| wall | condition | model value | margin |
|---|---|---|---|
| U-wall | S ≥ −3R/5 − W | −R/3 | **4R/15 ≈ 0.2667 R** (binding) |
| L-wall | S ≤ R/5 − W | −R/3 | 8R/15 ≈ 0.5333 R |

So the **binding constraint is the U-wall, margin 4R/15 ≈ 26.67% of R.**

**Exact requirement.** Thm 5 (cot-weight collapse S = Σ_{k,l} c_{k,l}·L3(k,l)) propagates a
relative error ε in the level-3 correlation L3(k,l)=R·μ(k,l)+O(εR) to S:
  |S − S_model| ≤ ε·R·‖c‖₁,  ‖c‖₁ = Σ|c_{k,l}| = cot-weight L¹-norm.
The walls close for ALL N iff  ε·R·‖c‖₁ < 4R/15 − 1 − W,  i.e.

  **ε < 4/(15·‖c‖₁) − (1+W)/R  ⟶  ε < 4/(15·‖c‖₁) ≈ 0.2667/‖c‖₁.**

In the sharp-asymptotic form R(N)=𝔖·q^{n-1}/(n(n-1))·(1+O(q^{-δn})) (equivalently L3 with
relative error q^{-δn}), **any δ > 0 suffices**, with an explicit finite threshold
  n ≥ n₀ = ln(15‖c‖₁/4) / (δ ln q).
For Gou–Wang–Xu (δ=1/24) at q=10²⁰⁰ this is n₀ ≈ 0.07 — trivially satisfied, i.e. the error
requirement is met with enormous margin once q is that large.

**Statistical framing (cross-check).** U-wall is √(R/10)·σ above the model mean
(gap 2/5−1/3 = 1/15, σ(m/R)=√(2/(45R)) ⇒ Z=(1/15)/√(2/(45R))=√(R/10) ≈ 0.3162√R). The
correlation theorem collapses the actual gap-sign process onto the exchangeable model up to
εR, so the O(√R) model fluctuation sits ~√(R/10) σ inside the U-wall; the DETERMINISTIC
closure only needs the εR error < 4R/15, i.e. the same 26.7% requirement.

---

## 3. Verdict

- **q large (q=p^k, q > 685090·p², k≥3; e.g. q=3¹⁵): H2.3_Fq provable-today.** Sawin–Shusterman
  give Goldbach (Remark 1.2) + twin (Thm 1.1) + **Chowla/all k-point correlations (Thm 1.3)**
  with power saving — every arithmetic input the concentration argument uses (R(N) asymptotic
  AND the L3/level-3 higher correlation) is a proven theorem. The 26.7% budget is met for
  n ≥ n₀ = O(log(15‖c‖₁/4)/(δ_SS(q) log q)).

- **q > 10²⁰⁰ (incl. prime fields): H2.3_Fq provable-today up to assembling the k-point
  correlations.** Gou–Wang–Xu give the 2-point Goldbach + prime-pairs (δ=1/24, uniform in h),
  which is exactly the R(N) asymptotic the walls need; their ratios+Sawin+Das–Howe framework
  is stated to generalize to the higher (k-point) correlations, but the k≥3 theorem is not
  written down explicitly. So: R(N) input done; L3 input = "provable by their method, to be
  assembled."

- **q small (q=3,5,7,…, up to ≈10²⁰⁰): NOT provable today — needs new work.** The required
  input (binary Goldbach over a fixed small F_q with o(1)/power-saving error, and the k≥2
  Λ-correlations) is **open** and is the function-field mirror of the open ℤ binary
  Goldbach / Hardy–Littlewood / twin-prime. It is NOT a "technical super-polynomial-in-n
  error" that Deligne removes for free: the genus/degree of the Chebotarev cover grows
  super-exponentially in n, so Weil/Deligne alone gives square-root cancellation in q only
  with super-polynomial n-constants — the fixed-q asymptotic is exactly what Sawin–Shusterman
  (geometric Burgess) and Gou–Wang–Xu (ratios of L-functions) had to build NEW machinery for,
  and only for large q.

**Named result X that would close the gap:** a fixed-small-q binary-Goldbach asymptotic
R(N;q) = 𝔖_q(N)·q^{n-1}/(n(n-1))·(1+O(q^{-δn})) for some fixed q (q=3,5,…) and δ>0, together
with the matching k-point correlation bound for the L3 statistic (relative error < 4/(15‖c‖₁)).
This is at least as hard as ℤ binary Goldbach; no known technique (Sawin–Shusterman's
geometric Burgess requires q > C p²; Gou–Wang–Xu's ratios requires q > 10²⁰⁰) reaches small q.

---

## 4. References

1. W. Sawin, M. Shusterman, *On the Chowla and twin primes conjectures over F_q[T]*,
   arXiv:1808.04001; Annals of Math. **196** (2022), no. 2, 457–506.
2. H. Gou, V. Y. Wang, M. W. Xu, *Landau's problems through ratios of L-functions*,
   arXiv:2611.18825 (2026).  ← Thm 1.5/1.6: fixed-q Goldbach/twin, q > 10²⁰⁰, δ=1/24.
3. A. O. Bender, P. Pollack, *On quantitative analogues of the Goldbach and twin prime
   conjectures over F_q[t]*, arXiv:0912.1702 (2009).
4. L. Bary-Soroker, *Hardy–Littlewood tuple conjecture over large finite fields*,
   arXiv:1206.3930 (2012), IMRN.
5. A. Entin, *On the Bateman–Horn conjecture for polynomials over large finite fields*,
   arXiv:1409.0846, Compositio Math. **152** (2016) 2525–2544.
6. D. Carmon, *The autocorrelation of the Möbius function and Chowla's conjecture for the
   rational function field in characteristic 2*, arXiv:1409.3694 (2014).
7. G. W. Effinger, D. R. Hayes, *Additive number theory of polynomials over a finite field*,
   Oxford Mathematical Monographs, OUP (1991).  (ternary Goldbach, all q)
