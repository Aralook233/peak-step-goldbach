# positive report — Fejér-type positivity certificate for the S-bound (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\positive`. **No submission.** Inputs read:
newtool/REPORT.md (T1/T2 exact-DFT collapse), route1/REPORT.md (Thm A/B re-signing),
padic/REPORT.md (sign = archimedean MSB; per-level reflection balance N_b^+=N_b^−),
prove_b/REPORT.md (b ≤ n/15, E ≤ n/5−6), MISSION.md, FINAL_STATUS.md,
newtool/hpe-epsilon/{hpe_notes,hpe_items}.md.  Anchor reproduced exactly at 2^20.
Scripts: `anchor.py`, `certificate.py`, `final_certificate.py`.

## 0. Verdict (up front)

**The Fejér-type positivity certificate EXISTS in exact form, but it is too weak.**
The one-sided lower bound `S ≥ −3n/5 − W` (U-wall) is equivalent to
`S + (3/5)n + W ≥ 0`, and this decomposes exactly as

> **S + (3/5)n + W  =  (1/q²)·Σ_j |Σ_{a=1}^{q−1} cot(πa/q)·ζ^{a d_j}|²  +  R(q),**

with q = 2D+1 (D = max|d_i|), ζ = e^{2πi/q}, d_j = s_{j+1}−2s_j+s_{j−1} the second
difference of the Goldbach chain. The **first term is a genuine sum of squares of
character sums over the chain** (each |Σ_a cot_a ζ^{a d_j}|² ≥ 0; the sum runs over
3-window subsets A_j = {j−1, j, j+1} whose reflection symmetry makes the sums real).
The residual R(q) = 4(SDD − ΣD_q²) + X + (3/5)n + W contains the **signed cot-kernel
coupling** 4·SDD = −(1/q²)Σ_{a,b} cot(πa/q)cot(πb/q)·Re L3(a,b), which is the
level-3 consecutive-4-window sum L3(a,b)=Σ_j ζ^{a d_j + b d_{j+1}} — and this is the
**only carrier of the sign information**. Level-1/local facts (primality mod small q,
span budget, reflection) bound it only to **|4·SDD| ≤ 4L_q²n ≈ 19.6 n** (L_q = (1/2q)Σ|cot|),
leaving a **deficit of 19.28 n** against the required wall −0.63 n. The cot (Hilbert)
kernel is **not positive semidefinite**: its frequency split is degenerate
(D_q⁺ = D_q⁻ = D_q/2), so any Fejér/PSD completion of it drops the sign and collapses
to sign-blind magnitude statistics, which route1 Thm B proved insufficient (the
sharpest such majorization is vacuous by 2.5×10⁴× at 2^20). **Certificate exists but
too weak; closes the wall only conditional on a low-frequency level-3 bound of strength
4·SDD ≥ −0.348 n (measured −0.235 n, margin 1.48×) — exactly H2.3 / S-FLUC.**

## 1. Anchor (2^20, full set, desk convention) — reproduced exactly

n = 8478, m = 2791 (m/n = 0.3292), C = 5537 (C/n = 0.6531), S = −2931
(S/n = −0.3457), B = 162, D0 = 332, T1 = 154, T0 = 8, **W = 157**, ties = 170,
D = max|d| = 930, **q = 2D+1 = 1861**, span = 1048570.
E_N = S + (n−3)/3 = −106 (E_N/n = −0.0125).
U-wall: S ≥ −3n/5 − W = −5331.8;  L-wall: S ≤ n/5 − W = 1450.6.
Defect := S + (3/5)n + W = **2400.8 = 0.2832 n** (⟺ E_N + 4n/15 + 1 + W ≥ 0). ✓

## 2. The exact certificate (all identities machine-verified, |·| < 1e−9)

**Thm 5 restatement (exact).** With D_q(x) = sign(x)/2 − x/q for |x| < q:
S = 4·SDD + X,  SDD = Σ_j D_q(d_j)D_q(d_{j+1}),
X = (2/q)Σ_j[d_j·sgn(d_{j+1}) + d_{j+1}·sgn(d_j)] − (4/q²)Σ_j d_j d_{j+1}.
At 2^20: 4·SDD = −1990.93, X = −940.07, 4·SDD + X = −2931.00 = S (diff 0.0).

**Sum-of-squares diagonal (the Fejér part).** Since cot(πa/q) is odd-symmetric
(cot(πa/q) = −cot(π(q−a)/q)) and d_j is an integer, the cosine half cancels and
Σ_{a=1}^{q−1} cot(πa/q)ζ^{a d_j} = 2 i q·D_q(d_j) ∈ iℝ, hence

> Σ_j D_q(d_j)² = (1/4q²)·Σ_j |Σ_a cot(πa/q)ζ^{a d_j}|² ≥ 0,

a **sum of squares of character sums** over the 3-window {s_{j−1}, s_j, s_{j+1}}.
At 2^20: 4·Σ_j D_q(d_j)² = 6448.1 = 0.7606 n.

**Certificate identity.**
> **S + (3/5)n + W  =  (1/q²)Σ_j |Σ_a cot(πa/q)ζ^{a d_j}|²  +  R(q),**
> R(q) = 4(SDD − Σ_j D_q(d_j)²) + X + (3/5)n + W = −4047.3 = −0.4774 n.

(Equivalently E_N + 4n/15 + 1 + W = same LHS; the 4/15 is the S-FLUC margin,
3n/5 = n/3 + 4n/15 the Eulerian centering + margin.)  R(q) is dominated by the
off-diagonal coupling 4(SDD − ΣD_q²) ≤ 0 (Cauchy–Schwarz), the mixed moment X,
and the positive shift (3/5)n + W.  Defect = 6448.1 − 4047.3 = 2400.8. ✓

## 3. Why the sign is not a square (the negative structural fact)

The sign-detector is the **cot (Hilbert) kernel**, and it is intrinsically signed:

* **Frequency split is degenerate.** Writing D_q = D_q⁺ + D_q⁻ (positive/negative
  cot coefficients) gives **D_q⁺ = D_q⁻ = D_q/2** for every x (verified for
  x = ±2, ±4, ±10, ±930, 0): cot's odd symmetry around q/2 is compensated by sin's
  sign flip, so the two halves are identical. The cot kernel cannot be separated
  into a PSD piece that carries the sign.
* **The sign enters with a minus sign.** 4·SDD = −(1/q²)Σ_{a,b} cot_a cot_b Re L3(a,b),
  and cot_a cot_b = u_a u_b is rank-1 PSD — but the overall sign is **negative**,
  so the PSD structure is an upper bound, not a lower bound on S. A Fejér
  (nonneg-kernel) completion therefore bounds the *magnitude* coupling, not the sign.
* **Level-3 location.** L3(a,b) = Σ_j ζ^{a d_j + b d_{j+1}} at q = 2D+1 is O(n)-sized
  (measured |L3(1,0)|/n = 0.87, |L3(1,1)|/n = 0.87, |L3(2,0)|/n = 0.62), not o(n):
  the sign content is a genuine n-scale level-3 object, matching newtool/hpe-epsilon.

## 4. Level-1 bounds and the exact deficit

Level-1 facts = primality mod small q, span budget Σg = N−6, reflection
s_{n+1−i} = N−s_i (⇒ d_{n+1−i} = −d_i, L3 real). They give:

* **|X| ≤ (2/q)·2·TV + (4/q²)Σd² = 2380.7 = 0.281 n** (span budget: |sgn|≤1,
  |d_j d_{j+1}| ≤ (d_j²+d_{j+1}²)/2, TV = Σ|d| = 985784, Σd² = 2.27×10⁸).
  Measured X = −940.1 = −0.111 n (bound loose 2.5×).
* **|4·SDD| ≤ 4L_q²·n = 166432 = 19.63 n** (trivial; L_q = (1/2q)Σ|cot(πa/q)| = 2.216 ≈
  (1/π)log q).  Measured 4·SDD = −1990.9 = −0.235 n.  **No n-scale bound exists from
  level-1 facts**: the L3 sums are O(n) and pointwise bounds are trivial.

Hence level-1 gives S = 4·SDD + X ≥ −(19.63 + 0.28)n = −19.91 n, while the wall
needs S ≥ −0.63 n.  **Deficit = 19.28 n.**  The certificate does not close
unconditionally.

**Sign-blind majorization (hint 2) is vacuous.** The sharp inequality
sgn(a)sgn(b) ≥ 1 − (1/2)(a−b)² gives S ≥ (n−3) − (1/2)Σ_j(d_{j+1}−d_j)², a genuine
sum of squares of third differences (PSD quadratic form in s). At 2^20
Σ(d_{j+1}−d_j)² = 6.86×10⁸, so the bound is S ≥ −3.43×10⁸ vs the needed −5331.8 —
**vacuous by 2.48×10⁴×** (magnitude/sign-blind, exactly route1 Thm B).

## 5. The precise conditional input (strength X) and how it maps to the known wall

The certificate closes the U-wall iff S = 4·SDD + X ≥ −3n/5 − W. Since level-1
gives X ≥ −0.281 n, it **suffices** to have

> **4·SDD = −(1/q²)Σ_{a,b} cot(πa/q)cot(πb/q) Re L3(a,b) ≥ −(3n/5 + W) + |X|_min
> = −0.348 n**,   i.e.   Σ_{a,b} cot_a cot_b Re L3(a,b) ≤ q²(3n/5 + W − |X|_min).

Measured 4·SDD = −0.235 n ≥ −0.348 n (margin 1.48×). This is a **cot-weighted
(low-frequency) upper bound on the level-3 sum**, and is exactly the content of
H2.3 / S-FLUC (E_N ≥ −4n/15 − 1 − W), equivalently H(ε) restricted to the
cot-weighted low-frequency projection (hpe_notes: the low-frequency region is
model-true at 1–3%, while the sup-form H(ε) fails at ε = 0.033 with measured
0.21–0.24). So the certificate re-derives the same minimal missing theorem, now
in Fejér/sum-of-squares form.

## 6. Verdict, itemized (answer to the three task items)

1. **(1) Beurling–Selberg truncation/majorant + reflection completion**: the exact
   DFT/cot identity collapses (T1/T2), and the one-sided Fejér version exists but its
   residual is the signed cot coupling — not boundable at n-scale by level-1 facts.
2. **(2) Σ|e(αs_{i+1})−e(αs_i)|² = Σ 4sin²(αg_i/2) and sin²-majorants of 1_{x>0}**:
   these are genuine sums of squares but **sign-blind** (they see |d|, TV, Σd² only);
   the sharpest such majorization S ≥ (n−3) − (1/2)Σ(d_{j+1}−d_j)² is vacuous by
   2.48×10⁴×. The sign of d_j requires the Hilbert/cot kernel, which is not PSD.
3. **(3) any other completion of squares**: none exists that closes the wall from
   level-1 inputs; the obstruction is structural (cot kernel not PSD, sign =
   archimedean MSB vs low-bit reflection), matching padic's MSB/low-bit dichotomy.

**Delivered**: the best certificate with exact constants (S + 3n/5 + W =
(1/q²)Σ_j|Σ_a cot(πa/q)ζ^{a d_j}|² + R(q), R(q) = −0.477 n), the residual terms
(4·SDD = level-3 cot coupling −0.235 n, X = mixed moment −0.111 n), and the verdict
**certificate exists but too weak — exact deficit 19.28 n at level-1, closing
conditional on low-frequency level-3 input 4·SDD ≥ −0.348 n (= S-FLUC/H2.3)**.
Verified numerically at 2^20 (0 violations; identities to machine precision).

## 7. Files

* `anchor.py` — anchor reproduction (n, m, C, S, W, D, q, E_N, walls).
* `certificate.py` — Thm 5 identity, cot-split degeneracy, sum-of-squares
  majorization, level-1 bounds, L3 transport, Fejér/sin² majorant.
* `final_certificate.py` — consolidated certificate decomposition + verdict
  (the §2/§4/§5 numbers).
Run with `py -3 <file>` (Python 3.13 + numpy; same definitions as newtool/dfpeak.py).
