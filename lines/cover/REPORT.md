# cover report — certifying the S-walls from small-moduli covering alone (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\cover`. **No submission.** Briefing: template/REPORT.md,
route1/REPORT.md, newtool/REPORT.md; covering engine: template/core.py `local_analysis`
(exact, Q = 47, pins by deterministic Miller–Rabin).

## 0. Verdict (up front)

**A full covering certificate does NOT exist.** The best certificates built from
(i) palindrome + even positive gaps + span ≤ N−6, (ii) the q-cover admissibility
facts (with the exact pin logic), (iii) the alternation/flat/ΛV lemmas are:

* **U-wall.** Every maximal alternating run of ℓ = 2k turnings in G(N) has span
  ≥ (k+1)·primorial(k+1) (§2: q | d for all q ≤ k+1 is forced; the prime q = k+2
  is pin-rescuable only for N ≡ 0 mod (k+2)), hence
  **C ≤ (n−2−D0)·2k*(N)/(2k*(N)+1)**, k*(N) = max{k : (k+1)·primorial(k+1) ≤ N−6}.
  This certifies **5m ≤ 2n for every even N ≤ 29** and nothing beyond:
  residual **R_U = 0.103n (2^16), 0.118n (2^18), 0.135n (2^20), 0.144n (2^22),
  → n/5 − D0 − O(W)**. The residual is provably uncloseable by these inputs:
  engine-verified admissible U-violating palindromes exist for **every even N ≥ 55,740**
  (k=9 alternation cycle, n = 46, C = 39, S = −35 vs wall −28.6) and N ≥ 57,136
  (k=10 cycle, n = 50, margin 8.0).

* **L-wall.** Covering contributes **nothing**: monotone runs with gaps 2,4,6,…
  are never q-killed (the values of i(i+1) mod q occupy ≤ (q+1)/2 < q classes),
  and Λ-hump palindromes are engine-ADMISSIBLE (verified; N ≥ 2,744 violators).
  The best span-only certificate is **C ≥ (n−1)²/(N−5−n) − 1 − T** (Cauchy–Schwarz
  over monotone runs); it closes L only when n ≥ 0.4N + O(1), false for G(N) at
  every N ≥ 6. Residual **R_L = 2n/5 − n²/N + O(1) → 2n/5**.

**What the residuals need, exactly.** By Thm 4 (I11) both walls are statements
about C. The needed arithmetic fact is

> **H(C):  |C − 2(n−3−D0)/3| ≤ 2n/15 − O(W)  (U)   and   |C − 2(n−3−D0)/3| ≤ 4n/15 − O(W)  (L)**,

i.e. the turning count of G(N) tracks the exchangeable (Eulerian) value 2n/3 with
error < 0.133n / < 0.267n. Via newtool Thm 5 (S = 4Σ D_q(d_i)D_q(d_{i+1}) + X,
X = O(n) at the informative modulus) this is a bound on the cot-weighted
**level-3 spacing sums** L3(k,l) = Σ_i ζ_q^{kd_i + ld_{i+1}} (q = 2D+1):

> **H(ε):  |L3(k,l) − n·μ(k,l)| ≤ εn**,  μ(k,l) = Ĝ(−k)Ĝ(k−l)Ĝ(l),  with
> **ε ≤ ε_needed_U = 0.0129–0.0159 (U)** and **ε ≤ ε_needed_L = 0.0225–0.0289 (L)**,

where Ĝ(k) = (1/n)Σ_i ζ^{kd_i} is the gap Fourier transform = the **pointwise
(local, window-wise) density of G(N)**. The 2/15 and 4/15 constants belong to the
**TV-distance** form (|S−S_model| ≤ 2·ε_TV·n ⇒ ε_TV ≤ 2/15 (U) / 4/15 (L)), which is
genuinely sufficient but empirically false (TV 0.35–0.45); the sup-Fourier H(ε)
above is **neither sufficient nor equivalent** (it controls only the cot-weighted
piece, cannot control the X term, and is numerically falsified: sup-ε ≈ 0.2 ≫
ε_needed). So the residual needs the pointwise
*joint* law of consecutive gaps of G(N) — the local density at level 3 — which is
strictly stronger than global r(N) ≍ N/log²N (global density enters only through
Ĝ at low frequencies; the identical-cycle violator families are density-capped at
n ≤ O(ln N), §4, so density-scale refutations are the k-tuples wall in disguise,
and no covering+span+density certificate is in sight either).

---

## 1. Setup and the covering model

N even; G(N) = {s₁<…<sₙ} = {p ∈ [3,N−3] : p, N−p prime}; gaps g_i = s_{i+1}−s_i
(even, palindrome g_j = g_{n−j}, span Σg_i = N−6); d_i = g_i−g_{i−1};
A_i = sign(d_i); **S = Σ_{i=2}^{n−2} A_iA_{i+1}**, C = #turnings (A_iA_{i+1} = −1),
D0 = #tie-adjacent products, **W = 3 − B + 2T1 + T0**, B = A₂ − A_{n−1}.
Walls (newtool Thm 4, exact; re-verified 0 violations here):

> 5m ≤ 2n ⟺ S ≥ −3n/5 − W ⟺ C ≤ 4n/5 − 3/2 + W/2 − D0/2;
> 5m ≥ n  ⟺ S ≤  n/5 − W ⟺ C ≥ 2n/5 − 3/2 + W/2.   (I11: S = n−3−D0−2C)

**Covering fact (exact).** For every prime q, **at most one element of G(N) is
≡ 0 mod q** (it would have to be the prime q itself); the "second pin" N−q is
≡ N mod q, and N−q ≡ 0 mod q would force N = 2q, when N−q = q is the same element.
So each of the two classes {0, N mod q} holds ≤ 1 element of G(N). A template T is
therefore *killed* mod q iff T mod q = Z/qZ with every class of multiplicity ≥ 2
(then every shift puts ≥ 2 distinct elements ≡ 0 mod q). With singleton-class pins
this is exactly the template engine's IMPOSSIBLE certificate (used here, Q = 47).

## 2. Exact cost tables (engine, Q = 47)

**Alternation span costs** (minimal span of an admissible alternation; full
palindrome of 2k+2 elements, resp. internal run of 2k+2 gaps):

| k | n=2k+2 | E_full (span; a,b) | E_run = (k+1)·primorial(k+2) | E_run exact (a,b;d) |
|---|---|---|---|---|
| 1 | 4 | 8 (2,4) | 4 → 12* | 12 (2,4; 6) |
| 2 | 6 | 16 (4,2) | 18 | 18 (4,2; 6) |
| 3 | 8 | 46 (10,2) | 120 | 120 (2,28; 30) |
| 4 | 10 | 122 (2,28) | 150 | 150 (2,28; 30) |
| 5 | 12 | 164 (14,16) | 1260 | 1260 (2,208; 210) |
| 6 | 14 | 1262 (2,208) | 1470 | 1470 (2,208; 210) |
| 7 | 16 | 1472 (2,208) | 1680 | 1680 (2,208; 210) |
| 8 | 18 | 1702 (22,188) | 1890 | 1890 (22,188; 210) |
| 9 | 20 | 1912 (22,188) | 23100 | 23100 (22,2288; 2310) |
| 10 | 22 | 23130 (30,2280) | 25410 | 25410 (100,2210; 2310) |

(* d must be ≥ 6 since gaps are even, positive, distinct.) E_full(3) = 46 agrees
with template's table (their n=10..20 values 122…1912 match exactly).

**Lemma B (run cost — the key covering lemma).** An alternation run of 2k+2 gaps
(a,b,a,…,a,b) with d = a+b: for any prime q ≤ k+1 with q ∤ d, both APs
{jd : 0 ≤ j ≤ k+1} and {jd+a : 0 ≤ j ≤ k} cover every class mod q, so every class
has multiplicity ≥ 2 — ≥ 2 distinct run elements ≡ 0 mod q, impossible (both
would have to equal q; the "second pin" N−q ≡ 0 mod q would force N = 2q, i.e.
N−q = q, the same element). Hence **q | d for all primes q ≤ k+1**, so
**span = (k+1)d ≥ (k+1)·primorial(k+1)**. The prime q = k+2 leaves exactly one
light class (multiplicity 1): the run can then survive only as a pin at q with
q | N — allowed, so the certificate uses primorial(k+1). (The engine's stricter
no-pin model kills q ≤ k+2, giving the table above with primorial(k+2); the
pin-refined search reproduces (k+1)·primorial(k+1) exactly for k = 2..11:
12, 18, 24, 150, 180, 1470, 1680, 1890, 2100, 25410, 27720 — 0 mismatches; k=1 is
the d ≥ 6 floor and k ≥ 12 exceeds the search bound.)

**Flat-run costs** (n elements, common gap h): minimal admissible h = primorial(n):
6 (n=3,4), 30 (5,6), 210 (7..10), 2310 (11,12), 30030 (13..16), 510510 (17..18) —
flat runs of L gaps have span ≥ L·primorial(L) ~ L·e^{(1+o(1))L}, length ≤ (1+o(1)) ln N.

**Monotone runs are unblocked (Lemma G).** Offsets t_i = i(i+1) (gaps 2,4,…) take
values {c : 4c+1 is a quadratic residue mod q}, (q+1)/2 < q classes — never cover
Z/q; so no prime kills an increasing run, and the Λ-hump palindromes are admissible
(engine-verified below). Covering therefore cannot touch the L-side.

## 3. The two certificates and the exact residuals

**U-certificate (Lemma U1, rigorous).** Every maximal alternating run of ℓ = 2k
turnings has span ≥ (k+1)·primorial(k+1) > N−6 for k > k*(N), so ℓ ≤ ℓ_max = 2k*(N).
Runs are separated by non-turning/tie products: n−3 = C + NT + D0 ≥ C + (C/ℓ_max) − 1,
hence

> **C ≤ (n−2−D0)·2k*(N)/(2k*(N)+1)**,  k*(N) = max{k : (k+1)·primorial(k+1) ≤ N−6}.

Closure: 2k*/(2k*+1) ≤ 4/5 ⟺ k* ≤ 2 ⟺ N ≤ 29 (E(2)=18, E(3)=24), and
(n−2−D0)·4/5 ≤ 4n/5 − 3/2 + W/2 − D0/2 ⟺ −1 ≤ 5W + 3D0 (always true).

> **Theorem (covering-only). 5m ≤ 2n for every even N ≤ 29.**

Census: the smallest upper failure is 412 (last 5188) — consistent, not implied.

**L-certificate (Lemma L1, span-only).** Split the n−1 gaps into monotone runs
(r ≤ C + 1 + T runs, Σℓ_j = n−1): span = Σg ≥ Σ ℓ_j(ℓ_j+1) ≥ (n−1)²/r + (n−1), so
**C ≥ (n−1)²/(N−5−n) − 1 − T** (tie-free: −1). It closes L iff n ≥ (2/5)(N−6) + O(1),
false for every real G(N) with N ≥ 6.

**Residuals on real G(N)** (k* = 11, 11, 14, 14):

| N | n | C/n | covU | wallU | **R_U** | covL = n²/(2N) | wallL | **R_L** |
|---|---|---|---|---|---|---|---|---|
| 2^16 | 870 | 0.640 | 785 | 695 | **+90** | 10 | 197 | **+187** |
| 2^18 | 2628 | 0.653 | 2394 | 2085 | **+309** | 25 | 571 | **+546** |
| 2^20 | 8478 | 0.653 | 7882 | 6737 | **+1145** | 68 | 1817 | **+1749** |
| 2^22 | 27410 | 0.655 | 25771 | 21817 | **+3954** | 179 | 5760 | **+5581** |

Asymptotics: R_U = n(1 − 1/(2k*+1) − 4/5) − (D0+2)·2k*/(2k*+1) + O(W)
→ **n/5 − D0** (0.161n at the data's D0-rate); R_L → **2n/5**. Both residuals
are Θ(n): the walls are not within reach of covering + span.

## 4. The adversaries (engine-verified, admissible for q ≤ 47)

**U-side — alternation cycles with 2-gap monotone separators (tie-free):** per
cycle 2k turnings and 2k+4 gaps, so C/n → 2k/(2k+4) = k/(k+2), S/n → (2−k)/(k+2);
violation (margin (2k−16)n/(5(k+2)) − O(W)) for **k ≥ 9**:

* **k=9** (unpinned, d = 2310): gaps (30,2280)-run, separators (2286, 2478), mid 6:
  **n = 46, C = 39, S = −35, span = 55,734, up_margin 6.4** — an admissible
  U-violator for **every even N ≥ 55,740** (N = 2r + 55734, r odd ≥ 3).
  (Also (8,2302)-run with separators (2310,2316): span 55,454, up_margin 4.0.)
* **k=10**: (880,1430)-run, separators (1474,1680): n = 50, C = 43, S = −39,
  span = 57,130, up_margin 8.0 — admissible for every even N ≥ 57,136.

(The "pinned"/double-pin variants are provably impossible: N−q ≡ 0 mod q forces
N = 2q and N−q = q, so the second pin never exists — the engine's IMPOSSIBLE
verdicts on those families are correct.)

**Density accounting.** m ≥ 2 identical cycles need cyc ≡ 0 mod primorial(2m(2k+4))
(the mirror orbit ∪_{j≤2m}(j·cyc + T′) otherwise covers Z/q), i.e. span ≥ m·e^{2n};
so every identical-cycle family has **n ≤ (ln N)/2** — it cannot reach the real
density cN/log²N. Mixed-cycle violators at density scale are the k-tuples wall:
open. Hence covering+span alone provably fails from N ≈ 55,740 (explicit), and no
covering+span+density certificate exists either — the residual must come from the
joint gap law regardless.

**L-side — Λ-hump palindromes** (gaps 2,4,…,2L,2L−2,…,2 + separator t), C = 2 per
cycle, C/n → 2/(2L+1):
* L=7, t=1270: **n = 30, C = 7, S = 13, span = 2,738, lo_margin 8.0** — admissible
  for every even N ≥ 2,744 (C/n = 0.233 vs wall 0.4). (Census: real L-failures
  ≤ 5,188.)

## 5. What the residual needs (exact statement)

Both residuals are one gap: covering + span force only
**C ∈ [n²/(2N), n(1 − 1/(2k*+1))]** ⊋ [2n/5, 4n/5] − O(W), while the true
C = 0.653n = the Eulerian value 2n/3. The residual therefore needs exactly:

> **H(C): |C − 2(n−3−D0)/3| ≤ 2n/15 − O(W) (U) ∧ ≤ 4n/15 − O(W) (L)** — the turning
> count of G(N) sits at the exchangeable-random-order value with error
> < 0.133n / < 0.267n.

Equivalent forms (exact, newtool Thm 4/5 + I11): the S-fluctuation
**|S + (n−3)/3| ≤ 4n/15 + O(W)** (H2.3/S-FLUC re-centered at −n/3), and the
turning-count form H(C). The level-3 spacing bound
**H(ε): |Σ_i ζ_q^{kd_i+ld_{i+1}} − n μ(k,l)| ≤ εn**, μ(k,l) = Ĝ(−k)Ĝ(k−l)Ĝ(l),
at modulus q = 2D+1, D = max|d| ~ c·log²N, is **not equivalent** to H(C)/S-FLUC:
it controls only the cot-weighted piece, cannot control the X term, and is
numerically falsified (sup-ε ≈ 0.2 ≫ ε_needed = 0.0129–0.0159 (U) / 0.0225–0.0289 (L));
the 2/15 / 4/15 constants belong to the TV-distance form. Ĝ(k) = (1/n)Σ_i ζ^{kd_i}
is the gap Fourier transform —
the **pointwise (local) density of G(N)** at levels 1–2. So:

> **The residual needs the pointwise joint law of consecutive gaps of G(N)
> (the local density at level 3), with the constants 2/15 and 4/15. It is
> strictly stronger than r(N) ≍ cN/log²N:** global density is a level-1 statement;
> the walls are level-3 statements, and covering + span + palindromicity supply
> nothing at level 3 (the §4 families). This is the same wall as
> struct/wild2/prove_b/newtool, now with exact covering certificates on both sides
> and exact constants for the missing input.

## 6. Bottom line

1. **No covering certificate closes either wall.** The only per-prime counts
   available for a real G(N) are the two excluded classes {0, N mod q} per prime;
   they bound run lengths (alternation ≤ 2k*(N) ≈ O(ln N), flat ≤ O(ln N)) but
   never the turning density 0.4 ≤ C/n ≤ 0.8.
2. **Best certificates (exact):** U: C ≤ (n−2−D0)·2k*/(2k*+1), k*(N) = max{k :
   (k+1)primorial(k+1) ≤ N−6} — proves 5m ≤ 2n for **N ≤ 29**; L: C ≥ (n−1)²/(N−5−n)
   − 1 − T — never binds. Residuals R_U → n/5 − D0, R_L → 2n/5.
3. **Provable failure of covering:** admissible U-violators for every N ≥ 55,740
   (n = 46) and every N ≥ 57,136; admissible L-violators for every N ≥ 2,744 —
   so (i)+(ii)+(iii) cannot certify either wall beyond these thresholds, and
   (iii) contributes nothing to L at all.
4. **The residual is exactly the pointwise joint law of consecutive gaps:**
   H(C): |C − 2n/3| ≤ 2n/15 (U) / 4n/15 (L) (exactly the S-fluctuation form); the
   TV-distance form with ε_TV ≤ 2/15 / 4/15 is a sufficient restatement (empirically
   false), while the sup-Fourier H(ε) form is neither sufficient nor equivalent
   (cannot control the X term; ε_needed ≈ 0.013–0.028). Strictly stronger than
   pointwise r(N) ≍ N/log²N.

## 7. Files

* `certify.py` — wall sanity + census ≤ 2000; exact E_full/E_run/flat tables
  (engine Q=47); Lemma B verification (E_run = (k+1)·primorial(k+2), 0 mismatches);
  U-cycle and Λ-hump adversary scans + targeted engine checks; certificate
  residuals at 2^16..2^22; density accounting. Run `py -3 certify.py`.
* `REPORT.md` — this report.
