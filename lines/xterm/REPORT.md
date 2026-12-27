# xterm report — exact reflection identities for the X term of S = 4·SDD + X (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\xterm`. **No submission.** Inputs read:
positive/REPORT.md (Thm 5: S = 4·SDD + X, X = (2/q)Σ[d_j sgn d_{j+1} + d_{j+1} sgn d_j]
− (4/q²)Σ d_j d_{j+1}, measured X = −0.111n at 2^20), route1/REPORT.md (Lemma 1:
palindromic gaps ⇒ d_{n+1−i} = −d_i; S ≡ −1_{d_k≠0} mod 2; S = 2S_half − 1_{d_k≠0}),
padic/REPORT.md (per-level balance N_b⁺ = N_b⁻). Scripts: `xterm_verify.py`,
`xterm_extra.py` (Python 3.13 + numpy).

## 0. Verdict (up front)

**The reflection identities exist and are exact, but they do not close the wall.**
The X term splits cleanly into **one signed object and one sign-blind object**:

> **X = (4/q)·M1 − (4/q²)·P**,  M1 := Σ_p d_p·sgn(d_{p+1}),  P := Σ_p d_p d_{p+1},

where reflection collapses the two mixed terms to one (**M = 2M1**, exact) and the
pair term P is **exactly expressible by sign-blind squares**:

> **P = Σ_{i=2}^{n−1} d_i² − d_2² − (1/2)·Σ_{p=2}^{n−2} (d_{p+1}−d_p)².**

This is the full content of reflection + evenness for X. The single surviving
signed term **M1 = Σ|d_p|·A_p A_{p+1} is the S-weighted total variation**, and its
sign is **free**: alternation gives M1 = −2n+6, unimodal gives M1 = 2n−10, on
identical |d|-data (|d|≡2, TV, ties=0, boundary |d_2|=2). Consequently
**(1) P is not sign-determined but is sign-blind-expressible (energy identity);
(2) M does not reduce to Σ|d| + ties + boundary — it retains the turning-weighted
sum; (3) the walls do NOT become provable from the cot-real bound + span alone
(deficit 19.3n unchanged); (4) all identities hold exactly (0 violations) on
2^20 (n=8478) and the failure census 4834/5188/4078, both parities.**

---

## 1. Setup (desk convention, = positive/anchor.py)

N even; G(N) = {s_1<…<s_n} = {p∈[3,N−3]: p, N−p prime}; gaps g_i = s_{i+1}−s_i
(all even); **d_i = g_i − g_{i−1}** (i = 2..n−1, second difference); A_i = sgn(d_i).
Palindromic g (g_i = g_{n−i}) ⇒ **d_i = −d_{n+1−i}**, A_i = −A_{n+1−i}. The
reflection i ↦ n+1−i on {2..n−1} is fixed-point-free when n even (m = n−2 even),
and has the single fixed point i* = (n+1)/2 with **d_{i*} = 0** when n odd (the
self-antipodal prime s = N/2 forces the two central gaps equal). The X-pair index
is p = 2..n−2 (m−1 = n−3 pairs). With n = 2k (even) or 2k+1 (odd):

> **P  = Σ_{p=2}^{n−2} d_p d_{p+1},**
> **M  = Σ_{p=2}^{n−2} [d_p sgn(d_{p+1}) + d_{p+1} sgn(d_p)],**
> **M1 = Σ_{p=2}^{n−2} d_p sgn(d_{p+1}),  M2 = Σ_{p=2}^{n−2} d_{p+1} sgn(d_p),**
> **X  = (2/q)M − (4/q²)P**,  q = 2D+1, D = max|d_i|.

---

## 2. The exact identities (all machine-verified, |·| = 0)

**I0 (telescoping).** Σ_{i=2}^{n−1} d_i = g_{n−1} − g_1 = 0 (palindrome g_{n−1}=g_1).

**I1 (energy / integration-by-parts — holds for ANY sequence, no reflection).**
By the pointwise 2ab = a²+b²−(a−b)² summed over p = 2..n−2:
> **Σ_p d_p d_{p+1} = Σ_{i=2}^{n−1} d_i² − (d_2² + d_{n−1}²)/2 − (1/2)·Σ_p (d_{p+1}−d_p)².**
With reflection d_{n−1} = −d_2 (so d_{n−1}² = d_2²):
> **P = Σ_{i=2}^{n−1} d_i² − d_2² − (1/2)·Σ_{p=2}^{n−2} (d_{p+1}−d_p)².**   **(I1)**
Every RHS term is a square of an even integer (d even ⇒ d_{p+1}−d_p even ⇒ its
square ≡ 0 mod 4, so the half is an integer). This is an **exact integer identity**
expressing the *signed* P purely via *sign-blind* (squared) quantities. At 2^20:
P = −116,190,120 = 226,752,464 − 100 − 342,942,484 (Σd²=226.75M, d_2²=100,
Σ(d')²=685.88M).

**I2 (reflection halving of P).** The pair (d_p, d_{p+1}) reflects to
(d_{n−p}, d_{n+1−p}) = (−d_{p+1}, −d_p); its product is reflection-even, so the
sum doubles except for the central pair (d_k, d_{k+1}):
> **P = 2·Σ_{p=2}^{k−1} d_p d_{p+1} + d_k d_{k+1},**   with
> d_{k+1} = −d_k (n even) ⇒ d_k d_{k+1} = −d_k² ;  d_{k+1} = 0 (n odd) ⇒ d_k d_{k+1} = 0.

**I3 (mixed-term reflection collapse).** The reflection of the p-th term of M1 is
d_{n−p} sgn(d_{n+1−p}) = (−d_{p+1})·sgn(−d_p) = d_{p+1} sgn(d_p), the p-th term of
M2. Hence **M1 = M2**, and
> **M = 2·M1 = 2·Σ_{p=2}^{n−2} d_p sgn(d_{p+1}).**   **(I3)**
The two mixed pieces of X are not independent: reflection identifies them.

**I4 (mixed-term halving).** Same doubling, central pair (d_k, d_{k+1}):
> **M1 = Σ_{p=2}^{k−1} [d_p sgn(d_{p+1}) + d_{p+1} sgn(d_p)] + d_k sgn(d_{k+1}),**
> with d_k sgn(d_{k+1}) = −|d_k| (n even) or 0 (n odd).

**I5 (mixed term = TV − turning correction, exact).** Using
d_p sgn(d_{p+1}) = |d_p| A_p A_{p+1} and the case split of 1 − A_p A_{p+1}:
> **M1 = (TV − |d_{n−1}|) − 2·Σ_{p: A_p A_{p+1} = −1} |d_p| − Σ_{p: d_p≠0, d_{p+1}=0} |d_p|**
>     **= TV − |d_2| − 2·Σ_turn |d_p| − Σ_tie |d_p|,**   TV = Σ_{i=2}^{n−1}|d_i|.   **(I5)**
The residual after subtracting TV and boundary is exactly the turning-weighted
magnitude 2Σ_turn|d_p| (plus the tie-weighted piece) — the sign content.

---

## 3. Answers to the four task items

**(1) Is Σ_j d_j d_{j+1} sign-determined / expressible via Σ|d_j d_{j+1}| + boundary?**
Not sign-determined (both signs occur; at 2^20 it is strongly negative, but the
unimodal palindrome makes it positive). **Not** expressible via Σ|d_j d_{j+1}| +
boundary: the re-signings of route1 Thm B have the same |d|-sequence, same
boundary magnitude, same ties, yet P(g_alt) = −Σ|d_p d_{p+1}| and
P(g_uni) = +Σ|d_p d_{p+1}| (tie-free). It **is**, however, exactly expressible via
sign-blind squares by the energy identity **(I1)**: P = Σd² − d_2² −
(1/2)Σ(d_{p+1}−d_p)². That is the correct "exact integer identity, not an
inequality".

**(2) Does the mixed term reduce to a function of Σ|d_j|, ties, boundary?**
No. Reflection gives the exact collapse **M = 2M1** (I3) and the exact
TV-correction identity (I5), but M1 = Σ|d_p|·A_p A_{p+1} retains a free sign:
> M1(alternation, d = ±2) = −2n + 6 ;  M1(unimodal, d = +2|−2) = 2n − 10,
both palindromic even, with **identical Σ|d| = 2(n−2), ties = 0, boundary
|d_2| = 2**. Verified numerically (n = 30: −54 vs +50; n = 100: −194 vs +190).
So no function of (Σ|d|, ties, boundary) separates them. The turning-weighted
sum 2Σ_turn|d_p| is the irreducible sign carrier — the exact reflection analog of
route1 Thm B and padic's MSB/low-bit dichotomy.

**(3) Does the simplified X close the walls from cot-real + span alone? No.**
Substituting I3 and I1 gives the simplified form
> **X = (4/q)·Σ_p d_p sgn(d_{p+1}) − (4/q²)·[ Σd² − d_2² − (1/2)Σ_p(d_{p+1}−d_p)² ].**
At 2^20: (4/q)M1 = −1074.27 = −0.1267n (signed), (4/q²)P = −134.20 = −0.0158n
(sign-blind), X = −940.07 = −0.1109n. ✓ (S = 4·SDD + X = −2931, diff 0.)
The magnitude bound is unchanged by the regrouping: |M1| ≤ TV, |P| ≤ Σd², so
|X| ≤ (4/q)TV + (4/q²)Σd² = (2/q)·2TV + (4/q²)Σd² (identical to positive §4), and
|4·SDD| ≤ 4L_q²n (cot-real bound, L_q ≈ (1/π)log q). Hence
> S ≥ −4L_q²n − (4/q)TV − (4/q²)Σd² = −(19.63 + 0.28)n = −19.91n
> against the required −3n/5 − W = −0.63n: **deficit 19.28n, unchanged.**
The energy identity does not help because the third-difference energy
Σ(d_{p+1}−d_p)² that now appears is itself a level-3 (spacing-smoothness) object
(≈ 685.9M ≈ 80,900n at 2^20), not controlled by reflection + span. The sign of X
is the sign of M1 = the S-weighted TV, i.e. the same S-fluctuation the walls test;
that is why the measured X = −0.111n deviates in sign from the model +0.06n (the
exchangeable E[A_p A_{p+1}] = −1/3 forces E[M1] ≈ −TV/3, but the joint law of
(d_p, d_{p+1}) — a level-3 datum — decides the actual value). Reflection+evenness
cannot pin it.

**(4) Verification — 0 violations, both parities:**

| N | n | parity | S | P = Σd d | M = Σ[d sgn+…] | M1 = M2 | X | S = 4SDD+X |
|---|---|---|---|---|---|---|---|---|
| 2^20 | 8478 | even | −2931 | −116,190,120 | −999,604 | −499,802 | −940.0704 | −2931.0000 (0.0) |
| 4834 | 125 | odd | −84 | −162,720 | −6,836 | −3,418 | −47.2914 | −84.0000 (0.0) |
| 5188 | 118 | even | −83 | −259,092 | −8,520 | −4,260 | −39.2498 | −83.0000 (0.0) |
| 4078 | 101 | odd | −26 | −91,296 | −2,208 | −1,104 | −11.1828 | −26.0000 (3.6e−15) |

Identities I0–I5 all `True` (exact integer equality) on all four anchors;
reflection d[j]=−d[m−1−j] and evenness d≡0 mod 2 hold; the central element obeys
d_k = −d_{k−1} (even n) resp. d_k = 0 (odd n).

---

## 4. Bottom line

1. **Σ d_j d_{j+1}** is exactly the sign-blind expression
   P = Σd² − d_2² − (1/2)Σ(d_{j+1}−d_j)² (I1) — an exact integer identity with no
   sign on the right; reflection merely sets d_{n−1}² = d_2².
2. **The mixed term** collapses by reflection to M = 2M1 = 2Σ d_p sgn(d_{p+1})
   (I3), and M1 = TV − |d_2| − 2Σ_turn|d_p| − Σ_tie|d_p| (I5); it does **not**
   reduce to Σ|d|, ties, boundary — M1 is the S-weighted TV with free sign
   (alternation −2n+6, unimodal 2n−10 on identical |d|-data).
3. **Simplified X** = (4/q)M1 − (4/q²)P, with P energy-expressible. Feeding it
   into S = 4·SDD + X leaves the wall **unprovable** from cot-real + span alone:
   exact deficit 19.28n, because the surviving signed term M1 and the
   third-difference energy are both level-3 spacing objects.
4. The verdict for the desk is **unchanged**: the X-term reflection identities are
   exact and structurally complete (they are precisely the content of reflection +
   evenness for X, matching padic's "halving + balance, nothing else"), but they
   do not produce a new n-scale bound; the missing input is still the level-3
   joint law of (d_p, d_{p+1}) (H2.3 / S-FLUC / H(ε)).

## 5. Files

* `xterm_verify.py` — anchor reproduction + identities I0–I5 + simplified X,
  verified on 2^20 and the failure census 4834/5188/4078 (0 violations, both
  parities). Run `py -3 xterm_verify.py`.
* `xterm_extra.py` — M1 sign-freedom certificates (alternation vs unimodal) and
  the energy-parametrized X decomposition at 2^20.
