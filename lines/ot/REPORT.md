# hpe-ot — optimal-transport distance from exchangeability (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\ot`. Delegated by `lead`. No submission.
Exact numerics (numpy bit-sieve to 2^27; OT solved exactly via LP `scipy.optimize.linprog` highs).
Reads `MISSION.md`, `xdis/REPORT.md`, `census3/ref.py` (conventions verbatim).

---

## 0. Verdict up front

1. **The right OT setup** compares the empirical measure of length-k **sign words**
   (`A_i = sgn(g_i − g_{i−1}) ∈ {+,−,0}`) of the real `G(N)` chain to the **Eulerian
   (exchangeable) descent-word distribution** of a uniform permutation, with the
   **earth-mover cost = adjacent-pattern (Hamming / path) metric** on the ordered alphabet
   `− < 0 < +`. Ties (`d_i = 0`, ~1–2% of positions, a discreteness artifact absorbed exactly
   by the `M = m + W` identity) are **dropped** for the primary `{+,−}` analysis; the
   palindrome antisymmetry `A_j = −A_{n−1−j}` is already built into the model (the Eulerian
   word is flip-reverse symmetric), so it does **not** contaminate the distance.

2. **The distance does NOT decay like 1/√n.** Full-range fitted exponent
   `α ≈ 0.28–0.37` (k=2..6), strictly below 1/2; the large-n tail (`n ≥ 4.3×10^4`) fits
   `α ≈ 0.08–0.19` with `R² ≈ 0.04–0.20` — i.e. a **plateau**, not a fluctuation floor.
   `W1·√n` *grows* (≈0.5→≈5 for k=2) over `n = 870 → 567k`, the signature `α < 1/2`.

3. **There is a detectable deterministic (level-2) structure**, but it is **small**:
   `m/n` sits persistently at **0.3304** (7.3σ below the exchangeable 1/3); the tie-free peak
   fraction is **0.338–0.343** (above 1/3). The OT distance plateaus at
   `W1 ≈ 0.005 (k=2), 0.0065 (k=3), 0.010 (k=4), 0.012 (k=5)`.

4. **Benchmark (Θ(1)) confirms the scale separation.** `W1(real, alternation) ≈ 0.55–0.58`,
   `W1(real, ramp) = 1.5`, `W1(real, flat) = 3.0` (k=3) — **60–250× larger** than the
   exchangeable distance. The real chain sits ≈100× closer to exchangeable than to any
   adversarial template.

5. **Provable-bound assessment: none below level-2.** `W1 → 0` ⟺ asymptotic exchangeability of
   the order statistic ⟺ level-2 gap independence ⟺ GCH/H2.3. No level-1 or unconditional bound
   exists; the minimal provable distance bound is "none below level-2", exactly the campaign's
   expectation. OT's value is a **clean quantitative target** — the concrete number
   `W1^{(k)} ≈ 0.005–0.012` is what a GCH-level proof must force to zero.

---

## 1. OT setup (definitions)

- **Chain**: `G(N) = {p : p, N−p odd prime}`, sorted `s_1<…<s_n`, `n=|G(N)|` even.
- **Sign word**: gaps `g_i = s_{i+1}−s_i`; curvature `d_i = g_i−g_{i−1}`; `A_i = sgn(d_i)`.
  Length `n−2`. Antisymmetric `A_j = −A_{n−1−j}` (palindrome exact).
- **Patterns**: length-k subwords of `A`, over `{+,−}` (ties dropped) — the order statistic of
  the *distinct* gaps. k = 2,3,4,5,6.
- **Model**: Eulerian descent-word distribution `P_E^{(k)}(w) = #{σ∈S_{k+1}: desc(σ)=w}/(k+1)!`,
  computed exactly by enumeration. (`P_E^{(2)} = (1/6,1/3,1/3,1/6)` for `++,+−,−+,−−`.)
- **Cost**: `cost(w,w′) = Σ_j |emb(w_j)−emb(w′_j)|` with `emb(−)=0, emb(0)=1, emb(+)=2`
  (= adjacent-pattern / Hamming distance; `−` and `+` are distance 2, `0` adjacent to both).
- **OT**: `W1(μ,ν) = min_coupling E[cost]`, solved exactly by linear programming (transportation
  polytope), no approximation. Sanity: `W1(P_E,P_E)=0`, `W1(δ,δ)=0`.

## 2. Main table (N = 2^16 … 2^27; alphabet {+,−})

| N | n | m/n | E_N/n | ties% | W1 k=2 | W1 k=3 | W1 k=4 | W1 k=5 |
|---|---|---|---|---|---|---|---|---|
| 2^16 | 870 | 0.32069 | −0.00690 | 2.76 | 0.01542 | 0.02989 | 0.05830 | 0.07738 |
| 2^17 | 1498 | 0.34045 | −0.05118 | 1.87 | 0.03340 | 0.03456 | 0.06871 | 0.09012 |
| 2^18 | 2628 | 0.32991 | −0.02207 | 2.44 | 0.01939 | 0.02083 | 0.05205 | 0.06991 |
| 2^19 | 4734 | 0.32932 | −0.01521 | 2.62 | 0.01686 | 0.02667 | 0.04484 | 0.05266 |
| 2^20 | 8478 | 0.32921 | −0.01250 | 2.01 | 0.01449 | 0.01903 | 0.02951 | 0.03883 |
| 2^21 | 14942 | 0.33349 | −0.02137 | 1.39 | 0.01604 | 0.01755 | 0.03214 | 0.03612 |
| 2^22 | 27410 | 0.32948 | −0.00501 | 1.43 | 0.00677 | 0.00815 | 0.01382 | 0.01933 |
| 2^23 | 49856 | 0.33121 | −0.00657 | 1.17 | 0.00693 | 0.00923 | 0.01388 | 0.01804 |
| 2^24 | 91492 | 0.33048 | −0.00598 | 1.20 | 0.00683 | 0.00886 | 0.01366 | 0.01925 |
| 2^25 | 166934 | 0.32966 | −0.00095 | 1.12 | 0.00454 | 0.00550 | 0.00907 | 0.01100 |
| 2^26 | 307700 | 0.33005 | −0.00213 | 1.03 | 0.00428 | 0.00458 | 0.00856 | 0.01031 |
| 2^27 | 567492 | 0.33119 | −0.00509 | 0.95 | 0.00565 | 0.00689 | 0.01131 | 0.01298 |

Anchor cross-check: `N=2^20` gives `S = −2931`, matching the cotscan anchor (`n=8478 S=−2931`)
exactly; `m/n = 0.3292` matches the desk's "0.329".

## 3. Scaling of the distance

**Full-range fit `log W1 = log C − α log n`:**

| k | α | R² |
|---|---|---|
| 2 | 0.280 | 0.816 |
| 3 | 0.308 | 0.889 |
| 4 | 0.343 | 0.908 |
| 5 | 0.355 | 0.936 |
| 6 | 0.366 | 0.937 |

`α < 1/2` in every column. **`W1·√n` is not constant — it grows** (k=2: 0.455→4.259; k=3:
0.882→5.191 over `n=870→567k`), the decisive signature that the distance is **larger** than the
CLT `1/√n` floor.

**Large-n tail (n ≥ 4.3×10^4, 23 dense points):** `α ≈ 0.08 (k=2), 0.11 (k=3), 0.14 (k=4),
0.19 (k=5)` with `R² = 0.04–0.20` — i.e. **no significant decay**: the distance has **plateaued**
at `≈ 0.005 (k=2), 0.0065 (k=3), 0.010 (k=4), 0.012 (k=5)`.

**Persistent bias (the plateau's content):** over the large-n region, `m/n = 0.33044 ± 0.00040`,
a **−0.00289 = 7.3σ** deviation from 1/3. Tie-free peak fraction `m/(non-tie pairs)` is
`0.3376–0.3428` (above 1/3): the raw `m/n ≈ 0.330` = a **+0.007 tie-free peak excess** (slightly
*more* alternation/peaks than i.i.d. — the level-2 / mod-3 signal) **diluted** by the ~2% tie
floor down to `0.330`.

## 4. Adversarial benchmark (Θ(1))

`W1(real, template)` vs `W1(real, exchangeable)`, k=3 / k=5 (alphabet `{+,−}`; `flat` is the
all-tie word, shown only for `{+,−,0}`):

| N | exch (k3) | altern (k3) | ramp (k3) | exch (k5) | altern (k5) | ramp (k5) |
|---|---|---|---|---|---|---|
| 2^16 | 0.0299 | 0.5534 | 1.5000 | 0.0774 | 1.2643 | 2.5000 |
| 2^20 | 0.0190 | 0.5643 | 1.5000 | 0.0388 | 1.2994 | 2.5000 |
| 2^24 | 0.0089 | 0.5745 | 1.5000 | 0.0192 | 1.3180 | 2.5000 |
| 2^27 | 0.0069 | 0.5764 | 1.5000 | 0.0130 | 1.3279 | 2.5000 |

`flat` (all-tie, `{+,−,0}`): `W1 = 3.0 (k=3), 5.0 (k=5)` — the maximal distance. Reference
`W1(Eulerian, template)`: alternation 0.583, ramp 1.5, flat 3.0 (k=3). **Ratio
adversarial/exchangeable ≈ 60–250×** — clean separation of scales.

## 5. What this quantifies, and the provable bound

- **The distance is the "amount of level-2 structure"**: the `W1^{(k)}` between the empirical
  order-pattern law and the exchangeable (Eulerian) law. A `1/√n` decay ⟺ exchangeable to second
  order (wall = pure fluctuation); a plateau ⟺ deterministic structure.
- **Measured: larger than `1/√n`** (α ≈ 0.28–0.37 full-range, plateau α ≈ 0.1 at large n). The
  real `G(N)` carries a **small but detectable** level-2 deviation: `m/n ≈ 0.3304 ≠ 1/3`
  (7.3σ), `W1 ≈ 0.005–0.012`. This is *not* Θ(1) (vs benchmark 0.55–3.0), so the wall's weak
  form (`5m ∈ [n,2n]`, `E_N ∈ [−(4/15)n,(8/15)n]`) holds with wide margin; but the **strong**
  form `E_N = o(n)` ⟺ exact exchangeability is **not** empirically realized — the deviation is a
  slow-decaying (or persistent) bias, not a `1/√n` fluctuation.
- **Provable bound: none below level-2.** Any `W1 → 0` proof forces the order statistic to be
  asymptotically exchangeable, which is precisely level-2 gap independence = GCH/H2.3 (the
  campaign's single open input). OT re-packages the wall as a *metric* statement — "prove
  `W1^{(k)} ≤ f(n) → 0`" — but the minimal such `f` is reachable **only** through level-2, so the
  minimal provable distance bound is **none below level-2**. The OT handle is a **sharpened
  quantitative target**, not a new route around the wall.

## Files

- `ot_analysis.py` — main computation (sieve, sign word, exact Eulerian law, exact LP-W1,
  templates). Reproducible: `python ot_analysis.py`.
- `ot_dense.py` — dense large-n sweep + large-n fit + tie-free peak fraction.
- `ot_rows.json` — raw per-N rows and fit.
