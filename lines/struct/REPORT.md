# L-goldbach-hpe18v-peaks -- structural desk report

Frozen object: `G_N = {p in [3,N-3] : p and N-p prime}` for even `N`;
`step S = { s_i : i in [2,n-2], g_i > g_{i-1} and g_i > g_{i+1} }`,
where `s_1<...<s_n` are the elements of `S` and `g_i=s_{i+1}-s_i`.
Claim: for all large even `N`, `t < (1+floor log_2 N)/5`, `S=step^t G_N`:
`0<|S| <= 5|step S|` and `5|step S| <= 2|S|`.

Main conclusion: **no purely combinatorial one-round (or multi-round) lemma of the
required kind is true; the needed input is a distributional statement about
Goldbach gaps far beyond current methods. Even the lower-bound half is not a
combinatorial consequence of symmetry/size/sifting.** Details and constructions below.
All computations are in `F:\GoldBach\hpe_work\struct`.

## 1. What is provable about `step` on arbitrary/symmetric finite sets

Let `n=|S|`, gaps `g_1,...,g_{n-1}>0`. Peaks indices are those `i=2,...,n-2`
with `g_i>g_{i-1}, g_{i+1}`. They are non-adjacent.

### Arbitrary finite sets
* Sharp universal upper bound: `|step S| <= ceil((n-3)/2)`.  Attained (n>=4) by
  alternating gaps `g_i=2` (even i), `=1` (odd i). Every count
  `0,1,...,ceil((n-3)/2)` is attainable (exhaustive check n<=14, alphabet {1,2}).
* No lower bound: all-equal gaps give `step S = empty`;
  alternating gaps give ratio -> 1/2 as n->infty.
  Thus pure cardinality gives only `0 <= |step S| <= ceil((n-3)/2)`.

### Symmetric sets (reflection x -> N-x; palindrome gap sequence g_i=g_{n-i})
* If n is even: `|step S| <= (n-2)/2` (same as general bound) and equality is
  attained by the palindromic alternating sequence
  `1,2,1,2,...,2,1` of length n-1.  Threshold: `(n-2)/2 > 2n/5` iff n>10;
  explicit symmetric counterexample to upper bound at **n=12**:
  gaps `1,2,1,2,1,2,1,2,1,2,1`; e.g. S = {1,2,4,5,7,8,10,11,13,14,16,17}
  is symmetric about 9 (N=18), has 5 peaks, ratio `5/12=0.4167>2/5`.
  Scaling by 6 and adding 1 makes it odd and all =1 mod 6: S gets symmetric
  about 55 (N=110) with the same ratio (affine maps commute with step).
* If n is odd: peaks pair under `i -> n-i` (no fixed index since n-i=i would
  require i=n/2 not integer), hence `|step S|` is even.  The pair structure
  forces `|step S| <= 2 floor((n-3)/4)`. Equality is attained by taking
  `g_i=2` at `i in {2,4,...,2r} union {n-2r,...,n-2}` where
  `r=floor((n-3)/4)`, and `g_i=1` elsewhere.  First violation of `2/5`:
  n=19, r=4, ratio 8/19=0.421>0.4 (gaps 2 at indices 2,4,6,8,11,13,15,17,
  else 1).  Exhaustive n<=14: possible counts for symmetric n odd are exactly
  `0,2,4,...,2floor((n-3)/4)` (with gap alphabet {1,2}); for symmetric n even
  every integer `0..(n-2)/2`.
* Thus symmetry alone does NOT imply either `|step S|>=n/5` or `<=2n/5`, even
  for arbitrarily large n. In fact the lower-bound violation can be at a
  fixed positive fraction: for every r>=1, n=20r+4, take palindrome gaps
  g_i=2 at i in {2+10j : 0<=j<=2r} and g_i=1 elsewhere. Then exactly the
  `2r+1` positions with gap 2 are strict peaks, the set is symmetric, and
  `|step S|/n=(2r+1)/(20r+4) -> 1/10 < 1/5` (verified for r=1..7; e.g.
  n=24 gives 3/24=1/8). The simpler 2-peak examples below give ratio 2/n.
* Sharp lower counterexamples within symmetric sets: put all gaps 1 except
  `g_2=g_{n-2}=2` (n odd >=7, or n even >=6). Then `step S` has exactly 2
  points (the two peaks) and ratio `2/n -> 0`; all-equal gaps gives 0.
  Also e.g. n=7 gaps `1,2,1,1,2,1` gives 2 peaks; n=6 gaps `1,2,1,2,1`
  gives 2 peaks. So even requiring `step S` nonempty leaves no positive lower
  bound.
* Parity theorem for symmetric S: if n is odd (equivalently the symmetric
  center is an element), `|step S|` is even. Tested on actual G_N: for all
  2756 even N<=50000 with N/2 prime, `|step G_N|` was even (0 violations).
  For n even, `|step S|` is odd iff the single central gap `g_{n/2}` is a
  strict peak.
* Non-propagation of symmetry: for symmetric S with `step S` nonempty, write
  L = left endpoints of peak gaps = step S, R = right endpoints. Reflection
  maps L onto R, and L and R are disjoint (a right endpoint cannot be the left
  endpoint of another peak gap: peak gaps are disjoint and non-adjacent).
  Hence `step S` is NOT symmetric about the original center `N/2`, and in fact
  `step S` is disjoint from its reflection `N-step S`. (It can by coincidence
  be symmetric about a different center; see Section 7: two such cases, one
  vacuous n=2.) Data: symstats enumerated 106928 nonempty post-step
  sets for N<=50000 using t=1,...,7 (beyond the statement's range);
  none was symmetric about N/2. Restricted to the statement's convention t<T
  (T<=3 for N<=50000) the count is 66514 nonempty post-step sets, again
  none symmetric about N/2 (count supplied by hpe-audit). So symmetry is only a
  first-round resource. (At t>=1 the relevant hypothesis is not symmetry.)

## 2. Multi-round dynamics are also combinatorial in the wrong direction

Both bounds fail for arbitrary finite sets over arbitrarily many rounds
(nonempty throughout). This rules out any proof that treats `step` abstractly.

### Lift lemma (forces upper-bound violation for arbitrarily many rounds)
For any finite `L={l_1<...<l_m}` whose gaps `h_i=l_{i+1}-l_i` satisfy
`min h_i >=3`, put `c=floor((min h_i -1)/2)`, `b_i=h_i-c` (i<m),
`b_m=c+1`, and define
`S = { l_1-c, l_1, l_1+b_1, l_2, l_2+b_2, ..., l_{m-1}+b_{m-1}, l_m,
        l_m+b_m, l_m+b_m+c }`.
Then `step S = L` and `|S|=2m+2`; gaps are `c,b_1,c,b_2,...,b_m,c`, b_i>c,
so exactly the even positions are peaks. Verified by code (`lift_check.py`).
The displayed S can have negative elements when l_1 is small; add a constant
to every element to put it in N (step is translation-equivariant; the
`lift_check.py` run starts at 0 and does contain negatives, which is harmless).
Iterating the lift from a 5-point set with huge gaps:
sizes go `5 -> 12 -> 26 -> 54 -> 110 -> 222 -> ...`
(each `m -> 2m+2`, so `m_T = 7*2^T-2` from m0=5), min gaps halve each time
(choose initial gaps large enough for T steps), and every
`|step^t S|/|step^{t-1} S| = m_{T-t}/m_{T-t+1} > 2/5` for t=1,...,T
(T=4, S=lift^4(base): the ratios in this order are .4909, .4815, .4615,
.4167 = 54/110, 26/54, 12/26, 5/12). So the upper bound 2/5 is NOT a
consequence of iterated combinatorics.

### Inflating with an increasing-gap tail (forces lower-bound violation)
Appending after the last element a strictly increasing sequence of positive
gaps adds no strict local maximum (strictly increasing gaps have no interior
peak; the old final valley has a larger neighbor), so `step` of the inflated
set is unchanged while its cardinality can be made as large as desired.
Combining with lift backwards: start with a tiny set (5 points, huge gaps);
at each level take lift then append an increasing tail until the size is at
least `5*|target|`. Then every round has ratio `<=~1/5` while staying
nonempty. Verified T=4 chain (`lower_chain_check.py`):
sizes `61110 -> 6110 -> 610 -> 60 -> 5`, ratios
`.099984, .099836, .098360, .083333`, all `<1/5` (=0.2).
So the lower bound is not a consequence of iterated combinatorics either.

## 3. Actual small-N data (reproduction + extension to 200000)

Scanned every even N, 32<=N<=200000 (independent of lead's run; `scan_iter.py`),
291483 round-instances total. Results:
* Exactly **302 distinct even N fail at least one round; all <=31624**, none in
  (31624,200000].  First failing-round type counts: lower 258, upper 28,
  step-empty 16. Here (struct labels) "lower" means `n>5m` (the lower bound
  on m fails: too few peaks), "upper" means `5m>2n` (the upper bound on m
  fails: too many peaks); these are opposite to the compute report's
  "upper"/"lower" names. By first failing round t: t=0:118, t=1:165, t=2:19.
  (t=0 failures stop at N=5188; t=1 at N=8656; t=2 at N=31624.)
* Global min ratio 1/18=.05556 at (N=488,t=0); global max 10/22=.454545 at
  (N=2398,t=1).
* Last failure N=31624, t=2: 42 -> 8 (ratio .190476). N=30446 t=2 upper
  52->21; N=25408 t=2 upper 39->16; N=8656 t=1 lower 53->9; N=4834 t=0
  upper 125->52 (ratio .416), N=5188 t=0 upper 118->50. N=44 t=0 lower
  6->1 (gaps 4,6,18,6,4: one central peak). All look like finite-size
  fluctuations/ties, not structural obstructions.
* After the last failure (31624<N<=50000) ratios are still close to the
  boundaries: t=0 min .2731/max .375; t=1 min .2393/max .3697; t=2 min
  .20635/max .4 exactly (e.g. N=39022, N=43346: 60->24). So 1/5 and 2/5 are
  not "obviously slack" in this range; the observed mean is ~0.30-0.32.
* Sizes: |G_31624|=474, |G_50000|=900.

Interpretation: random-gap heuristic predicts strict local maxima fraction
~1/3 (for iid continuous gaps; with ties less), so deviations outside
[.2,.4] need fluctuation ~O(1/sqrt n). Once n is a few hundred this is rare;
sum of exponential tails is summable, hence finite failures is plausible.
This exactly matches the observed cut-off. It is heuristic, not proof.

## 4. Local sifted models: congruence constraints alone are insufficient

`G_N` is sifted: for every prime q, its elements a satisfy
`a !=0 mod q` and `a !=N mod q`, apart from finitely many exceptions:
for prime q|P, if q|a then a=q (as a is prime), and if q|(N-a) then N-a=q,
i.e. a=N-q. Thus the exceptions are among `{q, N-q : q|P}`, not only
`3,N-3`; e.g. G_34={3,5,11,17,23,29,31} contains 5=q and 29=N-5.
To test whether that deterministic structure can force the ratio bounds, form
the periodic *maximal sifted model* for P=product of primes <=y and residue
c=N mod P:
`A(P,c) = { a mod P : gcd(a,P)=1 and gcd(c-a,P)=1 }`, repeated q periods,
`step` computed on the periodic sorted set (`sifted_model.py`,
`sifted_30030*.py`).  The infinite residue pattern is reflection-invariant
mod P (`a -> c-a` maps A(P,c) onto itself), and a truncation with
N ≡ c (mod P) and interval [3,N-3] is reflection-symmetric. However the
finite q-period arrays actually computed are NOT exactly reflection-symmetric
for most c (only the infinite pattern is); their ratios equal the symmetric
truncation ratio up to an O(1/n) boundary error. The model satisfies the
above congruence constraints on the bulk (by construction it omits the finite
exceptions q,N-q) and is denser than G_N (all allowed classes fully populated).

| P (y) | c's | min ratio | max ratio | verdict |
|---|---|---|---|---|
| 30 (y=5) | all 15 even | 0.0 (c=2) | 0.49162 (c=12) | both bounds fail |
| 210 (y=7) | all 105 even | 0.14858 (c=110) | 0.46444 (c=116) | both fail |
| 2310 (y=11) | all 1155 even | 0.20470 | 0.41978 | upper fails |
| 30030 (y=13) | all 15015 even, q=3 | 0.23444 (c=11440) | 0.39454 (c=3432) | inside |
| 510510 (y=17) | 120 sampled even, q=2 | 0.2761 | 0.3714 | inside |
| 30030 sample q=4 | 400 sampled | 0.2417 | 0.3904 | inside |

Concrete: for P=30, c=12 the allowed residues mod 30 are
`{1,11,13,19,23,29}` with gap pattern `[10,2,6,4,6,2]` repeated; peaks are
3 per 6 gaps so the ratio tends to **1/2** (>2/5). The residue pattern is
reflection-invariant mod 30, so its symmetric truncations N≡12 (mod 30)
form a symmetric 30-sifted family of arbitrarily long span (the finite
periodic arrays originally computed are not themselves exactly symmetric).
For c=2 the allowed residues
`{1,13,19}` give gaps `[12,6,12]` repeating and zero peaks (ratio 0).
So "symmetric + sifted by 2,3,5" does not imply either inequality (even with
density ~1/5). For P=210 even a density ~0.07-0.095 sifted residue pattern
does violate both (asymptotically for symmetric truncations N≡c mod210, as
the boundary error is O(1/n)).  As more primes are sieved the extremes shrink
toward 1/3 and by P=30030 all classes are inside; but this is an empirical
finite-P fact, NOT a theorem, and it does not address finite-size random
fluctuations that caused the actual G_N failures below 31624.

## 5. Precise obstruction / what extra input a proof needs

1. At t=0, `0<|G_N|` is exactly strong Goldbach for large even N. Therefore
   any unconditional proof of the stated claim (even its nonemptiness clause)
   proves Goldbach; no current unconditional method can do this. The parity
   problem in sieve theory blocks positive lower bounds for `|G_N|`.
2. A one-round lower bound `|step S|>=|S|/5` asserts a positive density of
   three-consecutive-gap strict-maximum configurations, i.e. exact adjacency
   patterns of Goldbach representations over windows of length ~gap size;
   proving this unconditionally is far beyond current sieve/circle methods
   (it is a distributional statement about gaps between Goldbach primes).
3. The upper bound `|step S|<=2|S|/5` is an anti-concentration statement on
   the same local gap patterns; it is not monotone in S and not implied by any
   deterministic property we found. Counterexample families above (symmetric
   alternating gap patterns, lift lemma at all iteration depths, sifted models
   at P=30,210,2310) show no combinatorial/symmetry/local-congruence proof can
   succeed; only prime-specific randomness (or an equivalent deep theorem) can.
4. CRT / admissibility: given any finite target pattern one can choose N mod P
   (P primorial) so prescribed elements avoid 0 and N mod q for all q|P; the
   maximal sifted models show violations even for P=210. But actual `G_N` is
   only a random-density subset (~1/log^2 N) of allowed classes, not the full
   sifted set, so no unconditional counterexample follows. Realizing a
   prescribed pattern inside G_N requires simultaneous primality of linear
   forms (prime k-tuple / Dickson-type conjecture) and excluding all other
   representations; neither is known. Thus no unbounded CRT failure family
   for the actual claim can be built from current structure alone.
5. Heuristically (Hardy-Littlewood/random gap model) the ratio is ~1/3 and
   concentrates; the conjecture is plausibly true for all large N, but its
   proof would subsume Goldbach plus very fine gap distribution. It should be
   labeled far beyond current technology, not a candidate for a Lean
   combinatorial reduction.

## Files
`scan_iter.py` (200k scan), `symstats.py`, `tail_stats.py`, `fail_details.py`,
`pal_counts.py`, `sifted_model.py`, `sifted_30030.py`, `sifted_30030_all.py`,
`dynamic_search.py`, `lift_check.py`, `lower_chain_check.py`, `scan200k.out`.

## 6. Follow-up: prime-specific candidate families and large-N landmine probes

(Compute-agent exhaustive certificate to 4,000,000 also reports exactly the
same 302 failing N, all <=31624; no new failures. Its worst t=3 cases are
all N<1e6, margins `5m-n>=41`, `2n-5m>=11`.)

New targeted computations (scripts `feature_stats.py`, `probe_large.py`,
`probe_2p29.py`; outputs `probe_large.out`, `probe_2p29.out`):

### N=2p (palindromic, diagonal element p in G_N)
* Then `n=|G_N|` is odd, peak indices pair, so `|step G_N|` is even and
  `<=2floor((n-3)/4)`; this is the only deterministic extra structure.
* N=2p is over-represented among small-N failures: in N<=31624, 1839 of
  15797 even N (11.64%) are 2p, but 76 of the 302 failing N (25.2%) are 2p;
  failure rate 4.13% for 2p vs 1.62% for other N. Explanation: N=2p has
  minimal singular series (no small odd prime divisor), hence the fewest
  Goldbach representations ~1.32 N/log^2 N, and paired peaks roughly double
  the variance (std about x1.1-1.2 in data). Both are finite-size effects.
* For N>31624, N=2p still reaches near-boundary t=2 cases (43346=2*21673
  gives 60->24 exactly 2/5), but never fails.
* Empirical ratio std (N<=100000): t=0 0.0139 (2p) vs 0.0127 (other);
  t=1 0.0180 vs 0.0157; t=2 0.0280 vs 0.0237. Means essentially equal
  (~.323 vs .325 at t=0, .3086 vs .3099 at t=1, .3026 vs .3075 at t=2).
  The variance still scales as 1/sqrt(n) with n~N/log^2 N -> infinity, so
  no infinite family of failures is predicted or observed.

### Very few representations / powers of two
* No even N has been found with anomalously few reps at large N: the
  pointwise heuristic minimum is still `~1.32 N/log^2 N -> infinity`.
  "Small singular series" candidates are N=2^k and N=2p. Tested N=2^m,
  m=18,...,29 (up to 536,870,912): all pass all required rounds.
  N=2^29, |G|=1,951,370, ratios .33147,.31474,.31604,.32011,.32183,.31940.
  N=2^20..2^28 all pass, ratios in [.313,.334].
* 23 N=2p samples with p from 1.5e5 to 5.8e7 (N up to 1.16e8): all pass,
  ratios in [.3066,.3364]. 8 random even N in [2^26,2^27): all pass,
  t=0 ratios .329-.3325, later .313-.323.
* N=2^29 and 3 random even N in (5.37e8,5.64e8), testing through t=5:
  all pass; t=5 ratios .3194,.3225,.3213,.3210. So the deepest iterate
  (t=5) is still tightly near 1/3 at 5e8.
* No candidate infinite failure family from small representation counts:
  proving such a family would require a uniform pointwise lower bound for
  r(N) (already far beyond Goldbach) and a local gap-distribution theorem.

### CRT-sifted patterns
* Maximal periodic sifted model is inside both bounds for every residue
  class mod 30030 (exhaustive, q=3) and for sampled classes mod 510510:
  no congruence-only infinite failure family. Any prescribed pattern still
  needs simultaneous primality of linear forms (Dickson/HL-type), and
  actual G_N is a sparse random subset of allowed classes, not the full
  sifted set. No unconditional actual-N family follows.

### Near-boundary record N
* After N=31624 the closest margins at t=2 are N=39022 and 43346 at
  exactly 2/5 (60->24), and N=39664 at .20635 (63->13). For larger N the
  records recede: exhaustive-to-1e6 worst t=3 is ratio 55/143=.384615
  (N=526166) and the smallest t=3 margins are 5m-n=41 (N=540256),
  2n-5m=11 (N=526166). Compute-agent's 500 random samples in
  [1.68e7,3.36e7] have t=4 ratios max .338; our t=5 at 5.4e8 are .319-.322.
  This is the expected 1/sqrt(n) recession; no second failure wave appears.

### Could one-round necessary conditions follow from known results?
* No. Unconditionally the only universal statements are upper-bound sieve
  bounds `|G_N| << N/log^2 N` (times singular series), elementary mean
  asymptotics for sum_{N<=X} r(N), and circle-method/asymptotic/excep-
  tional-set theorems that hold for almost all N or in an average.
  None gives a pointwise lower bound for r(N) for all large N (Goldbach),
  none controls three consecutive gaps at scale ~log^2 N, and the parity
  problem blocks lower-bound sieve arguments for positive-density patterns.
  Even a hypothetical pointwise Hardy-Littlewood asymptotic for r(N) alone
  would not control adjacency/local-maxima counts of G_N; that needs
  higher-order (at least 4-tuple / 8-linear-form) correlations plus
  "no other representation in between". So the one-round inequalities are
  plausibly true (random-gap concentration around 1/3) but no known result
  yields even the weakest single-round necessary condition for all N.

## 7. Tie-breaking perturbation, tie densities, and palindrome after round 1

(Scripts `tie_analysis.py`, `tie_fail_compare.py`, `tie_large.py`,
`inspect_31624.py`; outputs `tie_analysis_50000.out`,
`tie_fail_compare.out`, `tie_large.out`.)

### Exact relation between actual peaks and tie-broken peaks
For S with n elements, L=n-1 gaps g_1,...,g_L (integers; for G_N all even),
let `m`=strict interior peaks (candidates i=2,...,n-2 = L-2 positions),
`W`=weak peaks (`g_i>=g_{i-1}, g_i>=g_{i+1}`), and
`T=# {j=1..L-1 : g_j=g_{j+1}}` (adjacent-gap ties; a tie not involving
adjacent gaps cannot affect local comparisons). Add i.i.d. continuous noise
`xi_j` with `|xi_j|<1/2` to each gap, set `h_j=g_j+xi_j`, and let `M` be the
number of strict interior peaks of h. Then pathwise:
`m <= M <= W`, with every strict peak staying a strict peak.
A non-strict weak peak i needs at least one adjacent equality, and each
adjacent equal pair supports at most two candidate indices, so
`W-m <= 2T`, hence `M-m <= W-m <= 2T`.
Moreover, conditionally on g, the expected number of strict peaks of h is
`E[M|g] = m + sum_{i nonstrict weak} 1/k_i`, where k_i=2 if g_i is tied with
exactly one top neighbor and k_i=3 if all three triple entries are equal.
Therefore `0 <= E[M|g]-m <= (W-m)/2 <= T`. Exact deterministic consequences:
`m <= M <= m+2T`, `m <= E[M|g] <= m+T`, and `m >= E[M|g]-T`.

Consequences for a random-gap/McDiarmid argument:
* The upper inequality on peaks (`m<=2n/5`) transfers DOWN from the
  tie-broken count: `M<=2n/5 => m<=2n/5` pathwise. This is the useful
  direction.
* The lower inequality (`m>=n/5`) does NOT transfer: M can be larger than m
  by up to 2T (expectation: up to T). One would need `E[M|g]-T >= n/5`
  (or `M-2T>=n/5`); the exchangeable-continuous theorem for h does not
  supply a deterministic lower bound for m, since h is not an exchangeable
  random sequence when g is a fixed deterministic prime-gap vector.
* Tie-breaking can create failures out of actual passes: in N<=50000,
  among actual passing rounds, E[M]/n exceeds 2/5 in 10 (t=0), 2 (t=1),
  1 (t=2) cases (all on the too-many-peaks side; never low side because
  E[M]>=m).
* Also `E[M|g]` is not forced to equal the continuous mean `(L-2)/3=(n-3)/3`:
  at N=10^8,t=1 it is .31727 vs .33333, at t=2 .31845. It merely gets closer
  to 1/3 than the actual integer count because ties are averaged.

### Empirical relation at actual G_N rounds (all even N<=50000)
`tie_fail_compare.py`, all rounds that reach t with nonempty input
(66539 rounds total; we did NOT stop at an earlier failure, so t>=1 counts
are larger than the first-failure counts of Section 3):

| t | rounds | actual fails (low/high) | E[M]-fails (low/high) | actual fails repaired by E[M] | actual fails with T=0 | actual fails with W=m | new E[M]-fails from actual passes |
|---|---|---|---|---|---|---|---|
| 0 | 24985 | 118 (101/17) | 52 (25/27) | 76 | 23 | 32 | 10 |
| 1 | 24745 | 190 (181/9) | 132 (121/11) | 60 | 90 | 105 | 2 |
| 2 | 16809 | 19 (17/2) | 11 (8/3) | 9 | 8 | 9 | 1 |

Mean adjacent-tie density `T/(L-1)`, failing vs passing:
t=0 `.17077` vs `.03618`; t=1 `.05933` vs `.01702`; t=2 `.02333` vs `.005861`.
So failing rounds are strongly biased to small n/high tie density, but ties
do not explain most failures: 121 of 327 failing round-instances have T=0;
145 of 327 would be repaired (E[M] inside [n/5,2n/5]). Some explicit failures
with T=0 survive tie-breaking unchanged, e.g.
N=2398 t=1: 22->10 (10/22=.4545); N=30446 t=2: 52->21 (21/52=.40385);
N=5188 t=0: 118->50 (.4237); N=4834 t=0 has T=1 but W=m=52 so tie-breaking
leaves 52/125=.416. Thus tie-breaking is not a universal cure.

At the last failure N=31624 (T=3):

| round | n | m | m/n | T | T/(L-1) | E[M] | E[M]/n |
|---|---|---|---|---|---|---|---|
| t=0 | 474 | 142 | .29958 | 12 | .02537 | 147 | .31013 |
| t=1 | 142 | 42 | .29577 | 3 | .02128 | 43 | .30282 |
| t=2 | 42 | 8 | .19048 | 1 | .02439 | 9 | .21429 |

The t=2 failure is exactly a tie artifact: its gap sequence ends
`...,546,594,594,552`; the two adjacent 594's are tied top gaps
(...546<594=594>552). Before perturbation neither is strict (each sees the
equal 594); random tie-breaking makes exactly one of the two a strict peak
deterministically, so M=9 (not random) and 9/42=.2143 passes the lower bound.
By contrast N=31624 t=0,t=1 pass already. Tie density at N=31624 is NOT
anomalous compared with passing large N: t0 `.02537` is comparable to
N=10^6 t0 `.02870` and below N=50000 t0 `.03115`.

### Tie density at large N (decays, but slowly)
`tie_large.py` on `G_N` (n, m, T/(L-1), E[M]/n):

| N,t | n | m/n | T/(L-1) | E[M]/n |
|---|---|---|---|---|
| 10^6,0 | 10804 | .32395 | .02870 | .33373 |
| 10^6,1 | 3500 | .31314 | .01315 | .31795 |
| 10^8,0 | 582800 | .33034 | .01359 | .33501 |
| 10^8,1 | 192525 | .31469 | .006275 | .31727 |
| 10^8,2 | 60586 | .31752 | .002162 | .31845 |
| 10^8,3 | 19237 | .31814 | .000728 | .31840 |
| 10^8,4 | 6120 | .31912 | 0 | .31912 |
| 2^27,0 | 567492 | .33119 | .009477 | .33461 |
| 2^27,2 | 59064 | .31772 | .001608 | .31834 |
| 2^27,4 | 5986 | .32309 | .000501 | .32325 |

10 random even N in [2^25,2^27): mean T/(L-1)=.00958 (range .0045-.0150),
E[M]/n ~ .3345, E[M]-m ~ 1786. So bulk tie density falls roughly like
1/log^2 N, from ~.03 at 10^6 to ~.01 at 10^8; the absolute excess
E[M]-m is O(.001-.01)n, far below the ~.13n distance to the bounds, while
actual m/n is .31-.33. This is consistent with ties being negligible in
the large-N limit but NOT a proof: bounding T/n uniformly (and proving the
needed concentration for deterministic gap vectors) remains a hard local
prime-pattern problem.

### Does the palindrome persist? Does it help?
* At t=0 all 24985 `G_N` gap sequences are palindromic (exact symmetry).
* At valid t>=1, among 41554 rounds, only TWO have palindromic gap sequences:
  (N=548,t=1,n=2), a single gap (vacuous); and (N=718,t=1,n=4) with gaps
  `[120,132,120]`, a 4-point set symmetric about its own center 335, not
  about N/2=359. So the palindrome does NOT persist through iteration; there
  is no round>=2 palindromic structure to exploit. Deterministically, for
  symmetric S the left endpoints L=step S and mirror right endpoints
  R=N-L are disjoint, so S_1 is not symmetric about N/2; only accidental
  small coincidences about a shifted center occur.
* Palindrome plus ties yields only trivial parity facts, no inequality:
  for n odd the two central gaps are equal (so T>=1 and T is odd); for n even
  adjacent ties occur in mirror pairs (and peaks are paired except possibly
  the single central gap). Palindrome pairs peaks,
  giving `m` even for n odd and the sharp max `2floor((n-3)/4)` (Section 1),
  but flat palindromic gaps have m=0 while their random tie-break is an
  exchangeable continuous sequence with expected ~(n-3)/3 peaks; symmetric
  alternating palindromic gaps give m/n>2/5. So symmetry+tie analysis alone
  cannot bridge to either inequality, and after round 1 even the symmetry is
  gone.
