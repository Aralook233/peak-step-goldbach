# Hostile audit — L-goldbach-hpe18v-peaks

Auditor: `hpe-audit`.  Frozen input: `F:\GoldBach\goldbach-hpe-work\prepare_hpe.json`.
Status at time of writing: **open / no proof / no counterexample**.  No submission.

All numbers below were checked with my own code (`audit_peaks.py`, written from the Lean
text before seeing worker code; `audit_verify_report.py`, built on the same independent
core), and against the workers' code/results by code review and spot recomputation.

## 1. Definitions, read literally from the Lean text

* `k = 1 + Nat.log 2 N`.  Mathlib's `Nat.log` is the floor log (checked in
  `.lake/packages/mathlib/Mathlib/Data/Nat/Log.lean`), so for `N >= 1`,
  `k = N.bit_length()`.  `k/5` is natural-number division, `floor(k/5)`.
* `G_N = {p in {3,...,N-3} : p and N-p are prime}` **contains both endpoints** of every
  unordered Goldbach representation (plus the diagonal `p=N/2` once when it is prime).
  E.g. `G_32 = {3,13,19,29}`, `|G_32|=4`.  It is therefore the *ordered* odd-prime pair
  count, not the set of smaller summands.  Some prose ("first terms"/"首项") is
  misleading; the formal Finset is unambiguous and was used everywhere below.
* `adj a b := a<b and no x in S has a<x<b`: `b` is the immediate successor of `a` in `S`.
  Hence a witness is four consecutive elements `s[i-1] < s[i] < s[i+1] < s[i+2]`
  (`1 <= i <= m-3` for `m=|S|`), the peak gap is `s[i+1]-s[i]`, and the retained
  **left endpoint is `s[i]`**.  Conditions: `s[i]-s[i-1] < s[i+1]-s[i]` and
  `s[i+2]-s[i+1] < s[i+1]-s[i]` — strict, interior only.  There is no off-by-one.
* `S_t = step^t(G)`, the statement is for `t<T := floor(k/5)`:
  `0<|S_t| <= 5|S_{t+1}|` and `5|S_{t+1}| <= 2|S_t|`.
  i.e. retention `|S_{t+1}|/|S_t| in [1/5, 2/5]` (provided `|S_t|>0`).
* For `N>=32` even, `T>=1`; `t=0` gives `S_0=G_N`.  Thus `0<|G_N|` for all even
  `N>=N0` is strong binary Goldbach (representations with a 2 cannot occur for even
  `N>=6`).  The statement also gives the uniform power lower bound
  `|G_N| >= (5/2)^T >= (2/5) N^(log2(5/2)/5) = (2/5)N^0.26438...`, so it is much
  stronger than Goldbach alone.

## 2. Independent finite result

Pure Python (own sieve, own `G`, own gap-index step), every even `N` in `[32,50000]`:

* **302** failing `N`; by first failing `t`: **t=0: 118, t=1: 165, t=2: 19**.
* Failure types (my independent counts):
  * too few peaks `|S_t| > 5|S_{t+1}|`: 101 / 156 / 17 (t=0/1/2), total **274**
    (of which 16 have `|step S|=0`, all at t=0);
  * too many peaks `5|S_{t+1}| > 2|S_t|`: 17 / 9 / 2, total **28**.
* Last failing `N = 31624`.  `k=15`, `T=3`.
  Chain: `|G|=474 -> |S_1|=142 -> |S_2|=42 -> |S_3|=8 -> |S_4|=2`.
  At `t=2`: `42 <= 5*8=40` is **false** (`8/42=0.190476<1/5`); `5*8=40 <= 2*42=84`
  is true.  t=0 and t=1 pass (`474->142`: both; `142->42`: both).
  (The lead's `474,42,8` are reproduced.)
* Last failing `N` by first-bad t: t=0: 5188, t=1: 8656, t=2: 31624.
* `N=2p` (p prime) failures: total 76; split t=0/1/2 = 41/31/4; too-few 39/30/4.
  Last is **29506 = 2*14753** (t=2, 44->8); also after 4834: 5266=2*2633 (t1,36->7),
  5834=2*2917 (t1,42->8), 17246=2*8623 (t2,27->5), 19262=2*9631 (t2,30->5),
  20662=2*10331 (t2,30->5).  (This list corrects the original compute report.)
* Other reproduced statistics: bit-length bins 62/240, 155/768, 65/3072, 20/12288,
  0/8617; mod 3 `[27,121,154]`, mod 5 `[39,57,68,84,54]`, mod 7
  `[28,35,57,33,58,57,34]`; 2p base 2756/24985; `|G_50000|=900`.
* No even `N in [32,50000]` had `G_N` empty.  All failures are quantitative.
* `cs_50000.txt` F-lines and `naive_50000.json` agree with each other and with my
  302 `(N,t,|S_t|,|S_{t+1}|)` records, as sets.
* A second independent implementation in numpy (`audit_numpy_range.py`, reading the
  same formal definitions directly) scanned every even `N in [32,200000]`:
  `rounds=291483`, **302** failing N, by t 118/165/19, last `(31624, t=2, 42, 8)`,
  no failure beyond 31624; its failure set on [32,50000] equals the pure-Python
  and compute records exactly (`audit_numpy_200000.json`).

## 3. Code audit

* `compute/naive_peaks.py`, `compute/peaks.cs`, `compute/peaks_extreme.cs`,
  `compute/peaks_sample.cs`, `compute/peaks_hunt.cs`: gap-index loops are
  `i=1..m-3`, left endpoint `S[i]`, strict `g1<g2 and g3<g2`; correct.
  The C# mirror construction (primes `p<=N/2` with `N-p` prime, then reflect, with
  `N/2` counted once) is a correct enumeration of the symmetric formal `G`.
  C# uses `int`; at the limits used (`<=1e7` exhaustive; `<=1.3e8` probes with int
  products safe) no overflow.  `BitLength/5` equals `floor(k/5)`.
  `peaks_hunt.cs` sampling modes: uniform-even, `2p`, `N=2 mod 6`, `2p & p=1 mod 3`
  indexes are consistent; LCG/xorshift seeding per thread is nonzero; not exhaustive.
* `struct/scan_iter.py`, `symstats.py`, `tail_stats.py`, `fail_details.py`,
  `feature_stats.py`, `probe_large.py`, `probe_2p29.py` (numpy): `rr & ll` slice
  pairing is exactly `p` and `N-p`; gap formula same as above; correct.
  `scan200k.out` (291483 round-instances, 302 bad, same tail) and
  `probe_2p29.out` (N=2^29 and 3 random N near 5.6e8 through t=5) are consistent
  with the checked code.  Probe/large results are **samples/spot checks only**.
* `struct/lift_check.py`, `lower_chain_check.py`: formulas checked by hand:
  `lift` gives gap sequence `c,b1,c,b2,...,b_m,c` with all `b_i>c`, so peaks are
  exactly at the even positions and `step(S)=L`, `|S|=2|L|+2`; the increasing tail
  adds no peak if it starts above `c+1`, preserving `step`.  Starting from `L0=0`
  makes the displayed `S` contain negative integers; adding a constant fixes that
  (`step` is translation-equivariant) — noted in updated report.
* `struct/pal_counts.py`: rerun; outputs match all claimed attainable-count ranges.
* `struct/sifted_model.py` / `sifted_30030_all.py`: reran; reproduced P=30,210,2310
  min/max and exhaustive P=30030 q=3 min .234444 (c=11440), max .394537 (c=3432).
  The finite arrays are not literally symmetric for most c (checked), only the
  infinite residue pattern is; corrected in updated report.

No worker code contained a proof or an unbounded-family construction for the actual
conjecture at audit time.

## 4. Larger claims (audited, not all rerun by me)

* `compute/cs_1000000.txt`, `cs_4000000.txt`, `cs_10000000.txt`: same 302 failures,
  maximum 31624.  The F-lines are string-identical across the 50k/1e6/4e6/1e7
  certificates (302 each).  Code path is the audited `peaks.cs`; I did not rerun
  the full 4e6/1e7 sweeps myself.  cs_1e7 checks 4,999,985 even N; per-t stats:
  t=0 tests 4999985 fails118, t=1 4999689/165, t=2 4991809/19, t=3 4737857/0,
  margins t=3 min(5m-n)=41, min(2n-5m)=11, max .384615.
  t=3 margins from cs_4e6: min(5m-n)=41 at N=540256, min(2n-5m)=11 at N=526166,
  max m/n=55/143 at N=526166; I independently recomputed those two chains
  (540256: 4876,1576,484,144,37; 526166: 4721,1554,499,143,55).
* `compute/peaks_extreme_1e6.log` extremes reproduced independently for N=644
  (34->15, .441176), 1838 (55->8), 5188 (118->50), 1730 (72->22->2), 2398 (74->22->10),
  18400 (448->141->42->7), 25408 (416->131->39->16), 30446 (502->159->52->21),
  412 (22->9), 8656 (174->53->9).
* Random samples (`peaks_sample_500.log`, `probe_large.out`, `probe_2p29.out`) are
  finite random/targeted spot checks, pass with margins ~.32; they do not upgrade
  any exhaustive bound and do not refute or prove anything by themselves.
* Round-2 hunts with `peaks_hunt.cs` (code audited above): eight logs, 120,256
  samples total (six runs of 20,000: uniform/2p/2mod6/2p&p=1mod3 in [1e7,1e8],
  uniform/2p in [2^24,2^25]; plus 128 uniform and 128 2p in [2^29,5.4e8]) all say
  0 failures.  I independently recomputed chains for ~34 N named as minima in the
  [1e7,1e8] and [2^24,2^25] logs (e.g. 10149206: 58951,19280,6060,1949,609;
  18215186: 114628,37832,11990,3808,1226,421; 10082414: 58211,19126,6040,1918,615);
  all matched the logged n,m values; t=4 test counts 18530/18401/18550/18409 and
  the reported min/max values match the logs.  T=6 logs agree in scale with the
  independent `probe_2p29` run.  These are samples only, not an exhaustive bound.
* Struct/follow-up numeric claims checked: 2p base <=31624 = 1839/15797, rates
  4.13% vs 1.62%; N=39664 chain 612->193->63 (13/63=.206349); N=39022 568->193->60,
  43346 605->198->60 (24/60=.4); feature_stats means/stds for N<=100000 reproduce;
  `|G_{2^29}|=1,951,370`.  These are consistent with the reported probe outputs.

## 5. Flaws found and their disposition

1. **Compute report**: originally claimed "no N=2p failure after 4834". FALSE.
   Corrected by compute after my message; erratum appended. Total/split were right.
2. **Label clash**: compute calls `n>5m` "upper" (too few peaks) and `5m>2n`
   "lower" (too many peaks); struct's `scan200k` uses the opposite words.  Both used
   the correct formulas; both reports now warn to use formulas.  Do not aggregate
   "upper/lower" counts without this.
3. **Prose `G` mismatch**: "first terms / smaller summands" would give different set
   (e.g. |G_32| 2 not 4).  All actual computations use fully symmetric `G`; use
   formulas, not the prose.
4. **Struct report** (all fixed in updated report): shifted lift-ratio index
   (`m_{T-t}/m_{T-t+1}`, not `m_{T-t+1}/m_{T-t+2}`); lift negative elements;
   sifted exceptions are `{q,N-q:q|P}`, not only `3,N-3`);
   finite q-period sifted arrays not symmetric (only infinite pattern);
   "106928 nonempty post-step sets" is t=1..7 beyond statement range — the
   statement-range t<T count is 66514 (both have 0 symmetric); explicit
   fixed-positive-fraction lower example added (n=20r+4, gaps 2 at 2+10j,
   peaks 2r+1, ratio ->1/10).
5. **Lit assessment** (all fixed): missing final gap in 11-gap example; m0>=3
   derivation needed `5m1<=2m0`; stale audit status; r_ord vs r_unord notation.

## 6. Truthful conclusion

* Finite data are **not** a refutation of `exists N0`: `N0=31625` is the smallest
  natural consistent with all checks (31624 is even and fails; an odd N0 is allowed
  and 31625 <= all even N).  `N0=31626` also consistent.  Any true refutation needs
  an infinite/unbounded family of failing even N; none has been produced.  The
  statement may of course fail beyond every finite checked bound.
* No proof exists among the work; `t=0` nonemptiness alone is strong Goldbach for
  all even N>=N0, and the proportional statement implies a uniform power lower bound
  on ordered Goldbach counts and fine local-gap distribution, far beyond known
  unconditional results.  The literature search found no relevant theorem
  (reasonably reported as heuristic/desk conjecture).
* Purely combinatorial one-round/multi-round statements are false for arbitrary
  (even palindromic) finite sets; the verified constructions show no abstract
  `step` lemma can prove it.  This is supportive analysis only, not a counterexample
  to the arithmetic conjecture.
* **Verdict: open; no submission; finite verification only.**  No claimed proof or
  genuine counterexample required acceptance, and none is accepted.

## Evidence files

`audit_peaks.py`, `audit_verify_report.py`, this report.  Worker outputs:
`..\compute\REPORT_peaks.md`, `..\compute\cs_*.txt`, `..\compute\peaks*.cs`;
`..\struct\REPORT.md`, `..\struct\*.py`, `scan200k.out`, `probe_*.out`;
`..\lit\lit_assessment.md`.
