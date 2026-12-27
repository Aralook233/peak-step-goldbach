# hpe-combo — wild-pairing combination pass (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\combo`. Delegated by `lead`. **No submission.**
Principle: MOST-UNLIKELY pairings (user directive). Four wild pairings replace the
original three (the originals kept as §Secondary below).

Read: `sat`, `perfectoid`, `rl`, `compress`, `prob`, `census3` (ref.py +
failures_full_census.txt), `kiln`, `l2prob`, `chen`, `gpy`, `ot`, and MISSION.md
lines 43 (revmath) + 58 (beurling). All arithmetic exact (`math_execute` +
fractions).

---

## 0. Verdict up front

**None of the four pairings opens a route around the wall; all four reconfirm the
level-2 classification — but (A) produces a clean EXACT rescaling theorem, (B)
quantifies the wall's information content as 17 millibits, and (D) produces the
first clean failure-template dichotomy.** In order:

- **(A)** the lattice restriction (N≢0 mod3, gaps ≡0 mod6) rescales the rl
  ε*-curve **×3 in Gmax** (exact): ε*=2/3 moves 8→24 (Q={3,5}), rate 5→15. This
  *delays* the alternation but does **not** rescue the potential (ε*=2/3 = 0.667
  is still 2.5× above the wall's 4/15, and the certifiable window ε*≤4/15 only
  shifts 6→18, still ≪ log²N). The N≡0 mod3 mixed class is the *worse* (free)
  case.
- **(B)** the drift's information content is a **17.2-millibit/symbol entropy
  gap** (H(exchangeable)=0.9183 vs H(real)=0.9011), decomposed as
  −0.0324 (anti-persistence excess) + 0.02 (tie floor) = −0.0124 = E_N/n.
  Conditioning on (lattice, mirror, multiset) eats **none** of it — the gap is
  the non-uniformity of the order *given* the multiset, exactly the level-2
  carrier.
- **(C)** the failure-extinction at N=1,661,018 is **not** a fast-growth
  phenomenon: the search is polynomial (chain r_t ~ n/3ᵗ, total O(n)), so the
  P-H/Kirby–Paris mechanism does not apply. revmath's verdict stands (analytic
  Π₁, not independence).
- **(D)** the 3271 failures split **dichotomously**: 3175 (97%) FLAT (lower-wall,
  m/n<0.2, dies at N≤722,236) vs 96 (3%) ALTERNATING (upper-wall, m/n∈(0.40,0.43),
  5m−2n∈{1,2,4,5}, persists to N=1,661,018). Structural law: *failures ⟺ a
  bounded local flat-block OR an alternation block just over 2/5*; no third type.

**Strongest spark: (A).** It is the only pairing that yields a *new exact
theorem* (the ×3 lattice rescaling of ε*), which closes a real gap in the ledger
(the rl ε* curve was computed in the free class; the real chain is lattice). Its
honest content is negative (no rescue) but it is the cleanest, most reusable
statement of the four.

---

## (A) sat × perfectoid × rl — THE LATTICE THRESHOLD

### A.1 The three inputs, fused

- **sat** (unsat_core): the *only* binding constraint on admissible U-bad words
  is the **mod-3 reflected admissibility** (mod 5/7 clauses idle). So mod-3 is
  the arithmetic that matters.
- **perfectoid** (exact): for **N≢0 mod3, every interior gap ≡0 mod6** — the
  mod-3 staircase (gaps ≡2,4 mod6) is *forbidden* in the real chain; it lives
  only in the *relaxed* chain. For **N≡0 mod3** the gaps mix 0/2/4 mod6.
- **rl** (exact): ε*(Gmax,Q) = −(min admissible cycle mean). Q={3,5}:
  ε*=0 (Gmax≤4), 1/4 (=6), 2/3 (≥8). Computed in the **free** class (gaps 2,4,6,…).

**Fusion.** The rl ε* curve is over the *free* class, but the real N≢0 mod3
chain lives in the **6ℤ-lattice** class. Since every lattice gap is 3× a free
even gap, and ×3 preserves sign patterns and admissibility (see A.2), the lattice
class is **exactly** the free class rescaled by ×3.

### A.2 The ×3 rescaling is exact (why)

Gap word `g` → `3g`: comparisons (signs) invariant; span ×3; Gmax ×3; span-rate
×3. Admissibility (rl §3: "every odd q≤Q divides Δ′" + "some residue class ≤1
hit") is preserved:
- **q coprime to 3** (5,7,…): ×3 is a bijection mod q ⟹ admissibility mod q
  preserved exactly.
- **q=3**: all lattice offsets ≡0 mod 3, so classes 1,2 mod 3 are hit 0 times
  (≤1) — condition survives.
Hence `ε*_lattice(Gmax) = ε*_free(Gmax/3)` exactly, for Gmax ≥ 6.

### A.3 The lattice ε* table (exact)

| class | ε*=0 | ε*=1/4 (cert) | ε*=2/3 (alt) |
|---|---|---|---|
| free Q={3}      | Gmax≤2 | —       | Gmax≥4  (2,4; rate 3) |
| **lattice Q={3}**   | Gmax≤6 | —       | **Gmax≥12 (6,12; rate 9)** |
| free Q={3,5}    | Gmax≤4 | Gmax=6  | Gmax≥8  (2,8,2,8,4,6; rate 5) |
| **lattice Q={3,5}** | Gmax≤12 | **Gmax=18** | **Gmax≥24 (6,24,6,24,12,18; rate 15)** |

Threshold shift **×3** (4→12, 8→24); rate shift **×3** (3→9, 5→15); certifiable
window shift **×3** (6→18). All exact.

**Key refinement (new).** The *naive* lattice alternation `(6,12,6,12)` is
**inadmissible for Q={3,5}** (Δ′=18, 5∤18). The true Q={3,5} lattice witness is
`(6,24,6,24,12,18)` = 3×(rl's `(2,8,2,8,4,6)`), Δ′=90, Gmax=24, rate 15,
admissible (offset walk mod 30 = 0,6,0,6,0,12,0 — class 12 hit exactly once).

### A.4 Answer to the lead's question

**Does the lattice class have ε* ≤ 4/15 at larger Gmax?** *Formally yes, but it
is a uniform rescale, not a rescue.*
- The certifiable window (ε*=1/4 < 4/15) moves **6 → 18** (×3).
- But ε*=2/3 = 0.6667 is **2.5×** the wall's 4/15 = 0.2667, and it appears at
  Gmax=24 (lattice). The real max-gap ~ log²N ≫ 24, so **both** classes fail the
  potential at real density.
- The **N≡0 mod3 mixed class** (gaps ≡{0,2,4} mod6) is *not* lattice-restricted,
  so it keeps the free-class ε*=2/3 at Gmax=4/8 — the **worse** case. The lattice
  (N≢0 mod3) is the *nice* case that delays alternation ×3 but cannot close.

**Verdict (A):** no rescue; but the ×3 rescaling is a clean exact statement that
correctly relocates the rl ε* curve to the real chain's lattice class. It also
exposes that the "relaxed-class" alternating witnesses sat/rl use (gaps 2,4,8,…)
are **not realizable** in the N≢0 mod3 chain — the real chain's alternation is
3× more expensive, yet still not expensive enough to certify the wall.

---

## (B) compress × prob — MAX-ENTROPY ⟹ DRIFT-FREE

### B.1 The premise, made precise

Maximal-entropy conditional laws ⟹ p_t = 1/2 ⟹ drift a_t = A_{t−1}(2p_t−1)+1/3
has E[a_t]=0 ⟹ A_n = o(n). The drift is *exactly* the deficit of the conditional
law from maximal entropy. compress measured h_top = log 3 (maximal complexity,
p(L)~3^L) but metric rate h ≈ 0.98 bits (anti-persistent Markov, P(same)≈0.32).

### B.2 The drift's entropy gap (exact)

The exchangeable null (uniform order of the gap multiset, prob §2.1 exact) has
P(same sign)=1/3 ⟹ **H_null = h₂(1/3) = 0.918296 bits**. The real chain
(N=2²⁰) has P(same)=0.317 ⟹ **H_real = h₂(0.317) = 0.901089 bits**.

> **Entropy gap = 0.017207 bits/symbol ≈ 17.2 millibits.**

Decomposition (exact identity): `E_N/n = S/n + 1/3 = 2(P(same)−1/3) + P(tie)`
= 2·(−0.01633) + 0.02 = **−0.03267 (anti-persistence excess) + 0.02 (tie floor)
= −0.01267** ≈ measured −0.0124. So the drift is the *net* of a strong
order-1 anti-persistence excess (−0.033) and a discreteness tie floor (+0.02).

### B.3 Does conditioning eat it? — NO

- **lattice** ⊥ order: perfectoid exact (`sign ⊥ v_p` identically 0; the mod-6
  lattice constrains gap *values*, never their *order*). l2prob §4b confirms
  b/n≈2/15 for both N≡0 and N≢0 mod3.
- **mirror** forced content is O(1) (antisymmetry + center pair; prob §4.2). The
  Θ(n) near-origin correlation is *not* the mirror's.
- **multiset** is the conditioning that *defines* the null: prob §2.1 exact
  `E[w_i | multiset, uniform order] = −1/3`. The drift *is* the deviation of the
  real order from uniform order **given** the multiset.

**The 17.2-millibit gap is therefore irreducible** — it is the information content
of the non-uniformity of the order, i.e. the level-2 carrier. It is tiny (1.9% of
the null's 0.9183 bits) but **detectable at 7.3σ** only because n≈10⁵ gives
~10⁻⁴ resolution. The wall's information content ≈ **17 millibits/symbol, not
explained by lattice/mirror/multiset.**

---

## (C) revmath × census3 — FAILURE-EXTINCTION AS FAST-GROWTH EXHAUSTION

### C.1 The data

3271 failures; by round t: 118 / 255 / 1094 / 1785 / 19; max failing N =
**1,661,018** (round 4). Failures become sparse at large N (round-4 failures
have huge gaps: …951,964 → 1,661,018).

### C.2 Honest assessment: NOT fast-growth

- The round-t check is `5m ∈ [n, 2n]` per round; the chain `r_t ~ n/3ᵗ`
  (geometric) has **total work O(n)**, so the search (scan even N, verify chain)
  is **polynomial** (≈N²/log²N for a full census).
- **P-H/Kirby–Paris** needs a function whose termination outpaces *every*
  PA-provably-total function (Goodstein/hydra/Ackermann growth). The wall's
  counterexample search is PA-provably-total (polynomial) — **no fast-growth
  witness exists**, exactly as revmath concluded (r_t ~ n/3ᵗ geometric decay).
- "No failure beyond N₀=1,661,018" is a **finite empirical fact**, not a provable
  bound; the census does not extend beyond its bound. There is no "termination
  proof of a fast-growing function" — the process terminates *quickly*, and the
  termination *location* is data, not theorem.

**Verdict (C):** the failure-extinction does **not** correspond to a
fast-growth bound (provable or otherwise). It is the finite fingerprint of a
Π₁ statement (the wall) that, if true, is true-analytic — not an independence
phenomenon. revmath's "wall = analytic open problem" is reconfirmed from the
census side.

---

## (D) census3 × beurling — FAILURE-TEMPLATE CLASSIFICATION

### D.1 Classification (parsed exactly from failures_full_census.txt)

| | count | frac | m/n at fail | N range |
|---|---|---|---|---|
| **FLAT** (lower wall, 5m<n) | **3175** | 97.1% | <0.2 (mostly [0.05,0.2)) | 32 … 722,236 |
| **ALT** (upper wall, 5m>2n) | **96** | 2.9% | (0.40, 0.43) | 412 … 1,661,018 |
| boundary | 0 | 0% | — | — |

By round: t=0 (101 flat/17 alt), t=1 (246/9), t=2 (1082/12), t=3 (1740/45),
t=4 (6/13). **Flat dominates early rounds; alt dominates round 4** (13 of 19).

### D.2 The alternating (upper-wall) cluster is razor-sharp

All 96 alt failures have `5m − 2n ∈ {1,2,4,5}` (e.g. 46/113 → 5·46−2·113 = 4;
55/135 → 5). Their m/n sits at **0.4026…0.4286**, clustering just above the
wall 2/5 = 0.4. This is beurling's "亏缺 ∈[1, k_max(N)−4]" (MISSION §101) made
concrete: the upper-wall violation is a **bounded excess**, not a Θ(n) gap.

### D.3 The structural law

**Failures ⟺ (a bounded local FLAT block that collapses the chain) OR (a bounded
local ALTERNATION block barely over 2/5).** Two disjoint families, no third type:
- **FLAT (lower wall)** = span-law protected (beurling (A)/L1+L2). These are
  combinatorial, and **die at N ≤ 722,236** — the flat-collapse template is
  *bounded* and exhausted.
- **ALT (upper wall)** = level-2 / anti-alternation (beurling (B): the span-56
  `[2,10,2,10,2,4,…]` alternating word). These are rare (3%) but **persist to
  N = 1,661,018** and are *not* exhausted by the census — exactly the level-2
  carrier.

**Verdict (D):** the failure set is cleanly dichotomous. The lower wall's
failures are a *finite, bounded* family (flat blocks, now enumerated and
exhausted ≤722k); the upper wall's failures are the *level-2* family
(alternation blocks), sparse and unbounded in the census. This is a sharp
empirical restatement of beurling's asymmetry (lower wall = span law, upper wall
= level-2), with the failure census as the witness.

---

## Secondary — the original three combinations (brief)

1. **prob×kiln×rl (drift recursion).** Drift d(x)=S/φ(P_x)+1/3 with exact stage
   injections −2/3 (stage 3), +1/2, +1/12, +1/40, +13/720 (stages 5+), telescoping
   to 0. Dual certificate: A_n=o(n) ⟺ potential Φ with slope ε→0 ⟺ min cycle
   mean ≥ −ε. Initial-segment residue = the transient the first N≪P_x steps see
   (full-period d(x)→0 but initial segment → −δ(x)). Three-layer drift: full-period
   →0, worst-cycle ε*=2/3, initial-segment ≈ −0.007.
2. **l2prob×chen/gpy (consecutive-window sieve).** The 5-gap window's offsets are
   *varying* (the gaps), so the fixed-offset Maynard criterion (M₄>6/θ) is
   orthogonal; Σ over offsets recovers n (not N/log⁴N), consecutiveness is a
   tautology (interior G-free by definition). No power restored — b=2n/15=Θ(n)
   is the level-2 object.
3. **prob×ot (variance-bias decomposition).** E_N = M_n + A_n; bias A_n/n ≈ 0.007
   vs fluctuation M_n/n ≈ 0.003 (1/√n). The W1 plateau (0.005–0.012, W1·√n grows)
   is **bias-dominated**, not fluctuation-dominated — the 7.3σ m/n bias is 100%
   drift. Drift is ≪ wall (0.007 vs 0.267, 38×) but nonzero and level-2.

---

## Final recommendation

1. **Fold (A)'s ×3 rescaling into the rl/ledger** as the corrected ε* curve for
   the real (lattice) chain. It is the only *new exact theorem* here and removes
   a real mis-specification (rl's free-class witnesses are not realizable in the
   N≢0 mod3 chain).
2. **Record (D)'s dichotomy** (flat ≤722k vs alternating →1.66M) as the empirical
   confirmation of beurling's asymmetry; the 96 alternating failures are the
   cleanest finite witness of the level-2 upper wall.
3. **(B) and (C) are confirmatory** — no new route; they quantify the wall
   (17 millibits; polynomial search, no independence) and should be logged, not
   pursued.
4. **No submission; no proof.** All four pairings reconfirm: the wall is the
   level-2 gap-independence statement (H2.3/S-FLUC/GCH), and the only untried
   lever remains the anti-alternation input itself.

## Files

- `REPORT.md` — this report. Failure census parsed from
  `..\census3\failures_full_census.txt` (3271 rows); exact arithmetic via
  `math_execute`.
