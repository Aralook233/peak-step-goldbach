# knapsack report — local-admissibility × span-budget attack on the two walls

Workdir `F:\GoldBach\hpe_work\knapsack`. **No submission.** Briefings read:
template/REPORT.md, route1/REPORT.md, prove_b/REPORT.md. Engine: template/core.py
(`local_analysis`, exact; used with Q = n, which is complete since q > n always
has ≥ 1 free residue class). All verdicts below are engine-certified
(ADMISSIBLE / PINNED / IMPOSSIBLE with witness prime).

## 0. Verdict (up front)

**Lower wall: local+span nearly CLOSES it — the parent's preliminary
"E ≈ N/218 vs needed N/618" is wrong in both directions.** The flat-run
component priced at Θ(N) is actually **O(log N)** (multi-block congruence
death: ≥ 3 flat runs cover Z/3Z, exact certificate), and the true E-maximizer
is the single-V family with **E_max(N) = √(2N)·(1+o(1)) = 1438 at 2²⁰ ≪
n/5 − 6 ≈ 1690**. Hence E(G(N)) ≤ √(2N) ≤ n/5 − 6 for all N ≳ 1.4×10⁶ outside
the ≪X^{0.99} Montgomery–Vaughan exceptional set: **5m ≥ n closes for all large
non-exceptional N**, conditionally on two certified lemmas (run-span lemma;
multi-run separator lemma) stated in §3.

**Upper wall: local+span does NOT close it.** There is an admissible palindromic
template violating 5m ≤ 2n at span **56** (mixed (2,10)-alternation with central
defect 4): **5m − 2n = +1 for every N ≥ 62**. The violation mass grows to
k_max(N) − 4 ≈ ln N − 4 via pure alternation (min-span table below).
The wall is closed only by ruling out these reflected 24-prime patterns
(Dickson-level): the exact deficit is in §4.

---

## 1. The knapsack engine and the pricing lemmas (all engine-certified)

Definitions: offsets s_i = prefix sums of the palindrome gap vector; the
template is locally admissible iff for every prime q ≤ n some residue class
mod q is free (offset set ≠ Z/qZ), or an exact pin r = q − s_i survives
(engine's PINNED branch, MR-checked). Facts used (each verified exactly):

* **Flat lemma.** A flat run of m elements (gap h) needs q | h for all primes
  q ≤ m−1 (and the q = m edge is PINNED at r = m or impossible). h ≥ P(m−1),
  P = primorial.
* **q-regime (alternation).** Uniform alternation (a,b,…,a), n = 2k+2,
  d = a+b: admissible ⟹ Π_{q≤k+1} q | a·d; refined ±m·d condition for
  k+2 ≤ q ≤ 2k+2. Reproduced the template-report min-span table **exactly**:
  46 (n=8), 122 (n=10), 164 (n=12), 1262 (n=14), 1472 (n=16), 1702 (n=18),
  1912 (n=20). (Also: n=6 span 16 admissible (4,2); (2,4) span 14 is PINNED at
  r = 5 — exactly G(24).)
* **Multi-block congruence death (the new pricing input).** A chain of r equal
  blocks with shift σ: block t's classes mod q are block 1's + tσ. If q ∤ σ and
  q ≤ 2r, the union covers Z/qZ and the chain is IMPOSSIBLE (engine witnesses):
  flat chains (h=6,30): **≥ 3 blocks impossible, witness q = 3**; V-chains
  (shift 2m(m+2)): every tested (m,r≥3) IMPOSSIBLE; window chains (2,10,2,10,2)
  and monotone chains: die at the smallest prime ∤ σ. Separators must satisfy
  σ ≡ 0 mod q for all q ≤ 2r up to small "good-δ" sets ⟹ separator span ≥
  P(2r) − O(block span).

## 2. Lower wall: exact E-knapsack

**Flat runs only.** E_flat(2²⁰) = 17 (two mirrored runs ℓ=12, h=2310 and ℓ=15,
h=30030, ADMISSIBLE) — **O(log N)**, not N/218 ≈ 4810. Mirror-doubling changes
nothing: a mirrored "pair" of equal-h runs is one flat run (needs h ≥ P(2ℓ−2)),
and 3+ genuine runs die mod 3. The parent's linear estimate missed the inter-block
congruence: each block's offsets collapse to {0} mod q for q | h, and the shift
σ = ℓh + h + 2 ≡ 2 mod q, so blocks sit at classes {0}, {2}, {1} ≡ Z/3Z.

**V / tie shapes.** Tie-valley V: universally INADMISSIBLE mod 5 (the two arms
are QR-translates whose centers differ by exactly −1/2: union = Z/5Z for every
arm length — engine-verified). Multi-block V-chains: all tested IMPOSSIBLE
(witness 3). **The surviving E-carriers are single-V shapes (unimodal, tie-top).**

**Unimodal family k = 7^t** (gaps 2,4,…,2k,…,2), engine-ADMISSIBLE for
t = 1..4 (k = 7, 49, 343, 2401; n = 14..4802, Q = n exact):
E = n − 10, span = 2k², m = 1, S = n − 5: **5m = 5 < n**: these are admissible
L-wall violators per se, with E − (n/5−6) = 4n/5 − 4 (exact). E/n = 1 − 10/n → 1.
Admissibility mechanism (proved for q ≡ 3 mod 4, engine for q ≡ 1 mod 4):
the two arms are QR − 4⁻¹ and (2k² + 4⁻¹) − QR; q ≡ 3 (mod 4) primes never
cover; q ≡ 1 (mod 4) primes cover only for k in a bad set (k ≡ 0 mod 5 kills,
etc.); k = 7^t avoids all.

**E_max(N) — exact computation** (all k ≤ √(N/2) engine-checked, Q = n):

| N | E_max | shape (k) | n | E/n | E/√span | √(2N) | n/5−6 (real n≈N/123.7) |
|---|---|---|---|---|---|---|---|
| 2¹⁶ | 352 | unimodal 181 | 362 | 0.972 | 1.375 | 362 | 106 |
| 2¹⁸ | 714 | unimodal 362 | 724 | 0.986 | 1.395 | 724 | 424 |
| 2²⁰ | 1438 | unimodal 724 | 1448 | 0.993 | 1.404 | 1448 | 1696 |
| 2²² | 2886 | unimodal 1448 | 2896 | 0.997 | 1.409 | 2896 | 6784 |

**E_max(N) = √(2N)·(1+o(1))**: asymptotics 2k − 10 with 2k² ≤ N−6.
The comparison: E_max < n/5 − 6 already at 2²⁰, and the gap
n/5 − 6 − √(2N) ≈ 0.264·N/log²N − √(2N) grows: for the real G(N)
(n ≈ 1.32N/log²N for non-exceptional N), **E ≤ √(2(N−6)) ≤ n/5 − 6 for all
N ≥ 1.4×10⁶**, giving **5m ≥ n**.

## 3. Lower-wall closure: the exact conditional theorem and its lemmas

**Theorem (conditional).** Assume
* **(L1) run-span lemma:** every locally admissible run of ℓ consecutive
  non-peak positions has span ≥ ℓ²/2 + O(ℓ) (attained by the V-shape;
  exhaustively verified for all n ≤ 13, all structured families; flat:
  exponential; monotone: ℓ² + O(ℓ); zigzag chains: congruence-dead);
* **(L2) separator lemma:** in an admissible template with R ≥ 2 maximal
  non-peak runs, the inter-run separators carry span ≥ P(2R) − O(Rℓ²)
  (⟹ R ≤ (½+o(1))·log N/loglog N), verified on every tested chain family with
  exact IMPOSSIBLE certificates.

Then E = Σ(ℓ_r−3)₊ ≤ √(2·span) + O(1) ≤ √(2(N−6)) + O(1), and with the
almost-all Goldbach asymptotics (Chudakov–Estermann–van der Corput /
Montgomery–Vaughan, exceptional set ≪ X^{1−δ}):
**5m ≥ n for every even N ≥ N₀ ≈ 1.4×10⁶ outside the exceptional set.**
Margin: n/5 − 6 − E ≥ 0.264·N/log²N − √(2N) − 6 − o(·) → ∞.
Consistency: real E(2^k) = 0.059n, 0.052n, 0.050n ≤ √(2N) with room.

**Sharpest leftover sentence (L):** local admissibility + palindrome + evenness
+ the span budget N−6 force **E ≤ √(2(N−6))·(1+o(1))** (sharp: attained by the
admissible unimodal family k = 7^t), which is ≤ n/5 − 6 for all N ≥ 1.4×10⁶:
**the lower wall closes by arithmetic alone (local congruence + span), up to
Lemmas L1/L2 and the almost-all Goldbach input — no knowledge of the gap-size
distribution is needed.** The parent's "N/218 vs N/618" deficit analysis was
over-priced: the flat-run knapsack is O(log N) (17 at 2²⁰), and the correct
maximizer sits at √(2N) = 1438 < 1696.

## 4. Upper wall: exact deficit — NOT closed

* **Minimum admissible violator (exhaustive):** n = 12, gaps
  **[2,10,2,10,2,4,2,10,2,10,2]**, span 56, S = −9 < −3n/5 − W = −8.2,
  m = 5, b = 4, c = 1: **5m − 2n = +1**, up-margin 4/5, b − (2n/5 − c) = +1/5.
  Exact minimum over all n ≤ 13 (exhaustive over palindromic even templates)
  and over all n = 12 S = −9 shapes (exhaustive c-enumeration). Admissible for
  **every N ≥ 62**.
* **Pure alternation violators** (exact min-span, engine-verified):
  k = 5..9: spans 164, 1262, 1472, 1702, 1912 with **5m − 2n = k − 4**;
  at 2²⁰: k = 15, (a,b) = (170, 29860), d = 30030 = 2·P(16)/2·…, span 450 620,
  5m − 2n = 11. k_max(N) = max{k : minspan(k) ≤ N−6} ≈ ln N.
* **Alternation mass under the span budget:** b ≤ (n−3)/2 always; windows cost
  ≥ 10 span each; uniform alternation runs are priced a·d ≥ P(k+1) so b-run ≤
  k_max − 1; non-uniform window chains die at 3 blocks mod 5 (the single
  (2,4,2,4,2) window is PINNED at r = 5 — G(24) — and cannot be repeated).
  The hoped-for **b ≤ n/15 is false on data** (b/n = 0.137 > 0.067 at 2²⁰):
  the real b-mass comes from shape-varying windows, invisible to the q-regime.
  The wall's own form b ≤ 2n/5 − c fails on the n = 12 template above.
* **Sharpest leftover sentence (U):** local admissibility admits the reflected
  24-prime pattern with gaps (2,10,2,10,2,4,2,10,2,10,2) at span 56, giving
  **5m − 2n = +1 for every N ≥ 62**, and d ≡ 0 mod P(k+1) alternations give
  **5m − 2n = k_max(N) − 4 ≈ ln N − 4**; the upper wall is therefore
  closed only by the (Dickson-level) statement that these specific offset sets
  are never simultaneously prime — **local + span do not close it, with exact
  deficit 5m − 2n ∈ [1, k_max(N) − 4]**.

## 5. Answers to the sub-tasks

1. **E-knapsack (lower).** Flat-only: O(log N) (17 at 2²⁰), mirror-doubling
   irrelevant (pairs merge / die mod 3). With Λ/V monotone shapes: E_max(N) =
   √(2N)(1+o(1)) = 1438 at 2²⁰ (exact scan). vs needed 1/5 − o(1) in the
   per-template sense: sup E/n = 1 (admissible unimodal k = 7^t), i.e. the wall
   does NOT hold on all templates (deficit 4n/5 − 4); but for the real G(N),
   E ≤ √(2N) ≤ n/5 − 6 for N ≥ 1.4×10⁶ ⟹ wall closes (§3).
2. **b/C-knapsack (upper).** q-regime pricing caps uniform alternation at
   k_max(N) ≈ ln N; b ≤ n/15 is false; admissible violators with
   5m − 2n = 1 exist for every N ≥ 62 (§4).
3. **Decision.** L-wall: **closes (conditional on L1+L2, exact margin
   n/5 − 6 − √(2N))**. U-wall: **does not close; exact deficit
   5m − 2n = 1 (span 56) … k_max(N) − 4 (span k·d+a)**, needing a
   prime-k-tuples unavailability statement. The parent's preliminary numbers
   are corrected: flat E ≈ N/218 → 17 (= O(log N)); true E_max = √(2N) = 1438
   at 2²⁰ < 1696 (so the lower wall is on the CLOSED side, not the deficit side).

## 6. Files

* `knapsack.py` — engine wrapper, definitions (E, b, c), unimodal/tie-V/alternation
  families, exhaustive sweep n ≤ 13 (599 168 templates), flat/V-chain congruence
  certificates, alternation min-span table, attack tables, focused certificates.
* `run_final.py` — final E_max table (unimodal + tie-top scan).
* `REPORT.md` — this report.
