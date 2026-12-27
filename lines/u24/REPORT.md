# u24 report — rigid-pattern sieve upper bounds × almost-all r(N): the UPPER wall (5m ≤ 2n)

Workdir `F:\GoldBach\hpe_work\u24`. **No submission.** Briefings read: cover/REPORT.md,
knapsack/REPORT.md, prove_b/REPORT.md. All numerics below are exact (Miller–Rabin /
sieve; 0 mismatches/0 violations on the stated checks) unless flagged as an
asymptotic `≪`/`(1+o(1))`.

## 0. Verdict (up front)

**The upper wall does NOT close from these inputs. Verdict: DEFICIT** (not
closed-off-exceptional-set, not dead — the wall is presumably true and a
level-3 input would close it; the deficit is in the inputs, quantified below).

* **(1) Selberg reflected 12-prime upper bound — PROVED (self-contained, uniform).**
  Lemma 1: for **fixed** offsets, the reflected alternating-window count is
  ≪ 𝔖·N/log¹²N, **uniformly in the offsets** (no Bombieri–Vinogradov needed: the
  error is the trivial per-residue-class bound). Verified exactly: ν(p)-formula
  0/5000 mismatches, |A_d| = ν(d)N/d + O(ν(d)) 0/11040, W-vs-bound ratio ≲ 5.7e-10.

* **(2) The run organization does NOT rescue the offset sum.** The honest bound is
  `b ≲ 12.876·(C₁₂·C_s′)¹ᐟ⁶·N/log²N` (Lemma 4), where C₁₂ = 2¹²·12! ≈ 1.96×10¹²
  (classical Selberg constant) and C_s′ = H⁻⁵·Σ_{span≤H} 𝔖 ≈ 0.002 (measured, O(1)).
  Summing over **runs** instead of offsets only replaces the 5-parameter shape sum
  by a 2-parameter family that is *already* absorbed by the span split. Corrections:
  k_max(N) ≈ **ln N** (not lnN/lnlnN as knapsack wrote); uniform-alternation runs
  contribute ≪ N²/log¹²N (negligible).

* **(3) Conditional on r(N) ≥ c·N/log²N off ≪X^{1−δ} (Montgomery–Vaughan):
  5m ≤ 2n does NOT follow for all large non-exceptional N.** The almost-all input
  only fixes the *scale* of n (making the target 2n/5−c larger); the sieve bound on
  b is n-independent, so the ratio is what matters:

  | constants | best provable b | vs sharp target 0.4n−c | vs sufficient n/15 |
  |---|---|---|---|
  | fantasy (C₁₂=1, C_s′=0.00201) | 6.93·n | **factor 17.3** | factor 104 |
  | classical (C₁₂=2¹²·12!) | 775·n (trivial) | **factor ≈ 1940** | factor ≈ 1.2×10⁴ |

  **Exact gap:** to close the wall one needs b ≪ 0.4n − c ≈ 0.264·N/log²N
  off-exceptional; the strongest available input bound is
  12.876·(C₁₂C_s′)¹ᐟ⁶·N/log²N ≥ 4.57·N/log²N (even granting a *perfect* sieve
  constant C₁₂=1). The inputs are jointly consistent with b(N) ≍ N/log²N at every
  N — i.e. with the wall failing at every non-exceptional N — so **no argument from
  these inputs can confine failures to the exceptional set.**

---

## 1. Setup and the wall (prove_b normalization)

N even; G(N) = {p ≤ N/2 : p, N−p prime}, n = r(N) = |G(N)|, elements
x₁<…<xₙ, gaps gᵢ = x_{i+1}−xᵢ (even). Peaks (strict) at positions 2..n−2;
m = #peaks; **b** = #peak pairs at distance 2 = #"alternating 5-gap windows"
(6 consecutive elements, gaps g₁<g₂>g₃<g₄>g₅); **c** = #peak-components.
Exact (Thm U, prove_b; re-verified here on 14 947 N, 0 violations):
`m = c + b`, and `5m > 2n ⟺ 5b > 2n − 5c ⟺ b > 2n/5 − c`; sufficient clean form
`b ≤ n/15 ⟹ 5m ≤ 2n`.

A window at base t has offsets `0 < h₁ < … < h₅` (hⱼ = prefix sums of its 5 gaps)
and needs **12 primes**: t+hⱼ and N−(t+hⱼ), j = 0..5. The reflected singular
series is 𝔖(h;N) = Π_p (1−ν(p)/p)(1−1/p)^{-12}, ν(p) = |{−hⱼ mod p} ∪ {N−hⱼ mod p}|.

**Census correction.** Half-line upper-wall failures for even N ∈ [64, 60000]:
**{644, 1658, 4834, 5188}** (last = 5188 ✓). prove_b's "2 upper failures" was
incomplete — it missed 644 and 1658. (cover's "smallest failure 412" is the
*full-line* wall, where the middle-pair peak term `[N−2xₙ > g_{n−1}]` first tips
the balance; the half-line and full-line walls differ by exactly that one reflected
4-prime condition, which is why the censuses disagree.) Real G(N) at 2²⁰: n=4239,
m=1395, c=816, b=579 — matches prove_b's table exactly.

**Almost-all normalization correction.** For the half-line count n = r(N),
Montgomery–Vaughan give r(N) = (1+o(1))·**C₂**·Π_{p|N,p odd}(p−1)/(p−2)·N/log²N off
≪X^{1−δ}, with C₂ = 0.6601618… (= 1 for N = 2^k). prove_b's "n ≈ 1.32N/log²N" is the
*ordered* count (factor 2 too large); the correct c in r(N) ≥ cN/log²N is **C₂ ≈ 0.660**.
This doubles prove_b's "factor ≈ 57" (should be ≈ 114).

---

## 2. Lemma 1 — uniform reflected k-tuple upper bound (fixed offsets)

**Lemma 1 (reflected Selberg, self-contained).** Let N be even and
0 = h₀ < h₁ < … < h₅ ≤ N/2 with ν(p) = |{−hⱼ mod p} ∪ {N−hⱼ mod p}| ≤ 12 and
𝔖 = Π_p (1−ν(p)/p)(1−1/p)^{-12}. Then
`W(h;N) := #{t ≤ N/2 : t+hⱼ, N−t−hⱼ prime ∀j} ≪ 𝔖·N·(log(2h₅+3)/log N)¹²/log¹²N`,
uniformly in h and N, with absolute implied constant C₁₂. Classical constant
C₁₂ = 2¹²·12! ≈ 1.96×10¹²; a fully elementary argument (no BV) gives
C₁₂ ≤ (26e^{−γ})¹²·12!·2¹²·C₀ ≈ 10²⁴–10²⁷.

*Proof sketch (why uniformity in h is free).* Sieve the polynomial
P(t) = Π_j (t+hⱼ)(N−t−hⱼ) over t ≤ N. A_d = {t ≤ N : d | P(t)} has
`|A_d| = ν(d)·N/d + O(ν(d))`, ν(d) = |{−hⱼ mod d} ∪ {N−hⱼ mod d}| ≤ 12^{ω(d)} —
counting plain residue classes, **no prime-counting**, hence no Bombieri–Vinogradov
and no dependence of the error on h. The Λ² upper-bound sieve
(Halberstam–Richert, *Sieve Methods*, Ch. 2–3) gives
`S(A,P,z) ≪ N·V(z) + Σ_{d<z², d|P(z)} 3^{ω(d)}|r_d|`; with z = N^{1/26} the error is
≪ N^{1/13}log^{O(1)}N ≪ N/log¹²N, and V(z) = Π_{p<z}(1−ν(p)/p) ≍ 𝔖·(log z)^{-12}
(up to the (log(2h₅+3)/log z)¹² reflection factor ≤ (log N/log z)¹² = 26¹²).
∎

*Verification:* `verify_selberg.py` — (A) ν(p) union-formula vs direct count of
{t mod p : P(t) ≡ 0}: **0/5000**; (B) |A_d| = ν(d)N/d + O(ν(d)) for composite d:
**0/11040**, worst |r_d|/ν = 0.294; (C) exact W vs the bound over 6132 zigzag
patterns, max ratio 5.7×10⁻¹⁰. All pass.

**Key arithmetic the reports missed — the mirror congruence.** ν(p) includes the
mirror classes {N−hⱼ}. For N ≡ 1 (mod 3) every reflected window is forced to have
**all five gaps ≡ 0 (mod 6)** (else ν(3)=3 and 𝔖=0). Verified: all 579 windows of
G(2²⁰) have all gaps ≡ 0 mod 6, min window span 120. So 𝔖 is supported on an
admissible *lattice* of shapes (density ~1/6⁵ at N≡1 mod 3), not on all N⁵ shapes —
this is why prove_b's "Σ_σ 𝔖(σ) ≈ (N/2)⁵/9" overestimates by a constant ~10²–10³,
but it does **not** change the Θ(H⁵) scaling (Lemma 2).

**References (standard results).** Λ² sieve / uniform k-tuple bound:
H. Halberstam & H.-E. Richert, *Sieve Methods*, Academic Press 1974, Ch. 2–3
(the constant 2^k k! for the k-dimensional sieve is the standard quoted one; cf.
D. Goldston, J. Pintz, C. Yıldırım, *Primes in tuples I*, arXiv:math/0508185, and
J. Maynard, *Small gaps between primes*, arXiv:1311.4600, where this bound is used
as a black box). Singular-series average: P. X. Gallagher, *On the distribution of
primes in short intervals*, Mathematika 23 (1976) 4–9. Almost-all Goldbach:
H. L. Montgomery & R. C. Vaughan, *The exceptional set in Goldbach's problem*,
Acta Arith. 27 (1975) 353–370 (arXiv re-exposition: J. Pintz, arXiv:1804.09084).

---

## 3. Lemma 2–4 — the sum over offsets, the run structure, and the honest bound

**Lemma 2 (shape-mass = Θ(H⁵), corrected constant).** For even N, the reflected
singular-series mass over all window shapes of span ≤ H is
`Σ_{h : Σg ≤ H} 𝔖(h;N) = C_s′·H⁵·(1+o(1))` with C_s′ = O(1)
(empirically C_s′ ≈ 0.0010 at H=200, 0.0020 at H=300 on the mod-6 lattice at
N=2²⁰; provably ≤ 2¹¹·Π_p(1+O(p^{-2}))·(1/6⁵) < 10). The mirror congruence shifts
the constant (by ~6⁻⁵·…) but leaves the H⁵ scaling intact.

**Lemma 3 (span budget; re-verified).** b = b_{≤H} + b_{>H} with
`b_{>H} ≤ 12.5·N/H` (a window of span > H contains a gap > H/5; each gap lies in
≤ 5 windows; total span ≤ N/2). Verified **0 violations** at every breakpoint over
14 947 N ≤ 30000.

**Lemma 4 (honest bound).** Combining Lemmas 1–3 and optimizing H:
`b ≪ [12.5/(2.5^{1/6}) + 2.5^{5/6}]·(C₁₂C_s′)¹ᐟ⁶·N/log²N
   = 12.876·(C₁₂C_s′)¹ᐟ⁶·N/log²N`, attained at H* = (2.5/(C₁₂C_s′))¹ᐟ⁶·log²N.

**Run structure contributes nothing (the lead's step (2), resolved).** A maximal
alternation run is (i) **uniform (a,b)**: gaps alternate a,b,…,a — a 2-parameter
family at *any* length (the offsets are {j·d, j·d+a} for j ≤ k+1, d = a+b); by the
run-cost lemma (cover Lemma B, re-verified here: 0 mismatches on the modular facts
and the (k+1)·primorial(k+1) table) it needs q|d for all q ≤ k+1, so its (a,d)-mass
sits on the lattice d ≡ 0 mod P(k+1); its total b-mass is
≪ Σ_k Σ_{a,d} 𝔖_{a,d,k}·N/log^{4k+8}N ≪ N²/log¹²N·(logN)^{O(1)} — **negligible**; and
(ii) **shape-varying**: 5 free gap parameters per window, no span cost beyond the
trivial, so it is priced *only* by the span split (Lemma 4). Hence
"sum over runs" = "sum over (a,d) for uniform runs" (2 params ≤ H²) + "span split
for the rest" (H⁵): **the 5-parameter shape sum is irreducible**, and replacing
offsets by runs does not shrink it. The claim "R ≤ k_max runs" is also misstated:
the number R of maximal runs is ≤ C/2 (unbounded, up to ~n/2); it is the *length of
one uniform run* that is ≤ k_max(N) = max{k : (k+1)·primorial(k+1) ≤ N−6}
= (1+o(1))·**ln N** (verified: k*(2¹⁶…2²²) = 11, 11, 15, 15 vs ln N = 11.09, 12.48,
13.86, 15.25 — **not** lnN/lnlnN as knapsack §4 wrote).

**Consistency (the inputs cannot rule out failure).** The per-shape allowance
Σ_{span≤H*} 𝔖·N/log¹²N ≈ C_s′·(H*)⁵·N/log¹²N with H* = c·log²N is itself ≍ N/log²N
≫ 0.4n — i.e. the sieve permits b ≍ N/log²N at *every* N. Nothing in (per-shape
12-tuple bounds) + (span) + (run-cost) + (almost-all r(N)) forces b below 2n/5−c.

---

## 4. The almost-all input: exact analysis

Assume (MV): r(N) = (1+o(1))·C₂·Π_{p|N,p odd}(p−1)/(p−2)·N/log²N for all even
N ≤ X off a set of size ≪ X^{1−δ}. Then n ≥ (1−o(1))·0.66016·N/log²N off-exceptional.

(i) **Pointwise:** the sharp target is b ≤ 2n/5 − c ≥ (1−o(1))·0.264·N/log²N.
The sieve bound (Lemma 4) is n-independent, so
`b/(2n/5−c) ≲ 12.876·(C₁₂C_s′)¹ᐟ⁶/(0.4·0.66016) = 48.8·(C₁₂C_s′)¹ᐟ⁶`
= **17.3** (fantasy C₁₂=1) / **≈1940** (classical C₁₂=2¹²·12!). No closure.

(ii) **The N-average route also fails.** Σ_{N≤X} b(N) = Σ_shapes Σ_t #{N ≤ X : 6-shift
pattern} ≪ Σ_shapes Σ_{t≤X} 𝔖′·X/log⁶X ≪ X⁷/log⁶X (useless), and with the span split
Σ_N b(N) ≪ (C₁₂C_s′)¹ᐟ⁶X²/logX, which only gives
|{N ≤ X : wall fails}| ≪ (C₁₂C_s′)¹ᐟ⁶X·logX — no better than the trivial X. The
failures are **not** confined to the exceptional set by any available input.

(iii) **Why this is the same wall as cover/prove_b.** The wall is a *level-3* statement
(joint law of consecutive gaps); the almost-all r(N) bound is *level-1* (scalar). The
sieve+span bound is the strongest level-3 statement available and misses by the factor
above. Closing it needs exactly cover's H(ε) (|L3(k,l) − n Ĝ(k)Ĝ(l−k)Ĝ(−l)| ≤ εn with
ε ≤ 2/15−O(W/n)) or prove_b's Conjecture U (b ≤ 2n/5−c), i.e. uniform
Hardy–Littlewood for reflected k-tuples, k ≤ ~30, span ≤ c·log²N, error o(N/log^k N).

---

## 5. Corrections to the premises (verified)

1. **Half-line census** (5m>2n, N ≤ 60000): {644, 1658, 4834, 5188} — prove_b's
   "2 upper failures" missed 644, 1658. Last failure 5188 (confirmed).
2. **Almost-all constant**: prove_b's "n ≈ 1.32N/log²N" is the ordered count; the
   half-line n has c = C₂ = 0.66016 (their "factor ≈ 57" should be ≈ 114).
3. **k_max ≈ ln N**, not lnN/lnlnN (knapsack §4).
4. **"Admissible violator for every N ≥ 62 / 55,740" (knapsack/cover) used the
   non-reflected free-class test.** With the *reflected* (mirror) test — validated
   here against real G(N), 0 failures for N ≤ 2000 — the truth is:
   * minimal violator [2,10,2,10,2,4,2,10,2,10,2] (span 56, 5m−2n = +1):
     reflected-admissible iff N ∈ **15 classes mod 2310** (smallest N = 210);
     the n=12 family (spans ≤ 200) covers 30 even classes mod 2310 (smallest 150).
   * pure-alternation violators (5m−2n = k−4): reflected-admissible only in residue
     classes; smallest N: k=5→294 (35 mod 2310), k=6→1296 (1400 mod 30030),
     k=7→1506 (560 mod 30030), k=8→1716 (3465 mod 510510), k=9→4290 (3780 mod
     9699690), k=10→23218 (129360 mod 9699690). (cover's "every N ≥ 55,740" for the
     k=9 (30,2280) big-span template is the non-reflected test.)
   These still leave **infinitely many N** with a locally admissible U-violating
   template (the template/sieve gap is unchanged; the "deficit k_max−4 ≈ lnN" claim
   survives with reflected residue conditions).
5. **Reflected singular series vanishes on small spans** — the mirror congruence
   (Lemma 1 remark) concentrates 𝔖 on the mod-6 lattice, lowering C_s′ to ≈0.002.

---

## 6. Bottom line

1. **The uniform reflected 12-prime Selberg upper bound is provable, self-contained,
   and uniform in offsets** (Lemma 1) — but it is *pointwise*, and the sum over the
   ~H⁵ admissible shapes (Lemma 2) blows it up; the span split (Lemma 3) is the best
   available use, giving b ≲ 12.876·(C₁₂C_s′)¹ᐟ⁶·N/log²N (Lemma 4).
2. **Organizing windows into alternation runs does not help** (step (2) fails): uniform
   runs are a 2-parameter family with negligible mass (≪N²/log¹²N); shape-varying runs
   keep 5 parameters and are priced only by the span split. k_max ≈ lnN (correction).
3. **The almost-all input does not close the wall** (step (3): NO): the sieve bound is
   n-independent, so the ratio b/(2n/5−c) ≈ 48.8·(C₁₂C_s′)¹ᐟ⁶ = **17.3 (fantasy) /
   ≈1940 (classical)**; the N-average route gives no sub-linear exceptional bound.
   The inputs are jointly consistent with the wall failing at every non-exceptional N.
4. **Verdict: DEFICIT.** Exact gap: need b ≲ 0.264N/log²N off-exceptional, provable
   only b ≲ 4.57N/log²N even with a perfect sieve constant. The missing input is
   level-3 (joint consecutive-gap law): cover's H(ε) with ε ≤ 2/15, or uniform
   reflected k-tuple HL for k ≤ ~30 over span ≤ c·log²N with error o(N/log^k N).

## 7. Files

* `verify_selberg.py` — Lemma 1: ν(p) exactness, |A_d| identity, W-vs-bound.
* `verify_split.py` — Thm U identities, span budget b_{>H} ≤ 12.5N/H, census,
  table at 2¹⁶…2²², C_s′ measurement.
* `verify_runcost.py` — Lemma B, run-cost table, k_max, reflected local-admissibility
  test (validated against real G(N)), violator residue classes.
* `verify_final.py` — extended census + diagnostics, mod-6 lattice C_s′, alternation
  violator residue analysis, n=12 family coverage.
* `REPORT.md` — this report.
