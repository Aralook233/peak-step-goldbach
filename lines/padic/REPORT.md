# padic report — 2-adic / dyadic layered decomposition of S (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\padic`. **No submission.** Reads: newtool/REPORT.md
(T4: S = Σ sgn(g_i−g_{i−1})·sgn(g_{i+1}−g_i), walls 5m≤2n ⟺ S≥−3n/5−W and
5m≥n ⟺ S≤n/5−W, Eulerian mean S=−(n−3)/3), route1/REPORT.md (Lemma 1:
d_{n+1−i}=−d_i, S≡−1_{d_k≠0} mod 2), prove_a/PeakReduce.lean (g:ℕ→ℕ, n, strict
peaks). All three lead facts and every lemma below verified **0 violations** on
real G(N) for 211 N instances spanning both residue classes N≡0 mod 4 and
N≡2 mod 4, plus N=2^20 (n=8478). Scripts: `padic_decomp.py`, `verify_extra.py`,
`verify_eulerian.py`.

## 0. Verdict (up front)

**The 2-adic layering does NOT close either wall, and it does NOT produce a
new independent residual — it re-derives the same wall object E_N, now split
into exact per-dyadic-level pieces with one genuinely new structural theorem
(the per-level sign balance).** The decisive reason is a clean dichotomy that
the task's framing blurs:

> **The sign is an ARCHIMEDEAN (high-bit / MSB) datum; the "2-adic" symmetry
> data (evenness, v₂, central reflection mod 2^k, the twisted-sum line pinning)
> is LOW-BIT. They do not meet: x mod 2^k does not determine sign(x).**

Everything reflection + oddness can say about S is exact but *sign-blind at
n-scale*: it gives the parity S≡−1_{d_k≠0} (mod 2), the halving
S = 2S_half − 1_{d_k≠0}, and the per-level balance N_b^+ = N_b^− (the new
theorem), and **nothing else**. The explicit all-odd palindromic extremizers
(alternation → S=−(n−3), unimodal → S=n−5) realize both extremes while
satisfying every low-bit fact (1),(2),(3) — so reflection+oddness cannot pin
S at −n/3. The Eulerian value −(n−3)/3 is the *uniform-residue* prediction
(turning probability 2/3), i.e. the level-3 spacing law, re-expressed 2-adically.
The residual R_padic := S + (n−3)/3 = E_N, and the walls are exactly
R_padic ∈ [−4n/15 − 1 − W, 8n/15 − 1 − W].

---

## 1. Setup (desk convention)

N even; G(N) = {s_1<…<s_n} = {p∈[3,N−3] : p, N−p prime} (full antipodal set,
n = r(N)); gaps g_i = s_{i+1}−s_i (even); d_i = g_i − g_{i−1} =
s_{i+1} − 2s_i + s_{i−1} (i = 2..n−1); A_i = sign(d_i); S = Σ_{i=2}^{n−2}
A_i A_{i+1}.  In 0-based arrays (m = n−2) write d[j] = d_{j+2}, A[j] = sign
d[j]; then skew-symmetry is **d[j] = −d[m−1−j]** and S = Σ_j A[j]A[j+1].

## 2. The three lead facts — verified and sharpened

**Fact 1 (evenness), exact.** d_i = s_{i+1} − 2s_i + s_{i−1} is even, i.e.
v₂(d_i) ≥ 1, for every i. *Proof:* s_{i±1} odd ⇒ s_{i+1}+s_{i−1} even and
2s_i even. **Sharpening (Fact 1′, mod-4):**
> d_i ≡ 0 (mod 4) ⟺ s_{i+1} ≡ s_{i−1} (mod 4);  d_i ≡ 2 (mod 4) ⟺ s_{i+1} ≢ s_{i−1} (mod 4).
(So v₂(d_i)=1 ⟺ s_{i±1} differ mod 4.)  Verified 0 violations.

**Fact 2 (balanced parity), exact.** v_i := s_i − N/2 is integer (N even) and
all v_i have the SAME parity: **v_i ≡ 1 (mod 2) if N≡0 (mod 4), v_i ≡ 0 if
N≡2 (mod 4).** *Proof:* v_i = odd − (N/2).  Verified 0 violations. Writing
v_i = p + 2w_i (p = common parity) gives the clean second-difference form
d_i = v_{i+1} − 2v_i + v_{i−1} = 2·(w_{i+1} − 2w_i + w_{i−1}); the reflection is
v_{n+1−i} = −v_i exactly.

**Fact 3 (dyadic line pinning), exact and sharpened.** For modulus 2^k, put
z(a) := Σ_{s∈G} e^{2πi a s / 2^k}. Reflection s↦N−s gives
z(a) = e^{2πi a N/2^k} · z̄(a). With M := N/2^{v₂(N)} (odd):
> **z(a) = ρ(a)·e^{iπ a M/2}, ρ(a) ∈ ℝ.**
At the maximal axis modulus **k = v₂(N)+1** this is z(a) = (−1)^a z̄(a), i.e.
**z(a) ∈ iℝ for odd a and z(a) ∈ ℝ for even a**; for k ≤ v₂(N) it is always
real; for k > v₂(N)+1 it is pinned to the line at angle πaN/2^k (not an axis).
Verified to ≤1e−12 relative (e.g. N=2^20: a=1 → Re=0, |Im|=530.295;
a=2 → Im=0, Re=−44.478).  This is the *Fourier side of the low-bit reflection*:
the twisted sums live entirely on one axis per parity of a.

## 3. The central correction: sign is high-bit, not low-bit

The task asks to "express sgn(g_i−g_{i−1}) via the most-significant differing
binary digit … a sum over dyadic levels … determined by the chain mod 2^k".
The first half is right and is the only correct limb expansion; the second
half ("mod 2^k") is **false for a fixed k**:

> x mod 2^k does **not** determine sign(x). Counterexample: 3 ≡ −1 (mod 4),
> yet sign(3)=+1, sign(−1)=−1. The 2-adic residue (low bits) is sign-blind.

The correct expansion is by the **MSB** (most significant differing digit),
whose level index is the archimedean magnitude, not a congruence:

> **Lemma 0 (binary-limb / MSB decomposition of the sign).** For x ≠ 0,
>   sign(x) = Σ_{b≥0} η_b(x),   η_b(x) := sign(x)·1_{2^b ≤ |x| < 2^{b+1}}.
> η_b(x) = +1 iff x ∈ [2^b, 2^{b+1}−1], −1 iff x ∈ (−2^{b+1}, −2^b], else 0.
> Each η_b is determined by x mod 2^{b+1} **together with the archimedean bound
> |x| < 2^{b+1}**; the level index b = ⌊log₂|x|⌋ is itself archimedean.

Verified exhaustively (0 violations) on ±[1..2000] and large mixed-parity x.
Consequently the "dyadic levels" are *magnitude scales*, and no purely
congruence (mod 2^k) argument can separate the levels — the modulus must grow
with the gap amplitude, which is exactly the spacing law.

## 4. The exact dyadic layering of S

**Lemma 1 (level decomposition of S).** A_i = Σ_{b≥1} η_b(d_i) (b≥1 since d_i
even), and
> **S = Σ_{b,b′≥1} S^{(b,b′)},  S^{(b,b′)} := Σ_{i=2}^{n−2} η_b(d_i) η_{b′}(d_{i+1}).**
S^{(b,b′)} = (same-sign pairs with MSB-levels (b,b′)) − (opposite-sign pairs).
Each S^{(b,b′)} is an exact signed integer; Σ_{b,b′} S^{(b,b′)} = S identically
(verified: −295, −655, −641, −2931 at N = 2^16, 65538, 10^5, 2^20 — all equal
S). The diagonal S^{(b,b)} is the autocorrelation *within one scale*; the
off-diagonal is the *cross-scale* coupling.

**Lemma 2 (per-level sign balance — the new theorem).** For every MSB level b,
> **N_b^+ = N_b^−**,  N_b^± := #{i ∈ [2,n−1] : ⌊log₂|d_i|⌋ = b, ±d_i > 0}.
Equivalently Σ_i η_b(d_i) = 0 for every b, hence Σ_i A_i = 0. *Proof:* the
reflection i ↦ n+1−i is a fixed-point-free involution with d_{n+1−i} = −d_i,
so |d| (hence the MSB level) is preserved and the sign flips; it bijects the
"+" indices of level b onto the "−" indices.  Verified 0 violations at every
level on every N.

**Lemma 2′ (valuation-level balance, low-bit companion).** For every valuation
ℓ ≥ 1, #{i : v₂(d_i)=ℓ, d_i>0} = #{i : v₂(d_i)=ℓ, d_i<0}. *Proof:* reflection
preserves v₂ (since v₂(−x)=v₂(x)) and flips sign. Verified 0 violations
(valuation histograms at 2^20: {1:…} all level counts even).

**Lemma 3 (central residue symmetry).** r_i := s_i mod 2^k satisfies
r_{n+1−i} ≡ N − r_i (mod 2^k) for every k; for k = v₂(N)+1 this is
r_{n+1−i} ≡ 2^{k−1} − r_i (mod 2^k) because N ≡ 2^{k−1} (mod 2^k). Verified 0
violations. This is just the antipodal symmetry restricted mod 2^k — it carries
no information beyond reflection (it is *how* Lemma 1's skew-symmetry arises).

**Lemma 4 (parity, = route1 Lemma 1).** S ≡ −1_{d_k≠0} (mod 2), with the parity
carried entirely by the central fixed point P_k = A_k A_{k+1} = −A_k².

## 5. How far does −(n−3)/3 emerge from reflection + oddness alone?

**It does not — the residual is the entire deviation.** Precisely:

**Thm (reflection+oddness = parity + halving + level balance, nothing else).**
For the class of *palindromic gap sequences of odd s* (all s_i odd, d_i even,
s_{n+1−i} = N−s_i), the only constraints on S are
(i) S = 2S_half − 1_{d_k≠0} (halving, Lemma 1 of route1),
(ii) S ≡ −1_{d_k≠0} (mod 2),
(iii) N_b^+ = N_b^− and N_ℓ^+ = N_ℓ^− for every level (Lemmas 2, 2′).
These are consistent with the **full** range [−(n−3), n−5]:

| family (all-odd s, palindromic, d even) | S | status |
|---|---|---|
| alternation g = 2,4,2,4,… (d ≡ ±2) | −(n−3) | U-wall violator (all n ≥ 12) |
| unimodal g = 2,4,…,2k,…,2 | n−5 | L-wall violator (all n ≥ 8) |

(Verified exactly: n=12/30/100 → S = −9/−27/−97 and 7/25/95, all s odd, all d
even.)  Both extremizers satisfy Facts 1,1′,2,3 and Lemmas 1–4. Hence
**−n/3 is not a consequence of reflection+oddness; it is the value forced by the
uniform distribution of the prime residues — i.e. the spacing law.**

**The Eulerian value in dyadic form.** In the exchangeable model every adjacent
sign pair has E[A_i A_{i+1}] = −1/3, so E[S^{(b,b′)}] = −N^{(b,b′)}/3 where
N^{(b,b′)} := #adjacent pairs with MSB-levels (b,b′).  The measured per-block
ratio S^{(b,b′)}/N^{(b,b′)} is **not** flat at −1/3 — it is ≈ 0 at small scales
and saturates to ≈ −1 at large scales (large gaps are isolated peaks), the
global S/N ≈ −0.34 ÷ −0.36 being the weighted average (table, 2^20):

| scale block | S^{(b,b)}/N^{(b,b)} | S^{(b,b)} | N^{(b,b)} |
|---|---|---|---|
| b=4 | −0.139 | −22 | 158 |
| b=5 | −0.213 | −64 | 300 |
| b=6 | −0.490 | −354 | 722 |
| b=7 | −0.823 | −503 | 611 |
| b=8 | −0.985 | −262 | 266 |
| b=9 | −1.000 | −44 | 44 |

This is the *dyadic signature of the spacing law* (the "isolated large gap"
structure, the arithmetic cousin of PeakReduce's not_adjacent_peaks): it is
empirical, not a reflection/oddness consequence.

## 6. The exact residual R_padic (new decomposition, same constants)

Define the per-level correlation defect D_{b,b′} := S^{(b,b′)} + N^{(b,b′)}/3.
Since Σ_{b,b′} N^{(b,b′)} = n−3−D0 (D0 = # tie-adjacent sign pairs), Lemma 1
gives the exact split
> **R_padic := S + (n−3)/3  =  D0/3  +  Σ_{b,b′} D_{b,b′}.**
R_padic = E_N (the hpe_items residual), and the walls are exactly
> **U-wall ⟺ R_padic ≥ −4n/15 − 1 − W ;  L-wall ⟺ R_padic ≤ 8n/15 − 1 − W,**
W = 3 − B + 2T1 + T0.  (Re-verified with exact rational arithmetic, 0
violations on 1967 N.) At 2^20: S = −2931, (n−3)/3 = 2825, R_padic = −106;
D0 = 332, Σ_{b,b′}N^{(b,b′)} = 8143, Σ D_{b,b′} = −216.67, so R_padic =
110.67 − 216.67 = −106.  The decomposition is exact but the *defects*
D_{b,b′} are precisely the n-scale objects the desk needs and reflection+oddness
cannot bound: controlling Σ D_{b,b′} to O(n/15) is exactly the level-3 spacing
equidistribution H(ε) of newtool §2(D), re-expressed per dyadic scale.

## 7. Verdict, itemized (answer to the four task items)

1. **Facts 1–3 verified** (0 violations, both N mod 4 classes), and sharpened:
   Fact 1′ (mod-4 classification of v₂), Fact 2 (parity = N mod 4), Fact 3
   (z(a) = ρ·e^{iπaM/2}; axis at k=v₂(N)+1, real at k≤v₂(N), line at k larger).
   New dyadic identities found: **MSB-level balance N_b^+ = N_b^− (Thm),
   valuation-level balance N_ℓ^+ = N_ℓ^− (Thm), MSB-level decomposition
   S = Σ S^{(b,b′)} (exact).**
2. **Binary-limb expansion:** correct form is the MSB decomposition
   sign(x) = Σ_b η_b(x), η_b = ±1 on the dyadic interval [2^b, 2^{b+1}); it is
   *archimedean*, and "the chain mod 2^k" determines a level only together with
   |d_i| < 2^{b+1} (the modulus must grow with the gap). The 2-adic valuation
   (low-bit) layering is sign-blind and cannot express the sign.
3. **Central symmetry → per-level identities:** reflection gives exactly
   Lemma 2 (per-level sign balance), Lemma 2′ (valuation balance), Lemma 3
   (residue symmetry), Lemma 4 (parity). These are the *complete* consequence of
   reflection+oddness; they carry S no further than parity + halving, and the
   all-odd extremizers show S still ranges over [−(n−3), n−5]. −(n−3)/3 does
   **not** emerge; the residual is the entire deviation.
4. **Verdict:** no provable per-level bound closes either wall. The 2-adic
   layering yields exact structure but no n-scale control, because the sign
   lives at the archimedean top bit while the 2-adic symmetries live at the low
   bits, and the bridge (the gap-magnitude/spacing law) is the unprovable
   level-3 input. The "new residual" is **R_padic = E_N** with the *same*
   wall constants (−4n/15−1−W, 8n/15−1−W), now written as the exact per-level
   split R_padic = D0/3 + Σ_{b,b′} D_{b,b′}. Same wall, new decomposition.

## 8. Files

* `padic_decomp.py` — Facts 1,1′,2,3; Lemma 0 (MSB sign); Lemmas 1–4 (level
  decomposition, per-level balances, residue symmetry, parity); extremizers;
  exact-rational wall↔R_padic equivalence; uniform-residue model.  **0 violations.**
* `verify_extra.py` — valuation-level balance + valuation histograms. 0 violations.
* `verify_eulerian.py` — per-level S^{(b,b′)}/N^{(b,b′)} tables (the −1/3 drift).
