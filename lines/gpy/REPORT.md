# gpy report — GPY/Maynard sieve for small gaps between Goldbach primes (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\gpy`. **No submission.** Reads `..\MISSION.md`,
`..\perfectoid\REPORT.md`. Pure sieve-theory probe (no new numerics needed).

## 0. Verdict (up front)

**The reflected 4-tuple is a fixed-N 4-prime correlation whose GPY/Maynard lower
bound is blocked by two independent facts, and the reflection provides ZERO extra
saving — it changes only the main term (singular series) in the direction of
*harder* (vanishing reflected admissibility), while the level of distribution is
byte-for-byte θ = 1/2 (BV), identical to a plain 4-tuple.**  Precise threshold:
even under *full* Elliott–Halberstam (θ = 1) the Maynard sieve **cannot detect 4
primes in a k = 4 tuple** (needs `M_4 > 6`, but `M_4 ≤ M_105 ≈ 4.6`); to detect 4
primes one needs `k ≳ e⁶ ≈ 400` (EH) or `k ≳ e¹² ≈ 1.6×10⁵` (BV).  The fixed-N
nature additionally removes the `n → ∞` averaging that the sieve's "infinitely
many n" conclusion relies on.  **Verdict: level-2 (k-tuple / GCH), the same
closure path as H2.3 / W2 / GCH already on the campaign's ledger.**

---

## 1. The precise question (task 1)

`g_1,…,g_{n-1}` gaps of `G(N)`, `d_i = g_i − g_{i−1}` second differences,
`A_i = sign(d_i)`.  A peak is `g_{i−1} < g_i > g_{i+1} ⟺ A_{i−1}=+1 ∧ A_i=−1`, so
`m` (peaks) = number of `+→−` sign changes.  Total sign changes `= m + (#−→+)`,
and `#same-sign adjacent pairs = (n−1) − #changes`.  The U-wall `m ≤ 2n/5` is
equivalent to "**not too many sign changes**", i.e. a **LOWER bound on same-sign
adjacent pairs**, roughly `Σ same-sign ≥ n/5`.

A monotone run of length ℓ contributes `ℓ−1` same-sign pairs; a run is a
3-consecutive-gap order statistic (`g_i < g_{i+1} < g_{i+2}`).  The
sieve-accessible proxy for "enough same-sign pairs" the brief gestures at is the
**close-pair count** at fixed N:

    T_a(N) := #{ p : p, p+2a, N−p, N−p−2a all prime }            (the reflected 4-tuple)

`T_a(N)` counts pairs of Goldbach representations `{p, N−p}` and `{p+2a, N−p−2a}`
whose first coordinates differ by `2a` — i.e. **small gaps inside G(N)**.  The
U-wall's missing input is a **lower bound on `Σ_{2a ≤ H(N)} T_a(N)`**.

Precise question: *does the GPY/Maynard multidimensional sieve give an
unconditional lower bound on `T_a(N)` (or on `Σ_{a≤H} T_a(N)`) at some `a ≤ H(N)`?*

---

## 2. The exact sieve threshold (task 3, the deliverable)

**Maynard criterion** (James Maynard, "Small gaps between primes", the key
proposition; [IAS slides](https://www.ias.edu/sites/default/files/video/SeminarPresentationJamesMaynard.pdf)):

> If the primes have level of distribution `θ` and `H = {h_1,…,h_k}` is
> admissible, and **`M_k > 2m/θ`**, then there are infinitely many `n` such that
> at least **`m+1`** of the `n+h_i` are prime.

Here `M_k = sup_F (Σ_j J⁽ʲ⁾(F)) / I_k(F)` is the Maynard constant.  Known facts:

- **`M_k ≍ log k`** (Maynard: `M_k ≥ log k − 2 log log k − 2`; upper bound
  `M_k ≪ log k`); `M_k` is non-decreasing in k.
- **`M_2 = 4`** (this is exactly the GPY case; at θ = 1/2 the condition
  `M_2 = 4 > 2m/θ` fails for m = 1, recovering GPY's **θ > 1/2** barrier — GPY's
  original 1-dim weight detects 2 primes iff `2θ/(1+θ) > 1 ⟺ θ > 1/2`).
- **`M_105 > 4`** (Maynard's computed value → H₁ ≤ 600 with BV only).  Polymath8
  refined to `M_50 > 4` (→ H₁ ≤ 246).

**Threshold table** (from `M_k > 2m/θ`, `M_k ≈ log k`):

| target primes | m | need at θ=1/2 (BV) | need at θ=1 (EH) | k needed |
|---|---|---|---|---|
| 2 (one close pair) | 1 | `M_k > 4` | `M_k > 2` | k ≈ 50–105 |
| 4 (full reflected tuple) | 3 | `M_k > 12` | `M_k > 6` | k ≳ e¹²≈1.6e5 (BV), k ≳ e⁶≈400 (EH) |

**Consequences for the reflected 4-tuple (k = 4):**

1. **Full tuple (m = 3, all four of `p, p+2a, N−p, N−p−2a` prime):** needs
   `M_4 > 6/θ ≥ 6`.  But `M_4 ≤ M_105 ≈ 4.6 < 6` (monotone in k).  **Impossible
   for every θ ≤ 1 — including full Elliott–Halberstam.**  The k = 4 sieve simply
   has too little slack; 4 primes need `k ≈ e⁶` even under EH.  This is *not* a
   "θ is unproven" statement — it is structural: **no level of distribution θ ≤ 1
   closes the reflected 4-tuple at k = 4.**

2. **Single close pair (m = 1, i.e. `p, p+2a ∈ G(N)`):** needs `M_4 > 4` at
   θ = 1/2.  Marginal (4 < M_4 ≲ 4.6); and even in the favorable case it applies
   to a **standard slope-+1 4-tuple over `n → ∞`**, not to the fixed-N reflected
   tuple (§3 below).

3. **Level of distribution of the reflected 4-tuple = θ = 1/2 (BV), exactly the
   plain-tuple value.**  The four divisor conditions `d_1|p, d_2|p+2a, d_3|N−p,
   d_4|N−p−2a` CRT-combine (for pairwise-coprime squarefree `d_i`) into a single
   congruence `p ≡ a_0 (mod d_1d_2d_3d_4)`, and BV controls primes in that AP
   uniformly for `d_1d_2d_3d_4 ≤ N^{1/2}`.  **The slope −1 (reflection) is just
   another linear form; BV is slope-blind.**  θ = 1/2, no improvement.

---

## 3. Does the reflection give an extra saving? (task 2)

**No — and in two distinct senses the reflection makes things harder, not easier.**

**(a) Level of distribution is unchanged.**  GPY/Maynard's error term is the
distribution of primes in arithmetic progressions; it is governed by the modulus
`d_1d_2d_3d_4 ≤ N^{1/2}` via CRT, identically for `{p, p+2a, N−p, N−2a−p}` and
for any plain 4-tuple `{p, p+h₁, p+h₂, p+h₃}`.  The mirror `N−p` is a symmetry of
the **main term** (it swaps the two representations), never of the **error term**.
Hence the honest answer to "extra saving in level of distribution": **none.**

**(b) The main-term saving is a *handicap*, not a saving.**  The reflection
changes the singular series from the twin-prime type
`∏(1−1/(p−1)²)` to the Goldbach/reflected type `𝔖(N,a)`, which (i) **vanishes** on
the mod-3 obstruction (`N ≡ 0 mod 3` blocks `h ≡ ±1 mod 3`, cf. hpe-refadm §,
hpe-kuznetsov `R₂ = 0`), giving `σ_4` average ≈ 0.0074, and (ii) carries the
degenerate linear relations `L₁ + L₃ = N`, `L₂ + L₄ = N` (the forms pair off to
sum to N), which is the *reflected admissibility* condition `ν(p) ≤ 2k` — strictly
stronger than plain admissibility.  The only "saving" is the Goldbach constant
`𝔖(N) ≈ 1.32 > Π₂ ≈ 0.66` (a factor ~2 in the density), which is a main-term
constant and irrelevant to the θ-barrier.

**(c) Fixed-N kills the averaging.**  GPY/Maynard conclude "**infinitely many n**"
by summing over `n ∈ [1, X]`, `X → ∞` (the twin-prime regime).  The Goldbach small
gap is **fixed N**, `p ∈ [1, N/2]`, one instance.  A lower bound on `T_a(N)` at a
*fixed* N is a 4-prime correlation with density `log⁻⁴ N`; a *positive-proportion
/ positive-lower-bound* statement at fixed N is strictly harder than the Goldbach
conjecture itself (it implies `r(N) ≫ N/log² N` clustered).  The sieve's
averaging lemma has no fixed-N analogue.

---

## 4. The precise GPY-type lower bound achievable (task 3 continued)

**Unconditional:** `Σ_{2a ≤ H(N)} T_a(N)` has **no** sieve lower bound; the best
unconditional bound is the trivial `≥ 0`.  Concretely, all of the following fail:

- θ = 1/2 (BV) + k = 4 + m = 3 (full tuple): `M_4 ≈ 4.6 < 12`, **no**.
- θ = 1 (EH) + k = 4 + m = 3: `M_4 ≈ 4.6 < 6`, **no**.
- Any θ ≤ 1 + k = 4 + m = 1 (close pair): standard-tuple statement only; does not
  transfer to fixed N; and even then is the *existence* (infinitely many n), not a
  *fixed-N count*.

**Conditional (the level-2 object it *is*):** under **GCH** — the reflected k-tuple
asymptotic `T_a(N) ~ 𝔖(N,a)·N/log⁴N` uniform in `a ≤ H(N) ≤ C log²N` (this is
exactly the `R_k(δ;N)` hypothesis of hpe-level3 / the GCH of hpe-gtz-ie) — one
gets the honest lower bound

    Σ_{2a ≤ H} T_a(N) ≍ 𝔖(N)·H·N / log⁴N,

which is the "enough short gaps" input the U-wall needs.  **That asymptotic IS the
level-2 hypothesis (GCH/H2.3); it is not a consequence of anything unconditional,
and its failure mode is the mod-3 reflected-admissibility vanishing, not a θ gap.**

---

## 5. Corrections to the brief's framing (for the ledger)

1. **"BV gives θ = 1/2 for k = 2"** — imprecise.  BV gives θ = 1/2 **for all k**
   (it is a statement about primes in APs, k-independent).  `k` enters only
   through `M_k` in `M_k > 2m/θ`.
2. **"Zhang–Maynard 246 via k large with θ slightly < 1/2"** — the 246 used
   **k = 50 at θ = 1/2** (`M_50 > 4`), plus a mild MPZ-type level improvement on
   *restricted* moduli; the `θ > 1/2` need was **GPY's old 1-dimensional barrier**,
   which Maynard's multidimensional sieve **removed** (`M_k > 4` at θ = 1/2 for
   k ≥ 50).  Zhang's `θ = 1/2 + 1/584` served the *old* method.
3. **"reflected 4-tuples need θ > 1/2"** — true but understated.  The correct
   statement is stronger: **k = 4 cannot detect 4 primes under any θ ≤ 1** (needs
   `k ≳ e⁶`), and the fixed-N problem has no averaging to close even if θ = 1.
4. **"Chen line direction reversed"** (MISSION §46) — confirmed and sharpened here:
   the twin-prime machinery is an *upper-bound / existence-over-n* direction, and
   the reflected 4-tuple is a *fixed-N lower-bound count*; the two do not meet.

## 6. Files

- `REPORT.md` — this report (no code needed: pure threshold analysis).
