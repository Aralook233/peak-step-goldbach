# T=5 scan report — L-goldbach-hpe18v-peaks

Work dir: `F:\GoldBach\hpe_work\t5scan`. Frozen statement: `F:\GoldBach\goldbach-hpe-work\prepare_hpe.json`.
Program: `t5scan.cs` / `t5scan.exe` (csc 4.0.30319, x64, C# 5). Same G / step / T / good-definitions
as `F:\GoldBach\hpe_work\compute\peaks.cs`, with a bit-sieve and tight inner loop
(~1.3-2.3e9 inner iterations/s aggregate; 12 threads, i5-10400F).

Notation: at generation t, n=|S_t|, m=|S_{t+1}|; passing needs n>0, 5m-n>=0, 2n-5m>=0.
"up" = 5m-n; "lo" = 2n-5m; normalized = /n. T=5 (bit length 25..29) ⇔ N in [2^24, 2^29);
t=4 is the deepest generation ever tested exhaustively here.

## Validation of the new program

- `check` mode: fast G build vs byte-sieve reference identical for 4000 Ns around 2^24 (0 mismatches).
- Regression `exhaust [32,50000]`: exactly the same 302 failure records as the verified
  `cs_50000.txt` (string-identical `F` lines), same per-t minima
  (t=0: -15@1838, -14@5188; t=1: -12@1730, -6@2398; t=2: -7@18400, -2@25408).

## Coverage and results — all 0 failures

| scan | N range | Ns checked | t max | runtime | failures |
|---|---:|---:|---:|---:|---:|
| exhaust c0..c7 | [16,777,216, 25,165,822] all even (= [2^24, 2^24+2^23), first half of low octave) | 4,194,304 | 4 | ~1,970 s (8 chunks, 12 thr) | **0** |
| twop | all N=2p, p prime in [2^23, 2^24) | 513,708 | 4 | 250.9 s | **0** |
| stride 64 | full octave, N≡0 (mod 128) | 131,072 | 4 | 71.9 s | **0** |
| stride 65 | full octave, rotating residues | 129,056 | 4 | 73.0 s | **0** |
| lcg | 80,000 uniform samples over [2^24, 2^29) (whole T=5 domain) | 80,000 | 4 | 771.8 s | **0** |
| powers | N = 2^k, 2^k±2 for k=24..29 | 18 | 5 (at 2^29, 2^29+2) | 6.1 s | **0** |

Per-scan files: `<prefix>.{stats,bins}.txt` (+ `.fails.txt`/`.fail.*.cert.txt` only on failure — none produced).

## t=4 minimum margins (passing = positive)

Exhaustive window [2^24, 2^24+2^23), per 1,048,576-wide chunk:

| chunk | N range | min(5m-n) @N | min(2n-5m) @N | min up/n @N | min lo/n @N | max m/n @N |
|---|---:|---|---|---|---|---|
| c0 | [16.78M, 17.83M) | **440** @16911184 | 253 @17816252 | 0.4371 @17764244 | 0.2520 @17816252 | 0.3496 @17816252 |
| c1 | [17.83M, 18.87M) | 461 @17876438 | **246** @18313418 | 0.4480 @18292342 | **0.2453** @18313418 | 0.3510 @18313418 |
| c2 | [18.87M, 19.92M) | 484 @19317458 | 283 @19772822 | 0.4498 @19317458 | 0.2599 @19772822 | 0.3480 @19772822 |
| c3 | [19.92M, 20.97M) | 517 @20007706 | 291 @20430502 | 0.4611 @20788034 | 0.2568 @20430502 | 0.3486 @20430502 |
| c4 | [20.97M, 22.02M) | 544 @21705764 | 331 @21026332 | 0.4548 @21705764 | 0.2750 @21875078 | 0.3451 @21875078 |
| c5 | [22.02M, 23.07M) | 579 @22027636 | 321 @22415308 | 0.4692 @23005456 | 0.2620 @22761992 | 0.3476 @22761992 |
| c6 | [23.07M, 24.12M) | 591 @23580454 | 342 @23282104 | 0.4683 @23802700 | 0.2689 @23986826 | 0.3461 @23986826 |
| c7 | [24.12M, 25.17M) | 629 @24425902 | 372 @25106932 | 0.4785 @24845006 | 0.2743 @25106932 | 0.3452 @25106932 |

Window-global t=4 records: **min(5m-n)=440** at N=16911184 (n=945, m=277);
**min(2n-5m)=246** at N=18313418 (n=1003, m=352); min up/n=0.4371 at N=17764244;
min lo/n=0.2453 at N=18313418; max m/n=0.3510 at N=18313418. Both absolute minima
sit in the lowest ~1M of the T=5 range — confirming the heuristic that the risk is
largest right above 2^24 where |S_4| is smallest.

Special classes (t=4):
- N=2p (513,708 cases, full octave): min 448 @17113786 / 255 @17878486; min up/n=0.4622
  @25883918; **min lo/n=0.2477** @18804014 (n=1090, m=382); max m/n=0.3505 @18804014.
  mean |S_4| = 1360.0 vs ~2000 for uniform N — the 2p class has ~1/3 smaller S_4 and
  carries the smallest normalized lo-margin of any class, yet still far from the 2/5 boundary.
- N=2^k: k=24..29 all pass; 2^24 gives 589/387; N=2^29 and 2^29+2 pass t=5 (T=6).

## Scaling with N

LCG, 80,000 uniform samples over the five octaves of the T=5 domain (bin = bit length):

| octave | Ns | mean \|S_4\| | min(5m-n) | min(2n-5m) | min up/n | min lo/n | max m/n |
|---|---:|---:|---:|---:|---:|---:|---:|
| [2^24,2^25) | 2,579 | 2,071 | 510 | 326 | 0.5119 | 0.2912 | 0.3418 |
| [2^25,2^26) | 5,164 | 3,809 | 999 | 622 | 0.5234 | 0.3223 | 0.3355 |
| [2^26,2^27) | 10,323 | 7,014 | 1,809 | 1,140 | 0.5436 | 0.3229 | 0.3354 |
| [2^27,2^28) | 20,642 | 12,989 | 3,299 | 2,161 | 0.5511 | 0.3515 | 0.3297 |
| [2^28,2^29) | 41,292 | 24,096 | 6,357 | 4,063 | 0.5653 | 0.3589 | 0.3282 |

Log-log fits over N in [2^24, 2^29): min(5m-n) ~ N^0.908, min(2n-5m) ~ N^0.906,
mean |S_4| ~ N^0.885 (consistent with N/ln^2 N), while the normalized minima
*increase* with N (slope +0.020 / +0.024 per e-fold of N). Absolute margins therefore
grow like |S_4| and the relative safety margin grows with N.

For comparison, historical failures (N<=31624) had absolute violations of only 2-15
(i.e. margins as bad as -15); the weakest margins found anywhere in this T=5 campaign
are +246 (absolute) and +0.245 (normalized).

## Conclusions

1. No failure at t=4 (or any t) anywhere in the ~5.0M exactly-checked T=5 cases:
   4,194,304 exhaustive + 513,708 N=2p + 131,072 + 129,056 strided + 80,000 LCG + 18 powers.
2. All t=4 minima occur at the bottom of [2^24, 2^25) and are far from the retention
   boundaries [1/5, 2/5]; margins scale like |S_4| ~ N/ln^2 N and normalized margins
   grow with N. No pattern suggesting a failing family.
3. The evidence stays consistent with N0 = 31625 (finite evidence only; not a proof).
4. Next frontier: T=6 (t=5) at N>=2^29 — currently only 2 powers tested here
   (plus the 128-sample hunts in the compute report); a T=6 low-end scan would
   follow the same chunked recipe with a sieve to 2^30.

## Artifacts (this directory)

- `t5scan.cs`, `t5scan.exe` — the scanner (modes: exhaust, twop, twops, powers, lcg, stride, check).
- `t5_exhaust_c{0..7}.{stats,bins}.txt` — exhaustive window per-chunk results.
- `t5_twop_2p23_2p24.{stats,bins}.txt`, `t5_stride64_2p24_2p25.*`, `t5_stride65_2p24_2p25.*`,
  `t5_lcg80k_2p24_2p29.{stats,bins}.txt`, `t5_powers_k24_k29.*`.
- `t5_regress50000.*` — regression run reproducing the verified 302-failure set.
- `analyze_t5.py` — bin table reader + log-log fits.

---

# T=6 scan — N in [2^29, ...) (bit length 30..31, t=0..5)

Same program; adaptive per-thread buffers (EnsureCap) added for the larger N.
T=6 throughput measured at ~77-85 even-N/s aggregate with 6 threads (i5-10400F);
per-N cost is dominated by the pi(N/2) ≈ 27M-iteration G construction.

## A. Exhaustive window [2^29, 2^29+2^18) = [536,870,912, 537,395,198]  [DONE]

All 262,144 even Ns, 8 chunks of 32,768, 6 threads, ~400-480 s per chunk
(total ~3,400 s). **0 failures.** T=5 per-chunk minima (n=|S_5|, m=|S_6|):

| chunk | N range | min(5m-n) @N | min(2n-5m) @N | min up/n @N | min lo/n @N | max m/n @N |
|---|---:|---|---|---|---|---|
| c0 | [536.87M, 536.94M) | 3665 @536917736 | 2285 @536881742 | 0.5542 @536919346 | 0.3465 @536881742 | 0.3307 @536881742 |
| c1 | [536.94M, 537.00M) | 3654 @536969254 | 2320 @536952604 | 0.5542 @536975554 | 0.3502 @536955836 | 0.3301 @536955836 |
| c2 | [537.00M, 537.07M) | 3641 @537033806 | 2268 @537018178 | 0.5505 @537063406 | 0.3468 @537018178 | 0.3307 @537018178 |
| c3 | [537.07M, 537.13M) | 3710 @537072128 | 2288 @537119006 | 0.5585 @537098804 | 0.3437 @537083374 | 0.3313 @537083374 |
| c4 | [537.13M, 537.20M) | **3594** @537189386 | 2261 @537186242 | **0.5379** @537189386 | **0.3396** @537186242 | 0.3322 @537186242 |
| c5 | [537.20M, 537.26M) | 3647 @537226454 | 2310 @537211042 | 0.5457 @537226454 | 0.3472 @537242156 | 0.3306 @537242156 |
| c6 | [537.26M, 537.33M) | 3655 @537291212 | 2275 @537309064 | 0.5394 @537265388 | 0.3434 @537309064 | 0.3313 @537309064 |
| c7 | [537.33M, 537.40M) | 3655 @537372454 | **2260** @537377468 | 0.5513 @537366782 | 0.3422 @537377468 | 0.3316 @537377468 |

Window-global t=5 records: min(5m-n) = **3594** at N=537189386 (n=6681, m=2055);
min(2n-5m) = **2260** at N=537377468 (n=6605, m=2190); min up/n = 0.5379 at N=537189386;
min lo/n = 0.3396 at N=537186242; max m/n = 0.3322. All minima lie within the lowest
~500k of [2^29, ...) — same "risk concentrates at the low end" pattern as t=4 at 2^24,
and t=5 is comparatively SAFER than t=4 (normalized minima 0.538/0.340 vs 0.437/0.245).
mean |S_5| ≈ 10,000 across the window.

## B.-E. twop / strided / LCG / powers — all 0 failures

| scan | N range | Ns | t=5 min(5m-n) @N | t=5 min(2n-5m) @N | min up/n @N | min lo/n @N | runtime |
|---|---:|---:|---|---|---|---|---:|
| twop (low) | all N=2p, p prime in [2^28, 2^28+2^17) | 6,786 | 3641 @537033806 | 2298 @537124838 | 0.5542 @536975554 | 0.3509 @537124838 | 149.8 s |
| twops 256 | N=2p, every 256th p in [2^28, 2^29) | 52,977 | 3709 @538200778 | 2352 @537168094 | 0.5543 @751679438 | 0.3486 @562120142 | 1210.8 s |
| stride 256 | [2^29, 2^29+2^24), N≡0 mod 512 | 32,768 | 3710 @537072128 | 2304 @539283968 | 0.5566 @550915072 | 0.3474 @552575488 | 559.5 s |
| stride 257 | [2^29, 2^29+2^24), rotating residues | 32,641 | 3657 @539826926 | 2309 @537474862 | 0.5501 @539826926 | 0.3438 @538090120 | 552.2 s |
| lcg 20k | uniform [2^29, 2^30) | 20,000 | 3797 @536894234 | 2450 @541923034 | 0.5635 @642218632 | 0.3549 @629424800 | 484.7 s |
| lcg 6k | uniform [2^30, 2^30+2^24) | 6,000 | 7074 @1076620652 | 4482 @1075055698 | 0.5737 @1088170376 | 0.3594 @1082983396 | 177.4 s |
| powers | N=2^29, 2^30, ±2 (5 of 6 reach t=5) | 5 | 3957 @536870912 | 2671 @536870912 | 0.5905 @1073741824 | 0.3803 @1073741822 | 5.9 s |

## T=6 summary

- Total exactly-checked T=6 Ns: 262,144 (exhaustive) + 6,786 + 52,977 + 32,768 +
  32,641 + 20,000 + 6,000 + 6 ≈ 413,300. **0 failures.**
- Global t=5 records (all in the exhaustive low window): min(5m-n) = **3594** at
  N=537189386 (n=6681, m=2055); min(2n-5m) = **2260** at N=537377468 (n=6605, m=2190);
  min up/n = 0.5379; min lo/n = 0.3396; max m/n = 0.3322.
- Absolute t=5 margins grow with N (3594→7074 across one octave) roughly like
  |S_5| ~ N/ln^2 N; normalized margins grow slowly (up/n 0.538→0.574, lo/n 0.340→0.359).
- t=5 is comparatively SAFER than t=4: normalized minima 0.538/0.340 vs 0.437/0.245.
  Per-generation normalized lo-margins across the frontier runs: t=1 0.398, t=2 0.369,
  t=3 0.304, t=4 0.245, t=5 0.340 — t=4 remains the historically tightest generation.
- No failure, no near-boundary case, no pattern suggestive of a failing family.
  Finite evidence remains consistent with the conjecture holding for all N >= 31625.

