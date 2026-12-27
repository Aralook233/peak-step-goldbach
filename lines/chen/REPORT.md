# hpe-chen — U-wall via Chen's weight/switch method: VERDICT

**Task:** Attack the U-wall (5m ≤ 2n) with Chen Jingrun's weight/switch machinery.
**Deliverable:** exact proven upper bounds, the derivation for m, the comparison to 2n/5, and the verdict.
**Date:** 2026-12-26. No submission (this is a probe/analysis).

---

## 0. TL;DR

**Verdict: DOES NOT CLOSE.** The Chen/Selberg twin-prime upper-bound machinery is a
**fixed-offset (distance-2) pair-correlation** statement at scale `x/log²x`. The U-wall is an
**anti-concentration statement on the ORDER of consecutive Goldbach gaps**, an object of order
`Θ(n) = Θ(N/log²N)`. No fixed-offset k-tuple upper bound transfers to the peak count `m`; the only
a-priori bound is `m ≤ n/2` (sharp, attained by alternation). The lead's "4-prime constellation
{p, p+2a, N−p, N−p−2a}" does **not even encode the peak condition** — it encodes "two consecutive
Goldbach reps at distance 2a", true for all `n−1` consecutive pairs, not just the `≈ n/3` peaks.
The wall needs the consecutive-gap joint distribution = level-2 = H2.3/S-FLUC/GCH, which the
level-1 Chen/switch machinery provably cannot supply. This is consistent with the mission's own
Beurling classification (wall ⟺ level-2 gap independence).

---

## 1. Verified literature: the proven twin-prime upper bound (unconditional)

Notation: `C₂ = ∏_{p>2}(1−1/(p−1)²) = 0.6601618158…`, so `2C₂ = 1.3203236316…` is the
Hardy–Littlewood twin-prime constant. The conjecture is
`π₂(x) ~ 2C₂·x/log²x`. The best **unconditional** upper bounds `π₂(x) ≤ C·2C₂·x/log²x`:

| bound | constant C | reference |
|---|---|---|
| Selberg Λ² sieve | **4** (exact: `π₂(x) ≤ 4C₂x/log²x + O(x log log x /log³x)`) | Selberg 1947; see Penn State Math 571 §4 |
| Fouvry–Grupp | **3.454** | J. reine angew. Math. 370 (1986) 101–126 |
| Bombieri–Friedlander–Iwaniec | **3.39951** | Acta Math. 156 (1986) 203–251 (level 4/7) |
| Wu | ~3.4 | "A modification of the linear sieve…" 2004 |
| **Lichtman (current best)** | **3.29956** | *Algebra & Number Theory* 19:1 (2025), arXiv:2109.02851: `π₂(x) ≲ 3.29956·Π(x)` |

Chen's theorem (1973, Sci. Sinica 16): every sufficiently large even `N = p + P₂`. Twin byproduct:
`π_{1,2}(x) = #{p≤x : p+2 = P₂} ≥ c·2C₂·x/log²x`, `c = 0.098` (Chen '73) → `0.335` (Chen '78) →
`0.71` (Fouvry–Grupp '86) → `>1.1` (Cai, Wu et al.).

**The "switch" (Chen's double sieve):** `1_{n prime} ≤ w(n)` for an upper-bound sieve weight `w`,
so `π₂(x) ≤ Σ_{n≤x} w(n)w(n+2)`, evaluated as a **bilinear form** over the *fixed offset 2*.
Crucially this is **level-1 machinery** (BV level 1/2, or BFI level 4/7) — it never uses the
"level-2" (consecutive-gap) information the wall needs. This confirms the lead's premise *exactly*:
the twin upper bound is proven WITHOUT level-2, and its constant is ≈ 3.3 (not 4).

---

## 2. The frozen objects (recall)

`G(N) = {p ∈ [3,N−3] : p, N−p prime}`, `n = |G(N)| = r(N)` (both orientations), gaps
`g_i = s_{i+1}−s_i` (all even), curvature `d_i = g_i − g_{i−1}`,
**peak** = `{i : d_i > 0 > d_{i+1}}` (strict local max of gaps), `m = #peaks`.
**U-wall: `5m ≤ 2n`**, i.e. `m ≤ 0.4 n`.

Kernel-checked exact reduction (PeakReductions.lean, `upper_m_eq_c_add_b`, `upper_c_bound`):
`m = c + b` where `b = #distance-2 peak pairs = #alternating 5-gap windows`,
`c ≤ (n−1)/3`. Hence `5m ≤ 2n ⟸ b ≤ (n+5)/15 ≈ n/15`. The U-wall failure is **exactly** the
presence of `> n/15` close-pair (alternation) events.

---

## 3. Where the lead's reduction breaks (the crux)

### 3.1 The "close-pair 4-prime constellation" does not encode the peak condition

A peak at index `i` is a **4-element** configuration `s_{i−1}<s_i<s_{i+1}<s_{i+2}` with
`g_i > g_{i−1}` and `g_i > g_{i+1}`. As a prime configuration it is **8 primes** (4 elements +
4 reflections), and the *peak* (local-max) condition needs the gap on **both sides** of `g_i`.

The lead's constellation `{p, p+2a, N−p, N−p−2a}` (with `p = s_{i+1}`, `2a = g_{i+1}`) is the
consecutive pair `{s_{i+1}, s_{i+2}}` + reflections — **4 of the 8 primes**, and it encodes only
"`s_{i+1}`, `s_{i+2}` are consecutive Goldbach reps at distance 2a". This is true for **every one
of the `n−1` consecutive pairs**, regardless of whether `g_i` is a peak. So
`m ≪` [count of 4-prime constellations] is **false**: the 4-prime count is `Θ(n)`, not `o(n)`.

### 3.2 The peak count is a Θ(n) ordering statistic, invisible to fixed-offset sieves

`m = #{i : g_{i−1} < g_i > g_{i+1}}` is a pure **order statistic** of the gap sequence. The sharp
universal bound is `m ≤ ⌈(n−3)/2⌉` (peaks are non-adjacent), attained by alternating gaps
(`m/n → 1/2`). No sieve bound can improve this, because:
- a fixed-offset k-tuple sieve bounds `#{n : n, n+h₁, …, n+h_k prime}` with **fixed** `h_j`,
  at scale `x/log^k x`;
- the peak count sums over **all** (varying) offsets `2a = g_i`, and the "consecutive" restriction
  recovers exactly `n`, not `N/log^k N`.

Concretely: `#{consecutive pairs at distance 2a} = n−1` summed over all `a`, while
`#{4-tuples {p,p+2a,N−p,N−p−2a} at fixed a} ≪ 𝔖₄(2a)·N/log⁴N`. The second is `N/log⁴N` per `a`;
the first is `n ≍ N/log²N` total. They live on **different scales**.

### 3.3 The twin bound is in the WRONG direction for the wall

Peak gaps are **≥ 4** (even, strictly larger than both neighbors). To upper-bound `m` one needs a
**lower bound on the number of small/non-peak gaps** (to force the sequence away from alternation).
The twin-prime upper bound `π₂(x) ≤ 3.3·2C₂·x/log²x` bounds the number of **distance-2** pairs
*from above* — exactly the opposite of what is needed. Indeed a gap sequence can alternate with
**zero** distance-2 gaps (e.g. `4,6,4,6,…`, still `m ≈ n/2`), so the twin upper bound is orthogonal.

---

## 4. Make-or-break computation (exact constants)

HL: `n = r(N) ~ 2C₂·N/log²N·∏_{p|N,p>2}(p−1)/(p−2) ≥ 2C₂·N/log²N` (minimum at `N=2^k`).
Wall: `2n/5 ≥ (4/5)C₂·N/log²N = 0.5281·N/log²N`. (math_execute, exact to 4 dp)

Empirical (FINAL_STATUS §4.2/§5): `m ≈ 0.33n = 0.4357·N/log²N` (for `N=2^k`). So `m` already sits
at `0.4357/0.5281 = 0.825` of the wall — the wall is a **genuine Θ(n) statement with a real (20%)
margin**, not a "sieve away a log factor" problem.

Even the most optimistic (and *incorrect*) reading — bounding `m` by `Σ_{a≤G} #{4-tuples at 2a}` —
fails: with `#{4-tuples at 2a} ≪ 𝔖₄(2a)N/log⁴N`, `Σ_{a≤G} 𝔖₄(2a) ≍ G`, and valleys `> G` bounded
by `N/G`, the optimum over `G` gives `m ≲ 2√K·N/log²N` with `K = sup_a 𝔖₄(2a) ≥ 1`, i.e.
`m ≲ 2·N/log²N`, a factor ≈ 4× above the wall constant `0.5281`. (And this bound is not even valid
for `m`: it bounds close pairs, not peaks, and wrongly drops consecutiveness.)

---

## 5. Verdict

**DOES NOT CLOSE.** The Chen/Selberg/switch machinery gives `π₂(x) ≤ (3.29956+o(1))·2C₂·x/log²x`
unconditionally and without level-2 — but this is a **fixed-offset distance-2 pair** statement. The
U-wall `5m ≤ 2n` is an **anti-concentration statement on the order of consecutive Goldbach gaps**,
of order `Θ(n)`, requiring the **level-2 gap-independence** input `H2.3/S-FLUC` (equiv. GCH).
No fixed-offset k-tuple upper bound transfers to `m`; the peak indicator `1_{g_{i−1}<g_i>g_{i+1}}`
is not a bilinear form, and the "close-pair 4-prime constellation" fails to even encode the peak
condition (it holds for all `n−1` consecutive pairs).

This is **not** a new wall but a re-derivation of the mission's already-known conclusion
(FINAL_STATUS §5.5, §5.15): the U-wall's load-bearing input is exactly the anti-alternation /
level-2 gap-independence statement (Beurling classification: wall ⟺ level-2). The Chen/switch
method is level-1 and cannot provide it. The route is **archived as expected**, not a breakthrough.

### What *would* close it (for future routing)
1. A bound on `b = #distance-2 peak pairs ≤ n/15` — i.e., control the **consecutive-gap joint
   distribution** (H2.3/S-FLUC/GCH). This is the only known route (eleven independent lines converge).
2. A **lower** bound on small gaps (twin-prime conjecture / GPY–Maynard direction) would help the
   *opposite* way, but it is open and strictly stronger than what Chen provides.

## Files / references
- This report: `F:\GoldBach\hpe_work\chen\REPORT.md`
- [Lichtman, "A modification of the linear sieve, and the count of twin primes", ANT 19:1 (2025), arXiv:2109.02851](https://export.arxiv.org/abs/2109.02851) — `π₂(x) ≲ 3.29956 Π(x)`
- [Penn State Math 571 §4 (Selberg sieve), π₂(x) ≤ 4C₂x/log²x + …](https://personal.science.psu.edu/rcv4/571s25/Class571-04.pdf)
- zbMATH Zbl 0662.10033 (Fouvry–Grupp 3.454 / Chen 0.71), Zbl 0588.10051, Zbl 0588.10042.
- Mission context: `F:\GoldBach\hpe_work\FINAL_STATUS.md` §5.5/§5.15, §2.4 (U-wall exact reduction).
