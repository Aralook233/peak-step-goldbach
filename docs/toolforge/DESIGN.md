# LEVEL-2 TOOL — design blueprint to close the U-wall (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\toolforge`. **No submission** (this is a design analysis / blueprint, not a proof).
Inputs read: `MISSION.md`, `chen\REPORT.md`, `gpy\REPORT.md`, `delta\REPORT.md`, plus cross-refs
`l2prob\REPORT.md`, `prob\REPORT.md`, `hook\REPORT.md`, `gt\REPORT.md`, `level3\REPORT.md`, `kiln\REPORT.md`.

---

## 0. What the tool is being asked to be (one sentence)

> **A level-2 arithmetic machine that takes ONLY the primes' definition + parity + reflection, and
> outputs `b(N) ≤ n(N)/15` (equivalently `m ≤ 2n/5`) for all large N — improving the trivial bound
> `b ≤ (n−1)/2` by a factor 3.75× down to the exchangeable value `2n/15`, then a further 2× to `n/15`.**

The honest answer, established below and consistent with eleven prior lines: **no known component
assembles into this tool.** The missing module — *an order-sensitive sieve weight with provable
arithmetic evaluation* — is precisely the level-2 statement (H2.3 / S-FLUC / GCH) itself. This
document pins that module down as a well-posed research problem and records the proven no-go facts
that surround it.

---

## 1. SPECS

### 1.1 Frozen objects (desk convention, verbatim from the kernel-checked chain)

- `G(N) = {p ∈ [3, N−3] : p, N−p prime}` (full antipodal set), `n = |G(N)| = r(N)`, sorted `s₁<…<sₙ`.
- gaps `g_i = s_{i+1}−s_i` (all even, `i = 1..n−1`), curvature `d_i = g_i − g_{i−1}` (`i = 2..n−1`),
  `A_i = sign(d_i) ∈ {−1,0,+1}`.
- **peak** = `{i : d_i > 0 > d_{i+1}}` = `{i : g_{i−1} < g_i > g_{i+1}}`, `m = #peaks`.
- **U-wall** `5m ≤ 2n` ⟺ `m ≤ 0.4 n`.
- Kernel-checked reduction (`PeakReductions.lean`): **`m = c + b`**, `c ≤ (n−1)/3`,
  **`b = #distance-2 peak pairs = #alternating 5-gap windows`** (curvature pattern `+−+−`, i.e.
  `g_{i−1} < g_i > g_{i+1} < g_{i+2} > g_{i+3}`, peaks at gap-positions `i` and `i+2`).
- Sufficient form (exact): **`b ≤ n/15 ⟹ 5m ≤ 2n`**. Failure form (exact): `5m > 2n ⟹ b ≥ ⌊n/15⌋+1`.

### 1.2 Input (per the VETO — no GCH, nothing equivalent to pointwise `r(N)`)

The tool may use, and ONLY use:
1. **The primes' definition** — the Goldbach weight `1_G(t) = 1_{t prime}·1_{N−t prime}` (primality of
   `t` and its reflection `N−t`), i.e. the set `P = {p ≤ N : p, N−p prime}`;
2. **Parity** — `N` even, all gaps even, `n` even (N/2 ∉ G);
3. **Reflection** — `s ↦ N−s` gives `g_i = g_{n−i}` (palindrome), `A_i = −A_{n+1−i}` (antisymmetry),
   `Σ A_i = 0`, center pair `A_{n/2}A_{n/2+1} = −1`.

Forbidden as *input* (would be the wall itself): GCH / HL k-tuples for the Goldbach chain, the pointwise
asymptotic `r(N) ~ 𝔖(N)N/log²N`, level-of-distribution θ > 1/2, and any `o(n)` order-mixing statement.
BV (θ = 1/2) and the *level-1* lattice facts are permitted — they are unconditional.

### 1.3 Output

An unconditional bound **`b(N) ≤ n(N)/15`** for all large even `N` (hence `m ≤ 2n/5`). Or, equivalently,
an unconditional bound `m ≤ 2n/5`.

### 1.4 The required precision (the precise gap, with the arithmetic corrected)

There are **three landmarks** on `b`:

| landmark | value | as fraction of n | role |
|---|---|---|---|
| **trivial** (sharp, attained by pure alternation `+−+−…`) | `b ≤ m−1 ≤ (n−3)/2 − 1` | **`n/2`** | what is known unconditionally |
| **exchangeable** (iid-gap / Eulerian model, exact) | `b = 2(n−5)/15` | **`2n/15 = 0.1333n`** | the *model truth*, what data shows (`b/n ≈ 0.1329–0.1366`) |
| **needed** (sufficient for the wall) | `b ≤ n/15` | **`n/15 = 0.0667n`** | the tool's target |

Ratios (stated precisely, correcting the brief's conflation):

- **trivial → exchangeable = `(n/2)/(2n/15) = 15/4 = 3.75×`.** This is the brief's "3.75×".
- **exchangeable → needed = `(2n/15)/(n/15) = 2×`.**
- **trivial → needed = `(n/2)/(n/15) = 15/2 = 7.5×`.** The tool must actually improve the trivial
  bound by **7.5×**, not 3.75×; the "3.75×" is only the trivial→exchangeable leg.

**The separation task (the crux of the SPECS).** The tool must, using ONLY §1.2's arithmetic input,
separate **alternation-rich** chains (`b ≈ n/2`, attained by pure alternation `4,6,4,6,…` which is
*admissible* and *has zero distance-2 gaps*) from **exchangeable** chains (`b ≈ 2n/15`), and must do so
with enough room to land below `n/15`. Note the sharpness pressure: the alternation-rich family
`6,12,6,12,…` (all ≡ 0 mod 6) survives the parity+reflection+lattice input and has arbitrary length —
so **the level-1 input provably cannot make the separation** (prob §5.1). The separation is carried
entirely by the gap **order**, which is the level-2 object.

### 1.5 The load-bearing equivalences (what "success" would cash out as)

```
b ≤ n/15  ⟺  5m ≤ 2n  ⟺  S ≥ −3n/5 − W  ⟺  E_N := S + (n−3)/3 ≥ −(4n/15 + 1 + W)
          ⟺  4·SDD ≥ −0.348n   (binding U-form; gt §1.2)
```
where `S = Σ_{i=2}^{n−2} A_i A_{i+1}`, `W = 3 − B + 2T1 + T0 = O(1+#ties)`,
`S = 4·SDD + (4/q)M1 − (4/q²)dd` (hook L3), `SDD` a cot-weighted sum of `L3(k,l) = Σ_i ζ^{k d_i + l d_{i+1}}`.
The sign-autocorrelation `S` (and `b` through `m = c+b`) is the **level-2 carrier**; everything else in
the chain is level-1 and kernel-checked.

---

## 2. PARTS INVENTORY (capability vs need)

| machinery | what it provably does | which side it helps | why it is NOT enough for the tool |
|---|---|---|---|
| **Lichtman / Chen** (pointwise twin upper bound) | `π₂(x) ≤ 3.29956·2C₂·x/log²x` unconditional; the ONLY pointwise 4-prime-type upper bound known (Selberg 4 → FG 3.454 → BFI 3.39951 → Wu 3.4 → Lichtman 3.29956) | upper-bound on *small (distance-2) gap pairs* | **fixed-offset ✗** (offset 2, not consecutive), **order-blind ✗** (Chen weights are bilinear in the fixed offset; the peak indicator `1_{g_{i−1}<g_i>g_{i+1}}` is not a bilinear form — chen §3.1), **wrong direction ✗** (upper bound on small gaps is the *opposite* of the anti-concentration of order the wall needs — chen §3.3), **wrong scale ✗** (`x/log²x` per fixed offset vs `b = Θ(n) = Θ(N/log²N)` summed over varying offsets; consecutiveness recovers `n`, not `N/log⁴N` — chen §3.2) |
| **BV** (Bombieri–Vinogradov) | primes in APs, level θ = 1/2, **averaged over moduli** `q ≤ N^{1/2}`, k-independent | powers every Selberg/linear-sieve upper bound | averaged, not pointwise-fixed-N; **slope-blind** (reflection `N−p` is another linear form, θ unchanged — gpy §2); gives *tuple mass* not ζ-phase cancellation (level3 §3a) |
| **GPY / Maynard** (lower bound) | `M_k > 2m/θ ⟹ ≥ m+1 of k` primes infinitely often | **lower bound** on small-gap existence over `n→∞` | **wrong direction** (wall needs anti-concentration = upper bound on peaks); fixed-N kills averaging (gpy §3c); `M_k ≍ log k` |
| **Maynard structural cap** | `M_k ≍ log k`, **`M₄ ≤ M₁₀₅ ≈ 4.6 < 6`** (a *proven* metatheorem) | a **no-go**: the reflected 4-tuple needs `M_4 > 6/θ ≥ 6` for 4 primes | **kills the GPY route for the reflected 4-tuple under every θ ≤ 1 including EH** (gpy §2). This is a hard *negative* component, not a building block |
| **Gallagher** (correlation → order transfer) | "HL k-tuples ⟹ Poisson gaps ⟹ exponential gap law ⟹ exchangeable order" | the **shape** of the tool's *evaluation* module (correlation → order statistic) | **wrong input ✗**: needs the level-2 binary correlation / full k-tuple correlation as hypothesis; the tool has only level-1 (BV). Gallagher supplies the *order→correlation map* but not the correlation itself |
| **Circle method** (major + minor arc, binary Goldbach) | major arc ⟹ main term `𝔖(N)N/log²N`; **uniform second moment** `Σ_{n≤X} r(n)r(n+h) = 𝔖(h)X³/log⁴X` clean/provable for `h ≤ X^{1−ε}` (hpe-rh); uniform reflected 12-prime Selberg upper bound (u24) | the **other face** of the wall (the minor-arc error IS the pointwise `r(N)` asymptote); the uniform second moment is a *level-1* average over N | the minor-arc error is exactly the VETO'd object; the uniform second moment averages over N and **destroys the fixed-N order**; u24 gives `b ≲ 4.57N/log²N` vs needed `0.264N/log²N` (gap 17–1940×) |
| **kiln / prob operators** (order dynamics) | Doob `E_N = M_n + A_n`, `M_n = O(√n)` unconditionally (Azuma); `A_n = Σ_t[A_{t−1}(2p_t−1)+1/3]` the compensator; kiln's exact per-stage merge/sign operators; full-period `S/φ(P) → −1/3` | **exact and deterministic** — pinpoints the carrier as the near-origin mod-3/6 two-point gap congruence = level-2 | deterministic sieve has **no regeneration** (`C(φ(P)) → 1`, pure periodicity), so no mixing bound reaches `A_n`; `E_N = o(n) ⟺ A_n = o(n) ⟺ p_t → 1/2` is the wall restated, not a bound (prob §2.3, kiln §3) |

**Net of the inventory.** Every existing component is either (a) **order-blind** (Chen/BV/Selberg/circle
method — they see gap *values*, never their *order*), or (b) **order-sensitive but unevaluable**
(kiln/prob operators are exact but deterministic; Gallagher's map needs the level-2 input it is asked to
produce). No component is *both* order-sensitive *and* provably sieve-evaluable at level-1. That is the
entire gap.

---

## 3. THREE CANDIDATE DESIGNS

### D1 — REFLECTED CONSECUTIVE SIEVE (Chen-style weights + the G-free interior condition)

**Idea.** Reformulate the alternation-window indicator via Chen-type upper-bound weights, and check whether
the consecutive window count `b` (unlike the peak count `m`) factors through the twin upper-bound machinery:
"the window's 5 elements + 3 G-free interiors = a sieve-able configuration?"

**Attempted value-level reformulation (the exact one requested).** A `+−+−` window spans 6 consecutive
elements `s_{j−1}<…<s_{j+4}` (6 primes + 6 reflections = 12 primality conditions) with 5 gaps
`g_{j−1},…,g_{j+3}` and alternation `g_{j−1}<g_j>g_{j+1}<g_{j+2}>g_{j+3}`. The "3 G-free interiors" are the
three valley gaps being empty of `G(N)` — but this is **tautological** (they are consecutive by definition),
so `Σ_d ρ_N(d) = n−1 = Θ(n)`, no saving (l2prob §4a). The hoped reformulation "interior G-freeness ⟺ specific
composite-covering conditions" does yield value-level *level-1* facts (which residues survive the sieve), but
the **alternation is a strict partial order on 5 gap values**, and

> **hook §7 (proven, exact): `S` — hence `b` through `m=c+b` — is not even a *function* of all 16
> value-level invariants.** Two palindromic even-gap words `(12,6,8,2,8,6,12)` and `(12,6,4,10,4,6,12)`
> share span, TV, Σd², Σg², maxgap, Σ|d_i||d_{i+1}|, Σg_i g_{i+1}, D0, W, … identically, yet `S = −5` vs `−1`.

**The exact obstacle.** The alternation-order condition `g_{i+1} > g_i < …` couples the gap VALUES' *relative
sizes* (order-sensitive), while Chen/switch weights are **order-blind bilinear forms** over a fixed offset.
The window indicator therefore does **not** factor through the twin upper-bound machinery: `1_{window}` is not
a linear combination of `1_{p, p+2a prime}`-type fixed-offset counts, and any such combination is order-blind
and provably cannot dominate the order-sensitive indicator (hook §5–7). The "composite-covering" content of
G-freeness is level-1 and already `n−1`; the alternation content is level-2 and irreducible from it
(perfectoid `sign ⊥ v_p`; l2prob §4b lattice⊥order).

**Verdict D1: FAILS.** Re-derives chen §3.1–3.2 + l2prob §4a,c + hook §7. The window's 5 elements + 3 G-free
interiors are a sieve-able *value-level* configuration, but the *window indicator* (the thing that picks out
alternation) is order-sensitive and does not factor through it.

### D2 — AVERAGED-THEN-EXTRACT (the "crack" route; parallel to hpe-crack — assessed complementarily)

*Note: `hpe-crack` is not present in `F:\GoldBach\hpe_work\` (no directory, no grep hit). It is read here as
the "average over N to get an almost-all theorem, then extract the fixed-N bound" pattern — the same shape
that succeeded for Zhang–Maynard bounded gaps, where the object was a single fixed-offset k-tuple.*

**Idea.** Average over `N` (where the sieve/circle method *does* work: Tsuda 0.8201, Akeno 0.765, MRT 2016,
hpe-rh's uniform second moment), then extract a fixed-N bound by uniformity/reflection.

**Why it fails — the average destroys the order signal.** `b(N)` (and `m(N)`) is an order statistic of the
*sorted fiber* `G(N)`. The available averages are:
- small-gap almost-all bounds (Tsuda/Akeno) — the **wrong direction** (existence of small gaps, not
  anti-concentration of order — l2prob §3);
- the uniform second moment `Σ_{n≤X} r(n)r(n+h)` — a **level-1 moment** (sum over N), which by gt §3.2
  does **not** determine `m`/`b`: `m` is an **all-k (unbounded-complexity) order statistic**, and its image
  law under any finite-complexity averaging is a renewal/Markov functional with **TV-Lipschitz = +∞**
  (contract; gt §3.2 failure points 1–2).
The extraction step needs either a monotonicity in `N` (none — the wall is a per-N fiber statement with no
known N-monotonicity) or an exceptional-set bound `N^{1−δ}` *plus* a per-N level argument excluding the
exceptional set — but MV almost-all only gives `|failure| ≪ X log X`, **compatible with "every non-exceptional
N fails"** (u24). So the extraction is not a level-1 step; it is the wall again.

**Verdict D2: FAILS.** Averaging is exactly what destroys the fixed-N order content; the extract step needs
the same level-2 input. This is the *complementary* half of D1: D1 fails because order-sensitivity can't be
sieve-evaluated at fixed N; D2 fails because averaging erases the order. Together they bound the tool from
both sides.

### D3 — SECOND-ORDER SECOND MOMENT (the reflected binary correlation ρ_N)

**Idea.** The lines' minimal level-2 input is `ρ_N` (reflected binary). Design the tool that bounds `ρ_N`'s
*fluctuation*: `ρ_N(d) = #{t : t, t+d, N−t, N−t−d all prime}` (4 primality conditions, twin-type within-N),
to be controlled at `d ~ log²N`, pointwise in N, uniform in d.

**What D3 must overcome — and why nothing known does.**
1. **It is the twin problem, pointwise in N, with reflection.** `ρ_N(d)` is a fixed-N 4-prime correlation of
   density `log⁻⁴N`; a pointwise bound at fixed N is strictly harder than `r(N) ≫ N/log²N` (gpy §3c).
2. **Reflection is a handicap, not a saving.** The reflected singular series `𝔖(N,a)` vanishes on the mod-3
   obstruction (`N≡0 mod 3` blocks `h≡±1 mod 3`), `σ₄ ≈ 0.0074`; the reflection only gives the conjugation
   `ρ_N(d) = ρ_N(−d)`, which halves pattern count but leaves magnitude (gpy §3b, level3 §3c).
3. **The fluctuation is an 8-point object, two levels up.** Bounding `Σ_d (ρ_N(d) − model)²` or
   `Σ_d ρ_N(d)ρ_N(d')` is exactly level3's `A_h` = ζ-weighted reflected 8-point correlation (16 primes) +
   consecutiveness to `k = h+4`. The available binary-Λ results (Heath-Brown '83, Tao–Teräväinen '21 fixed h;
   MRT '16 average; Matomäki–Merikoski '21 all-h *only* under Siegel) are **2-point Λ-correlations** — two
   levels short.
4. **Best unconditional bound is trivial.** `Σ_{|h|≥3} δ_h ≤ 2n−22+60/n = 16934 @2²⁰` vs needed `2/225 =
   0.008889` — **gap 1.905 × 10⁶** (level3 §4). No sub-trivial bound exists: Selberg upper bounds control
   *mass*, not ζ-phase *cancellation*; and the lsr twin-cluster set is level-1-flat yet maximally level-2-defective.

**Verdict D3: FAILS unconditionally — and is not even a reduction.** Bounding `ρ_N`'s fluctuation **is** GCH /
H2.3 / S-FLUC — the wall. The "second-order second moment" of the reflected binary correlation has no
unconditional content below the trivial bound, and its controlled form is the level-2 statement itself.

---

## 4. THE BLUEPRINT (3 modules — which exists, which is missing)

```
   primes' def + parity + reflection
              │
   ┌──────────▼──────────┐
   │  M1 INPUT FILTER     │  →  gap multiset + mod-6 lattice + reflection symmetries     [EXISTS]
   └──────────┬──────────┘
              │  (value-level, level-1 facts: all gaps ≡0 mod6; palindrome/antisymmetry; ΣA=0)
   ┌──────────▼──────────┐
   │  M2 ORDER-SENSITIVE  │  →  a weight W on consecutive 5-gap windows that
   │  WEIGHT              │      dominates the alternation indicator and is sieve-evaluable   [MISSING — the crux]
   └──────────┬──────────┘
              │  (order content: 1_{g_{i−1}<g_i>g_{i+1}<g_{i+2}>g_{i+3}})
   ┌──────────▼──────────┐
   │  M3 ARITHMETIC       │  →  evaluate Σ_i W(i) as a bounded signed combination of           [EXISTS in shape]
   │  EVALUATION          │      reflected k-tuple counts R_k(δ;N), bounded by BV/Selberg/circle
   └──────────┬──────────┘
              ▼
        b(N) ≤ n/15  ⟹  m ≤ 2n/5
```

**M1 (input filter) — EXISTS, provable elementarily (level-1).**
Converts primality+parity+reflection into (i) the mod-6 lattice: `N≢0 mod3 ⟹` every gap ≡ 0 mod 6 except
the ≤2 gaps touching `s=3, N−3`; `N≡0 mod3 ⟹` gaps ≡ {0,2,4} mod 6 (prob §4.1); (ii) the exact reflection
symmetries: palindrome `g_i = g_{n−i}`, antisymmetry `A_i = −A_{n+1−i}`, `ΣA_i=0`, center pair `=−1`,
`m = m_v`, `b5pp = b5vp` (prob §4, hook L6, l2prob §4d). **Citation: prob §4; kiln §1 (mod-3 staircase);
hpe-refadm.** This module is *order-blind* — it constrains the gap *multiset*, never the *order*.

**M3 (arithmetic evaluation) — EXISTS in shape, order-blind.**
Given any order-blind weight `W = Σ_δ κ(δ)·1_{window matches δ}`, its total is `Σ_δ κ(δ)·R_k(δ;N)`, evaluable
by level-1 arithmetic: the uniform reflected k-prime Selberg upper bound (u24 Lemma 1), the uniform second
moment (hpe-rh), the circle-method major/minor arc (hpe-rh). **Citation: u24; hpe-rh; chen §1 (Lichtman).**
This module can evaluate any order-blind weight to `N/log^{2k}N` per fixed `δ` — but it is *blind* to the
alternation condition, which is an order comparison, not a fixed offset set.

**M2 (order-sensitive weight) — MISSING. This is the crux.**

### 4.1 The precise specification of the missing module (the research problem)

> **Construct a non-negative weight `W(i) = W(g_{i−1}, g_i, g_{i+1}, g_{i+2}, g_{i+3})` on consecutive
> 5-gap windows of `G(N)` such that**
>
> **(a) ORDER-SENSITIVITY (domination):** `W(i) ≥ 1_{g_{i−1}<g_i>g_{i+1}<g_{i+2}>g_{i+3}}` pointwise, so
> `Σ_i W(i) ≥ b`; **and** `Σ_i W(i) ≤ n/15 + o(n)` on the exchangeable (iid-gap) model — so that an arithmetic
> bound on `Σ_i W(i)` separates alternation-rich (`b ≈ n/2`) from exchangeable (`b ≈ 2n/15`) chains and lands
> below `n/15`;**
>
> **(b) SIEVE-EVALUABILITY:** `Σ_i W(i) = Σ_{δ ∈ 𝒜} κ(δ)·R_k(δ;N)` is a finite signed combination of reflected
> k-tuple counts `R_k(δ;N) = #{t : t+δ_i, N−t−δ_i all prime}` with **bounded `k ≤ K₀`** (independent of N) and
> coefficients `κ(δ)` depending only on the offset set `δ` (order-blind), so that M3 bounds it by level-1
> (BV θ=1/2) arithmetic.**

### 4.2 Why this module's existence is exactly the level-2 statement

The two clauses are jointly unsatisfiable by every known machine, and each direction is **proven**:

- **(a) forces order-sensitivity.** The alternation indicator is a strict partial order on 5 gap values; it is
  **not a function of the value-level data** — hook §7's witness pair (identical span/TV/Σd²/Σg²/maxgap/… but
  `S=−5` vs `−1`) proves no value-level combination can dominate it.
- **(b) forces order-blindness.** Any bounded-complexity signed combination of reflected k-tuple counts is a
  function of the gap *values* (through the offsets δ), hence order-blind. Equivalently, by gt §3.2 the
  consecutiveness inclusion–exclusion of the window indicator is **all-k (unbounded complexity)**, so no
  finite `K₀` captures it; and the peak functional is **not continuous in any finite `U^k` topology**
  (TV-Lipschitz +∞, contract).

Therefore:

> **A weight satisfying (a)+(b) is an *order-sensitive sieve weight with provable arithmetic evaluation*.
> Clause (a) is order-sensitivity, clause (b) is sieve-evaluability at level-1; hook + gt + level3 + gpy +
> chen together prove that (a) and (b) are mutually exclusive for this statistic. So the module's existence
> is equivalent to the wall: finding it IS the level-2 proof (it would give `b ≤ n/15`); refuting its
> possibility is a *negative* characterization of why the wall is hard.**

The one known way (a)-content has ever been encoded arithmetically is the **F_q[t] Chowla engine**
(GWX q>10²⁰⁰ / Sawin–Shusterman), which provably handles order-sensitive correlations *at q ≫ n* — but the
ℤ transfer is **GCH itself** (hpe-fqpaper; hpe-fqlift `W_GB ≡ GCH`). So M2 exists in a different world and
fails to transfer to ℤ without the wall. This is the sharpest statement of the missing module's nature.

---

## 5. VERDICT

**Does any known component assemble into the tool? — NO (honest, and expected).**

- The **existing** modules M1 and M3 are both *order-blind*; they provably cannot see the alternation that
  `b` measures (hook §7, chen §3, l2prob §4).
- The **missing** module M2 must be *order-sensitive yet sieve-evaluable*, and its existence **is** the
  level-2 statement: `b ≤ n/15 ⟺ S ≥ −3n/5−W ⟺ E_N ≥ −4n/15 ⟺ H2.3/S-FLUC/GCH`.
- Every candidate route to M2 is pinned by a proven no-go: **D1** (order not a value-level function — hook),
  **D2** (averaging erases the order — gt/contract/u24), **D3** (the binary correlation's fluctuation is the
  twin problem pointwise in N, 1.9×10⁶ off — level3/gpy/delta).

The blueprint's contribution is to **pin the missing module down as a precise research problem** (§4.1) and
to record that the negative direction — *no bounded-complexity order-sensitive weight is sieve-evaluable at
level-1* — is **already proven** (hook for value-level irreducibility; gt for all-k complexity and U^k
discontinuity; level3 for the 1.9×10⁶ trivial-bound gap; gpy for the M₄≤4.6 structural cap; chen for the wrong
direction; delta for "binary = level-2"; kiln/prob for deterministic no-mixing). The tool therefore **cannot
be assembled from known parts**, and the missing module — *an order-sensitive sieve weight with provable
arithmetic evaluation* — is, by the campaign's own Beurling classification, **the wall itself** (`wall ⟺
level-2 gap independence`).

**No submission.**
