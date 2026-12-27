# L-goldbach-hpe18v-peaks — finite verification report

Work dir: `F:\GoldBach\hpe_work\compute`.
Frozen statement: `F:\GoldBach\goldbach-hpe-work\prepare_hpe.json`.

## Definitions used (direct transcription)

- `G(N) = sorted {p in [3,N-3] : p prime and N-p prime}`.
- `step(S) = { b in S : exists consecutive a<b<c<d in S with
  b-a < c-b and d-c < c-b }` (left endpoint of a strict interior gap maximum).
- `k = 1 + floor(log2 N)` (= bit length for N>=1), `T = floor(k/5)`.
- For `t<T`, `S_t = step^t(G)`; good iff
  `0<|S_t| and |S_t| <= 5|S_{t+1}| and 5|S_{t+1}| <= 2|S_t|`.
- A failure is reported at the first bad `t`.

## Code and certificate files

- `naive_peaks.py` — literal Python transcription (slow, used as independent oracle).
  Output: `naive_50000.json`.
- `peaks.cs` — parallel exhaustive C# verifier (.NET Framework 4.x `csc.exe`, C# 5).
  Build: `csc.exe /nologo /optimize+ /platform:x64 /out:peaks.exe peaks.cs`.
  Run: `peaks.exe 4000000 cs_4000000.txt 12`.
  Output includes per-generation stats and every `F N T t |S| |stepS|` record.
- `cs_50000.txt`, `cs_1000000.txt`, `cs_4000000.txt` — result certificates.
- `failures_1e6.json`, `summary.json` — machine-readable failure list/summary.
- `peaks_extreme.cs/.exe`, `peaks_extreme_1e6.log` — worst-margin N locator.
- `peaks_sample.cs/.exe`, `peaks_sample_500.log` — random spot checks at larger N.

## Reproduction at 50,000 (independent Python, then C#)

Checked all 24,985 even N in [32,50000]. Result: **302 failures**.
First-failing-t counts: **t=0: 118, t=1: 165, t=2: 19**.
C# failure records are set-identical to the Python output.

Last failing N overall: **31624**, with `T=3`, `t=2`,
sizes `|G|=474 -> |S_1|=142 -> |S_2|=42 -> |S_3|=8`;
since `42 > 5*8=40` the upper retention bound fails at t=2.
(Lead's numbers |G|=474, |S|=42, |stepS|=8 reproduced.)

## Exhaustive result to 4,000,000

Checked all **1,999,985** even N in [32,4,000,000], 12 threads,
wall time 192.44 s (the machine was shared; the 1e6 run took 14.50 s).
Total failures: **302**, exactly the same set as up to 50,000.
**No failure > 31624; the last failing N remains 31624.**
No even N in [31626,4,000,000] fails.

Per-t statistics from `cs_4000000.txt`
(`tests` = N values that reach t without earlier failure;
`sum|S|` over those tests; margins are positive when passing):
```
t  tests     fails  sum|S|          min(5m-n) min(2n-5m) floor(1e6*m/n) max
0  1999985   118    43130981385     -15       -14          441176
1  1999689   165    14234429704     -12       -6           454545
2  1991809   19     4479234310      -7        -2           410256
3  1737857   0      1384175240      41        11           384615
```
Here `n=|S_t|`, `m=|S_{t+1}|`. At t=3 every test has
`5m-n >= 41` and `2n-5m >= 11`, so plenty of margin; the worst t=3
cases were already attained at N<1e6 (see below). t=4 is not reached
by an exhaustive N<=4e6 since T=4 there (t ranges 0..3).

## Failure structure

No failure has `|S_t|=0` (Goldbach nonemptiness held in all tested cases);
all failures are quantitative. Classify by `n=|S_t|`, `m=|S_{t+1}|`:

- "upper" = too few peaks: `n>5m` (retention `m/n<1/5`).
- "lower" = too many peaks: `5m>2n` (retention `m/n>2/5`).

Label warning: these "upper"/"lower" names are local to this report; the
struct scan200k labels are the opposite way round for the same two
conditions. Always use the explicit formulas `n>5m` (too few peaks) and
`5m>2n` (too many peaks). This is unrelated to the truth of either
inequality. Also, formal `G` contains both endpoints `p` and `N-p` of every
Goldbach pair (it is not only the "first terms"/smaller members).

| t | failures | upper | lower | first N | last N | last upper N | last lower N |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 118 | 101 | 17 | 32 | 5188 | 4078 | 5188 |
| 1 | 165 | 156 | 9 | 514 | 8656 | 8656 | 4814 |
| 2 | 19 | 17 | 2 | 16436 | 31624 | 31624 | 30446 |

By bit-length group (N ranges): [32,511]: 62 failures/240 (25.8%);
[512,2047]: 155/768 (20.2%); [2048,8191]: 65/3072 (2.12%);
[8192,32767]: 20/12288 (0.163%); [32768,50000]: 0/8617.
By T: T=1:62, T=2:221, T=3:19. 16 failures have `m=0` (necessarily upper).
All failing N are even; no N>=32 with empty G was found.

The 19 t=2 failures are
16436,16508,17128,17246,17276,17554,18290,18400,19262,19598,20312,
20662,21752,23476,25408,29444,29506,30446,31624.
Their `(n,m)` pairs:
(41,8),(21,4),(30,5),(27,5),(36,7),(26,5),(43,8),(42,7),(30,5),(33,6),
(28,5),(30,5),(38,7),(37,7),**(39,16)**,(46,9),(44,8),**(52,21)**,(42,8).
The bold two are lower violations; the rest are upper.
Examples: 412: (22,9) lower [ratio .409]; 5188: 118->50->12 (t=0 lower, later passes);
8656: 174->53->9 (t=1 upper); 25408: 416->131->39->16 (t=2 lower, ratio .4103);
30446: 502->159->52->21 (t=2 lower, ratio .4038);
31624: 474->142->42->8 (t=2 upper, ratio .1905).

## Worst margins and trend

From `peaks_extreme_1e6.log` (same numbers persist at 4e6):
- t=0: min(5m-n)=-15 at N=1838 (55->8); min(2n-5m)=-14 at N=5188 (118->50);
  max m/n=15/34=.441176 at N=644.
- t=1: min upper margin -12 at N=1730 (22->2); min lower -6 / max ratio 10/22
  at N=2398.
- t=2: min upper -7 at N=18400 (42->7); min lower -2 / max ratio 16/39
  at N=25408.
- t=3: min(5m-n)=41 at N=540256 (|S_3|=144, |S_4|=37);
  min(2n-5m)=11 and max m/n=55/143=.384615 at N=526166 (143->55).
  Both are just above 2^19=524288 where T first becomes 4.
The same t=3 minima (41, 11) and max ratio already occur in the 1e6 run,
so no closer call appears between 1e6 and 4e6.

## Larger-N random spot checks (not exhaustive)

`peaks_sample.exe 33554432 500 20261220 16777216 33554430` drew 500
distinct-ish random even N in [2^24,2^25) (T=5, so it exercises t=4).
Seed LCG, max sieve 33,554,432, 3.32 s, **0 failures**.
Worst margins found (min over 500 at each t; passing):
```
t  min(5m-n)  min(2n-5m)  max m/n
0  60139       31763       0.334611 (76304/228038)
1  17394       12857       0.318296
2  5566        3934        0.322726
3  1775        1143        0.328204
4  525         328         0.338346 (360/1064)
```
This is only a sample and does not upgrade the exhaustive bound.
T=6 (t=5, N>=2^29) was not attempted.

## Residue / structural observations (empirical, finite sample)

Using all 302 failures in [32,50000] against the 24,985 even N in that range:

- `N = 2p` with p prime (equivalently |G| is odd, with a self-complementary
  middle element p=N/2) is strongly enriched: 76/302 failures are of this
  form; 2,756/24,985 = 11.03% of all tested N are. Split: t=0 41/118,
  t=1 31/165, t=2 4/19. Almost all are "upper" (39/41, 30/31, 4/4).
  For N=2p the central two gaps of G coincide (palindromic gap sequence),
  so neither central gap can be a strict local maximum; this is a plausible
  mechanism for a reduced peak fraction, but it is a bias, not a rule:
  most N=2p pass. The last N=2p failure is 29506; the N=2p failures after
  4834 are 5266=2*2633 (t=1, 36->7), 5834=2*2917 (t=1, 42->8),
  17246=2*8623 (t=2, 27->5), 19262=2*9631 (t=2, 30->5),
  20662=2*10331 (t=2, 30->5), 29506=2*14753 (t=2, 44->8). All halves are
  prime. (This corrects an earlier draft sentence claiming no N=2p failure
  occurred after 4834; the 76 total and the 41/31/4 split were correct.)
- Strong dependence on small-prime divisibility: failures are rarer when
  N has small prime factors. Among N in [32,50000]:
  divisible by 3: 27/8328 (0.324%) vs not: 275/16657 (1.651%);
  divisible by 5: 39/4997 (0.780%) vs not: 263/19988 (1.316%);
  divisible by 7: 28/3569 (0.785%) vs not: 274/21416 (1.279%).
  By N mod 3: residue 0: 27, residue 1: 121, residue 2: 154 (base 8328,
  8328, 8329 per residue). All 19 t=2 failures have N not divisible by 3;
  N divisible by 105: 0/238 failures. This is consistent with failure risk
  being anti-correlated with the Goldbach singular-series factor / number
  of representations, and appears only as a statistical bias.
- Mod 5 totals (residues 0..4): 39,57,68,84,54.
  Mod 7 totals (residues 0..6): 28,35,57,33,58,57,34.
  Some residue cells look hot (e.g. mod 7 residue 5 has 9/19 of the t=2
  failures), but the samples are small and no single congruence class is
  necessary or sufficient.

No arithmetic progression, scaling family, or other infinite family of
failures is suggested by the data. The failure set is confined to small N
and dies out by bit-length 15 (N<2^15); there is no evidence here for an
infinite failing family. If the conjecture is true, the data are consistent
with N0 = 31625 (all even N in [31625,4e6] pass, since 31624 is the last
even failure; N0=31625 is odd and the quantifier only constrains even N).
This is, of course, only finite evidence and not a proof for large N.

## Erratum / clarifications (appended after audit)

1. The earlier sentence "no failure with N=2p occurs after 4834" was false.
   Correct list of N=2p failures with N>4834:
   5266=2*2633 (t=1, 36->7), 5834=2*2917 (t=1, 42->8),
   17246=2*8623 (t=2, 27->5), 19262=2*9631 (t=2, 30->5),
   20662=2*10331 (t=2, 30->5), 29506=2*14753 (t=2, 44->8); all halves prime.
   Last 2p failure: 29506. Totals stay 76, split 41/31/4 by t, too-few
   (n>5m) 39/30/4.
2. `upper` here means too few peaks `n>5m`; `lower` means too many peaks
   `5m>2n`. The struct scan200k labels use the opposite words; use formulas.
3. Formal G contains both endpoints p and N-p of every Goldbach pair, not
   just the smaller "first" member.
4. Smallest N0 consistent with the finite data is 31625 (odd), not 31626:
   all even N>=31625 up to 4e6 pass, and 31624 is even and fails.

## Round 2: exhaustive extension to 10,000,000, plus high-N hunts

### Exact exhaustive scan

`peaks.exe 10000000 cs_10000000.txt 12` completed in **1143.75 s**
(~19 min). Checked all **4,999,985** even N in [32,10,000,000].
Total failures: **302**, exactly the same failure records as the 4e6 run
(string comparison of all F lines: identical). **No failure > 31624; last
failing N remains 31624.** No even N in [31626,10,000,000] fails.

Certificate stats from `cs_10000000.txt`:
```
t  tests     fails  sum|S|             min(5m-n) min(2n-5m) max m/n
0  4999985   118    236537245713       -15       -14          0.441176
1  4999689   165    78169088496        -12       -6           0.454545
2  4991809   19     24612422579        -7        -2           0.410256
3  4737857   0      7758645558         41        11           0.384615
```
The t=3 minimum margins and maximum ratio are unchanged from 4e6; in
particular no closer t=3 call appears anywhere in (4e6,1e7]. As before
T=4 is the maximum on this range (t=0..3); t=4 requires N>=2^24 and is
covered only by the samples below.

### High-N random / targeted hunts

Program `peaks_hunt.cs` (compiled `peaks_hunt.exe`) uses the same G and
step routine as `peaks.cs`, parallelised over random samples. It tracks
absolute margins `up=5m-n`, `down=2n-5m` and normalized margins
`up/n=5(m/n)-1`, `down/n=2-5(m/n)`. Normalized margin 0 is the boundary;
passing requires both >=0 (and n>0). It reports any failed N.

All results: **0 failures in 120,256 random samples**. Logs are
`hunt_*.log` in this directory.

| mode | range of even N | samples | T reached | failures | runtime | log |
|---|---|---:|---|---:|---:|---|
| uniform | [10,000,000, 100,000,000] | 20,000 | 4 and 5 (t up to 4) | 0 | 54.30 s | `hunt_mode0_1e7_1e8.log` |
| N=2p, p prime | [10,000,000, 100,000,000] | 20,000 | 4 and 5 | 0 | 50.30 s | `hunt_mode1_2p_1e7_1e8.log` |
| N=2 mod 6 (i.e. N=2 mod 3) | [10,000,000, 100,000,000] | 20,000 | 4 and 5 | 0 | 49.91 s | `hunt_mode2_mod3_2_1e7_1e8.log` |
| N=2p, p=1 mod 3 (so N=2 mod 6) | [10,000,000, 100,000,000] | 20,000 | 4 and 5 | 0 | 44.58 s | `hunt_mode3_2p_mod3_1_1e7_1e8.log` |
| uniform | [2^24=16,777,216, 33,554,430] | 20,000 | 5 (t up to 4) | 0 | 16.43 s | `hunt_mode0_2p24_2p25.log` |
| N=2p, p prime | [2^24, 33,554,430] | 20,000 | 5 (t up to 4) | 0 | 15.12 s | `hunt_mode1_2p_2p24_2p25.log` |
| uniform | [2^29=536,870,912, 540,000,000] | 128 | 6 (t up to 5) | 0 | 10.69 s | `hunt_T6_uniform_2p29.log` |
| N=2p, p prime | [2^29, 540,000,000] | 128 | 6 (t up to 5) | 0 | 9.97 s | `hunt_T6_2p_2p29.log` |

Notes: the [1e7,1e8] runs each sieve to 1e8 once (1.3--1.6 s) and use
12 threads. In [1e7,1e8], T=4 below 2^24 and T=5 at/above 2^24, so the
t=4 test counts are 18,530 (mode 0), 18,401 (mode 1), 18,550 (mode 2),
18,409 (mode 3). The two top-threshold runs put 20,000 samples through
t=4. The T=6 runs use 4 threads and sieve to 5.4e8 (7.4 s / 7.1 s of the
quoted runtime); all 128 samples pass through t=5.

Worst **normalized** margins at the deepest tested generation:

| run | t | min up/n | min down/n | max m/n | argmin up/n N | argmin down/n N |
|---|---:|---:|---:|---:|---:|---:|
| uniform [1e7,1e8] | 4 | 0.503609 | 0.306347 | 0.338731 | 18220706 | 28867504 |
| N=2p [1e7,1e8] | 4 | 0.491713 | 0.302783 | 0.339443 | 20066174 | 27173126 |
| N=2 mod 6 [1e7,1e8] | 4 | 0.506148 | 0.275058 | 0.344988 | 17218466 | 21505238 |
| N=2p,p=1 mod3 [1e7,1e8] | 4 | 0.481855 | 0.305994 | 0.338801 | 17632718 | 30149486 |
| uniform [2^24,2^25) | 4 | 0.481855 | 0.283034 | 0.343393 | 17632718 | 18215186 |
| N=2p [2^24,2^25) | 4 | 0.476636 | 0.281853 | 0.343629 | 19048618 | 18407374 |
| uniform T=6 | 5 | 0.571288 | 0.358474 | 0.328305 | 537665278 | 537391210 |
| N=2p T=6 | 5 | 0.573289 | 0.362147 | 0.327571 | 537697354 | 539901662 |

Across all hunts the smallest normalized margins seen are
**up/n = 0.476635514 at N=19048618** (t=4, n=1070, m=316; m/n=0.295327)
and **down/n = 0.275058275 at N=21505238** (t=4, n=1287, m=444;
m/n=0.344988). Both are far from the boundaries 1/5 and 2/5. The smallest
absolute sampled margins at t=4 are 5m-n=471 (N=16918756, n=929, m=280)
and 2n-5m=279 (N=16970138, n=987, m=339); for comparison the decisive
failures had absolute violations of only 2--15. At t=5 (128+128 samples)
the normalized margins are all >=0.358. Thus the high-N sampling finds
no near-boundary or failing case, including the special N=2p class.
