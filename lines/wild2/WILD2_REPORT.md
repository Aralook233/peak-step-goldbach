# hpe-wild: radical-attack report for L-goldbach-hpe18v-peaks

Work dir: `F:\GoldBach\hpe_work\wild2`.  No proof, no counterexample family,
no submission.  Below: the sharpest new obstructions and new structural facts,
plus new computations.  Status: claim still OPEN, now with a much sharper
picture of exactly why.

## 0. Executive summary

1. **Dense/congruence models provably fail the multi-round claim at every
   residue class.** Exact cyclic (infinite-periodic) analysis of the maximal
   sifted sets: mod 30030, **all 15015 even classes violate some round ≤ 7**
   (t=0 is inside [0.23458, 0.39472] for every class, matching the earlier
   truncated-array result to 4 decimals). First-violation rounds drift right
   as the modulus grows (P=30: t≤2; 210: t≤3; 2310: t≤5; 30030: t=3..7;
   510510 sample: t≥6). So the *multi-round* part of the claim is not a
   congruence phenomenon at all: the maximal sifted superset of G(N) violates
   the bounds for every class and every large N, and the claim can hold only
   through the *sparsity/randomness* of the actual prime-pair set.
2. **The exchangeable random-gap model does NOT explain the failure census.**
   Exact Eulerian peak-count law vs the observed 302 failures: predicted 28.5
   t=0 failures, observed 118 (4.15x). Bucketed: [3,10): 1.08x (model OK);
   [10,20): 2.7x; [20,40): 15.3x; [40,80): 48x; [80,160): 83x; [160,inf): 0/0.
   The excess is exactly the two deterministic degeneracies (palindromic
   pairing, integer ties), and it collapses above n~130, consistent with
   tie density ~ 1/log^2 N.  Hence: the finite census requires the
   degeneracies; the large-N truth requires only the random model.
3. **Tie-breaking identity verified on real data** (all 70,763 round
   instances, N<=50000):  M = m + W,  m <= M <= m+T,  W <= T  with 0
   violations, where M = # strict peaks + # weak-max tie-runs.  The upper
   transfer (M <= 2n/5 ==> m <= 2n/5) is true but empty: the worst M/n for
   n>=100 is 0.4237 at N=5188 (t=0, W=0), i.e. the upper-bound obstruction is
   pure alternation, not ties.  The lower bound does not transfer (m = M - W).
4. **Sharp structural reductions, verified on real data (0 violations):**
   * CorL: n>=30 and 5m<n  ==>  a run of >=4 consecutive non-peak interior
     gaps (6 consecutive elements = 12 primes at t=0), shape = flat-topped
     hills/valleys; tie-free such runs are strictly monotone or single-V.
   * CorU: 5m>2n  ==>  adjacent peaks at distance 2 (5 gaps in strict
     alternation, 12 primes at t=0).
   Every failure mode is therefore a rigid prime configuration: ties are
   mirrored 3-term APs (6 primes), monotone runs are convex/concave prime
   runs (>=8 primes), alternation is a 12-prime interlaced pattern.  All are
   admissible; none is provably absent.  This is the sharpest obstruction.
5. **Descent idea: empirically dead.** For failing N and peak gap h at the
   failing round, P(N±h fails) = 309/1964 = 15.7% vs local-window baseline
   12.8%: a weak 1.23x local autocorrelation of the failure indicator, no
   deterministic descent.  Theoretically there is no map step^t(G(N)) ->
   G(N') since for t>=1 the sets are asymmetric prime subsets with no pair
   structure; peak gap h only yields representations of N±h.
6. [adversarial probes: PENDING]

## 1. Setup recap (frozen statement)

N even, k = 1+floor(log2 N), G = {p in [3,N-3] : p, N-p prime}, step(S) keeps
the left endpoint of every strict interior gap maximum.  Claim: for all
large even N, all t < k/5: 0 < |S_t|, |S_t| <= 5|S_{t+1}|, 5|S_{t+1}| <= 2|S_t|.
Known: exhaustive pass to 1e7 with exactly 302 failures <= 31624.

## 2. New: exact cyclic multi-round analysis of maximal sifted models

Method: for modulus P and class c, the allowed residue set
A = {a mod P : gcd(a,P)=gcd(c-a,P)=1} generates a bi-infinite periodic set.
Its step dynamics are exact on the gap cycle (wrap-around peaks, arc sums
between kept positions); this is the q-period -> infinity limit of the
truncated arrays used earlier (struct checked only t=0, q=3).

Results (each class checked through round 7; "violates" = some round fails
a desk bound; J = elements per period):

| P | classes | violate | first-violation rounds | t=0 ratio range |
|---:|---:|---:|---|---|
| 30 | 15/15 | 15 | 0:8, 1:6, 2:1 | [0.0, 0.5] |
| 210 | 105/105 | 105 | 0:24, 1:28, 2:44, 3:9 | [0.150, 0.467] |
| 2310 | 1155/1155 | 1155 | 0:28, 1:32, 2:44, 3:228, 4:638, 5:185 | [0.205, 0.420] |
| 30030 | 15015/15015 | **15015** | 3:64, 4:628, 5:2190, 6:8694, 7:3439 | [0.23458, 0.39472] |
| 510510 | 300 sampled | 54 within 8 rounds | 6:10, 7:44 | [0.2646, 0.3698] |

Details: c=11440 (struct's worst t=0 lower class): J=2400/period, ratios
0.235, 0.306, 0.308, 0.340, 0.333, then 0.5 at t=5 (6->3, upper violation).
c=3432: ratios 0.395, 0.282, 0.320, 0.328, 0.310, 0.231, 0.333, 0.0: lower
violation at t=7 (1 element). c=2 mod 30: allowed {1,13,19}, cycle
(12,6,12): 0 peaks, violates t=0.

Interpretation.  For every c mod 30030 and every N ≡ c (mod 30030) with
N >= 2^{5*8} (so that T = k/5 > 7), the *maximal sifted set* in [3,N-3]
violates the desk bounds.  The desk claim is therefore FALSE on every dense
congruence superset of G(N), and true (empirically) only on the sparse
prime-pair set.  Any proof must use sparsity/primality essentially; any
congruence-only argument, in either direction, cannot work: congruence
families are not counterexample families, and the dense-model failure also
rules out congruence-based proofs of the multi-round part.

## 3. New: exact failure census vs the exchangeable model

Exact law of the peak count for L gaps (Eulerian-number recurrence,
P(m=k) = p(L,k), p(m,k) = [(2+2k)p(m-1,k) + (m-2k)p(m-1,k-1)]/m; matches
the lit moments E=(L-2)/3, Var=2(L+1)/45 for L>=3).  Predicted t=0 failure
probability Q(n) = P(m<n/5) + P(m>2n/5).  N <= 50000:

| n-bucket | #N | predicted | observed | obs/pred |
|---|---:|---:|---:|---:|
| [3,10) | 26 | 13.95 | 15 | 1.08 |
| [10,20) | 91 | 11.19 | 30 | 2.68 |
| [20,40) | 253 | 2.74 | 42 | 15.3 |
| [40,80) | 631 | 0.50 | 24 | 48 |
| [80,160) | 1632 | 0.08 | 7 | 83 |
| [160,∞) | 22352 | 0.00 | 0 | - |
| total | 24985 | 28.47 | 118 | 4.15 |

So the lit claim "the random model explains the data" is quantitatively wrong
for the finite census: at n=20..160 the actual Goldbach gap sequences fail
15-83x more often than exchangeable continuous gaps would.  The excess is
exactly the deterministic degeneracy: (i) palindromic pairing (peaks come in
mirror pairs, halving the effective sample); (ii) integer ties (each weak-max
plateau eats a peak).  Both are rigid prime configurations.  The empirical
failure rate decays like ~n^{-2.6} for n<=125 and then collapses (0 failures
for n>125 through 1e7 exhaustive): the tie density ~1/log^2 N and the
exponential exchangeable tail together close the census.  No second failure
wave is predicted or observed.

## 4. New: tie-breaking perturbation is an exact identity, not a transfer

For any gap sequence: M = m + W, where m = strict peaks, W = # maximal
tie-runs that are weak local maxima, M = strict-peak count after ANY generic
tie-breaking perturbation with noise < 1 (even integer gaps make every
strict inequality margin >= 2).  Hence m <= M <= m + T, T = # tie pairs
(pathwise, deterministic), and E[M | g] = m + W under random tie-breaking.
Verified on all 70,763 round instances (N<=50000): 0 violations of
M = m + W, m <= M <= m+T, W <= T.

Consequences (confirms/refines hpe-struct):
* Upper transfer: M <= 2n/5 implies m <= 2n/5.  But the worst M/n for n>=100
  is 0.4237 at N=5188 (n=118, m=50, W=0) - the genuine alternation failure.
  The upper bound is an alternation obstruction, ties are irrelevant there.
* Lower bound does NOT transfer: m = M - W, and W <= T with T the tie count;
  ties are mirrored 3-term APs of primes (s, s+h, s+2h, N-s, N-s-h, N-s-2h
  all prime, 6 primes).  A lower-bound proof via the random-model M ~ n/3
  needs W <= 2n/15 - o(n): W is controlled by 6-prime events, unprovable
  (Dickson-type).  The "tie-breaking symmetrization" route is therefore
  blocked precisely and only by mirrored 3-AP configurations.

## 5. New: sharp structural reductions (pure combinatorics, verified)

CorL (lower side): if n >= 30 and 5m < n, the gap sequence contains a run of
>= 4 consecutive interior non-peak gaps (6 consecutive elements).  Proof:
(n-3-m) non-peak interior indices in <= m+1 runs; all runs <= 3 gives
n <= 4m+6, contradicting 5m < n for n >= 30.  Each such run is a
"flat-topped hill/valley": every interior maximum plateau has length >= 2
(i.e. contains a tie), and a tie-free run is strictly monotone or a single
strict valley; a strictly monotone run of s gaps has span >= s(s+1)
(even gaps), so s <= sqrt(N).  Verified on all N<=50000, all rounds:
0 violations (74 lower-fail instances with n>=30; observed runs length 4..16).

CorU (upper side): if 5m > 2n, there are adjacent peaks at distance 2
(5 consecutive gaps strictly alternating, 6 consecutive elements).  Proof:
peaks are non-adjacent and pairwise distance >= 3 gives
m <= (n-1)/3 < 2n/5.  Verified: 0 violations (30 upper-fail instances).

At t=0 the 6 consecutive elements give 12 primes in mirrored position; for
t>=1 the same corollaries hold for 6 primes (no mirror needed).  Every
failure mode is therefore a rigid prime configuration: ties = mirrored
3-AP (6 primes); monotone runs = convex/concave prime runs (>= 8 primes);
alternation = 12-prime interlaced pattern.  All patterns are admissible
(no local obstruction), and excluding ~n/5 of them for every large even N
would imply r(N) >= c N^{0.264...}, subsuming strong Goldbach and needing
6-12-tuple prime distribution control.  Both directions are beyond known
methods and parity-blocked: this is the sharpest obstruction.

## 6. Descent and renormalization ideas: dead ends, now quantified

* Minimal-counterexample descent: no mechanism.  For t>=1, S_t is an
  asymmetric subset of primes with no pair structure, so no natural map to
  any G(N').  A t=0 peak gap h yields representations of N-h and N+h
  (a + (N-b) = N - (b-a) with a<b consecutive in G(N)), but nothing forces
  those to fail.  Empirically P(N±h fails) = 15.7% vs 12.8% local baseline
  (309/1964 vs 251/1964, 1.23x): only weak short-range autocorrelation of
  the failure indicator at small N, no descent signal.
* Palindrome renormalization: the gap palindrome does NOT persist past
  round 1 (struct verified: 2 accidental small cases only); exact defect:
  reflected new gap = original new gap - (g_{i_j} - g_{i_{j+1}}), so the new
  gap sequence is palindromic iff all consecutive peak heights are equal.
* Parity (PairCountParity): gives m even when n odd; consistent with but
  weaker than the window.  No bound.
* Probabilistic fixed point rho ~ 0.320-0.321: consistent with deep-round
  data (t=5 ratios ~0.319-0.322 at N~5.4e8); the [1/5,2/5] window has
  margins 0.12/0.08 around rho, and n_t ~ N^{0.68}/log^2 N grows, so the
  random model is comfortable at every round; transfer to G(N) is blocked
  exactly by the Section 4/5 configurations.

## 7. Adversarial probes (actual G(N)) - completed, all pass

* Exhaustive, all rounds: every even N ≡ 11440, 3432, 8176 (mod 30030) in
  [31626, 2e7) - i.e. the worst-lower, worst-upper and earliest-cyclic-model
  classes - 1995 N total, **0 failures**.  Tightest margins at t=2: 27
  (c=8176, N=38206: 68->19, ratio 0.279), 40 (c=11440, N=41470: 90->26),
  69 (c=3432, N=33462: 142->43).
* Samples in [2^24, 1e8): 30 each of classes 11440, 3432, 8176, ≡2 mod 30,
  and N=2p (p in [3e7,5e7]): 150 N, **0 failures**; smallest absolute margin
  at any round 469 (c=8176, N=18296446, t=4: 1237->401).
* NEW - primes-only dynamics: the desk step on the set of ALL odd primes
  <= N passes every round, N=2^26: 0.3241, 0.3122, 0.3164, 0.3208, 0.3201;
  N=2^28: 0.3247, 0.3126, 0.3163, 0.3201, 0.3197, 0.3198.  The retention
  renormalizes to ~0.320 on a deterministic arithmetic sequence, exactly the
  lit simulations' fixed point rho ~ 0.320-0.321.  Contrast: dense congruence
  sets violate every class (Sec 2), sparse deterministic prime sequences
  follow the random renormalization.

## 8. Bottom line: sharpest obstruction (final form)

The claim sits strictly between two Dickson-hard walls:
* Lower side: 5|step S| < |S| forces (CorL) a 6-element peak-free run -
  12 primes (t=0) in mirrored flat-topped-hill/valley position; ties inside
  it are mirrored 3-term APs (6 primes), tie-free parts are convex/concave
  prime runs.  Excluding ~n/5 such configurations for every large even N is
  a 6..12-prime tuple statement, parity-blocked.
* Upper side: 5|step S| > 2|S| forces (CorU) a 12-prime strictly
  alternating 5-gap pattern.  Ties are irrelevant here (worst M/n = 0.4237
  has W=0).
* Tie-breaking perturbation gives only the exact identity M = m + W,
  m <= M <= m+T; the upper transfer is empty, the lower transfer needs
  W <= 2n/15 which is the mirrored-3-AP count.
* Dense congruence models fail the multi-round claim at every class mod
  30030 by round 7 (and violate at t=0 for P<=2310): so no congruence
  argument works in either direction; sparsity of G(N) is the only carrier
  of the claim.
* The claim implies r(N) >= c N^{0.264...} for all large even N (subsuming
  strong Goldbach), and its failure census (302 N <= 31624) is quantitatively
  explained by palindrome pairing + integer ties (15-83x excess over the
  exchangeable law at n=20..160, collapsing above n~130 as ties ~1/log^2 N).
* No unbounded counterexample family exists within current reach: congruence
  families are excluded (dense models fail, sparse G(N) passes exhaustively
  in the worst classes to 2e7), and realizing a bad rigid pattern in a full
  G(N) requires prime-tuple theorems.  Refutation and proof are both beyond
  known methods; the claim remains OPEN with the above as the sharpest
  obstruction.

## 9. Files in wild2/


cyclic_sifted.py (+ cyclic_details.py): exact cyclic multi-round sifted
models.  eulerian_census.py, census_buckets.py: exact census prediction.
structural.py: tie identity, CorL/CorU verification, descent test.
adversarial.py: residue-class probes + primes-only dynamics.
