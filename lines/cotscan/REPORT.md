# cotscan report — the operative wall 4·SDD ≥ −0.348n, sampled 2^16..2^31 (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\cotscan`. **No submission.** Inputs read:
positive/REPORT.md (S = 4·SDD + X; 4·SDD = −(1/q²)Σ cot(πa/q)cot(πb/q)·Re L3(a,b);
the sufficient-condition wall 4·SDD ≥ −0.348n = −(3n/5+W) + |X|_min, with the level-1
bound |X| ≤ 0.281n), rephase/REPORT.md (cot transport identity, model 4·SDD/n = −0.225,
discrepancy −0.00986n at 2^20), h23scan/REPORT_h23scan.md (desk convention, even-N
scanner, tight Ns). Script: `cotscan.cs`/`cotscan.exe` (bit-sieve + G-build identical to
h23scan.cs, extended with the exact 4·SDD), `analyze_cotscan.py`.

## 0. Verdict (up front)

**The sufficient-condition wall 4·SDD ≥ −0.348n is FALSE in general: it is violated at
N = 81,062 (4·SDD/n = −0.36490, margin ratio 1.0486, i.e. headroom 0.954×).** This is a
small-N failure, not a large-N one: the worst case sits just above 2^16, where the level-1
bound |X| ≤ 0.281n (which was folded into the constant 0.348) is loose and W/n is still
non-negligible. The **trend of the mean is toward 1** (mean ratio 0.578 → 0.785, converging
to ≈ 0.958 = |−1/3|/0.348, headroom 1.044×), so the margin does **not** grow away from the
wall — the wall is **asymptotically tight but not asymptotically violated**, because
4·SDD/n → −1/3 ≈ −0.3333, which stays above −0.348 by 4.4%.

Concretely:
- **Min headroom = 0.954×, tightest N = 81,062** (the only in-scope violation).
- **Trend verdict: toward 1** (margin shrinks; mean ratio 0.578 → 0.785, asymptote ≈ 0.958).
- **Violation count: 1** (N = 81,062), full certificate `cotscan.viol.81062.cert.txt`.
- No asymptotic violation: limit 4·SDD/n → −1/3 > −0.348.

## 1. Anchor (2^20) — reproduced exactly, implementation trusted

n = 8478, S = −2931, D = 930, q = 1861, X = −940.0704, **4·SDD = −1990.9296**,
4·SDD/n = −0.234835, ratio = 0.674813, headroom = 1.4819× (report: 1.48×). The exact
integer form 4·SDD = [S·q² − 2·Amix·q + 4·Bprod]/q² and the direct D_q double sum agree
to 3e-12. (Amix = Σ[sgn d_j·d_{j+1} + d_j·sgn d_{j+1}] = −999,604; Bprod = Σ d_j d_{j+1}.)

## 2. What the wall actually is (the small-N caveat)

4·SDD ≥ −0.348n is a **sufficient** condition: S = 4·SDD + X ≥ −3n/5 − W follows if
4·SDD ≥ −(3n/5+W) + |X|_max, using the worst-case level-1 bound |X| ≤ (4/q)·TV + (4/q²)Σd²
= 0.281n (at 2^20). It is not the actual U-wall. At N = 81,062 the actual X/n = −0.1276,
not −0.281, so the true threshold for 4·SDD is −3n/5 − W − X = −0.517n, and 4·SDD/n =
−0.36490 clears it; the actual H2.3 wall also holds (S = −490 ≥ −642 = −3n/5−W;
E_N = −159.3 ≥ −311.3 = −(4n/15+1+W)). **The violation is an artifact of the loose X-bound
calibrated at 2^20, not a failure of the true wall.**

## 3. Scan coverage (all even N, 2 threads, ~282 s)

| segment | N range | count |
|---|---:|---:|
| exhaustive | [65536, 2^20) | 491,520 |
| dense stride (step 2048) | [2^20, 2^24) | 7,680 |
| log-stride (256/octave) | [2^24, 2^31) | 1,792 |
| LCG (seed 12345, even lo) | [2^16, 2^31) | 800 |
| tight Ns (h23scan) + special (2^k, 2^k±2, 2^31−2, 2^31−4) | — | 65 |

Total 501,833 distinct even N in [65534, 2147483644]. Sieve π(2^31−1)=105,097,565 exact
(primes list 54,400,027 = π(2^30)−1, matches h23scan). Note: h23scan's `lcg2` used odd
lo = 10000001, so its "tight" odd Ns (e.g. 725,639,755) are not Goldbach Ns; here all N
are even, and the even tight Ns (10,166,020, 10,210,108, 11,572,864, …) are included.

## 4. Results

**Violation (only one).** N = 81,062: n = 995, S = −490, D = 750, q = 1501, W = 45,
Amix = −106,512, Bprod = −8,444,448, X = −126.929 (X/n = −0.12757),
**4·SDD = −363.071, 4·SDD/n = −0.364895, wall −0.348n = −346.26 → ratio 1.0486,
headroom 0.9537×.** S/n = −0.49246, so 4·SDD/n = S/n − X/n = −0.36490. d-sequence and G
set in `cotscan.viol.81062.cert.txt`.

**Octave table** (bit = ⌈log₂N⌉):

| bit | range | count | mean 4SDD/n | min 4SDD/n | mean ratio | max ratio | min headroom | mean S/n |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 16 | [2^15,2^16) | 1 | −0.20130 | −0.20130 | 0.5784 | 0.5784 | 1.729× | −0.38670 |
| 17 | [2^16,2^17) | 32768 | −0.20570 | **−0.36490** | 0.5911 | **1.0486** | **0.954×** | −0.34376 |
| 18 | [2^17,2^18) | 65536 | −0.21525 | −0.32880 | 0.6185 | 0.9448 | 1.058× | −0.34350 |
| 19 | [2^18,2^19) | 131072 | −0.22246 | −0.31621 | 0.6393 | 0.9087 | 1.101× | −0.34152 |
| 20 | [2^19,2^20) | 262144 | −0.22921 | −0.31334 | 0.6586 | 0.9004 | 1.111× | −0.34046 |
| 21 | [2^20,2^21) | 514 | −0.23556 | −0.28332 | 0.6769 | 0.8141 | 1.228× | −0.34030 |
| 22 | [2^21,2^22) | 1026 | −0.24071 | −0.29176 | 0.6917 | 0.8384 | 1.193× | −0.33957 |
| 23 | [2^22,2^23) | 2050 | −0.24589 | −0.28402 | 0.7066 | 0.8162 | 1.225× | −0.33914 |
| 24 | [2^23,2^24) | 4106 | −0.25045 | −0.29930 | 0.7197 | 0.8601 | 1.163× | −0.33866 |
| 25 | [2^24,2^25) | 260 | −0.25517 | −0.28287 | 0.7332 | 0.8128 | 1.230× | −0.33828 |
| 26 | [2^25,2^26) | 282 | −0.25817 | −0.28476 | 0.7419 | 0.8183 | 1.222× | −0.33798 |
| 27 | [2^26,2^27) | 282 | −0.26182 | −0.28156 | 0.7524 | 0.8091 | 1.236× | −0.33758 |
| 28 | [2^27,2^28) | 303 | −0.26501 | −0.28173 | 0.7615 | 0.8096 | 1.235× | −0.33744 |
| 29 | [2^28,2^29) | 369 | −0.26723 | −0.29181 | 0.7679 | 0.8385 | 1.193× | −0.33714 |
| 30 | [2^29,2^30) | 461 | −0.27034 | −0.28958 | 0.7768 | 0.8321 | 1.202× | −0.33692 |
| 31 | [2^30,2^31) | 659 | −0.27313 | −0.29125 | 0.7849 | 0.8369 | 1.195× | −0.33675 |

Linear fit (all 501,833 Ns): ratio vs log₂N slope = **+0.01800/octave** (R² = 0.143);
4·SDD/n vs log₂N slope = **−0.00627/octave**. Mean 4·SDD/n is monotone decreasing
(−0.206 → −0.273) and marching toward −1/3.

## 5. Trend verdict (and why)

The two components of 4·SDD/n = S/n − X/n move as follows (per-octave means):

- **S/n → −1/3** (Eulerian centering): mean S/n rises from −0.344 (2^16) to −0.337 (2^31),
  i.e. E_N/n = S/n + 1/3 → 0⁻, exactly the h23scan observation. Limit −1/3 = −0.33333.
- **X/n → 0** as ≈ −c/(lnlnN)²: mean X/n decays −0.138 → −0.064, tracking 1/(lnlnN)²
  (0.168 → 0.107); ratio X/n ÷ (1/(lnlnN)²) ≈ −0.82 → −0.60, so X/n genuinely vanishes
  (the level-1 bound |X| ≤ 0.281n is the finite-N size, not the asymptote).

Therefore **4·SDD/n → −1/3 = −0.33333** from above, the wall is −0.348, and

> asymptotic headroom = 0.348 / (1/3) = **1.0440×**, ratio → **0.95785**.

So the margin ratio **trends toward 1** (0.578 → 0.785 → 0.958), i.e. the wall tightens
asymptotically and the margin does **not** grow away. It never reaches 1 in the limit
(−1/3 > −0.348 by 0.0147n = 4.4%), so **no asymptotic violation** — but the observed
in-scope **maximum ratio already exceeds 1 (1.0486) at N = 81,062**, a small-N violation of
the sufficient condition. The worst-case headroom is therefore 0.954× at N = 81,062.

**Bottom line.** (1) min headroom = 0.954×, tightest N = 81,062 (a violation). (2) The
margin trends **toward 1**, not away — mean ratio → ≈0.958, headroom → 1.044×, so the wall
is asymptotically tight but not asymptotically broken. (3) The single violation is a small-N
effect of the loose level-1 X-bound baked into the constant 0.348; the true U-wall
(S ≥ −3n/5−W) holds at N = 81,062, and the wall 4·SDD ≥ −0.348n holds for every other
scanned N in [2^16, 2^31).

## 6. Files

- `cotscan.cs` / `cotscan.exe` — scanner (`verify` reproduces 2^20; `cot` runs the sweep).
- `cotscan.rows.txt` — 501,833 rows (`N n m C S D q Amix Bprod X fourSDD fourSDDn ratio wallOK ...`).
- `cotscan.viol.81062.cert.txt` — full certificate (d-sequence + G set) for the violation.
- `analyze_cotscan.py` — octave/trend/asymptotic analysis.
- `REPORT.md` — this report.
