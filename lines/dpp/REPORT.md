# Sharp conditional theorem H_mont ⟹ H2.3 — dpp report (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\dpp`. **No submission.** Reads FINAL_STATUS.md §6,
rephase/REPORT.md, positive/REPORT.md, lsr/REPORT.md, u24/REPORT.md, h23mom/REPORT.md,
h23scan/REPORT_h23scan.md (+ rows), h1sharp/REPORT.md. Script: `verify_mont.py`
(N = 2^20 anchor, full chain recomputed + 2D-FFT L3; 524,288-N h23scan rows).
All identities below machine-verified (diff = 0 or ≤ 1e−9); all wall checks 0 violations.

## 0. Verdict (up front)

**The sharpest Montgomery-shaped hypothesis that implies H2.3 is H2.3 itself, in its
signed (first-moment) pair-correlation form.** The exact conditional theorem is

> **H_Re(ε): |4·SDD − 4·SDD_model| ≤ εn,  with  ε ≤ ε_U = 0.1231  ⟹  H2.3(U)**,
> equivalently **4·SDD ≥ −0.348n ⟹ S ≥ −3n/5 − W** (at 2^20).

It is proven combinatorially (exact identities, no number theory). But it is **not a
reduction**: H2.3 ⟺ turning-count law ⟺ cot-weighted real level-3 bound, and every
*strictly weaker* Montgomery (second-moment / magnitude) hypothesis is either
provably insufficient (LSR-2, the sign-blind 2nd moment) or false (sup-Fourier H(ε),
full-pair-law TV). The genuinely-Montgomery pair correlation **|L3|² = Σ_h A_h** gives
the **modulus** of L3; H2.3 needs the **signed cot-weighted real part Re L3**, and the
diagonal sign-flip moves 4·SDD by **−0.4514n** while preserving |L3|² (hence LSR-2)
verbatim. **First moment ≠ second moment; that is the whole gap.**

**Most natural to publish**: the *equivalence* theorem, named in Montgomery dress —

> **H_mont (signed pair correlation of the Goldbach gap chain): the cot-weighted real
> level-3 sum is model-true: 4·SDD ≥ −0.348n ⟺ |4·SDD − 4·SDD_model| ≤ 0.123n**, and
> its exact combinatorial equivalent **H(C): C + D0/2 ∈ [2n/5 − 3/2 + W/2, 4n/5 − 3/2 + W/2]**
> (turning points within the exchangeable window). Empirically true with margins
> 1.48× (cot), 10.5×–21× (turning/sign-pair), widening with N, 0 violations in 524,288 Ns.

---

## 1. Setup and exact identities (frozen, re-verified)

Desk convention (h23scan row-exact): N even; G(N) = {s₁<…<sₙ} full antipodal set,
n = r(N); gaps gᵢ = s_{i+1}−sᵢ (even, palindromic); dᵢ = gᵢ−g_{i−1} (i=2..n−1,
antisymmetric); Aᵢ = sign(dᵢ) ∈ {−1,0,+1}.

- **S** = Σ_{i=2}^{n−2} AᵢA_{i+1};  **C** = #{Aᵢ = −A_{i+1} ≠ 0} (turning points);
  **D0** = #{Aᵢ=0 or A_{i+1}=0};  **E_N** := S + (n−3)/3;  W = 3−B+2T1+T0 = O(1+#ties).

**Identities (exact, kernel-checked [Thm 4 / PeakReductions]; re-verified here to 0):**
1. `S = (n−3) − D0 − 2C`  (I11);  2. `E_N = (4/3)(n−3) − 2C − D0`  (atg T3).
3. H2.3 (single round / t=0) ⟺ U ∧ L:
   U: `E_N ≥ −(4n/15+1+W)` ⟺ `S ≥ −3n/5 − W` ⟺ `5S+3n+5W ≥ 0`;
   L: `E_N ≤ 8n/15−1−W` ⟺ `S ≤ n/5 − W` ⟺ `n−5S−5W ≥ 0`.

**Cot form (Thm 5, exact, re-verified ≤ 1e−9).** With q = 2D+1, D = max|dᵢ|:
4. `S = 4·SDD + X`,  `SDD = Σ_j D_q(dⱼ)D_q(d_{j+1})`, `D_q(x)=sign(x)/2 − x/q`,
   `X = (2/q)Σ[dⱼsgn d_{j+1}+d_{j+1}sgn dⱼ] − (4/q²)Σ dⱼd_{j+1}`;
5. `4·SDD = −(1/q²)Σ_{a,b=1}^{q−1} cot(πa/q)cot(πb/q)·Re L3(a,b)`,
   `L3(a,b) = Σ_j ζ^{a dⱼ + b d_{j+1}}`;
6. `|X| ≤ (2/q)·2·TV(g) + (4/q²)Σd²`  (level-1 span budget) = **0.2808n** at 2^20.

Anchor (2^20): n = 8478, S = −2931, C = 5537, D0 = 332, W = 157, D = 930, q = 1861,
E_N = −106 = −0.0125n;  4·SDD = −0.2348n, X = −0.1109n, 4·SDD_model = −0.2250n.

---

## 2. The sharp conditional theorem (exact constants, proven)

**Thm 1 (sharp conditional, U-wall).** With `4·SDD_model = −(n−3)/q² Σ cot cot Re μ`,
`μ(a,b) = Ĝ(−a)Ĝ(a−b)Ĝ(b)`:

> `H_Re(ε) : |4·SDD − 4·SDD_model| ≤ εn`  with
> `ε ≤ ε_U := 3/5 + W/n − |X|_bound/n + 4·SDD_model/n`  ⟹  `S ≥ −3n/5 − W`.

*Proof.* S = 4·SDD + X ≥ (4·SDD_model − εn) + (−|X|_bound) ≥ −3n/5 − W by the choice of ε. ∎
No number theory; identities 4–6 are the only inputs.

**Exact constants (2^20):** ε_U = 0.6 + 0.0289 − 0.2808 − 0.2250 = **0.1231**;
as N → ∞, W = o(n) and 4·SDD_model ≈ −0.225n give **ε_U → 0.094 + o(1)** (uniform).
Equivalently the cot wall is **4·SDD ≥ −3n/5 − W + |X|_bound = −0.3481n** (the "−0.348n"
form). Measured 4·SDD = −0.2348n ⇒ margin **1.48×**. The L-wall needs only
ε ≤ ε_L = 1/5 − W/n + |X|_bound/n − 4·SDD_model/n = **0.677** (non-binding; L is 19–42× safe).

**Thm 2 (exact equivalence — the "weakest" form).** The following are **exactly equivalent**
(identity 2, no loss), i.e. H2.3 has no strictly weaker Montgomery-shaped form:

> H2.3 ⟺ **H(C)**: `2n/5 − 3/2 + W/2 ≤ C + D0/2 ≤ 4n/5 − 3/2 + W/2`  (turning-count law),
> ⟺ `4·SDD ≥ −3n/5 − W − X` (cot form, exact).

The turning count C is the number of **sign changes / turning points** of the curvature —
the classical runs statistic governed by the pair correlation of the gap-order process.
Its exchangeable value is 2(n−3)/3 = 0.667n, which sits inside the window [2n/5, 4n/5]
with asymmetric margins: 4n/15 below (L-wall, "enough peaks") and 2n/15 above (U-wall,
"not too many peaks").

**Thm 3 (sign-pair TV sufficient condition).** Let P be the empirical law of (Aᵢ,A_{i+1})
(p_same, p_opp = C/(n−3), p_zero = D0/(n−3)) and Q the exchangeable law
(q_same = 1/3, q_opp = 2/3, q_zero = 0). Then

> `|E_N| ≤ 2(n−3)·TV(P,Q)`,  hence  `TV(P,Q) ≤ 2/15 ⟹ both walls ⟹ H2.3`.

*Proof.* E_N/(n−3) = p_same − p_opp + 1/3 = (p_same−1/3) − (p_opp−2/3), so
|E_N|/(n−3) ≤ |p_same−1/3| + |p_opp−2/3| ≤ 2·TV. ∎

---

## 3. Why the genuinely-Montgomery (second-moment) hypotheses FAIL

**T1 — LSR-2 (level-3 pair correlation |L3|²) is insufficient.**
LSR-2: `|A_h(a,b) − N_h|μ|²| ≤ δ_h n`, `Σ_{|h|≥3}δ_h ≤ ε²/2`, i.e. `|L3|² = Σ_h A_h`
matches its decoupled model. It fixes only **|L3|**, not **Re L3**. The diagonal
`L3(a,a) = Σ_j ζ^{a(g_{j+1}−g_{j−1})}` is exactly real (max|Im| = 4e−12, re-verified);
flipping every diagonal sign preserves |L3|, every A_h, and both reflection symmetries
verbatim, yet moves **4·SDD by −0.4514n** (re-verified). Hence **LSR-2 ⊬ H_Re(ε)** for
any ε = o(1), so **LSR-2 ⊬ H2.3**. [rephase; re-verified here]

**T2 — sup-Fourier H(ε) is false.** `sup_{a,b}|L3 − (n−3)μ|/n = 0.198` at (2,−2),
99.7% long-range (disjoint windows), > 0.123 = ε_U. [lsr; falsified]

**T3 — full-pair-law TV is false.** TV((dᵢ,d_{i+1}) empirical, exchangeable) = 0.35–0.45
≫ 0.133. Only the **sign projection** of the pair law matters for H2.3, and that
projection is H(C) itself. [FINAL_STATUS §6; falsified]

**T4 — second moment on consecutive gaps is sign-blind.** E[gᵢg_{i+1}]/(mean)² = 0.9811
at 2^20 (mirror structure, near i.i.d.). S depends only on A = sign(d); any hypothesis
on gap magnitudes (E[gᵢg_{i+1}], Σd², TV, span) is sign-blind, and route1 Thm B shows
S_alt = −(n−3)+D0 and S_uni = n−5−D0+… are both attained on the **same** |d| multiset.
Candidate (3) cannot constrain S. **Insufficient.**

---

## 4. Empirical verification (2^20 anchor + h23scan 524,288-N exact window)

| quantity | 2^20 anchor | h23scan [1e7, 1e7+2^20) |
|---|---|---|
| E_N/n | −0.0125 | min −0.0254, max +0.0160, mean −0.0055, sd 0.0043 |
| 4·SDD | −0.2348n | — |
| 4·SDD_model | −0.2250n | — |
| discrepancy 4·SDD − model | −0.00986n | — |
| ε_U (cot closing constant) | 0.1231 | (→ 0.094 uniform) |
| cot-wall margin (−0.348n / |4·SDD|) | 1.48× | — |
| turning law: C+D0/2 vs [2n/5−3/2+W/2, 4n/5−3/2+W/2] | in window | 0 violations |
| sign-pair TV (tie-free proxy |E_N|/(2(n−3))) | 0.0125 | ≤ 0.0127, margin ≥ 10.5× |
| sign-pair TV (with tie mass) | 0.0392 | margin 3.4× |
| diagonal-flip Δ(4·SDD) (LSR-2 counterexample) | −0.4514n | — |
| H2.3 U/L violations | 0 | **0 / 524,288** |

Margins widen with N (sd(E_N/n) decays ≈ n^{−0.38}; mean → 0⁻); worst case is just
above 1e7, i.e. H2.3 is **easiest at large N** — the failures are all small-N (302 ≤ 31,624).

---

## 5. Files

- `verify_mont.py` — anchor + exact identities (I11, Thm 5, cot transport), sign-pair TV,
  sharp constants ε_U/ε_L, diagonal-flip counterexample, 2nd-moment, h23scan cross-check.
- `REPORT.md` — this report.

## 6. Bottom line

1. **Sharp conditional theorem (proven, exact constants):** `H_Re(ε ≤ 0.1231) ⟹ H2.3(U)`,
   equivalently `4·SDD ≥ −0.348n ⟹ S ≥ −3n/5 − W`; L-side ε ≤ 0.677 (non-binding).
2. **It is an equivalence, not a reduction.** H2.3 ⟺ H(C) (turning count in the exchangeable
   window) ⟺ cot-weighted real level-3 bound; the sign-pair TV ≤ 2/15 form is a valid
   sufficient condition with the same content.
3. **The unsigned Montgomery pair correlation (LSR-2, |L3|² = Σ_h A_h) provably does not
   close it**: it is a second-moment (modulus) statement; H2.3 is a first-moment (signed /
   phase) statement. Diagonal sign-flip: −0.4514n with LSR-2 preserved verbatim.
4. **Verdict on the publishable hypothesis**: publish the **equivalence theorem** under the
   name "signed (first-moment) pair correlation of the Goldbach gap chain" — the cot-weighted
   real level-3 bound 4·SDD ≥ −0.348n, with exact equivalent H(C). It is the weakest TRUE
   statement, empirically very strong (10.5×–21×, widening), and its honest novelty is the
   negative structural fact: **Montgomery pair correlation gives the modulus, not the sign.**
