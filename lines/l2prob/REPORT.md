# l2prob — the LEVEL-2 STATEMENT as a standalone 小题 (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\l2prob`. **No submission.** Reads `..\MISSION.md`,
`..\FINAL_STATUS.md` (§2.4/§2.5/§5.5, PeakReductions.lean reduction), `..\perfectoid\REPORT.md`,
`..\gpy\REPORT.md`, `..\chen\REPORT.md`. Scripts: `probe_b.py`, `probe_b2.py` (real G(N), exact).

---

## 0. Verdict up front (a definitional correction to the brief)

**The brief's load-bearing object is mis-specified.** The object `b` that the kernel-checked
reduction `m = c + b` actually consumes is the **distance-2 peak-pair count** (= alternating
**5-gap** windows, curvature pattern `+−+−`), and it satisfies

> **b/n = 2/15 + o(1) = Θ(n)**, **not** o(n), **not** ≈ 0.02–0.03.

Concretely @N=2²⁰ (n=8478): b=1158, b/n = **0.1366** ≈ 2/15 = 0.1333. The sufficient condition
**`b ≤ n/15` (= 0.0667) is FALSE on real data** (0.1366 > 0.0667), as the mission's own §5.5
already records ("b ≤ n/15 在数据上为假"). The wall `m ≤ 2n/5` still holds — because it is
`c + b ≤ 2n/5` and the slack sits in `c` (`c ≈ n/5 = 0.19n ≪ (n−1)/3`), not in `b`.

Where "0.02–0.03" comes from: it is the density of a **10-gap fully-alternating window**
(11 consecutive elements), `2·E₁₀/10! = 0.0278` (Euler zigzag `E₁₀ = 50521`), measured
`0.0281 @2²⁰` — a *different*, rarer object than the reduction's `b`. The lead conflated
the reduction's 5-gap object (density 2/15) with this long-run object (density ≈ 0.028).

**Consequence.** The "stronger 小题 b = o(n)" is **false** for the alternation-window count
(which is Θ(n)). The correct strong 小题 is the *deviation* form `E_N = o(n)`
(`E_N = S + (n−3)/3`), i.e. equidistribution of the gap-order statistics to the exchangeable
(random-permutation) model. That is the level-2 statement; the wall (H2.3) is its weakened form.

---

## 1. The 小题, precisely (three forms)

**Setup.** Even N; `G(N) = {s₁<…<sₙ}` = odd primes p with N−p prime (both orientations,
n = r(N)); gaps `g_i = s_{i+1}−s_i` (even); curvature `d_i = g_i−g_{i−1}`, `a_i = sign(d_i) ∈ {+,0,−}`;
peak = `{i : a_i=+, a_{i+1}=−}`; `m = #peaks`.

**Definition (the load-bearing b).** A **distance-2 peak pair** / **alternation window** is
`{i : (a_i,a_{i+1},a_{i+2},a_{i+3}) = (+,−,+,−)}` (5 gaps `g_{i−1}<g_i>g_{i+1}<g_{i+2}>g_{i+3}`, peaks
at gap-positions i and i+2). `b = b(N) = #distance-2 peak pairs`.

**Form 1 — peak count (the U-wall).** `m ≤ 2n/5`. This is the load-bearing statement
(empirical m/n ≈ 1/3 = 0.33, margin n/15).

**Form 2 — sign autocorrelation (exact, Thm 4 / §2.5).**
`5m ≤ 2n ⟺ S ≥ −3n/5 − W ⟺ E_N := S + (n−3)/3 ≥ −(4n/15 + 1 + W)`,
where `S = Σ_{i=2}^{n−2} a_i a_{i+1}`, `W = 3 − B + 2T1 + T0 = O(1 + #ties)`.

**Form 3 — window/component count (exact, §2.4, kernel-checked).** Peak graph: connect peaks at
distance 2; `c = #components`, `b = #edges = #distance-2 peak pairs`. Then
`m = c + b` and `c ≤ (n−4)/3 + 1 ≤ (n−1)/3`. Hence

> `b ≤ n/15 ⟹ 5m ≤ 2n`  (exact sufficient form, `upper_sufficient`; the converse is false),
> `5m > 2n ⟹ b ≥ ⌊n/15⌋+1`  (exact failure form, `upper_failure`).

**Relation to the reflected binary correlation** `ρ_N(d) = #{s : s, s+d, N−s, N−s−d prime}`
(= gpy's `T_a`, the reflected 4-tuple). Each distance-2 peak pair at `s_{j−1}<…<s_{j+4}` contains the
reflected 4-prime parallelogram `{s_{j+1}, s_{j+2}, N−s_{j+1}, N−s_{j+2}} ⊂ ρ_N(g_{j+1})` with
*consecutive embedding* (the valley pair `s_{j+1}, s_{j+2}` is consecutive). But `ρ_N(d) ≥ 1` for
**every** gap `d` (each consecutive pair is one), so `Σ_d ρ_N(d) = n−1 = Θ(n)`: the correlation is
the *unrestricted* object and does **not** single out windows. The alternation/order condition is
irreducible additional structure — exactly chen §3.1's point. **`b` is not equivalent to `Σρ_N`; it
is a consecutiveness-and-order-restricted sub-count, and the order content is the whole game.**

**Corrected strong 小题.** `E_N = o(n)`, equivalently (Thm 4) `m = n/3 + o(n)`,
`b = 2n/15 + o(n)`, `S = −n/3 + o(n)`, `c = n/5 + o(n)`. This is *stronger* than the wall
(H2.3 is `|E_N| ≤ 4n/15 + O(W)`, margin 0.2667n). Empirical: `E_N/n = −0.063 (1e5),
−0.0125 (2²⁰), −0.0050 (2²²)` — the deviation is tiny and shrinking.

---

## 2. Empirical truth table (probe_b.py / probe_b2.py, exact arithmetic)

| N | n | m/n | b/n (5-gap) | c/n | S/n | E_N/n | b5pp−b5vp | 10-gap alt. | ties/n |
|---|---|---|---|---|---|---|---|---|---|
| 65536 (≡1 mod3) | 870 | 0.3207 | 0.1287 | 0.1920 | −0.3391 | −0.006 | — | — | 0.028 |
| 65538 (≡0) | 1858 | 0.3315 | 0.1238 | 0.2078 | −0.3525 | −0.019 | — | — | 0.014 |
| 100002 (≡0) | 2846 | 0.3285 | 0.1328 | 0.1957 | −0.3957 | −0.063 | — | — | 0.008 |
| 1048576=2²⁰ (≡1) | 8478 | 0.3292 | **0.1366** | 0.1926 | −0.3457 | −0.0125 | 30 | 0.0281 | 0.020 |
| 2097152 (≡1) | 14942 | 0.3335 | 0.1329 | 0.2006 | — | — | — | — | 0.014 |
| 4194304=2²² (≡1) | 27410 | 0.3295 | 0.1316 | 0.1979 | −0.3383 | −0.0050 | 64 | 0.0289 | 0.014 |

**Model values (exchangeable/random-permutation, exact):** m = (n−3)/3, b = 2(n−5)/15,
c = (3n−5)/15 = n/5−1/3, S = −(n−3)/3, E_N = 0; 4-gap alternation = 5/12; 5-gap = 4/15;
10-gap = 2E₁₀/10! = 0.0278; 11-gap = 2E₁₁/11! = 0.0177.

**Two decisive facts.**
1. **Reflection symmetry exact:** `m = m_v` and `b5pp = b5vp` up to tie-boundary effects
   (m−m_v = 45, b5pp−b5vp = 30 @2²⁰; both O(#ties)). This is the antipodal involution
   `d_i ↦ −d_{n+1−i}` (perfectoid §3, exact).
2. **Exchangeable equidistribution at every level:** peaks 1/3, distance-2 pairs 2/15,
   4-gap alternation 5/12, 10-gap alternation 0.0278 — all match to 3–4 decimals,
   **independent of N mod 3** (the mod-6 lattice does not touch the order statistics, perfectoid §2d).

---

## 3. Literature verdict (fresh standalone sweep)

**The fixed-N fiber G(N) is essentially untouched except for the small-gap direction; the
order/alternation/peak structure has no prior work.**

- **Tsuda 2024** [Monatshefte für Mathematik 206 (2025) 217–258](https://rd.springer.com/article/10.1007/s00605-024-02032-3),
  "Small gaps between primes that satisfy the Goldbach equation": for **almost all** even N,
  ∃ p,p′ with N−p, N−p′ prime and `|p−p′| < 0.8201… · S(N)⁻¹ log²N` (Bombieri–Davenport). This is
  the **fixed-N fiber** small-gap statement (min-gap direction).
- **Akeno 2025** [arXiv:2508.02769](https://arxiv.org/abs/2508.02769), *Acta Arithmetica* 226
  (2026) 49–101, DOI [10.4064/aa251203-27-9](https://doi.org/10.4064/aa251203-27-9): improves to
  min gap ≤ **0.765…**× average gap (almost all N); Maynard–Tao gives bounded gaps with bounded error.
  Studies exactly `P ∩ (N−P) = G(N)`.
- **Mikawa 1993 / Pintz / Lu / Althöfer** ("gaps between Goldbach numbers"): the **even Goldbach
  sequence** (gaps between consecutive even numbers that are a sum of two primes) — a **different**
  object; already classified in MISSION §46 (pintz). Not the fixed-N fiber.
- **OEIS A036263 / A228850**: record-length *"alternating" runs of ordinary prime gaps* — the
  only "alternation" concept in the literature, and it is about **ordinary** prime gaps
  (computational, no theorem), not Goldbach, not fixed-N.
- **Miño Arnoso (Nov 2026, Zenodo working paper)** "The Champion Pair of Consecutive Prime Gaps":
  most-frequent consecutive-gap *pairs* for ordinary primes — tangential (joint gap distribution,
  ordinary primes).
- **Bilokon (Oct 2026, Zenodo working manuscript)** "Goldbach Intersection Geometry": `I_k(n)=S(n)∩S(n−k)`
  — a crossed reflected-correlation, **unvetted preprint**, no theorem on the alternation object.

**Verdict: thin, as expected.** The reflected binary correlation ρ_N is the gpy object
(GPY/Maynard lower bound **blocked**: M₄ ≤ 4.6 < 6, no level-of-distribution θ≤1 closes it, and
fixed-N kills averaging — gpy §2–§4). The *order* of G(N)'s gaps — the level-2 carrier — has **no
existing work at all**. The small-gap results (Tsuda/Akeno) are the **wrong direction** (they bound
min-gap from above = existence of small gaps; the U-wall needs the *opposite*, anti-concentration
of the order).

---

## 4. Frontal attacks (exact constants, honest verdicts)

### (a) Consecutiveness rigidity — DOES NOT CLOSE
An alternation window's "interior corridors" are the 3 middle gaps; each is **G-free by definition**
(between consecutive G(N) elements) — the "G-freeness" is a tautology, not a sieve input. The
Rankin mirror lemma (MISSION §65) gives `max gap ≫ logN·logloglogN`, a **lower** bound on the
*largest* gap (wrong direction). Counting "corridors of alternating length" = counting the order
pattern of consecutive gaps = the object itself, of order Θ(n). The consecutiveness buys **nothing**
over the general 4-tuple — it is the *source* of the Θ(n)=Θ(N/log²N) scale (vs ρ_N ~ 𝔖₄·N/log⁴N
per fixed offset), and the peak condition is an order statistic invisible to any fixed-offset sieve
(chen §3.2). **Verdict: re-derivation of chen/gpy; no saving.**

### (b) Mod-6 lattice attack — DOES NOT CLOSE (lattice ⊥ order)
N≢0 mod3 ⟹ all interior gaps ≡ 0 mod6, so alternation needs *distinct* multiples of 6. But the
lattice constrains gap **values**, never their **order**: empirically b/n ≈ 2/15 for **both** N≡0
and N≢0 mod3 (table: 0.1287/0.1238/0.1328/0.1366). This is the exact identity `sign ⊥ v_p`
(perfectoid §3, 0 violations all p, all levels). The "small vs large gap split" hits the twin
upper-bound machinery: `#{gaps ≤ 6K} ≪ Σ_{k≤K} 𝔖₂(6k)·N/log²N ≪ K·N/log²N` (Lichtman constant
3.29956), which is the **upper bound on small gaps** — the wrong direction for anti-alternation.
**Verdict: no closure; the mod-6 lattice is orthogonal to the order statistic.**

### (c) One-sided sieve (Chen-type weights on the consecutive window count) — DOES NOT CLOSE
`1_{window at i}` is a sum over gap-value tuples, but the gaps are **consecutive** G(N)-elements;
the Chen/switch machinery can only bound the *unrestricted* count `Σ_d ρ_N(d) = n−1` (every
consecutive pair is a ρ_N-event), i.e. Θ(n) with no saving, and it is level-1 (BV 1/2 / BFI 4/7),
blind to order. "Interior G-freeness" is sieve-compatible but already trivially n−1. **Verdict:
exactly chen's §3.2/§4 (upper-bound sieve recovers n, not N/log⁴N; direction reversed); no closure.**

### (d) Mirror-difference injection — gives exact symmetry, NO magnitude bound
Reflection `i ↦ n+1−i` maps `d_i ↦ −d_{n+1−i}`, hence `+−+− ↔ −+−+` exactly: **b5pp = b5vp** and
**m = m_v** (verified: differences O(#ties)). This is a fixed-point-free involution (order 2), so it
gives parity/decomposition but **no size bound** — an involutive set can still be Θ(n). The
exchangeable model is exactly reflection-symmetric, so reflection yields no inequality beyond
exchangeable (which already has b = 2n/15). The only structural bound on non-window positions is the
kernel's `c ≤ (n−1)/3` (sharp: attained by b=0, peaks at distance 3); reflection does not sharpen it.
**Verdict: exact symmetry is real and new-clean, but it bounds nothing.**

**Best unconditional bound on b (trivial, sharp):** `b ≤ m − 1 ≤ (n−3)/2 − 1 ≈ n/2`,
attained by pure alternation `+−+−…`. Empirically b = 2n/15, so the trivial bound is 3.75× loose and
no unconditional improvement exists (consistent with level-2/GCH being the only route).

---

## 5. Honest status of the 小题

1. **Identity established.** The 小题 now has a clean standalone identity: the fixed-N fiber
   G(N), its gap **order** statistics, and the anti-alternation U-wall `m ≤ 2n/5`. Its three exact
   forms are the peak count, the sign autocorrelation `S ≥ −3n/5 − W`, and the window/component
   count `m = c + b` (b ≤ n/15 *sufficient*, not equivalent). The reflected binary correlation ρ_N
   is the gpy object and is *not* equivalent to b (order content is irreducible).
2. **Literature:** thin, confirmed. Fixed-N fiber has only small-gap work (Tsuda 0.8201, Akeno
   0.765), the **wrong** direction; the order/alternation object has **zero** prior work.
3. **Attacks:** all four (a)–(d) are honestly DEAD — (a)(c) re-derive chen/gpy, (b) is lattice⊥order
   (perfectoid), (d) gives exact reflection symmetry but no magnitude bound. No unconditional bound
   on b below the trivial n/2 − O(1).
4. **The key correction to the ledger:** `b` (alternation windows) is **Θ(n) = 2n/15 + o(n)**,
   **not** o(n), **not** ≈0.02–0.03; and `b ≤ n/15` is **false** on data. The strong 小题 is the
   **deviation** `E_N = o(n)` (full exchangeable equidistribution of gap order), of which the wall
   H2.3 (`|E_N| ≤ 4n/15`) is the weakened, load-bearing form. This is the level-2 statement, and it
   remains OPEN — the F_q[t] analog (hpe-fq) is provable only at q ≫ n, and the ℤ transfer is GCH.

**No submission; no proof; finite numerics only.** Two probe scripts (`probe_b.py`, `probe_b2.py`)
and this report are the deliverables.
