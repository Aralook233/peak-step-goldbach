# Cross-consistency & Acceptance Audit — L-goldbach-hpe18v-peaks

**Scope:** F:\GoldBach\hpe_work (paper bundle + MISSION.md + FINAL_STATUS.md + Lean corpus).
**Auditor:** hpe-table (subagent of lead). **Date:** 2026-12-26.
**Sources read in full:** `paper/main_en.tex` (1485 ln), `paper/main_cn.tex` (1266 ln),
`paper/README.md`, `MISSION.md` (104 ln), `FINAL_STATUS.md` (574 ln), plus grep across all
`*.lean` (100+ files) and 30+ sub-reports for constant provenance.

---

# AUDIT 1 — TABLEWARE (formal-system cross-consistency)

## 1.1 Constant cross-consistency table

Legend: **EN** = main_en.tex, **CN** = main_cn.tex, **RD** = paper/README.md,
**MI** = MISSION.md, **FS** = FINAL_STATUS.md, **TS** = desk task statement.
✅ = identical everywhere it appears · ⚠️ = mismatch · ➖ = absent (no occurrence).

| Constant (task list) | EN | CN | RD | MI | FS | TS | Verdict |
|---|---|---|---|---|---|---|---|
| ε_U = **0.1231** | 0.1231 | 0.1231 | 0.1231 | 0.1231 (×2), 0.123 (×1) | **0.123 (×5)** | 0.1231 | ⚠️ **MISMATCH** |
| E_N ≥ **−(4n/15+O(W))** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✅ |
| E ≤ **√(4·span)−16** | ✓ | ✓ | ✓ | ✓ (line 62/63) | **➖ (says √(2·span)−10)** | — | ⚠️ **STALE** |
| min-mean **−2/3** | ✓ | ✓ | ✓ | ✓ | **➖** | — | ➖ in FS |
| primorial **20/122/152/1262** | ✓ | ✓ | ✓ | — | **46/122/164/1262** (different table) | — | ⚠️ **two tables** |
| S_free **3 / 35/8 / 8.311357 / 9.625136** | ✓ | ✓ | ✓ | ✓ (line 38) | **➖** | — | ➖ in FS |
| S_refl ≈ **2.403**log²Q (Selberg 0.379, 6.34×) | ✓ | ✓ | ✓ | ✓ (line 37) | **➖** | — | ➖ in FS |
| E[m]=(n−3)/3, Var=2(n+1)/45 | ✓ | ✓ | ✓ | ✓ (line 37) | ✓ (line 129, once) | — | ✅ (partial) |
| E_N/n = **−0.5** (planted CRT) | ✓ | ✓ | ✓ | ✓ (line 37) | **➖** | — | ➖ in FS |
| anchor N=2²⁰: n=8478, m=2791, S=−2931, D=930, q=1861, W=245, D0=332 | ✓ | ✓ | ✓ | — | ✓ | ✓ | ✅ **fully consistent** |
| margins 5.2×/19×, 4·SDD 1.48× | ✓ | ✓ | ✓ | ✓ | ✓ | — | ✅ |
| N0 = **31625**, census = **302** | ✓ | ✓ | ✓ | ✓ (line 41) | ✓ (§4.1) | — | ✅ |
| t-range **<(1+log₂N)/5** | floor `k=1+⌊log₂N⌋` | floor | floor | — | floor | **real log₂** | ⚠️ **see 1.3** |

### Detailed findings

**F1 — ε_U = 0.1231 vs 0.123 (genuine mismatch).**
- Authoritative source: `dpp/REPORT.md` line 74 — `ε_U = 0.6 + 0.0289 − 0.2808 − 0.2250 = 0.1231`;
  `rephase/REPORT.md` line 106 — `ε ≤ 0.348 − 0.225 = 0.123` (truncated).
- Paper (EN lines 80, 493, 680, 682, 1258, 1287, 1397; CN mirror) and MISSION (lines 54, 59) and
  `dpp`, `fqlift`, `burgess`, `kuznetsov` all use **0.1231**.
- **FINAL_STATUS.md** (lines 386, 399, 400, 486, 487) and `rephase/REPORT.md` use **0.123**.
- MISSION is internally split: lines 54 & 59 say 0.1231, line 70 says 0.123.
- **Consequence:** paper/README line 110 claims the constant table is "与 FINAL_STATUS 逐字一致"
  (word-for-word identical to FINAL_STATUS) — **false for ε_U**.

**F2 — Lower-wall E bound: √(4·span)−16 vs √(2·span)−10 (stale constant).**
- `h1sharp/ResidualSharp.lean` (docstring, lines 8–11) explicitly states: *"the uniform
  `E ≤ √(2·span)−10+O(log span)` is FALSE; the residual two-peak middle tie-free V family forces
  the constant **√2** instead"*, and proves `(2ℓ+L)² ≤ 4·span`.
- `knapsack/lean4/LowerWallSqrt2.lean` proves `twoPeak_E_le_sqrt4_sub16` (`E ≤ Nat.sqrt(4·span)−16+C₀`,
  C₀≥7) and the extremizer `middleV_E_le_sqrt4_sub16` (`E ≤ Nat.sqrt(4·span)−16+1`).
- Paper (EN §7.3 line 1319; CN; RD line 116) and MISSION (lines 62, 63) use **√(4·span)−16**.
- **FINAL_STATUS.md §夜班收尾 (line 539) still states the sharp bound as `E ≤ √(2·span)−10`**
  ("H1 修正形式 + L-conv 已证"), and §3.4/§5.5 carry "HLwall = E ≤ √(2·span)+C" as the sharp target.
  Both are the **falsified** form per h1sharp. FINAL_STATUS was never updated with the √2 correction.

**F3 — Primorial span: 20/122/152/1262 vs 46/122/164/1262 (two different tables, not a typo).**
- `automaton/REPORT.md` §4 and paper §7.2 (constant-alternation ℓ=2, `a=2`, `d=a+b=prim(k+1)`):
  20 (n=8), 122 (n=10), 152 (n=12), 1262 (n=14).
- `knapsack/REPORT.md` lines 42–43 and FINAL_STATUS §5.4 line 304: general "交替 q-regime" min-span
  table 46 (n=8), 122 (n=10), 164 (n=12), 1262 (n=14), 1472, 1702, 1912.
- These are **two distinct objects** (constant two-gap alternation vs general alternating q-regime);
  they agree at n=10 and n=14 but differ at n=8 (20 vs 46) and n=12 (152 vs 164). The paper contains
  **both** (§7.2 = 20/122/152/1262; §op:dickson = "pure alternation span 164,1262,1472,1702,1912").
  No error, but the README's blanket "与 FINAL_STATUS 逐字一致" claim does not hold for the span table
  (FINAL_STATUS has the q-regime table, not the automaton table).

**F4 — S_free / S_refl / Beurling constants are ABSENT from FINAL_STATUS.md.**
- S_free values (3, 35/8, 8.311357, 9.625136), S_refl≈2.403 & Selberg 0.379 & 6.34×, the Beurling
  classification, and E_N/n=−0.5 all appear in **MISSION** (lines 37–40) and the **paper**, but
  grep confirms **0 occurrences in FINAL_STATUS.md**. FINAL_STATUS ends at §5.14 (第三日收束 2026-12-23)
  and never absorbed the automaton/srate/Beurling "收官" material that MISSION and the paper report.
  The paper README's "常数核对表" therefore cannot be "与 FINAL_STATUS 逐字一致" — its real source is
  MISSION + sub-reports (`srate`, `srefl`, `hpe-beurling`), not FINAL_STATUS.

**F5 — Anchor is fully consistent (the one thing that is truly verbatim everywhere).**
n=8478, m=2791 (m/n=0.3292), S=−2931 (S/n=−0.3457), D=930, q=1861 (=2D+1), W=245, D0=332,
C=5537, ties=170, E_N=−106 reproduced identically in `prime/REPORT.md`, `audit2/AUDIT2.md`,
`cotscan`, `positive`, `lsr`, `dpp`, `wild2b`, `route1`, `xterm`, `compress`. Matches the desk task
anchor exactly.

## 1.2 Lean statement fidelity (spot-check of top-level theorem statements)

| Lean file | Top-level statement | Human claim | Match? |
|---|---|---|---|
| `glue/HpeGlue.lean` | `hpeStatement = ∃N₀≥32, ∀even N≥N₀, ∀t<k/5: 0<|S_t| ∧ |S_t|≤5|S_{t+1}| ∧ 5|S_{t+1}|≤2|S_t|` (k=1+⌊log₂N⌋) | frozen statement | ✅ verbatim |
| `glue/HpeGlue.lean` | `hpe18vPeaks_of_HpeInput : HpeInput → hpeStatement` | conditional reduction | ✅ |
| `glue/HpeGlue.lean` | `HpeInput` per-round: `0<|S_t|, 15·b≤|S_t|, 5·E+30≤|S_t|` | §3.3 per-round clauses | ✅ |
| `prove_a/PeakReduce.lean` | `tiebreak_peak_identity : M = m + W` | tie identity M=m+W | ✅ |
| `prove_a/PeakReduce.lean` | `corU : 2n<5m → ∃p, g(p−1)<g(p)>g(p+1)<g(p+2)>g(p+3)` | CorU 5-gap alternation | ✅ |
| `prove_a/PeakReduce.lean` | `corL`, `tieFree_vshape`, `monotone_run_sqrt_bound` | CorL / run shape / span law | ✅ |
| `prove_c/PeakReductions.lean` | `upper_sufficient` (15b≤n), `lower_sufficient` (5E+30≤n), U/L equiv | U/L exact equivalences | ✅ |
| `knapsack/lean4/LowerWallSqrt2.lean` | `twoPeak_E_le_sqrt4_sub16`, `middleV_E_le_sqrt4_sub16` | "E ≤ √(4·span)−16" | ✅ (finite C₀, see F6) |
| `h1sharp/ResidualSharp.lean` | `twoPeak_span_convex : (2ℓ+L)² ≤ 4·span` | √2 correction | ✅ |
| `altlean/HpeAutomaton.lean` | `alternation_return`, `weight3_mem` (w∈{−2,1,4}), `mean_value_identity`, `crt_step`, `crt_obstruction` | automaton −2/3, period-sum, CRT | ✅ (partial, see F7) |

**F6 — "O(log span)" is loose.** The paper (EN §7.3) writes `E ≤ √(4·span)−16+O(log span)`, but
`LowerWallSqrt2.lean` proves a **finite** additive slack `+C₀` (C₀≥7 for two-peak; C₀=1 for the
extremizer), not `O(log span)`. The `O(log span)` in the paper overstates the Lean result.

**F7 — The automaton / Beurling layer is NOT Lean-kernel-checked.** `HpeAutomaton.lean` formalizes
only the alternation-return, per-edge weight ∈{−2,1,4}, mean-value identity, and CRT obstruction.
**Grep confirms 0 `.lean` files mention `S_free`, `2P/φ`, `srate`, `Beurling`, `E[m]`, `Var`,
`GCH`, `S-FLUC`.** The exact span-rate law S_free(Q)=2P/φ(P), the counting lemma, the bounded-gap
theorem, and the entire Beurling classification (E[m]=(n−3)/3, Var=2(n+1)/45, E_N/n=−0.5) are
**"exact arithmetic" (Python `fractions.Fraction`) / engine-certified / numerical — NOT kernel-checked**.
The paper's "Lean-ready" label (EN §7.6 claim*, line 1099) is accurate only if read as
"specified for future Lean", not "Lean-proven". The Beurling Thm A "kernel-checked at the model layer"
(EN line 1174) refers only to the model-layer S_model=−(n−3)/3 centering, not to E[m]/Var.

## 1.3 Formalization gaps (quantifier / range / constant)

**G1 — t-range: floor vs real log.** Desk task states `∀t < (1+log₂N)/5` (real log₂). The paper
`def:frozen` and Lean `hpeStatement`/`HpeInput` use `k = 1 + ⌊log₂N⌋` (via `Nat.log 2 N`) and
`t < k/5 = (1+⌊log₂N⌋)/5`. For integer t these differ by at most 1 in the allowed t-range, and only
when log₂N is non-integer near a boundary. Minor but real: the frozen statement is (marginally)
weaker than the desk phrasing for non-power-of-2 N. Not material at the N=2²⁰ anchor (log₂ exact).

**G2 — FINAL_STATUS stale on the lower-wall sharp constant (see F2).** This is the largest
single-constant drift: the "final synthesis" file still asserts the falsified `√(2·span)−10`.

## 1.4 Axiom inventory (grep across all 100+ .lean files)

- `^axiom ` = **0**, `^constant ` = **0**, `^opaque ` = **0** (declaration keywords).
- `sorry` / `admit`: every match is inside a **comment/docstring asserting absence**
  ("No sorry/admit/axiom") — 0 real occurrences.
- `axiom`: every match is a `#print axioms <thm>` **probe command** (verification, not declaration) —
  0 real declarations.
- `native_decide` / `bv_decide`: every match is inside a comment asserting absence — 0 real uses.
- Verdict: **clean.** Consistent with the claimed "only propext / Classical.choice / Quot.sound".
  (Grep-level confirmation; I did not re-run Lean 4.36.0.)

---

# AUDIT 2 — CUSTOMER (acceptance criteria)

## 2.1 Do we have a proof of the claim? — **NO.**

The desk claim is: ∃N₀≥32, for ALL even N≥N₀ and ALL t<(1+log₂N)/5: `0<|S_t| ∧ |S_t|≤5|S_{t+1}| ∧
5|S_{t+1}|≤2|S_t|`. This is **not proven**. The reduction terminates in a single open input
**H2.3 / S-FLUC / GCH** (`4·SDD ≥ −0.348n ⟺ E_N ≥ −(4n/15+O(W)) ⟺ H(C) ⟺ δ-window`), which is
open. The upper wall is open (Dickson-level reflected 24-prime (2,10)-alternation). Per-round
propagation (t≥1) is open in both ℤ and F_q[t]. There is also no unbounded failure family (the claim
is neither proven nor refuted).

## 2.2 What we CAN honestly deliver

1. **The reduction chain + six equivalences — kernel-checked (Lean rc=0, standard 3 axioms).**
   step⟺curvature; tie identity M=m+W; CorU/CorL; U/L exact equivalences (b≤n/15, E≤n/5−6);
   S-walls (Thm 4: 5m≤2n ⟺ S≥−3n/5−W, 5m≥n ⟺ S≤n/5−W); cot collapse S=4·SDD+X (Thm 5);
   E_N-wall. Six faces: H2.3 ⟺ H(C) ⟺ H_Re(ε≤0.1231) ⟺ δ-window (exact); TV form (strictly
   sufficient, false); sup-Fourier (falsified).

2. **Negative structural theorems** (each provably insufficient/false): LSR-2 ⊬ H_Re (diagonal sign
   flip −0.4514n); sup-H(ε) false (0.198 @(2,−2), plateau 0.21–0.24); TV false (0.35–0.45);
   sign-blind statistics impossible; per-round propagation impossible without global input
   (witness n=31; 603/200k round-0-valid→round-1-fail); ATG/inclusion–exclusion diverge; spectral /
   Burgess / Kuznetsov repackagings re-express (not reduce) the wall.

3. **F_q prototype (function-field).** H2.3_Fq is a *theorem* in two large-q regimes
   (GWX q>10²⁰⁰; SS q=p^k>685090 p²); small q open (binary-Goldbach mirror); the propagation gap
   reappears verbatim.

4. **Finite-state exact laws** (exact arithmetic `fractions.Fraction`, machine-verified):
   min/max mean-cycle −2/3 / →4/3; period-sum theorem; CRT obstruction; counting lemma + bounded-gap
   closure (unconditional); **exact span-rate law S_free(Q)=2P/φ(P)** (attained, logarithmic);
   S_neg=S_free on full primorial sets (mod-3 alternation). *(Lean-formalized only for
   alternation-return / weight / mean-value / CRT — see F7.)*

5. **Beurling classification (capstone): wall ⟺ level-2 gap independence** on parity–Beurling+PNT.
   Thm A sufficiency via exact Eulerian law E[m]=(n−3)/3, Var=2(n+1)/45 + Chebyshev (margin n/3);
   Thm B necessity via planted CRT system E_N/n=−0.5 (span-56 word). *(engine-certified +
   construction, NOT Lean-kernel-checked.)* Lower wall span-protected by L1+L2 alone; only the
   anti-alternation upper wall is level-2-load-bearing; srefl's 2.403log²Q is a heuristic, not a bound.

6. **Unconditional bounded-gap closure** (counting lemma, Mertens P/φ(P)~e^γ log Q,
   Q₀≈exp(0.5615·G_max)).

7. **Computational evidence** (engine-certified, non-proof): exactly 302 failing N, all ≤31624,
   consistent minimal N₀=31625; ~5.05M cases (T=5) + ~413k (T=6) with 0 failures; 524,288 consecutive
   N at 10⁷ + samples to 2.1×10⁹ with 0 violations; 0 large-N realizations of 20 dangerous templates
   over all even N≤2³¹−2; margins E_N 5.2×/19×, 4·SDD 1.48×.

## 2.3 Recommended closing package

**Present:** items 1, 2, 3, 4, 5, 6, 7 above — the complete machine-checked reduction, the six
equivalences, the negative structural theorems, the F_q prototype, the finite-state exact laws, the
Beurling classification, the unconditional bounded-gap closure, and the exhaustive computational
evidence — with the status markers [kernel-checked] / [engine-certified] / [numerical] / [open]
strictly enforced. Do NOT claim the automaton/Beurling layer is Lean-proven (it is exact-arithmetic
+ engine-certified, not kernel-checked).

**Single honest one-line answer to "is the task solved?":**

> **No — the claim is not proven; we deliver a complete, machine-checked reduction of the statement
> to a single open input (H2.3/S-FLUC/GCH: 4·SDD ≥ −0.348n), plus a Beurling classification, a
> function-field prototype, and strong exhaustive evidence (302 failures ≤31624, N₀=31625), but no
> proof and no unbounded failure family.**

---

# Appendix — items the lead should fix (cross-consistency repair list)

1. **FINAL_STATUS.md** (line 539 §夜班收尾 + §3.4/§5.5): replace the falsified `E ≤ √(2·span)−10` /
   `HLwall = E ≤ √(2·span)+C` with the corrected `E ≤ √(4·span)−16` (LowerWallSqrt2.lean,
   ResidualSharp.lean).
2. **FINAL_STATUS.md**: unify ε_U to **0.1231** (currently 0.123 in 5 places); or annotate 0.123 as
   the truncated form.
3. **FINAL_STATUS.md**: backfill the automaton/srate/Beurling constants (S_free 3, 35/8, 8.311357,
   9.625136; S_refl 2.403 / 0.379 / 6.34×; E[m]=(n−3)/3, Var=2(n+1)/45, E_N/n=−0.5; min-mean −2/3;
   primorial span 20/122/152/1262) or delete the paper README's "与 FINAL_STATUS 逐字一致" claim.
4. **paper README + §7.6/§7.8**: clarify that the automaton layer and Beurling classification are
   "exact arithmetic / engine-certified", NOT kernel-checked in Lean (only HpeAutomaton.lean's
   alternation-return / weight / mean / CRT lemmas are Lean-formalized).
5. **paper §7.3**: replace "E ≤ √(4·span)−16+O(log span)" with the finite-slack form the Lean actually
   proves (`+C₀`, C₀≥7 two-peak / C₀=1 extremizer), or mark the `O(log span)` as non-formalized.
6. **t-range**: reconcile the desk's `t<(1+log₂N)/5` (real log) with the frozen statement's
   `t<(1+⌊log₂N⌋)/5`; document the (minor, at-most-1) difference explicitly.
