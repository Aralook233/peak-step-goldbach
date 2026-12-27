# ATG feasibility probe (route ③): global-to-local contradiction for L-goldbach-hpe18v-peaks

Workdir `F:\GoldBach\hpe_work\atg`. **No submission.** Briefing read:
`newtool/REPORT.md`, `newtool/hpe-epsilon/{hpe_notes,hpe_items}.md`, `prove_b/REPORT.md`.
Verification base: GT 2010 *Linear equations in primes* (arXiv:math/0606088),
Def 1.5 / Lemma 1.6 / Cor 1.7 / Thm 1.8 read in full text; GTZ 2012
(arXiv:1009.3998) + GT 2012 MN(s) complete the finite-complexity case.
Numeric constants computed with the math engine (values below).

## 0. Verdict (up front)

**DEAD as a proof route; its almost-all endpoint is not reachable either.**
Every candidate ingredient is either (i) provable but at a scale that is blind
to the window statistic (off by X³/log⁶X ≈ 6.8×10⁹ at 2²⁰, and 15X⁴/log¹⁰X ≈
6.9×10¹³ for the 12-prime certificates), or (ii) exactly the fixed-offset
("binary"/infinite-complexity) wall — which is strictly stronger than pointwise
r(N). The contradiction argument has **zero force**: the only known global
bounds (S ≥ −(n−3), C ≤ n−3 per N) are compatible with universal failure at
any density ρ ∈ [0,1]. The best conceivable outcome — the almost-all theorem
E_N ≥ −(4n/15+o(n)) for all but o(X) N — is equivalent to a global upper bound
Σ_N(C + D0/2) ≤ (4/5+o(1))Σ_N n(N), for which **no known technology produces
any constant below the trivial 1.0** (optimal upper-bound sieve: 80.16·N/log²N
≈ 64.5× the target at 2²⁰, flat in N up to polylog drift). The route collapses
to the global (L¹ over N) form of the H2.3 bridge of hpe_items — a restatement,
not a reduction. No counterexample to the desk found (consistent with
hpe_notes: 0 violations above 2·10⁵ up to 10⁷).

## 1. Exact global identities (new, verified by desk arithmetic)

Notation as in hpe_items: G(N) full antipodal set, n = |G(N)|, gaps g_i,
d_i = g_i − g_{i−1}, C = #turning points, S = Σ sign(d_i)sign(d_{i+1}),
E_N := S + (n−3)/3, D0 = tie-adjacency count, W = 3 − B + 2T1 + T0.

- **T3 (exact).** From I11 (2C = (n−3) − D0 − S): S = (n−3) − 2C − D0, hence
  **E_N = (4/3)(n−3) − 2C − D0**, and globally
  **Σ_{N≤X} E_N = (4/3)Σ(n(N)−3) − 2Σ_N C(N) − Σ_N D0(N)**.
- **T4 (exact).** From I3/I4 (2(m−m_v) = B + D0 − 2T1 − T0, C = m + m_v):
  **Σ_N m(N) = (1/2)Σ_N C(N) + (1/4)Σ_N(B + D0 − 2T1 − T0)**.
- **Desk ⟺ (exact).** 5m ≤ 2n ⟺ **C + D0/2 ≤ (4/5)n − 3/2 + W/2**;
  5m ≥ n ⟺ **C + D0/2 ≥ (2/5)n − 3/2 + W/2** (re-derivation of Thm 4 in
  (C, D0)-form; consistent with hpe_items H2.3 exactly).
- **Provable part.** Σ_{N≤X} n(N) ~ #prime pairs p+q ≤ X ~ c₁X²/log²X (PNT,
  no r(N) input). **Everything else in T3/T4 — ΣC, ΣD0, ΣT — has no known
  bound beyond the trivial 0 ≤ C, D0 ≤ n−3, 0 ≤ T ≤ n−3 per N.** In
  particular the tie terms are NOT provably negligible: the GTZ-provable
  upper bound for the global tie count (all mirrored 3-APs of G(N), no
  consecutiveness; finite-complexity system, complexity ≤ 3, provable today)
  is Θ(X³/log⁶X) = 56.8·𝔖₆·Σn at X = 2²⁰ — *weaker* than the trivial T ≤ n.
  (Measured ties/n = 0.0201 at 2²⁰, decreasing — empirical o(n), not provable.)

## 2. (a) Global sums as counts of prime solutions to linear systems

**T1 (provable, exact theorem).** The ALL-tuples global count
Σ_{N≤X} C(n(N),4) = #{p1<p2<p3<p4, q_j = N−p_j: all 8 prime, p1+q1 = … =
p4+q4 ≤ X} is a **nondegenerate finite-complexity system**: 8 affine-linear
forms in 5 variables (p1..p4, q1; q_j = p1+q1−p_j), no two affinely dependent,
complexity ≤ t − dim(Ψ̇) = 3. The row-space of its 3×8 equation matrix
(p1+q1−p2−q2, p1+q1−p3−q3, p1+q1−p4−q4) has no element with ≤ 2 nonzero
entries (verified: any combination with ≤ 2 nonzero coefficients vanishes).
Hence, **unconditionally** (GT 2010 Main Theorem; GI(s) and MN(s) now known
for all s by GTZ 2012 and GT 2012):
  **Σ_{N≤X} C(n(N),4) = α∞·Π_p α_p · X⁵/log⁸X · (1 + o(1))**,
with α∞ = volume of the chamber {0 ≤ x1<x2<x3<x4, 0 ≤ y ≤ 1, x_j, y−x_j ∈
[0,1]-scaled} and α_p the p-adic densities of the 3-equation system
(computable; the leading local factor β_p = p⁵(p−2)³/(p−1)⁶ for p > 4).
**No pointwise r(N) is used anywhere.**

**T2 (provable).** Σ_N r(N)² = #{p1+q1 = p2+q4... } = #{p1+q1 = p3+q3 ≤ X}
~ c₂·X³/log⁴X: one equation in 4 prime unknowns, nondegenerate, provable
(Theorem 1.8, A = (1,1,−1,−1); classical circle method).  Same for the tie
system (s, s+h, s+2h, N−s, N−s−h, N−s−2h): finite complexity, provable,
Θ(X³/log⁶X) (weak, see §1).

**T5 (the window sums are NOT finite-complexity systems).**
Σ_N S(N) = Σ_{N≤X} Σ_{i=2}^{n−2} sign(d_i)sign(d_{i+1}) is a sum over
**consecutive 4-windows** = reflected 8-prime configurations carrying the
exclusion factor Π_{p1<r<p4}(1 − 1_{r prime}1_{N−r prime}) — a product of
~(p4−p1) ≈ c·log²N factors, i.e. an unbounded family of linear-form
conditions. It is an **order-statistic of the chain (nearest-neighbor
statistic)**, not a linear-system count. Consequence — **T6 (scale gap,
exact)**:
  per N: A(N)/W(N) = C(n,4)/(n−3) = n³/24·(1+o(1)) = **2.54×10¹⁰ at 2²⁰**;
  globally: ΣA/ΣW = (α∞Πα_p/24·(2c₁)⁻¹)·X³/log⁶X = **6.8×10⁹ at X = 2²⁰**
  (computed X³/log⁶X/24 = 6.77×10⁹).
The GTZ main term of T1 exceeds the window scale by X³/log⁶X; **an asymptotic
with error o(X⁵/log⁸X) contains zero information about the Θ(X²/log²X)-sized
window sums**, and the trivial majorization C(N) ≤ A(N) (windows ⊆ 4-tuples)
is vacuous by 6.8×10⁹. This is the same measured wall as REPORT.md §A
(decoupling factor 988 at level 2), here at level 3–4 with exact exponent.

## 3. (b) Can the consecutiveness exclusion be handled?

**(i) Fixed windows = fixed offsets = infinite complexity — open even before
the exclusion.** Summing over fixed gap-shapes (a,b,c): for fixed (a,b,c),
Σ_{N≤X} #{p1: p1, p1+a, p1+a+b, p1+a+b+c, N−p1, N−p1−a, … prime} — the forms
p1 and p1+a are **affinely dependent** (parallel linear parts), so by GT 2010
Def 1.5/Lemma 1.6 the system has **infinite complexity** — it "encodes a
binary problem" exactly as twin primes (n, n+2) and fixed-N Goldbach (n, N−n)
do. Moreover the count factors: ≈ (1/2)·K(S)² with K(S) = #{n ≤ X/2 :
n+s prime ∀ s ∈ S}, |S| = 4 — the **fixed 4-tuple count, square**: HL with
d = 1, t = 4, open (no asymptotic for any fixed admissible tuple of size ≥ 2;
Maynard-type methods give only "≥ 2 primes in a 50-tuple", nothing for
k = 4 as a count). Upper bounds exist per shape (Selberg ≪ C₄S(S)X/log⁴X,
C₄ = 2⁴·4! = 384) but diverge over shapes.
**(ii) Sieve over shapes (optimal span split, constants exact).**
C(N) = C_{≤H} + C_{>H}; each window spans 3 gaps, Σ(window spans) ≤ 3(N/2),
so C_{>H} ≤ 1.5N/H; C_{≤H} ≲ C₈·(H/2)³·N/log⁸N (C₈ = 2⁸·8! = 10,321,920;
~H³ even gap-shapes with turning pattern). Optimizing H = (4/C₈)^{1/4}log²N:
  **C(N) ≲ 80.16·N/log²N** (= 1.4142·C₈^{1/4}·N/log²N),
which at 2²⁰ equals **64.5× the needed 4n/5** (437,400 vs 6,782), and is flat
in N (≈ 64.5×·(1.554/(n log²N/N))) up to the H2.4 drift — it **never closes**.
(Reproduced prove_b's b-analog: 5N/log²N = 48.3× n/15 at 2²⁰ ✓.) The TV/global
bound m ≤ TV/4 ≤ N/4 is 38.7× the target at 2²⁰ — vacuous (REPORT G2).
**(iii) Thinning (Poisson series).** The exclusion expands into
Σ_j (−1)^j [#(4+j)-reflected tuples at fixed offsets inside the window]; each
fixed-j term is an infinite-complexity system (fixed offsets), and j runs up
to ≈ 2c·𝔖(N) ≈ 8–30 (prove_b: k ≈ 12 + 2c·S(N)) at offsets ≤ c·log²N:
**needs HL for reflected k-tuples, k ≈ 12–30, uniform in span up to c·log²N
with error o(N/log^k N)** — strictly beyond fixed-k HL, beyond GRH, beyond
every known averaged binary-correlation result (Matomäki–Merikoski
arXiv:2112.11412 needs Siegel-exceptional input for all-h binary correlations;
Mikawa-type averaging covers H ≪ X^{1/3}, not polylog offsets).

## 4. (c) Contradiction? or at best almost-all?

**Zero contradiction force — quantified.** The only unconditional global
inputs are the per-N trivialities −(n−3) ≤ S ≤ n−3 (equivalently
0 ≤ C, D0 ≤ n−3). A failure of U requires S ≤ −3n/5 − W; a failure of L
requires S ≥ n/5 − W. Consistency with the trivial bounds requires
ρ·(−3n/5 − W) + (1−ρ)(n−3) ≥ −(n−3), i.e. **ρ ≤ 2(n−3)/(8n/5−3+W) → 1.25**,
and ρ·(n/5 − W) + (1−ρ)(−(n−3)) ≤ (n−3), i.e. **ρ ≤ 5/3** — both > 1:
**any failure density ρ ∈ [0,1] is compatible with everything provable,
including ρ = 1.** The ATG dual certificate makes it worse, not better:
ρ-density of U-failures forces Σ_N b(N) ≥ ρ·(n̄/15)·X (prove_b Thm U(iv)),
while the best provable bound on the certificate configurations (all reflected
12-prime alternating windows, no consecutiveness — a nondegenerate
finite-complexity system, provable by GTZ at Θ(X⁶/log¹²X)) exceeds this by
**15·X⁴/log¹⁰X ≈ 6.9×10¹³ at 2²⁰** (computed X⁴/log¹⁰X = 4.6×10¹²). The
L-certificate (E > n/5 − 6 forced blocks) is identical in scale.

**Almost-all endpoint — unreachable, and it is exactly global H2.3.**
The almost-all theorem E_N ≥ −(4n/15+o(n)) for all but o(X) N is equivalent
(by T3) to **Σ_{N≤X}(C(N) + D0(N)/2) ≤ (4/5+o(1))Σ_N n(N)**. Known bounds:
trivial 1.0·Σn; optimal sieve 51.6·n per N (worse than trivial); TV-bounds
worse still. No known technology yields any constant < 1.0, while 0.8 is
needed — and even the weaker *global-average* form (Eulerian centering
Σ_N E_N = o(Σn), i.e. ΣC ≈ (2/3)Σn) is an L¹-over-N statement of the open
joint-gap-law (W2) content: the known almost-all machinery (Chudakov–Estermann–
van der Corput / Montgomery–Vaughan for r(N)) is a Parseval/L² argument on
Σ_{p+q=N}-type sums, and the window/turning statistics are **not functions of
those sums** — no Parseval identity exists with S(N) or C(N) on one side
(Thm 5's cot-form only re-expresses S as a q-average of the L3 window sums,
which are themselves the open object). **Hence the almost-all theorem is a
hypothesis of the same depth as the desk — the route produces nothing.**

## 5. (d) Where pointwise r(N) first enters

The route has three candidate steps:
1. **All-tuples global asymptotic (T1): provable, no r(N) anywhere.**
2. **Passage to windows:** needs either
   (2a) *decoupling at fixed N* — the level-1 twisted binary sums, whose
   main term is r(N)·c_q(a)/φ(q)·(1+o(1)) — **this is the first step that
   requires pointwise r(N)** (hpe_notes §3, H2.1; GRH suffices; BV/SW/MV do
   not), or
   (2b) *thinning/fixed-offset* — needs reflected k-tuple HL, k ≳ 12, at
   offsets ≤ c·log²N: strictly stronger than pointwise r(N) (which is the
   d = 1, t = 2 infinite-complexity system (n, N−n) itself, GT 2010 Ex. 1).
3. **Local sign algebra (T3/T4): exact, no input.**
The critical path is (2b): **the window statistic is blocked one step before
r(N) is ever needed, by an input that strictly implies (and is not implied
by) pointwise r(N).** If the route instead insists on (2a), pointwise r(N) is
the first obstruction (H2.1: max_a |T(a) − n·c_q(a)/φ(q)|/n ≈ 0.01–0.06
measured vs main scale n/φ(q) — factor ≈ 56 at 2²⁰, hpe_items), and even
granting GRH the route still dies at (2b). **The global argument cannot
avoid both walls: it needs the fixed-offset wall at its first substantive
step.**

## 6. Bottom line

1. The global sums Σ_N m(N), Σ_N S(N), Σ_N E_N reduce **exactly** (T3/T4) to
   Σ_N C(N) and Σ_N D0(N) — global order-statistics (turning/tie counts) of
   the Goldbach chain — plus the provable pair count Σ_N n(N).
2. The candidate linear-system objects are **provable** (all-tuples T1 at
   Θ(X⁵/log⁸X), second moment T2, tie system) but sit **X³/log⁶X ≈ 6.8×10⁹
   (2²⁰) above** the window scale, so they certify nothing about the window
   statistic; the 12-prime dual certificates are off by 15X⁴/log¹⁰X ≈
   6.9×10¹³.
3. The consecutiveness exclusion is not sieve-friendly: fixed offsets are
   infinite-complexity ("binary") systems per GT Lemma 1.6 — open even
   without the exclusion (fixed 4-tuple counts squared) — and the optimal
   shape-summed upper-bound sieve is 64.5× above the target, flat in N.
4. **No contradiction is possible** (trivial bounds admit ρ = 1); the
   almost-all endpoint is exactly the global form of the H2.3 bridge and no
   known method reaches any constant below the trivial one.
5. **Feasibility verdict: DEAD (proof); almost-all: not attainable — it is
   the open hypothesis itself (global H2.3).** The first obstruction, stated
   exactly: the fixed-offset (degenerate/infinite-complexity) reflected
   k-tuple counts at offsets ≤ c·log²N — the d = 1, t ≥ 2 Hardy–Littlewood
   wall — needed at the very first step (2b), before pointwise r(N) (which
   enters at the decoupling step (2a) and is strictly weaker than what (2b)
   requires). Recommendation: do not allocate further rounds to route ③; its
   content is now fully documented as a restatement of the W2/H2.3 wall in
   averaged form.

## 7. Files / method notes

* This REPORT.md (all constants computed with the local math engine; values:
  C₈ = 10,321,920; 80.1588; 64.4847; C₄² = 147,456; 48.2677; 0.4; 0.8; 1.25;
  1.6667; 1.6243×10¹¹; 56.7817; 2.5390×10¹⁰; 4.6115×10¹²; 6.7679×10⁹;
  38.6506; 0.2667; 0.5333).
* Literature verification: arXiv only (Semantic Scholar tools unavailable in
  this session — no AI4Scholar API key; not retried). GT 2010 full text read
  (Def 1.5, Lemma 1.6, Cor 1.7, Thm 1.8, Ex. 1 quoted verbatim in §3/§5);
  GTZ 2012 (arXiv:1009.3998), GT 2012 (arXiv:0807.1736) cited for the
  completion GI(s)/MN(s) ∀s. Negative claim "no known results on the joint
  law of within-chain Goldbach gaps" rests on arXiv keyword absence plus the
  sweeps recorded in hpe_notes/prove_b (Chirre–Valås Hagen arXiv:2512.23534,
  Halupczok arXiv:1212.4406, Matomäki–Merikoski arXiv:2112.11412 are
  N-argument/short-interval results; none touch the within-chain structure).
