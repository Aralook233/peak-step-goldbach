# hpe-propagation report: step-stability (propagation) attack for L-goldbach-hpe18v-peaks

Workdir: `F:\GoldBach\hpe_work\propagation`. **No submission.**

Task: does the round-0 condition set of `HpeInput` (U: `15b ≤ n`,
L: `5E+30 ≤ n`, plus the S-walls `5m ≤ 2n`, `n ≤ 5m` they imply) propagate
to the step image under the peak step, when the gap list is restricted to
**locally admissible palindromic even gap sequences**?  Find any admissible
violator, or prove none up to the search bound; classify the failure
mechanisms of non-admissible witnesses; attempt a proof.

## Headline verdict

**No propagation theorem exists — for any of the four conditions, and
local admissibility does not save it.**  Three independent lines of
evidence:

1. **Exhaustive small-gap search**: over `{2,4,6}` there are **no** locally
   admissible palindromic even gap lists at all for `n ≥ 20` (the last
   admissible palindromes are at n = 18; n = 12–18 counts: 4, 2, 2, 1).
   At the witness's own n = 31 every one of the 14 348 907 palindromes is
   IMPOSSIBLE (14 348 906 by a mod-3 cover, 1 by a mod-5 cover).  All
   163 034 round-0-valid palindromes at n = 31 carry a mod-3 cover
   certificate; 92 % contain the adjacent 2,2 pattern.
2. **Unconditional real-data counterexamples**: among real Goldbach sets
   G(N), N ≤ 20 000, 375 pass the full round-0 set, 352 of them fail round 1.
   Every condition fails on real prime data:
   U' at N = 16 600 (15b'−n' = +142), L' at N = 672 (+44),
   **S-upper' at N = 2270** (5m' = 45 > 2n' = 44) and
   **S-lower' at N = 672** (n'−5m' = +11).
3. **Infinite locally admissible counterexample families** (gaps in
   {h−2, h, h+2}, h = primorial(n), ADMISSIBLE with 2 residue classes mod
   every q ≤ n): F4 kills L' and S-lower' at **every** n ≡ 2 (mod 8),
   n ≥ 34; F46-j20 (n = 466) kills **U' alone** (all other round-1
   conditions hold, with exact equalities); F46-j21 (n = 486) kills
   **S-upper'** (5m' = 200 > 2n' = 198) while L' and S-lower' hold.

So the witness list's failure at round 1 was **not** an artifact of local
non-admissibility: the mechanism (merged-gap alternation producing
distance-2 peak pairs b') survives inside the admissible class, via
block-length variation (4h- vs 6h-blocks) which keeps all offsets in 2
classes mod q.  Admissibility kills the *small-gap* realizations of the
mechanism (mod-3/mod-5 covers), but the mechanism itself is
combinatorially compatible with admissibility.

---

## 1. Setup and exact definitions

Step operator (left-endpoint convention, matches
`HpeGlue.step_eq_image` / `PeakReductions`): strict peaks at 0-based gap
indices, kept = left endpoints, new gaps = Σ g[pᵢ:pᵢ₊₁].

* n = #elements, m = #peaks, b = #pairs of peaks at distance 2,
  E = Σ(ℓ−3)₊ over maximal runs of non-peak interior gaps.
* Round-0 set (all of: `n>0`, U: 15b ≤ n, L: 5E+30 ≤ n, S-upper: 5m ≤ 2n,
  S-lower: n ≤ 5m).  U ⇒ S-upper (U4) and L ⇒ S-lower (L3) are
  kernel-checked; U4/L3 also hold at round 1, so the only independent
  round-1 conditions are U' and L'.
* Local admissibility: template/core.py engine, Q = max(47, n+2):
  ADMISSIBLE (CRT set nonempty) / PINNED (exact r found) / IMPOSSIBLE
  (rigorous certificate: witness prime q + residue-class structure).
  For n ≤ Q an IMPOSSIBLE verdict has no loophole: any realization must be
  a pin at a covering prime q ≤ n ≤ Q.

### Structural facts (exact constants, combinatorial, no admissibility)

* **T1** n' = m; hence L' = 5E'+30 ≤ m needs m ≥ 30, and with round-0
  U giving m ≤ 2n/5: **L' can hold only for n ≥ 75**.  For every
  30 ≤ n ≤ 74, L' fails unconditionally on every round-0-valid list.
* **T2** U' ⇒ S-upper' (U4) and L' ⇒ S-lower' (L3) at round 1.
* **T3** a flat merged list (m' = 0) has E' = m−6, so
  5E'+30 = 5m > m = n': **L' (and S-lower') fail whenever the merged
  list is flat** — the F4 family, hence every n ≡ 2 (mod 8), n ≥ 34.

## 2. Exhaustive tables

### 2a. Small-gap palindromes are essentially all locally impossible

Full enumeration (palindrome + even gaps), engine verdicts:

| n | alphabet | total | ADMISSIBLE | PINNED | IMPOSSIBLE | q=3 / q=5 / q=7 certs |
|---|---|---|---|---|---|---|
| 11 | 2..10 | 3 125 | 0 | 0 | 3 125 | 3124 / 1 / 0 |
| 13 | 2..10 | 15 625 | 0 | 0 | 15 625 | 15624 / 1 / 0 |
| 15 | 2..10 | 78 125 | 0 | 0 | 78 125 | 78124 / 1 / 0 |
| 17 | 2..10 | 390 625 | 0 | 0 | 390 625 | 390624 / 1 / 0 |
| 19 | 2..10 | 1 953 125 | 0 | 0 | 1 953 125 | 1953124 / 1 / 0 |
| 21 | 2,4,6 | 59 049 | 0 | 0 | 59 049 | 59048 / 1 / 0 |
| 23 | 2,4,6 | 177 147 | 0 | 0 | 177 147 | 177146 / 1 / 0 |
| 25 | 2,4,6 | 531 441 | 0 | 0 | 531 441 | 531440 / 1 / 0 |
| 27 | 2,4,6 | 1 594 323 | 0 | 0 | 1 594 323 | 1594322 / 1 / 0 |
| 31 | 2,4,6 | 14 348 907 | 0 | 0 | 14 348 907 | 14348906 / 1 / 0 |
| 31 | 2,4 | 32 768 | 0 | 0 | 32 768 | 32768 / 0 / 0 |
| 12 | 2,4,6 | 729 | 3 | 1 | 725 | 664 / 54 / 7 |
| 14 | 2,4,6 | 2 187 | 2 | 0 | 2 185 | 2058 / 115 / 12 |
| 16 | 2,4,6 | 6 561 | 0 | 2 | 6 559 | 6304 / 238 / 17 |
| 18 | 2,4,6 | 19 683 | 0 | 1 | 19 682 | 19170 / 487 / 25 |
| 20 | 2,4,6 | 59 049 | 0 | 0 | 59 049 | 58024 / 988 / 37 |
| 22 | 2,4,6 | 177 147 | 0 | 0 | 177 147 | 175098 / 1994 / 55 |
| 24 | 2,4,6 | 531 441 | 0 | 0 | 531 441 | 527344 / 4022 / 75 |
| 26 | 2,4,6 | 1 594 323 | 0 | 0 | 1 594 323 | 1586130 / 8098 / 95 |
| 28 | 2,4,6 | 4 782 969 | 0 | 0 | 4 782 969 | 4766584 / 16261 / 124 |
| 30 | 2,4,6 | 14 348 907 | 0 | 0 | 14 348 907 | 14316138 / 32601 / 168 |
| 32 | 2,4,6 | 43 046 721 | 0 | 0 | 43 046 721 | 42981184 / 65303 / 234 |
| 33 | 2,4,6 | 43 046 721 | 0 | 0 | 43 046 721 | 43046720 / 1 / 0 |
| 35–47 | 2,4,6 / 2,4 | (constrained) | 0 | 0 | — | — |

(odd rows from partA.json, even rows from partA2.json; n = 35–47 from the
mod-3-confined generator partB.json, which for these alphabets provably
enumerates every mod-3-viable palindrome.)

The single q=5 certificate per odd n is the all-6 flat list (offsets
0,6,12,… cover Z/5Z with every class ≥ 2 once n ≥ 11).  The admissible
remnants at n = 12–18 (4/2/2/1 lists, all central-tie walks, e.g.
n = 12: `[4,6,2,6,6,4,6,6,2,6,4]` ADMISSIBLE, `[6,4,2,4,6,2,6,4,2,4,6]`
PINNED at r = 7) are the mod-3 2-class walks; by n = 20 the mod-5/7
covers exhaust them.  **In particular: there is no locally admissible
palindromic even gap list over {2,4,6,8,10} or {2,4,6} anywhere in the
round-0-relevant range n ≥ 30** — the round-0-valid ones below are all
IMPOSSIBLE:

| n | round-0-valid | all IMPOSSIBLE | q=3 | pattern-union coverage |
|---|---|---|---|---|
| 30 | 353 788 | ✓ | 99.9 % | 353 744 / 353 788 |
| 31 | 163 034 | ✓ | 100 % | 163 034 / 163 034 (100 %) |
| 32 | 787 742 | ✓ | 99.8 % | 787 691 / 787 742 |
| 33 | 341 075 | ✓ | 100 % (minus all-6) | 341 075 / 341 075 (100 %) |

### 2b. The witness's own n = 31 (alphabet {2,4,6})

* round-0-valid palindromes: **163 034**; round-1-invalid: **163 034**
  (100 %).  Round-1 failure breakdown: U 58 533, **L 163 034 (all)**,
  S-upper 0, S-lower 74 224.
* All 163 034 are IMPOSSIBLE, certificate **q = 3 in every case**.
* Pattern coverage among them: d22 (adjacent 2,2) 150 013 (92.0 %),
  d44 127 097, d242 97 106, d262 97 106, d464 101 609; union coverage
  **163 034 / 163 034 = 100 %** (pattern_union31).
* n = 31 alphabet {2,4}: 81 round-0-valid, all 81 IMPOSSIBLE (q = 3),
  81/81 contain 2,2.
* Witness-family scan: all 363 palindromic `[2,h₁,2,2,h₂,2]`-block lists
  (h₁,h₂ ∈ {4,…,24}, 3–5 blocks) are IMPOSSIBLE with certificate q = 3;
  the 121 round-0-valid ones all fail round 1.

So **at n = 31 the lead's hypothesis holds exactly**: every round-0-valid
palindrome is locally impossible, and the mod-3 cover (usually the 2,2
run) is the killing certificate.

### 2c. Constrained sweep (mod-3-confined palindromes → engine)

For odd n ≥ 21 over {2,4,6,8,10} the mod-3-confined palindromes are only
the end-cap lists `[v, 6,…,6, v]` and the all-6 list (5 leaves per n), and
the engine verdicts are all IMPOSSIBLE (4× q=3 via pin-value failure
3+s_L composite, 1× q=5).  **Zero admissible lists** in the constrained
sweep for n = 21–47 over {2,4,6,8,10} / {2,4,6} / {2,4} (even n are
covered by the full sweep partA2: admissible survivors only at n ≤ 18).

## 3. Failure mechanisms of non-admissible witnesses (minimal facts)

The witness `[2,4,2,2,12,2]×3 + …` has merged gaps [8,16,8,16,8,16,8,8,8]:
the [8,16] alternation is a W-shape pair (b' = 2).  Its offsets mod 3 are
{0,2,0,2,1,1,…}: classes 0,1,2 each with ≥ 2 elements → the rigorous
mod-3 certificate: for **every** shift r there are ≥ 2 distinct elements
≡ 0 (mod 3), both ≥ 3, so both would have to equal 3 — impossible.
Minimal syntactic carriers:

* **F1 (mod-3 double-2)** two consecutive gaps ≡ 2 (mod 3) — in
  particular 2,2 — give three consecutive elements x, x+2, x+4 covering
  Z/3Z.  Non-pinned escape exists only if the run sits at offsets {0,2,4}
  (r = 3, elements 3,5,7) and no other offset is ≡ 0 (mod 3).
* **F2 (mod-3 confinement)** admissible ⇒ offsets span ≤ 2 classes mod 3,
  or 3 classes with the unique pin class {0} and r = 3 (a₁ = 3), all
  elements 3+sᵢ prime.  Consequence for palindromes: with odd n (L even)
  the 2-class condition forces all interior gaps ≡ 0 (mod 3) (the ±1-moves
  must cancel in pairs, and the mirror condition s_L ≡ x forces an
  imbalance ≡ 2 (mod 3) which the alternating walk cannot produce),
  leaving only the end-cap pin candidates [v, 6,…,6, v], all dead on the
  pin value (3+s_L composite) for n ≥ 11; with even n the central gap
  opens 2-class walks (the n = 12–18 survivors), killed by mod-5/7 covers
  by n = 20.
* **F3 (mod-5 cover / V-valley)** 5 offsets spanning Z/5Z: IMPOSSIBLE
  unless a singleton class with offset s ≤ 2 gives a pin r = 5 or 3.
  The Λ/V window (a,b,b,a) with {0, a, a+b, a+2b, 2a+2b} spanning Z/5Z is
  the V-valley case: (12,6,6,12) is PINNED at r = 5 (= G(46) exactly);
  (2,6,6,2), (4,6,6,4) die on the pin value (25, 9, 15 composite).
  The all-6 flat list is killed the same way (q = 5, all classes ≥ 2);
  the [2,6,4]-period (mod-3 confined) is killed by its mod-5 cover.
* **F4 (pins)** a singleton residue class at prime q with r = q − sᵢ ≥ 3
  makes the element equal q; at most one per q; value-checked by
  deterministic Miller–Rabin (sieve-backed here).  This is the only
  escape route, and it is what realizes G(24) ([2,4,2,4,2], r = 5),
  G(46), G(4834)-type lists.
* **F5 (flat-h)** offsets {jh}: admissible iff q | h or n < q for every q;
  h = 2·Π_{q≤Q}q is admissible for all n ≤ Q (all offsets ≡ 0 mod every
  q ≤ Q).  This is the base of the admissible counterexample families.

## 4. The counterexamples (admissible, palindromic, even, round-0-valid)

Notation: h = primorial(n) = Π_{q≤n} q; blocks
B4 = [h+2, h, h−2, h] (merged gap 4h, run length 3 ⇒ ΔE = 0),
B6 = [h+2, h, h, h, h−2, h] (merged gap 6h, run length 5 ⇒ ΔE = 2).
Offsets walk in {0, ±2} mod q for every q | h (each +2 is cancelled inside
a block), so the offset set spans ≤ 2 classes mod every q ≤ n:
**ADMISSIBLE with no pin needed** (engine-verified).

* **F4(k)**: `B4^k, h+2, mirror` — n = 8k+2, m = 2k−1, b = 0, E = 0.
  Round 0: all four conditions hold for every k ≥ 4 (n ≥ 34).
  Merged list = flat 4h: m' = 0, E' = m−6 ⇒ 5E'+30 = 5m > m = n'.
  **L' and S-lower' fail at every n ≡ 2 (mod 8), n ≥ 34** (U' and
  S-upper' hold).  Verified at n = 66, 114, 122 (all ADMISSIBLE).
* **F46(j, k = j+8)**: `(B4,B6)^j, B4^(k−j), h+2, mirror` —
  n = 8k+12j+2, m = 2(k+j)−1, E = 4j.  Round 0 valid for all j.
  Merged list = [4h,6h]-alternation around a 4h-plateau:
  m' = 2(j−1), b' = 2(j−2), E' = 2(k−j)−3.
  * j = 4, k = 12 (n = 146): U' fails (15·4 = 60 > 31); L' fails (95 > 31).
  * **j = 20, k = 28 (n = 466): U' fails alone** —
    15·36 = 540 > 95 = n', while L' (5·13+30 = 95 ≤ 95), S-upper'
    (5·38 = 190 ≤ 2·95), S-lower' (95 ≤ 190) all hold with equalities.
  * **j = 21, k = 29 (n = 486): S-upper' fails** —
    5·40 = 200 > 2·99 = 198, while L' (95 ≤ 99) and S-lower' hold
    (U' fails too, as U4 demands).
  All engine-verified ADMISSIBLE.

### Unconditional real-G(N) counterexamples (census N ≤ 20 000)

375 round-0-valid G(N); 352 fail round 1 (verdicts: 333 PINNED,
19 ADMISSIBLE, 0 IMPOSSIBLE — sanity ✓).  Worst round-1 margins among
the valid ones: U' +142 (N = 16 600), L' +44 (N = 672),
S-upper' +1 (N = 2270: n' = 22, m' = 9, 45 > 44),
S-lower' +11 (N = 672: n' = 21, m' = 2).
Only 23 of 375 propagate fully.  (Over all N the t=1 upper-wall excess
reaches +6 at N = 2398 — the census's 10/22 record — but that N is not
round-0-valid.)  Small pinned examples: G(24) = {5,7,11,13,17,19}
([2,4,2,4,2]) has round-0 S-walls valid and round-1 S-lower' failing
(n' = 2, m' = 0); G(276), G(558), G(672) likewise.
The 23 fully propagating cases exist (e.g. N = 1560: n = 144 → n' = 42,
m' = 13, b' = 2, E' = 1: all four round-1 conditions hold), so full
propagation is possible but not forced.

## 5. What a "propagation theorem" would need — and why it cannot hold

* U' = 15b' ≤ n' fails because the step can **create** distance-2 peak
  pairs: merged [4h,6h]-alternation gives b' = 2(j−2) while b = 0.
  Admissibility (2 classes mod q) permits exactly such block structures,
  so no local arithmetic fact can force b' = 0.  The margin
  15b' − n' = 28j − 2k − 59 is unbounded (F46), matching the real-data
  excess +142 at N = 16 600.
* L' = 5E'+30 ≤ n' fails structurally: n' = m < 30 for n ≤ 74 (T1), and
  flat merged lists (E' = m−6) fail at every n (T3, F4).
* S-upper'/S-lower' follow U'/L' (T2) and fail on the same families and
  on real data (N = 2270 / N = 672).
* Conclusion: **each of the four conditions has admissible (and for each
  also unconditional real-G(N)) counterexamples to propagation.**  The
  per-iterate assumptions in HpeInput are therefore genuinely
  per-iterate: no local-admissibility hypothesis (palindromic even gap
  list, 2-class mod-q confinement, pins) can discharge clauses 2–3 at
  t ≥ 1.  A propagation result, if any, must use **global** input
  (N-dependence, e.g. the optional D(N) ≤ C·(log N)² bound, or a bound on
  how many rounds the merged list can keep alternating).

## 6. Files

* `attack.py` — step engine (left-endpoint), conditions, mod-3 fast
  certificate, mod-3-confined palindrome generator, self-tests
  (witness, G(24), flat-210, [2,6,4]).
* `sweep_main.py` / `partA.json` / `partB.json` — full and constrained
  sweeps (A: unfiltered; B: mod-3-confined; C: census + randomized scan
  with admissibility filter + witness-family scan).
* `sweep_A2.py` / `partA2.json` — even-n full sweeps.
* `pattern_union31.py` — n = 31 pattern-union coverage.
* `extract_small.py` — the n = 12–18 admissible survivors and the 23 fully
  propagating real G(N) examples.
* `census2.py` / `census2.json` — real G(N), N ≤ 20 000, per-condition
  worst margins, verdicts of violators.
* `constructions.py` / `constructions.json` — the F4 / F46 admissible
  counterexample families (engine-verified).
* `REPORT.md` — this report.
