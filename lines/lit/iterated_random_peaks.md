# Iterated strict-local-maximum coarsening of random gaps: literature and rigorous baseline

## Question and process

Take n gaps `X_1,...,X_n` and points with cumulative positions. In the random model the gaps are i.i.d. (or exchangeable), here first assumed continuous so there are no ties. Retain the left endpoint of every strict interior local maximum of the gap sequence. If the retained gaps are at indices `p_1<...<p_k`, the next-round gaps are

`Y_j = X_{p_j}+X_{p_j+1}+...+X_{p_{j+1}-1}`,  `j=1,...,k-1`.

Thus the process is **not** repeated selection of local maxima of the original values, nor ordinary block maxima. It is an adaptive additive renormalization: each new edge is the sum of the block from one selected peak through the edge immediately before the next selected peak. This distinction matters for the literature search and for iteration.

## 1. What is rigorously known for the first round

Let `N_n` be the number of strict interior local maxima of `X_1,...,X_n` (indices `2,...,n-1`). For i.i.d. continuous gaps,

* each interior index is a strict local maximum with probability `1/3`;
* `E N_n = (n-2)/3`;
* exactly, `Var(N_n) = 2(n+1)/45`.

Derivation of the variance: write `I_i=1{X_i>X_{i-1}, X_i>X_{i+1}}` for `i=2,...,n-1`. Then `Var(I_i)=2/9`; adjacent indicators are mutually exclusive, so `Cov(I_i,I_{i+1})=-1/9`; indicators at distance at least 3 are independent; and at distance 2, `P(I_i=I_{i+2}=1)=2/15`, hence `Cov=2/15-1/9=1/45`. There are `n-2` indicators, `n-3` adjacent pairs and `n-4` distance-2 pairs, so summing gives `Var(N_n)=(n-2)(2/9)+2[(n-3)(-1/9)+(n-4)(1/45)]=2(n+1)/45`. The formula was checked by exhaustive enumeration of all permutations for n=4,...,9 in `verify_peak_moments.py`.

The distribution depends only on the ranks, so its law is the same for every continuous distribution and, more generally, for every exchangeable continuous sequence. (For exchangeable continuous variables every one of the n! orderings has probability 1/n!). Hence all moments and tail bounds below are universal for exchangeable continuous inputs, not just iid ones.

**Exponential concentration.** `N_n` is a function of n independent coordinates whose value changes by at most 3 when one coordinate changes. McDiarmid's bounded-difference inequality therefore gives, for every `t>0`,

`P(|N_n-E N_n| >= t) <= 2 exp(-2 t^2/(9n))`.

The same tail holds for exchangeable continuous inputs because `N_n` has exactly the same law as in the iid uniform case. In terms of the original m-point set (`n=m-1` gaps), `E N_n=(m-3)/3`. The two desired inequalities are `m/5 <= N_n <= 2m/5`. For m>=30, leaving this interval forces

`|N_n-(m-3)/3| >= (m+15)/15`.

Consequently

`P(N_n < m/5 or N_n > 2m/5) <= 2 exp(- 2(m+15)^2 / (2025(m-1)))`.

This is exponentially small in m. In particular, the proportion of strict local maxima satisfies

`N_n/n -> 1/3` almost surely for iid continuous gaps,

by the exponential Borel--Cantelli bound. Therefore the requested interval `[1/5,2/5]` **is rigorously provable under the first-round i.i.d. (indeed exchangeable) continuous-gap model**, as an almost-sure asymptotic statement and with an explicit high-probability finite-n bound. It is not a deterministic statement for every realization: any strictly monotone finite gap sequence has zero interior peaks and has positive probability `(2/n!)` under iid continuous gaps. Ties matter: for iid Bernoulli{0,1} gaps, a strict peak requires the pattern 0,1,0 and has probability only 1/8, below 1/5. Continuity/no-ties, or approximately continuous gaps, is essential to the universal 1/3 value.

Literature for this one-round fact: Di Warren and E. Seneta, *Peaks and Eulerian numbers in a random sequence*, J. Appl. Probab. (1996), DOI 10.1017/S0021900200103754; D. Romik, *Local extrema in random permutations and the structure of longest alternating subsequences*, DMTCS (2011), DOI 10.46298/dmtcs.2956 (https://inria.hal.science/hal-01215067); J. Fulman, G. B. Kim and S. Lee, *Central limit theorem for peaks of a random permutation in a fixed conjugacy class of S_n*, Ann. Combin. 26 (2022), 97--123, DOI 10.1007/s00026-021-00561-4. These establish moments/Gaussian limits for one-step peak counts; they do not study the additive re-spacing iteration above.

## 2. Iteration: what is not known

After the first step the `Y_j` are block sums whose block endpoints are selected from the `X_i` by local comparison. They are **not i.i.d. and the one-round exchangeability/rank argument does not apply**. The first block starts with a selected high value and includes the descending/rising path to the next peak; block lengths are random and depend on heights. The empirical second-round density is not 1/3 and varies with the gap law (below), confirming that the first-round theorem cannot simply be re-invoked.

I found no paper deriving a formula, concentration inequality, or fixed-point distribution for this exact adaptive sum-of-blocks-at-peaks process. Searches over OpenAlex, general web, and arXiv for "iterated local maxima", "iterated peak coarsening", "peaks of random sequence after iteration", etc. returned one-step local-extrema/peaks literature and unrelated coarsening literature, but not this iteration. Terms such as "iterated peaks", "peak algebra", "iterated maxima/minima" and "double records" in the literature refer to different operations (peak sets of permutations, block max/min nesting, or positional records).

A general qualitative point (not a numerical theorem): starting from a bi-infinite stationary ergodic iid sequence, the selected peak point process and the inter-peak block-sum sequence are stationary and ergodic. Iterating this factor map should preserve stationarity/ergodicity. Hence, for each **fixed** finite round r, a spatial ergodic theorem should give a deterministic almost-sure density `rho_r(F)` for the retention ratio at round r. This does not identify `rho_r(F)`, does not show `rho_r` is independent of the law F, and does not give uniform control for a number of rounds growing with n. I did not locate this observation stated for this specific process either.

## 3. Numerical experiment (heuristic evidence only)

I simulated the literal operation above in `sim_peaks.py`, `sim_replicates.py`, `sim_limit_precision.py`. The last uses 60 independent arrays of n=1,000,000 i.i.d. gaps for each law and reports mean retention `N_n/n` at each round (round 0 is the original iid gaps). Representative rows:

| law | r0 | r1 | r2 | r3 | r4 | r5 | r6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Uniform | .33333 | .31953 | .32064 | .32101 | .32075 | .32141 | .31976 |
| Exponential | .33332 | .31540 | .31587 | .31867 | .32010 | .32016 | .32119 |
| Pareto(2.5) | .33333 | .32280 | .31946 | .31951 | .32079 | .32041 | .31901 |
| Log-normal | .33332 | .31613 | .31418 | .31715 | .31916 | .32071 | .32015 |

Standard errors are <=0.00005 for r0--r1, about 0.0001--0.0002 at r2--r3, and 0.0003--0.0009 at r4--r6. The first round is universal 1/3. The second round is already law-dependent: about .3154 for exponential vs .3228 for Pareto(2.5), far beyond sampling error. By roughly r4--r6 all tested laws (also gamma(0.5), gamma(2), beta(.2,.2)) are near **0.320--0.321**. A separate run at n=2,000,000 with 12 replications gave the same plateau. Mean gaps grow by a factor about 3.12 per round.

Interpretation: iteration appears to flow toward an attracting retention density near 0.320--0.321, perhaps universal across continuous iid laws, but this is an empirical finite-size observation, not a theorem. In particular, the early transient is not universal, and no exact limiting constant or law of the limiting gap process was found. Starting with n gaps and retention about .32 per round for `T=floor((1+floor log2 n)/5)` rounds would leave about `n*.32^T = n^{0.672...}` gaps, still enormous. Thus a random model plausibly supports survival through all T rounds and ratios in [1/5,2/5], with large margins, but only the first round is proved by the simple theorem above.

## 4. Records and other superficially similar processes

* **Records**: `X_n` is an upper record if it exceeds all previous values. For iid continuous data, record indicators are independent with probabilities 1/n; `E[#records]=H_n~log n`, a vanishing fraction of n, and record values grow without bound. This has no fixed linear retention density and is not local-maximum filtering. "Iterated records" or double records also concern record times/values, not gaps between selected positions.
* **Block maxima / extreme-value renormalization**: maxima of blocks of iid variables, after affine scaling, converge to a max-stable GEV law (Gumbel/Frechet/Weibull). That is a universal fixed-point theory for *values*, not for how many local maxima are retained or for sums of gaps between peaks.
* **Peak sets/peak algebra in combinatorics**: these count or classify permutations by peak positions/alternating runs. They do not re-sum spacings and iterate.
* **Random maximal independent sets / Luby-style local-maxima algorithms**: these select local maxima of independent random priorities then remove neighbors and resample, producing a different random process on vertices. They are not the deterministic-additive renormalization here.

## Bottom line for the Goldbach claim

Under a continuous iid or exchangeable gap model, the first-round interval [1/5,2/5] is a rigorous large-n theorem with exponential error, centered at 1/3. For later rounds there is no located theorem, but simulation strongly suggests typical retention settles near .320--.321 and stays far inside the interval; this would make all T rounds heuristically comfortable. None of this proves anything about the deterministic Goldbach gap arrays: the actual gaps are discrete (ties), have strong arithmetic correlations, and are not known to be exchangeable or random. It only explains why the constants 1/5 and 2/5 bracket the iid peak density 1/3 and why the claim is heuristically plausible.
