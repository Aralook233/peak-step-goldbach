# H2.3 / H2.4 numerical evidence sweep — L-goldbach-hpe18v-peaks (h23scan)

Work dir: `F:\GoldBach\hpe_work\h23scan`. Scanner: `h23scan.cs`/`h23scan.exe`
(csc 4.0.30319, x64, C# 5 — same bit-sieve + G-construction as
`t5scan.cs`, extended with the desk stats). 6 threads (i5-10400F).
Date: 2026-12-20/21.

## Desk convention (implemented exactly, verified row-exact)

G(N) = {p ∈ [3, N−3] : p, N−p prime} (full antipodal set, **n = r(N) both
orientations, N/2 counted once when prime** — set convention, as in t5scan's
BuildG mid-handling; the hpe_epsilon.py `g_full_*` junction duplicates N/2 for
N = 2p, which none of its published anchor values used).
g_i = gaps; d_i = g_i − g_{i−1}; A = sign(d); S = Σ A_i·A_{i+1};
m = #peaks; mv; C = m+mv; B, D0, T1, T0, ties; W = 3 − B + 2T1 + T0;
D = max|d_i|; maxgap = max g_i; E_N = S + (n−3)/3.

H2.3 walls (exact integer form, no floats):
U: E_N ≥ −(4n/15 + 1 + W) ⟺ **5S + 3n + 5W ≥ 0**;
L: E_N ≤ 8n/15 − 1 − W ⟺ **n − 5S − 5W ≥ 0**.
Thm 4 (verified per N, every N): 5m ≤ 2n ⟺ 5S+3n+5W ≥ 0; 5m ≥ n ⟺ n−5S−5W ≥ 0.
H2.4 normalizations: Dll2 = D/(lnN·lnlnN)², Dl2 = D/ln²N.

## 0. Implementation check battery (all PASS)

| gate | instrument | result |
|---|---|---|
| G build vs byte-sieve reference | `check` 4000 Ns @ 1e7 | 0 mismatches |
| 2^31 sieve | `checkbig`: π(2147483647) = **105,097,565** exact; odd primes ≤ 2^30 = 54,400,027 = π(2^30)−1; Miller–Rabin (2,7,61) 0/20000 | OK |
| 21 anchors | C# vs hpe_epsilon.desk_stats/g_full_big (numpy) | **row-exact**, published E_N/n reproduced (−0.0630, −0.0019, −0.0125, −0.0214, −0.0066, +0.0033, −0.0062, +0.0278) |
| small census | 99,983 rows: 90,398 vs small_desk.jsonl row-exact; 9,585 N=2p rows vs junction-corrected numpy | **0 mismatches**, Thm 4 verified per row |
| 1e7 window | 2,001 Ns vs numpy | 0 mismatches |

## 1. Exact scan: all even N in [10^7, 10^7 + 2^20)  (524,288 Ns, 233.7 s)

**0 violations** of every wall (desk 5m-bounds, H2.3 U/L, Thm 4 equivalences).

| quantity | value | at N |
|---|---|---|
| min E_N/n | **−0.025418** | 10,166,020 |
| max E_N/n | **+0.015976** | 10,210,108 |
| mean / sd / [p01, p99] | −0.005461 / 0.004274 / [−0.015872, +0.004598] | |
| U margin vs −4/15 | gap 0.2412 (**10.5×** inside) | |
| L margin vs +8/15 | gap 0.5174 (**33.4×** inside) | |
| min slackU/n, min slackL/n | 1.2687, 2.4491 | 10,956,156 / 10,790,050 |
| max D | **3534** → Dll2 = **1.7347**, Dl2 = **13.4576** | 10,908,124 |
| Dll2 mean/median/sd; p90/p99/p999 | 0.6222 / 0.6533 / 0.1951; 0.8585 / 1.0354 / 1.2122 | |
| max maxgap | **3702** (maxgap/ln²N = 14.0973); maxgap ≤ q = 2D+1 holds (3702 ≤ 7069) | 10,908,124 |

Per-chunk (131,072 Ns each): min E_N/n ∈ [−0.0254, −0.0237], max ∈ [+0.0127,
+0.0160] — the minimum sits at N ≈ 1.02e7–1.03e7 (low end of the window).

## 2. Strided / LCG / special samples to N < 2^31 (12,177 Ns, 530 s)

stride: 8,154 Ns, step 131,072 even Ns, [1e7, 2^31−2]; lcg1: 2,000, seed 12345,
A = 2654435761, C = 2·seed+1, M = 1,068,741,824 (gcd(A%M,M)=1 printed);
lcg2: 2,000, seed 54321, lo = 1e7+1 (M odd); special: 23 Ns = 2^k, 2^k±2
(k = 24..30), 2^31−2, 2^31−4. **0 violations in every sub-run.**

Combined samples (stride+lcg1+lcg2+special):
- E_N/n: min **−0.014537** @ N = 11,572,864 (stride, bottom of range); max
  **+0.003290** @ 1e7. U gap 0.2521 (**18.3×** inside), L gap 0.5300 (**162×**).
- D: max **6708** @ 725,639,755 (lcg2) → Dll2 = **1.7720**, Dl2 = **16.1147**.
  Dll2 mean/median/sd = 0.7620/0.8043/0.2369; p90 1.0408, p99 1.2130,
  p999 1.3867. maxgap 6750 @ 725,639,755 (maxgap/ln²N = 16.2156; maxgap ≈ D).
- special N = 2^31−2: n = 18,889,052, D = 1532, Dll2 = 0.3526, E_N/n = −0.00362;
  N = 2^31−4: n = 6,817,542, D = 4782, Dll2 = 1.1007 — all pass.

Octave table (bin = bit length − 24, combined samples):

| bin | range | Ns | mean ENn | min ENn @N | max ENn @N | max D | max Dll2 @N | sd(ENn) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | [2^24,2^25) | 41 | −0.00625 | −0.01454 @11572864 | +0.00329 @10000000 | 2292 | 1.0870 @13407872 | 0.00330 |
| 1 | [2^25,2^26) | 98 | −0.00487 | −0.01300 @17077888 | +0.00320 @28442325 | 2958 | 1.2118 @33378502 | 0.00315 |
| 2 | [2^26,2^27) | 195 | −0.00465 | −0.01429 @34379392 | +0.00099 | 3252 | 1.1989 @66608798 | 0.00238 |
| 3 | [2^27,2^28) | 384 | −0.00435 | −0.01005 @94148224 | +0.00120 | 3720 | 1.2922 @99653248 | 0.00170 |
| 4 | [2^28,2^29) | 765 | −0.00407 | −0.00999 @172791424 | +0.00006 | 3954 | 1.2129 @177128001 | 0.00134 |
| 5 | [2^29,2^30) | 1529 | −0.00384 | −0.00759 @276251785 | +0.00055 | 5058 | 1.4440 @404002432 | 0.00103 |
| 6 | [2^30,2^31) | 3055 | −0.00360 | −0.00667 @585668224 | −0.00072 | 6708 | 1.7720 @725639755 | 0.00082 |
| 7 | [2^31,2^32) | 6110 | −0.00340 | −0.00601 @1455462016 | −0.00115 | 6360 | 1.5072 @1698469504 | 0.00067 |

## 3. Violations — none

All 536,465 scanned Ns (524,288 exact + 12,177 sampled) satisfy: 5m ≥ n,
5m ≤ 2n, E_N ≥ −(4n/15+1+W), E_N ≤ 8n/15−1−W, and the Thm-4 equivalences
per N. The certificate machinery (`<prefix>.viol.<N>.cert.txt` with full
stats + d-sequence + G set) was exercised on the pre-fix run only and is
dormant otherwise; all `*.viols.txt` are empty.

## 4. Empirical constants, trends, H2.4 C=8 verdict

1. **H2.3 — wide and widening.** sup|E_N/n| over the whole campaign =
   0.0254 (at 1.017e7). Mean E_N/n → 0⁻ (−0.0063 → −0.0034 across octaves);
   sd(E_N/n) decays ≈ n^−0.38 (0.0033 → 0.00067); |min E_N/n| per octave
   shrinks (0.0145 → 0.0060). Margins: U 10.5× at 1e7, 18–26× in samples;
   L 33× → 160–245×. **Safety grows with N; worst case is just above 1e7.**
2. **D law (H2.4).** The (lnN·lnlnN)² normalization is stable: campaign sup
   **Dll2 = 1.772** @ 725,639,755; per-octave sup Dll2 = 1.09, 1.21, 1.20,
   1.29, 1.21, 1.44, 1.77, 1.51 — **no accelerating loglog² drift**; mean
   Dll2 grows slowly (+0.0306 per e-fold of N; +0.02/octave), consistent with
   the logloglog term of the law, not a failure. The 0.7·(lnN·lnlnN)² figure
   is the **typical-scale** constant (mean 0.62 in the exact window, median
   0.80 over samples); the **sup** constant is ≈ 1.8.
3. **H2.4 C=8 survives**: sup Dll2 = 1.772 ≪ 8 → headroom 8/1.772 = **4.5×**,
   with the sup flat across octaves.
4. **Correction to hpe_items §H2.4**: the strict-log² constant "max 6.77 over
   the sweep" was a sampling artifact — the exact window [1e7, 1e7+2^20)
   alone reaches **Dl2 = 13.46** (D = 3534), and samples reach **16.11** at
   7.26e8, tracking ≈ 1.77·(lnlnN)². On the strict log² scale the empirical
   constant is C ≈ 16, not 10, and keeps drifting with (lnlnN)² as the law
   predicts.
5. **Fluctuation scale.** sd(E_N)/√n̄ grows 1.15 → 3.96 across octaves — E_N's
   sd scales closer to n^0.8 than √n, dominated by the spread of E_N/n·n
   rather than pure √n noise (flagged; per-N fluctuation model |E_N| ≪
   n^{1/2+ε} needs the de-trended statistic; the wall-relevant statement is
   sd(E_N/n) → 0).
6. maxgap ≈ D throughout (ratios 1.006–1.048); maxgap ≤ q = 2D+1 holds for
   every scanned N.

## Artifacts

- `h23scan.cs`, `h23scan.exe` — scanner (modes: check, checkbig, deskcsv,
  anchors, exhaust, stride, lcg, special, big).
- `h23_exhaust_w1e7.{rows,chunks,viols}.txt` — 524,288 rows.
- `h23_big_stride.{rows,chunks,viols}.txt`, `h23_big_lcg1.*`, `h23_big_lcg2.*`,
  `h23_big_special.*` — 12,177 rows total.
- `h23_anchors.rows.txt`, `h23_deskcsv_small.txt`, `h23_deskcsv_1e7.txt`.
- `validate_h23.py` + output, `analyze_h23.py`, `h23_analyze_full.txt`,
  `h23_analysis.json`, logs `*.log`.

Seeds: lcg 12345 / 54321 (A = 2654435761, C = 2·seed+1); anchors/deskcsv fixed
lists; 6 threads everywhere.
