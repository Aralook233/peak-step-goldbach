# VCSC verification & sharpening — L-goldbach-hpe18v-peaks

Workdir `F:\GoldBach\hpe_work\vcsc`. **No submission.** Delegated by `lead`.
Inputs read: `prime/REPORT.md` (§5 VCSC conjecture), `newtool/hpe-epsilon/hpe_notes.md`
(D0/T1/T0/B), `prove_a/PeakReduce.lean` (tie-break), `route1/REPORT.md` (palindrome),
`newtool/dfpeak.py` (identities I1–I11), `h23scan/*` (exact + sampled desk census to 2^31).

## 0. Verdict (up front)

**The VCSC conjecture is empirically TRUE at scale in a sharpened, sign-corrected form.**
The exact identity is `E_N = D0/3 − 2δ` with `δ := C − C_exch`, `C_exch = (2/3)(n−3−D0)`.
The conjecture's *form* (`E_N = O(D0·log^c N)`, hence `E_N = o(n)`) holds with small constants,
but its *claimed leading term* `+D0/3` is a centering artifact: the actual value is
**`E_N ≈ −0.27·D0`** (equivalently the turning deficit **`δ ≈ +0.30·D0`**, strictly positive
for ≥99.8% of large N). The conjecture's own phrase "equivalently `E_N = D0/3 + O(D0 log^c N)
= O(D0 log^c N)`" is therefore consistent (the `O()` absorbs `−2δ`), but the honest statement
is sign-definite: **`δ = C − C_exch = +Θ(D0)`**, with `δ/D0` ∈ [0.11, 0.78] on all samples to
2^31 and mean 0.30 (stable across octaves). The exact decomposition delivers `α = +1/3` on
`D0` (NOT `−1/3`), and the "rest" is the turning deficit `−2δ`, which is **not** expressible
from tie counts alone — so **no wall becomes provable from tie-count bounds alone.**

---

## 1. Setup, notation, data

Desk convention (== dfpeak.py / h23scan / hpe_epsilon.py), **full** antipodal set:
`G(N) = {p ∈ [3,N−3] : p, N−p prime}`, `n = |G|`; gaps `g_i`; `d_i = g_i − g_{i−1}`;
`A = sign(d)`; `S = Σ_{i=2}^{n−2} A_i A_{i+1}`; `m = #peaks`, `mv = #valleys`, `C = m+mv`;
`B = A_2 − A_{n−1}`; `D0 = #(A_i=0 or A_{i+1}=0)`; `T1 = #(+1,0)+#(0,−1)`; `T0 = #(0,0)`;
`ties = #(A=0)`; `W = 3 − B + 2T1 + T0`; **`E_N = S + (n−3)/3`**.

Data (all row-exact, cross-verified in h23scan REPORT):
* `small_desk.jsonl` — **99,983 rows**: every even N ≤ 2·10^5 with n ≥ 5 (exact census).
* `h23_exhaust_w1e7.rows.txt` — **524,288 rows**: every even N ∈ [10^7, 10^7+2^20) (exact).
* `h23_big_{stride,lcg1,lcg2,special}.rows.txt` — **12,177 rows**: sampled to N < 2^31.

All arithmetic below is exact integer arithmetic (3-multiples for the rationals
`E_N`, `δ`, `C_exch`), no floating point in the identity checks.

---

## 2. Task 1 — EMPIRICAL (falsifiability check)

**2.1 Exact identities verified first (0 violations on all 636,448 rows):**

| id | statement | violations |
|---|---|---|
| I3 | `2(m − mv) = B + D0 − 2T1 − T0` | 0 |
| I11 | `2C = (n−3) − D0 − S` | 0 |
| J1 | `E_N = (4/3)(n−3) − 4m + B − 2T1 − T0` | 0 |
| A | `E_N = D0/3 + (4/3)(n−3−D0) − 2C` | 0 |
| B | `E_N = (4/3)D0 + B − 2T1 − T0 − 4(m − m_exch)`, `m_exch=(n−3−D0)/3` | 0 |
| D | `E_N = D0/3 − 2δ`, `δ = C − (2/3)(n−3−D0)` | 0 |

**2.2 The key ratio |E_N|/D0 and |δ|/D0:**

| dataset | rows | max \|E_N\|/D0 (at N) | max \|δ\|/D0 (at N) | δ<0 fraction |
|---|---|---|---|---|
| N ≤ 2·10^5 (exact) | 99,983 | **33.833** (57,264) | **17.083** (57,264) | 18.24% |
| [1e7, 1e7+2^20) (exact) | 524,288 | **2.113** (10,956,156) | **1.223** (10,956,156) | 0.19% |
| samples to 2^31 | 12,177 | **1.229** (14,456,448) | **0.781** (14,456,448) | 0% |

* The small-N blowup is a **tiny-D0 artifact**, not a conjecture violation at scale: the
  argmax N = 57,264 has `D0 = 4, ties = 2, n = 1520, E_N = −135.33` — a *single* tie pair,
  so `|E_N|/D0 = 33.8` is `|E_N|/4`. Every top-12 blowup row has `D0 ∈ {2,4}` (one tie pair).
* For **large N the ratio is bounded and shrinking**: octave-by-octave sup of
  `|E_N|/D0` = 2.113 (2^24) → 1.133 (2^25) → 0.84 (2^26) → 0.92 (2^27) → 0.84 (2^28) →
  0.81 (2^29) → 0.77 (2^30) → 0.77 (2^31). The exact 1e7 window pins the true sup there at
  **2.11**; the sparse samples only bound it from above by 1.23.

**2.3 The `|E_N| ≤ D0·(log N)^c` test (implied constant 1):**

| c | max \|E_N\|/(D0·log^c N), N ≤ 2e5 | max \|E_N\|/(D0·log^c N), N ∈ [1e7,1e7+2^20) |
|---|---|---|
| 0.0 | 23.17 (22,038) | 2.045 (10,802,724) |
| 0.5 | 7.33 (22,038) | 0.508 (10,802,724) |
| 1.0 | 3.09 (57,264) | 0.126 (10,802,724) |
| 1.5 | 0.933 (57,264) | 0.031 (10,802,724) |

Reading: **there is no small universal `c` with constant 1 holding for *all* N** (small N
violates by up to 23× at c=0, 3× at c=1). Asymptotically the check passes with room: at
N ≈ 1e7, `|E_N| ≤ 2.05·D0` (c=0) or `|E_N| ≤ 0.126·D0·log N` (c=1). **The conjecture is
asymptotic; it is not a uniform-in-N bound.**

**2.4 The sharpened law (the real content):**

```
         mean δ/D0    median δ/D0    mean E_N/D0    median E_N/D0
small N≤2e5:   0.339       0.290         −0.344        −0.248
exhaust 1e7:   0.303       0.285         −0.273        −0.237
samples 2^31:  0.309       0.290         −0.284        −0.246
```
Per-octave mean `δ/D0` (combined, 524k+12k rows): 0.3030 → 0.3049 → 0.3040 → 0.3072 →
0.3066 → 0.3077 → 0.3086 → 0.3095 (bitlength 24→31). Stable ≈ **0.30**, *not* 1/3, *not* 0.
Hence the corrected leading behaviour is
**`δ = C − C_exch = (+0.30 ± o(1))·D0`**,  equivalently  **`E_N = (−0.27 ± o(1))·D0`**.

Sign-convention check (is `E_N` closer to `+D0/3` or `−D0/3`?):
* small N: 65.3% closer to `−D0/3`;  exhaust 1e7: 90.4%;  samples to 2^31: **99.97%**.
* `δ > 0` (i.e. `C > C_exch`, ties *inflate* the turning count) for 99.81% of the exact
  1e7 window and 100% of samples to 2^31 — a strong empirical bias, though not a theorem
  (978/524,288 exceptions in the 1e7 window, e.g. N = 10,337,544 has `δ = −335`).

---

## 3. Task 2 — EXACT IDENTITY HUNT

**Exact identity (delivered, machine-verified 0 violations):**

> **E_N = D0/3 − 2δ,   δ := C − C_exch,   C_exch = (2/3)(n−3−D0).**   (Form D = Form A)

This is the conjecture-native form: `E_N = D0/3 + (4/3)(n−3−D0) − 2C`. Expanding over the
4 non-tie window types `(A_i,A_{i+1})` gives the explicit-coefficient sum:

> **E_N = D0/3 + (4/3)·N_same − (2/3)·C**  where `N_same = #(++ , −−)` non-tie same-sign windows.
> Equivalently **E_N = D0/3 + Σ_{non-tie i} (A_i A_{i+1} + 1/3)**, coefficients
> `+4/3` on `(++,−−)`, `−2/3` on `(+−,−+)` turnings, `+1/3` on `D0` (tie windows), `0` on `B,T1,T0`.

The tie-structure form (coefficients on D0, T1, T0, B explicitly):

> **E_N = (4/3)·D0 + B − 2·T1 − T0 − 4·(m − m_exch),   m_exch = (n−3−D0)/3.**   (Form B = J1)

**Sign convention resolved.** In the requested form `E_N = α·D0 + β·T1 + γ·T0 + δ_B·B + (rest)`
the exchangeable coefficient is **`α = +1/3`**, not `−1/3`. The candidate
"`E_N = −D0/3 + (boundary terms)`" is **not an exact identity**: `E_N + D0/3 = 2(D0/3 − δ)`
depends on `δ` (the turning deficit), which is genuine non-tie content — it is *small*
(`≈ +0.067·D0`, since `δ ≈ 0.30·D0 < D0/3`) only because `δ ≈ D0/3` empirically, and that
residual is not a function of `(B,T1,T0)`.
Numerically at the anchors (`E_N/D0`, vs candidate `−1/3`): 2^16 = −0.125, 1e5 = −0.823,
2^18 = −0.468, 2^20 = **−0.319**, 2^22 = −0.177, 1e7 = +0.090 — it is the *mean* `≈ −0.27`
that is stable, not the single-N value.

**Does either wall become provable from tie counts alone? NO (definitive).**
Substituting the exact identity into the walls (route1 Thm 4 / h23scan exact integer form):

> U-wall `E_N ≥ −4n/15 − 1 − W`  ⟺  `δ ≤ 2n/15 + (1+W+D0/3)/2`
> L-wall `E_N ≤  8n/15 − 1 − W`  ⟺  `δ ≥ −4n/15 + (1+W+D0/3)/2`

So the wall is a window on `δ` of width `2n/5`. The tie counts `(D0, T1, T0, B)` determine
`C_exch` and `W` (hence the window *position*) but **not** `δ` (hence not `C`, not `m`, not
`S`, not `E_N`). Explicit certificate of non-determinism with identical tie data
`D0 = T1 = T0 = 0`: the alternating sign sequence has `C = n−3`, `δ = (n−3)/3`; the
single-turn sequence has `C = 1`, `δ = 1 − (2/3)(n−3)`. Both are tie-free; `δ` differs by
`Θ(n)`. This is route1 Thm A/B restated in `δ`-coordinates. **The tie-decomposition reduces
the wall to `δ = o(n)` exactly, and `δ` is the genuine level-2 (joint-gap-law) sign
autocorrelation — not a function of tie counts.** No tie-count bound can close either wall.

---

## 4. Task 3 — VERDICT

1. **Conjecture empirically TRUE at scale, in sharpened sign-corrected form.**
   `E_N = O(D0)` holds for large N with `|E_N|/D0 ≤ 2.11` (exact, N∈[1e7,1e7+2^20)) and the
   sup decreasing to ≈ 0.77 by 2^31; `|δ|/D0 ≤ 1.22` (1e7) / 0.78 (2^31). With c=1 the
   constants drop below 1 (`|E_N| ≤ 0.126·D0·log N` at 1e7). It is **not** uniform in N:
   small-N `|E_N|/D0` reaches 33.8 (single-tie `D0=4` cases).
2. **Exact identity FOUND**: `E_N = D0/3 − 2δ`, `δ = C − C_exch` (Forms A/B/D/J1, 0 violations).
   The exchangeable coefficient on `D0` is `+1/3`; the "candidate `E_N = −D0/3 + boundary`"
   is refuted as an *identity* (its residual `2(D0/3−δ)` is non-tie content, not boundary).
3. **Sharpened law**: `δ = C − C_exch ≈ +0.30·D0` (stable 0.303→0.310 across octaves 2^24→2^31,
   **not** 1/3), hence `E_N ≈ −0.27·D0`; `δ > 0` for ≥99.8% of large N. This is strictly
   stronger and sign-correct versus the stated `E_N = D0/3 + O(D0)`.
4. **What the tie-decomposition reduces the wall to**: `E_N = D0/3 − 2δ` is exact, and both
   walls become the single window `δ ∈ [−4n/15, 2n/15] + (1+W+D0/3)/2` on the turning
   deficit. `δ = o(n)` (the VCSC content) sits ~10× inside this window. But `δ` is **not**
   controlled by `(D0, T1, T0, B)`: tie-count bounds alone fix the window, never `δ`. The
   wall does **not** reduce to tie-count bounds; `δ` is the genuine level-2 sign-correlation.

---

## 5. Files

* `vcsc_analysis.py` — loads all six datasets, verifies I3/I11/J1/A/B/D exactly, computes
  `|E_N|/D0`, `|δ|/D0`, `|E_N − D0/3|/D0`, effective `K_c`, and the sign-convention census.
* `vcsc_followup.py` — distribution of `δ/D0` & `E_N/D0` (min/p25/med/p75/max/mean), the
  small-N blowup table, and per-octave sup/mean trends.
* `REPORT.md` — this report.
Run with `py -3 <file>` (pure Python 3.13, no numpy).
