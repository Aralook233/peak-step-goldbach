# Literature and strength assessment: L-goldbach-hpe18v-peaks

## Bottom line

I found **no published theorem, conjecture, or preprint that implies, or contradicts, the claimed peak-ratio bounds**. The statement is much stronger than binary Goldbach and much finer than any known distribution theorem for Goldbach representations. It is best classified as a synthetic/desk conjecture: `prepare_hpe.json` marks it `origin: dynamic` and `role: lemma`, its brief says "Desk conjecture"/"本站探索", and the supplied source URL points to the unrelated `PairCountParity` lemma rather than to a paper about gaps. Exact-phrase web searches for "strict local maxima"/"gap peaks"/"coarsening"/"Hpe18vPeaks" with Goldbach found no mathematical source. The genuinely relevant literature concerns (i) total representation counts, (ii) exceptional even integers, and (iii) gaps between consecutive *Goldbach numbers* (the even integers that are sums of two primes). None controls local spacings inside the representation fiber `G(N)` of a fixed N.

## 1. Exact object and elementary facts

For even N let

`G(N) = {p : 3 <= p <= N-3, p and N-p are prime}`,

listed as `s_0 < ... < s_{m-1}`. This is the set of first coordinates of ordered odd-prime representations; `m = |G(N)| = r_ord(N)`. Put `g_i = s_{i+1}-s_i` (0 <= i <= m-2), `L=m-1`, `T=floor((1+floor log2 N)/5)`, and `S_t = step^[t](G(N))`, `m_t=|S_t|`.

* `step(S)` retains `s_i` exactly when `g_i` is a **strict interior local maximum**: `1 <= i <= m-3` and `g_{i-1}<g_i`, `g_i>g_{i+1}`. Adjacent gaps cannot both be strict maxima, so a peak is a left endpoint of a peak gap and the output consists of isolated positions in the original indexing. Ties and boundary gaps are excluded.
* Reflection `p -> N-p` leaves `G(N)` invariant. In the sorted list, `s_{m-1-i}=N-s_i` and `g_{m-2-i}=g_i`; the gap sequence is a palindrome. This is an exact deterministic fact, but **the left-endpoint rule does not preserve reflection symmetry after one step**. At level 0, peaks (gap indices) occur in mirror pairs `i <-> m-2-i`; a fixed peak index can exist only when `m` is even. In particular, for odd `m` one must have `m_1` even. This is all the symmetry gives about peak counts.
* `PairCountParity` (source `paircount.json`) says exactly: for even N, the ordered odd-prime pair count `m` is odd iff `N/2` is an odd prime. This follows from the involution `(p,N-p) <-> (N-p,p)`: `N/2` is the only possible fixed point. When `N/2` is prime, odd `m` merely reflects the tautological diagonal pair `(N/2,N/2)`. The parity result gives no lower bound when `N/2` is composite (then `m` is even and may be 0), says nothing about `m_1`, and cannot be applied after t=0 because `S_t` is no longer a prime-pair count. It is not a route to the claim.
* Pure combinatorics cannot yield either asserted proportion. For arbitrary positive gaps, peaks form a nonadjacent subset of indices `1,...,m-3`, so `m_1 <= floor((m-2)/2)` and `m_1` may be 0. Thus `m_1 >= ceil(m/5)` is false (constant gaps have no strict peaks), and `m_1 <= floor(2m/5)` is false: take m=12 and palindromic gaps `2,4,2,4,2,4,2,4,2,4,2` (11 gaps, sum32); the five odd-indexed interior gaps are strict peaks, so `m_1=5` and `5*m_1=25>24=2*m`. The arithmetic properties of Goldbach gaps are therefore indispensable.

## 2. What the statement implies

Write `m_t=|S_t|`.

1. **t=0 is strong binary Goldbach.** `0<m_0` says every even `N>=N0` is a sum of two odd primes. Hence a proof would prove the strong Goldbach conjecture for all sufficiently large even N (the finitely many smaller cases are in principle a finite verification). The conjecture is at least as hard as strong Goldbach. It is strictly stronger: ordinary binary Goldbach only gives `m_0>=1`, not the proportion/peak assertions even for the first step.
2. **Even t=0 forces several representations and a genuine local peak.** Since `m_1>=1`, the upper inequality `5m_1<=2m_0` gives `m_0>=3`. Reflection then gives at least `m_0>=4` unless `m_0` is odd, and the odd case requires even `m_1>=2`, hence the upper inequality gives `m_0>=5`. The parity/symmetry argument in fact rules out `m_0=5` because a 5-term palindrome has no strict interior peak, so the diagonal case starts at `m_0>=7`. Thus every large N has at least two distinct unordered representations (at least four odd prime-pair entries); if `N/2` is an odd prime there are at least four unordered representations including the diagonal. Moreover the gap sequence must be nonmonotone enough to contain a strict peak; e.g. with `m_0=4`, the palindromic gaps must satisfy the middle gap `> ` the end gaps.
3. **Every round contracts cardinality by a factor in `[1/5, 2/5]`** because
   `m_t/5 <= m_{t+1} <= (2/5)m_t` for `0<=t<T`. Hence
   `(1/5)^T m_0 <= m_T <= (2/5)^T m_0`.
   Since `m_T>=1`, `m_0 >= (5/2)^T`. Since an input to a nonempty `step` needs four points, `m_{T-1}>=4`, giving the slightly sharper `m_0>=4(5/2)^{T-1}`. With `T=floor((1+floor log2 N)/5)`,
   **`r_ord(N)=m_0 >= c N^alpha`, `alpha=log_2(5/2)/5 = 0.2643856189...`**, for a positive constant c (one can take c around 0.4; the sharper input-size bound gives 16/25). Equivalently every large even N has a uniformly power-growing number of ordered Goldbach representations, and `N/logarithmic` factors do not enter the exponent.
4. **It also asserts survival/proportion control through about `(log_2 N)/5` iterated coarsenings**, not merely a one-shot count. Under a random model with typical retention 1/3, the final surviving size would be of order `N/log^2 N * (1/3)^T = N^{0.683...}/log^2 N`, so nonemptiness at level T is far weaker than the expected available count. This makes the statement heuristically plausible, but that is a probabilistic analogy, not a theorem.

## 3. What the existing literature proves (and does not prove)

### Total representation counts and averages
Write `r_ord(N):=m=|G(N)|` for the ordered odd-prime pair count and `r_unord(N)` for the usual unordered count. The Hardy--Littlewood heuristic predicts the count (after either normalization, up to the elementary factor) to be of order `S(N) N/(log N)^2`, where the singular series `S(N)` depends on the odd prime divisors of N (see the survey [Li 2023](https://arxiv.org/abs/2306.17769), eq. (1), and [Bhowmik--Halupczok 2018](https://arxiv.org/abs/1809.06920)). This is far larger asymptotically than the lower bound `N^0.264` above, but it is only a heuristic; in particular it says nothing about local peak ratios.

Unconditionally, average results only give asymptotics for weighted/averaged representation counts, not a lower bound for every N. For example Languasco--Zaccagnini, *The number of Goldbach representations of an integer* (Proc. AMS 140 (2012), 795--804), study the number of Goldbach representations of an integer, and [Goldston--Yang 2016](https://arxiv.org/abs/1601.06902) obtain asymptotic formulas for an average under RH. Such theorems allow exceptional N and contain no spacing information inside the fiber. They cannot imply the pointwise bound, let alone the peak ratios.

### Unconditional progress toward binary Goldbach
* Chen's theorem: every sufficiently large even integer is a prime plus a number with at most two prime factors (`1+2`), not prime+prime.
* [Helfgott 2013](https://arxiv.org/abs/1312.7748): the ternary/weak Goldbach conjecture is proved. It concerns three primes and does not give binary representations.
* Oliveira e Silva--Herzog--Pardi 2014: computational verification of binary Goldbach up to `4*10^18`, a finite range only (Math. Comp. 83 (2014), 2033--2060; cited as item [192] of the survey).
* The exceptional-set literature gives `E(X) << X^{1-delta}` (Montgomery--Vaughan 1975, Acta Arith. 27, 353--370) and `E(X)<X^{0.72}` for large X ([Pintz 2018](https://arxiv.org/abs/1804.09084)). Even a tiny exceptional set does not cover the remaining N; the conjecture quantifies over *every* large even N and additionally over gap patterns. Circle-method minor arcs are precisely the obstacle already for `r_ord(N)>0`.

### "Gaps between Goldbach numbers" is a different problem
A Goldbach number is an even integer that is a sum of two primes. Literature on gaps between consecutive Goldbach numbers studies gaps between adjacent even N's (or the exceptional set), not the prime summands for one fixed N. [Li's survey 2023](https://arxiv.org/abs/2306.17769) records moment bounds `sum_{g_n<=X}(g_{n+1}-g_n)^gamma = 2^{gamma-1}X+O(X^{1-delta})` for `gamma<3` (Mikawa 1993) and `gamma<341/21` (Pintz 2018; see also Pintz, "The bounded gap conjecture and bounds between consecutive Goldbach numbers", Acta Arith. 155 (2012), 397--405, and Pintz's arXiv:1804.05561). These results say exceptional even numbers cannot be too clustered. They do not measure `s_{i+1}-s_i` for the set `G(N)` of prime representatives of a fixed N and give no control of local maxima or retention ratios. Short-interval work such as [Grimmelt 2019/2022](https://arxiv.org/abs/1910.05187) is likewise about almost-all even integers in intervals, not spacing within one representation fiber.

### "Constancy" and exact count structure
I found no theorem asserting constancy, monotonicity, or boundedness of `r_ord(N)` or `r_unord(N)`, nor any theorem prescribing their values. The only exact deterministic constraint universally available is the parity statement above (plus trivial upper bounds such as `r_unord(N) <=` number of primes in `[N/2,N-2]`; [Deshouillers--Granville--Narkiewicz--Pomerance 1993](https://ui.adsabs.harvard.edu/abs/1993MaCom..61..209D) show 210 is the last N attaining that crude upper bound, which is unrelated to gaps/peaks). The singular-series heuristic predicts systematic dependence on the divisors of N (the bands of the "Goldbach comet"), i.e. nonconstancy rather than constancy. Averaged asymptotics imply representation counts are unbounded in the mean; they do not give a uniform lower bound. These facts neither support nor contradict the peak ratios.

### Parity/sieve tools
The sieve parity phenomenon is the standard obstruction to turning upper-bound sieve estimates for prime pairs into a positive lower bound for every N; see Friedlander--Iwaniec, "The parity phenomenon?" (Notices AMS 2009), and "Using a parity-sensitive sieve to count prime values of a polynomial" (PNAS 94 (1997), 1054--1058). It explains why `1+1` remains inaccessible by sieve alone. `PairCountParity` is an elementary involution modulo 2, not a parity-breaking input: an even count can still be zero, and an odd count arising when `N/2` is prime is just the diagonal pair. It cannot prove positivity for general N, cannot count strict peaks (not even their parity after t=1), and cannot control ties or monotone runs.

## 4. Likely truth, source, and viable routes

* **No known contradiction.** The lower bound `r_ord(N) >= cN^0.264` is much weaker than the Hardy--Littlewood prediction of order `S(N)N/log^2 N`, and finite failures below a threshold are explicitly allowed. Neither classical sieve bounds nor exceptional-set theorems prohibit such lower bounds or peak ratios.
* **Heuristic support (not proof).** If the gaps of `G(N)` behaved like a long random sequence, the probability an interior gap is a strict peak is about 1/3, matching the middle of `[1/5,2/5]`. Large-deviation estimates would make failures for each N extremely rare once `m` is large, suggesting only finitely many failures and eventual truth. The observed finite failures are concentrated at small cardinalities and look consistent with this picture.
* **Finite audit (independent rerun and team checks).** My supplied `audit_peaks.py` run through N=50000 finished and finds **302 failing even N among 24985**, with **last failure N=31624**. For N=31624, k=15, T=3, sizes are `|G|=474 -> 142 -> 42 -> 8`; t=2 fails the lower side because `42 <= 5*8=40` is false (retention 8/42=0.190476...). Some other failures are on the upper side: N=30446 has `52 -> 21` at t=2, and `5*21=105 <= 2*52=104` fails. These are not refutations because the statement has an existential threshold, but they show both inequalities are tight in actual data and that no small-case elementary argument can simply start at 32. The audit agent additionally reports exhaustive C# checks through 4,000,000 and an independent numpy scan through 200,000, both finding only the same 302 failures with last 31624, plus passing random probes up to 1.346e8 (including N=2p). Those larger checks were reported to me, not rerun by me; all are finite evidence only.
* **Fatal obstacles to a proof.** (i) Already t=0 implies binary Goldbach; no known unconditional method proves it. (ii) A proof would have to establish a *uniform power lower bound* for `r_ord(N)` for every N, far beyond current average/exceptional-set results. (iii) The peak-ratio statements are about fine local order inside the prime-pair fiber. Circle-method statements concern sums/counts; sieve methods have the parity obstruction; no equidistribution/local-spacing theorem for Goldbach summands is known. Even Hardy--Littlewood for `r_ord(N)` alone would not imply these gap-pattern inequalities. (iv) Collapsing/ties are essential and strict local maxima are non-continuous under small perturbations, so an analytic approximation to indicators would need very strong pointwise error control.
* **Possible directions, all far beyond current technology.** A sufficiently strong uniform pair-correlation/random-gap hypothesis for the set `{p: p,N-p prime}` (for every large N) would make the claim plausible via concentration of local-peak counts. Finite computation can only locate counterexamples or gather evidence. A refutation would require an infinite family of N with a bad ratio; none is suggested by known theory. The synthetic provenance and the choice of thresholds bracketing the random 1/3 value suggest a heuristic random-sequence motivation rather than a literature conjecture.

## References used
- Goldston--Yang, *The Average Number of Goldbach Representations*, arXiv:1601.06902 (RH averages).
- Languasco--Zaccagnini, *The number of Goldbach representations of an integer*, Proc. AMS 140 (2012), 795--804.
- Goldbach survey by Huixi Li, arXiv:2306.17769v2 (overview, singular series, exceptional set, moments of gaps between Goldbach numbers).
- Bhowmik--Halupczok, *Asymptotics of Goldbach Representations*, arXiv:1809.06920.
- Helfgott, *The ternary Goldbach conjecture is true*, arXiv:1312.7748.
- Pintz, *A new explicit formula ... II. The exceptional set in Goldbach's problem*, arXiv:1804.09084.
- Montgomery--Vaughan, *The exceptional set in Goldbach's problem*, Acta Arith. 27 (1975), 353--370.
- Grimmelt, *Goldbach Numbers in Short Intervals*, arXiv:1910.05187.
- Deshouillers--Granville--Narkiewicz--Pomerance, *An upper bound in Goldbach's problem*, Math. Comp. 61 (1993), 209--213.
- Friedlander--Iwaniec, *The parity phenomenon?* Notices AMS (2009); *Using a parity-sensitive sieve...*, PNAS 94 (1997), 1054--1058.
- Task metadata: `goldbach-hpe-work/prepare_hpe.json` and `goldbach-hpe-work/paircount.json`.

## Random-model addendum

See `iterated_random_peaks.md` in this directory for a separate assessment of iterated peak coarsening under i.i.d./exchangeable gap models. First-round retention has a rigorous universal mean `1/3`, variance `2(n+1)/45` and exponential concentration; later rounds were investigated only heuristically/numerically (apparent plateau near 0.320--0.321).
