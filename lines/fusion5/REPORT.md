# Fusion ⑤ — the conditional full spectrum (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\fusion5`. Delegated by `lead`. **No submission.**
Reads `..\MISSION.md` (§59 Beurling, §104 glue), `..\glue\README.md` (HpeInput → hpeStatement,
the three per-round inputs, kernel-checked), `..\l2prob\REPORT.md` (exchangeable values at every
layer), `..\prob\REPORT.md` (Doob `E_N = M_n + A_n`; drift `A_n = o(n) ⟺ level-2`),
`..\mvbridge\REPORT.md` (L-wall `5m ≥ n` from `mv_rep_lower` + structural gates),
`..\FINAL_STATUS.md` (§1 frozen statement, §2.5 Thm 4, §5.15 Beurling/MV).

---

## 0. Verdict up front

**The strongest conditional theorem the campaign can state is:**

> **order-2 exchangeability at every round + (MV on the L-side) ⟹ the desk claim,**
> with every constant explicit. The assumption **is** the per-round level-2 statement;
> the theorem is the campaign's canonical conditional form — the direct per-round
> upgrade of **Beurling Thm A** (which is single-round and model-level).

All constants below are machine-checked. The one honest correction to the brief's
margin framing: the binding margin is the **upper** wall margin `n_t/15`, not the lower
`2n_t/15` the brief quotes (§2).

---

## 1. Notation and the frozen claim (verbatim)

`N` even; `k = 1 + ⌊log₂N⌋`; `G(N) = {p ∈ [3, N−3] : p, N−p prime}`; `S_0 = G(N)`;
`S_{t+1} = step(S_t)` (keep left endpoints of strict interior peaks, one shot per round);
`n_t = |S_t|`; `m_t = |S_{t+1}| = #{strict peaks of the gap list of S_t}`;
`b_t = #distance-2 peak pairs`; `E_t = Σ(ℓ−3)₊ over non-peak runs`; sign autocorrelation
`S_t = Σ A_i A_{i+1}`; centered deviation `E_N^{(t)} := S_t + (n_t−3)/3`.

**Frozen statement** (`hpeStatement`, kernel-checked in `HpeGlue.lean`):

> ∃ N₀ ≥ 32, ∀ even N ≥ N₀, ∀ t < k/5 :
> **0 < n_t  ∧  n_t ≤ 5 m_t  ∧  5 m_t ≤ 2 n_t**   (i.e. `n_t/5 ≤ m_t ≤ 2n_t/5`, non-empty).

Single-round dictionary (Thm 4, §2.5 FINAL_STATUS): `5m ≤ 2n ⟺ S ≥ −3n/5 − W ⟺ E_N ≥ −(4n/15+1+W)`;
`5m ≥ n ⟺ S ≤ n/5 − W ⟺ E_N ≤ 8n/15 − 1 − W`. Tie-free: `E_N = (4/3)(n−3) − 4m`, so
`E_N = o(n) ⟺ m = n/3 + o(n)`.

---

## 2. Task 1 — the conditional theorem, all constants explicit

**Assumption (L2-per-round).** There is `ε = 1/15 − η` (any `η > 0`) and `N₀ ≥ 32` such that,
for every even `N ≥ N₀` and every round `0 ≤ t < k/5`:

- **(A) order-2 exchangeability at round t:**  `|m_t − n_t/3| ≤ ε·n_t`
  (peak fraction `m_t/n_t ∈ [1/3 − ε, 1/3 + ε]`), where the realized deviation is controlled
  by the Eulerian fluctuation `Var[m_t] = 2n_t/45` (sd = `0.2108·√n_t`, Beurling Thm A), so the
  ε-window absorbs the fluctuation once `n_t ≥ 2/(45ε²)` (= **10** at 1σ for ε = 1/15);
- **(B) non-emptiness / survival:** `n_t > 0`.

**Conclusion.** Then the desk claim holds: `0 < n_t ∧ n_t ≤ 5m_t ∧ 5m_t ≤ 2n_t` for all `t < k/5`.

**Margins, explicit** (verified `2/5−1/3 = 1/15 = 0.0667`, `1/3−1/5 = 2/15 = 0.1333`,
`√(2/45) = 0.2108`):

| frame | center | walls | upper margin | lower margin | binding |
|---|---|---|---|---|---|
| m-fraction | `m_t/n_t = 1/3` | `[1/5, 2/5]` | `2/5−1/3 = n_t/15` | `1/3−1/5 = 2n_t/15` | **`n_t/15` (upper)** |
| 5m | `5m_t = 5n_t/3` | `[n_t, 2n_t]` | `2n_t−5n_t/3 = n_t/3` | `5n_t/3−n_t = 2n_t/3` | **`n_t/3` (upper)** |

With `ε = 1/15 − η`, the surviving margins are `5η·n_t` (upper) and `n_t/3 + 5η·n_t` (lower).
The fluctuation `±5ε·n_t` (equivalently `±O(n_t^{3/4})`) is `o(margin)`: `n_t/3 > C·n_t^{3/4}
⟺ n_t > (3C)⁴`.

**Correction to the brief's framing.** The brief quotes "the margin `n_t/3 − n_t/5 = 2n_t/15`
vs fluctuation `O(n_t^{3/4})`". That `2n_t/15` is the **lower** margin; because `2/5` is nearer
`1/3` than `1/5` is, the **binding** margin is the **upper** one `n_t/15 = 0.0667 n_t`. Both are
`Θ(n_t) ≫ O(n_t^{3/4})`, so either closes; the honest binding constant is `n_t/15`.

**`N₀(ε)`, explicit existence.** The fluctuation must be below the margin at the *final* round.
Since `n_{t+1} = m_t ≈ n_t/3`, `n_{t_max} ≈ n₀·3^{−k/5} = n₀·N^{−(log₂3)/5} = n₀·N^{−0.31699}`
(`(log₂3)/5 = 0.31699`). With `n₀ = r(N) ≈ C₂·N/log²N` (`C₂ = 0.66016`), we get
`n_{t_max} ≈ C₂·N^{0.683}/log²N → ∞`, so `n_{t_max} ≥ (3C)⁴` (and `≥ 10`) holds for all
`N ≥ N₀(ε)`. `N₀(ε)` is explicit once the `O(n^{3/4})` constant `C` is fixed.

---

## 3. Task 2 — round-propagation: trivially closed because per-round

Under the assumption, each round's `S_{t+1} = step(S_t)` retains the needed bounds **for free**,
because assumption (A) is asserted at *every* `t < k/5` — the exchangeability bound is applied to
`S_t` whatever `S_t` is, and delivers the walls at that round directly (no `b ≤ n/15` /
`E ≤ n/5 − 6` detour; `m_t = n_t/3 + o(n_t)` already lands inside `[n_t/5, 2n_t/5]`).

This is exactly the lesson of `hpe-propagation`/`contract`: the per-round clauses do **not**
propagate from `t = 0` (F4/F46 witness families; 352 of 375 round-0-valid chains fail round 1).
So a conditional theorem with any content **must** state the assumption at every round — which is
what `HpeInput` already does (clauses 2–3 at every `t < (1+log₂N)/5`), and what Fusion ⑤ makes
cleaner. The "real content" is therefore (i) the margins at every round (§2 table) and (ii) the
**round count** `t_max = ⌈k/5⌉ − 1 ≈ (log₂N)/5` (≈ 5 rounds at `N = 2²⁰`), across which the
survival clause `n_t > 0` must hold — automatic under the exponential decay `n_t ≈ n₀/3^t`
(§2 horizon check).

---

## 4. Task 3 — the cleanest statement + honest note

> **Fusion ⑤ (canonical conditional form).** IF for every even `N ≥ N₀` and every round
> `0 ≤ t < k/5` the gap order of `S_t = stepᵗG(N)` is order-2 exchangeable
> (`m_t = n_t/3 + O(n_t^{3/4})`, peak fraction `∈ [1/3−ε, 1/3+ε]`, `ε = 1/15−η`) **AND** the
> chain is non-empty (`n_t > 0`), **THEN** the desk claim holds: `0 < n_t`, `n_t ≤ 5m_t`,
> `5m_t ≤ 2n_t` for all `t < k/5`.
> On the **L-side alone**, exchangeability may be replaced by the MV+structural input
> (`mv_rep_lower` + `HLwallSqrt2`) at `t = 0` — the L-wall closes **without** level-2.

**Honest note (the assumption IS the per-round level-2 statement).** By Thm 4 (§2.5),

> `m_t = n_t/3 + o(n_t)` ⟺ `E_N^{(t)} = o(n_t)` ⟺ (Doob, §5) `A_n^{(t)} = o(n_t)`
> ⟺ `p_t → 1/2` ⟺ conditional exchangeability ⟺ level-2 (GCH / H2.3 / S-FLUC),

and the four exchangeable values (`m = n/3`, `b = 2n/15`, `c = n/5`, `S = −n/3`, all
`N mod 3`-independent, l2prob §1) are equivalent statements of it. So "order-2 exchangeability
at every round" is the wall H2.3 relocated to per-round form — **not a weakening, not a new
unconditional input**. Fusion ⑤ is therefore the campaign's canonical conditional form: the
direct per-round upgrade of **Beurling Thm A** (`E[m] = (n−3)/3`, `Var[m] = 2n/45`, Chebyshev
⟹ `5m = 5n/3 ± O(n^{3/4}) ∈ [n, 2n]`, single round, model-level) to the realized chain at every
round, folded with the `t`-max.

**Asymmetry (Beurling Thm B + mvbridge).** level-2 is load-bearing **only for the U-wall**
(anti-alternation). The L-wall closes at `t = 0` **without** level-2 via span law L1+L2 +
`mv_rep_lower` (`mvbridge`, kernel-checked: `5m ≥ n`, single named analytic input
`r(N) ≥ ¼·N/log²N`, closure at `N ≥ 10¹⁴`). The per-round L-clause (`5E_t + 30 ≤ n_t`) at `t > 0`
remains an assumption absent a propagation theorem. `HpeInput`'s U-clause `15·b_t ≤ n_t` is
strictly *stronger* than exchangeability's content — indeed `b = 2n_t/15` under exchangeability
makes `15b_t = 2n_t > n_t`, so exchangeability delivers `5m_t ≤ 2n_t` **directly** (via
`m_t = n_t/3`), bypassing the false `b ≤ n/15` route (l2prob §0: `b/n = 0.1366 > 0.0667`).

---

## 5. Task 4 — the drift language (prob)

> **drift `A_n^{(t)} = o(n_t)` for every round `t < k/5` ⟹ the desk claim.**

`A_n^{(t)}` is the Doob compensator of `E_N^{(t)}` in the decomposition `E_N^{(t)} = M_n^{(t)} + A_n^{(t)}`
(`M_n^{(t)} = O(√n_t)` **unconditionally**, Azuma — the fluctuation is free;
`A_n^{(t)} = Σ_i [A_{i−1}(2p_i−1) + 1/3]` is the predictable drift). Equivalently:

> **`p_t^{(t)} → 1/2` (weighted mean) at every round ⟹ the desk claim,**

since `A_n^{(t)} = o(n_t) ⟺ p_t → 1/2 ⟺ conditional exchangeability ⟺ level-2` (prob §2.3).

---

## 6. Constants table (machine-verified)

| constant | value | source |
|---|---|---|
| U-wall margin (m-fraction) | `1/15 = 0.06667` | computed |
| L-wall margin (m-fraction) | `2/15 = 0.13333` | computed |
| Eulerian sd of m | `√(2n/45) = 0.2108·√n` | Beurling Thm A |
| ε for both walls | `ε ≤ 1/15 − η` | computed |
| n for 1σ inside ε=1/15 | `2/(45ε²) = 10` | computed |
| per-round decay exponent | `(log₂3)/5 = 0.31699` | computed |
| exchangeable values | `m=n/3, b=2n/15, c=n/5, S=−n/3, 4-gap 5/12, 10-gap 0.0278` | l2prob §1 |
| `E_N` window | `[−4n/15−O(W), 8n/15−O(W)]` | Thm 4 / FINAL_STATUS §1 |
| MV input | `r(N) ≥ ¼·N/log²N`, closure `N ≥ 10¹⁴` | mvbridge |
| HLwallSqrt2 | `E ≤ √(4·span) − 16 + C₀`, `C₀ = 7` | mvbridge |
| round count | `t_max = ⌈k/5⌉ − 1 ≈ (log₂N)/5` | FINAL_STATUS §1 |

## 7. Files

- `REPORT.md` — this report (deliverable). No code; the conditional theorem assembles existing
  kernel-checked/engine-certified modules (`HpeGlue.lean`, `PeakReductions.lean`, `MVBridge.lean`,
  Beurling classification).
