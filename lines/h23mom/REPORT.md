# H2.3 via second moments over N — h23mom (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\h23mom`. **No submission.** Briefings read: `atg/REPORT.md`
(gtzie/ empty → fallback), `lsr/REPORT.md`, `u24/REPORT.md`, `newtool/hpe-epsilon/hpe_notes.md`,
plus `cover/REPORT.md`, `h23scan/REPORT_h23scan.md`, `newtool/hpe-epsilon/hpe_items.md`,
`lit2/REPORT.md`. No `hpe-gtz-ie` report exists in the tree; the "average asymptotics"
available are atg T1/T2 and the PNT pair count (quoted below).

## 0. Verdict (up front)

**Almost-all H2.3 via second moments over N is NOT reachable from the level-1
moment inputs (Σ r(N)², GTZ 8–16-prime counts, SW/BV/MV, GRH). The method reduces
almost-all H2.3 to a SHARP second moment Σ_N E_N² = o(X³/log⁴X) — a hypothesis of
exactly the same depth as the desk (the W2 level-2 wall, now in L²-over-N form).
Verdict: NEEDS HYPOTHESIS Y (= H23-L2 below); not DEAD — the short-range part is
provably negligible and the transfer lemma is exact — but the long-range
(disjoint-window) second moment sits at the *trivial constant scale* X³/log⁴X
= Θ(X n̄²), and no known level-1 moment moves it below that scale.**

The one genuinely new positive fact (Thm 2): the **index-short-range** (overlapping
windows) part of Σ_N |D(N)|² is O(Σ_N n) = O(X²/log²X) = o(X³/log⁴X), provably, by a
combinatorial count alone (the Selberg/span machinery of u24 is **not even needed**).
The obstruction is entirely the **index-long-range** (disjoint-window) part, which is
exactly the same level-2 object lsr isolated, and which averaging over N does not tame
below the level-1 second-moment scale.

---

## 1. Setup and the operative statistic

Desk convention (hpe_notes.md, verified row-exact by h23scan): N even;
G(N) = {s_1<…<s_n} full antipodal set, n = r(N); gaps g_i = s_{i+1}−s_i (palindrome
g_j = g_{n−j}); d_i = g_i − g_{i−1} (i = 2..n−1, antisymmetric d_i = −d_{n−i+1});
S = Σ_{i=2}^{n−2} sign(d_i) sign(d_{i+1}); **E_N := S + (n−3)/3** (Eulerian-centered;
S_model = −(n−3)/3 exact by sign exchangeability).

**H2.3 (almost-all form, the target).** For all but o(X) even N ≤ X:
  E_N ≥ −(4n/15 + o(n)).
(Equivalently the failure density ρ(X) := X^{-1}·#{even N≤X : E_N < −(4/15)n} → 0.)

The "window-sum defect" D(N) of the brief is the cot-weighted level-3 window sum
deficit; the cleanest object for the second moment is E_N itself, which is a
**3-gap-local bounded statistic**:
  E_N = Σ_{i=2}^{n−2} f_i ,  f_i = sign(d_i)sign(d_{i+1}) + 1/3 ,  |f_i| ≤ 4/3.
(Every window sum L3(a,b) = Σ_i ζ^{c·(s_{i−1},s_i,s_{i+1},s_{i+2})}, Σc=0, is a
4-element consecutive-window exponential sum; E_N is its cot-weighted sign projection.
The second-moment analysis below is written for E_N and holds verbatim for each
per-frequency defect D_{a,b}(N) = L3(a,b) − (n−3)μ(a,b), since |f| ≤ 4/3 ⇒ the same
O(n)/Σn short-range bound and ≤ Σ n² long-range bound apply with the phase.)

## 2. Moment decomposition (exact)

**Thm 1 (double-sum).** E_N² = Σ_{i,i'=2}^{n−2} f_i f_{i'}. Split by index distance
|i−i'|, and sum over even N ≤ X:

  Σ_N E_N² = Σ_N Σ_{|i−i'|≤2} f_i f_{i'}  +  Σ_N Σ_{|i−i'|≥3} f_i f_{i'}
           =: M_short(X)  +  M_long(X).                                          (1)

Same split for |D_{a,b}(N)|² = Σ_{i,i'}(w_i−μ)(w̄_{i'}−μ̄) with w_i = ζ^{c·s_{(i)}}:
near (|i−i'|≤3, overlapping 4-windows) vs far (disjoint 4-windows), reproducing lsr
Thm 1 (i) but now summed over N.

## 3. Short-range part — provably negligible (new)

**Thm 2.** M_short(X) ≤ (16/9)·5·Σ_N (n(N)−3) ≪ X²/log²X = o(X³/log⁴X).

*Proof.* For |i−i'|≤2 the two 3-windows share ≥1 gap-index, so f_i f_{i'} is a bounded
functional of ≤5 gaps and |f_i f_{i'}| ≤ (4/3)² = 16/9; there are ≤ 5(n−3) such pairs
per N. Summing over even N ≤ X uses Σ_N n(N) ~ c₁X²/log²X (PNT pair count). ∎

This is the global form of lsr's "near part is benign" and it needs **no** Selberg and
**no** span budget: the index-overlap count is O(n) and each term is O(1). (The u24
reflected-Selberg bound controls the *size* of individual window configurations, which
matters only if one wants the short-range part at sharper scale; at second-moment scale
the combinatorial bound already suffices.)

## 4. Long-range part — the wall (unchanged by averaging over N)

For disjoint windows (|i−i'|≥3) the two windows involve 8 distinct primes, and for the
per-frequency defect the phase factors: w_i w̄_{i'} = ζ^{c·(s_{(i)}−s_{(i')})}
= ζ^{c·(p_{(i)}−p_{(i')})} because Σc=0 — **independent of N**. Hence

  M_long(X) = Σ_{N≤X} Σ_{disjoint consecutive-window pairs} ζ^{c·(p−p')} − (model terms).

**Thm 3 (trivial/provable bound).** |M_long(X)| ≤ Σ_{N≤X} n(N)² = Σ_{even N≤X} r(N)²
  = (c₂+o(1))·X³/log⁴X,  with c₂ a computable absolute constant.

*Proof.* |ζ^{…}| ≤ 1 and #(disjoint window pairs) ≤ n²; the model cross-terms
(2Re((n−3)μ̄L3) and (n−3)²|μ|²) are each O(n²) per N, absorbed. Σ r(N)² is the
classical second moment of the Goldbach function (see §7). ∎

**Why averaging does not close it (the crux).** The "consecutive-window" constraint is
the order-statistic/exclusion factor Π_{p₁<r<p₄}(1 − 1_{r, N−r prime}) — an unbounded
family of linear-form conditions, **infinite complexity** (atg T5), and it survives
Σ_N. The disjointness *does* decouple (level-1), but consecutiveness does not:
  · dropping consecutiveness replaces L3 by the all-4-tuples object U3, whose second
    moment Σ_N|U3|² ~ Σ_N n⁴ ~ X⁵/log⁸X sits **X²/log⁴X ≈ 2.98×10⁷ (at 2²⁰)** *above*
    the window scale (atg §2 T6, X³/log⁶X ≈ 6.8×10⁹ for A/W — same wall, re-derived);
  · the model subtraction (n−3)μ is engineered to cancel the *mean* phase; whether the
    residual over disjoint pairs is o(n²) is precisely lsr's level-2 statement LSR-2,
    now averaged over N — open (W2: fixed-h only, Heath-Brown 1983 / Tao–Teräväinen
    2021; all-h only under Siegel-exceptional, Matomäki–Merikoski arXiv:2112.11412).
So the best unconditional long-range bound is the trivial |phase| ≤ 1, i.e. **Thm 3 is
sharp at the level-1 moment scale, and nothing better is available.**

## 5. The transfer lemma (exact) and the scale gap

**Thm 4 (second moment → almost-all).** Let B(X) = {even N≤X : E_N < −(4/15)n}. Then
  |B(X)| ≤ (225/16)·Σ_{N≤X} E_N²/n(N)².                                            (2)

*Proof.* N∈B ⇒ E_N²/n² > 16/225 ⇒ 1_{N∈B} < (225/16)E_N²/n²; sum. (Cantelli's
one-sided form gives the same with σ²/(σ²+(m+4/15)²), m = mean of E_N/n.) ∎

**Scale bookkeeping (explicit exponents).** n̄ ~ X/log²X (~5456 at 2²⁰); #even N≤X ~ X/2;
  · diagonal/trivial scale:  Σ_N n² ~ X·n̄² ~ **X³/log⁴X**;
  · fluctuation scale (GCH): Σ_N n  ~ **X²/log²X** = (X/log²X)⁻¹·(X³/log⁴X) — smaller
    by **n̄ ≈ X/log²X ≈ 5456 at 2²⁰**.
With Thm 3 (Σ E_N² ≤ (16/9)Σ r(N)² ≪ X³/log⁴X) and n(N) ≫ N/log²N a.a. (Montgomery–
Vaughan), (2) gives **|B(X)| ≪ X**, i.e. failure density ≤ O(1) — **trivial**. To get
|B(X)| = o(X) one needs Σ_N E_N² = o(X³/log⁴X), i.e. the variance σ² := X^{-1}Σ e_N²
(e_N = E_N/n) must **vanish**. Measured (h23scan): sd(E_N/n) ≈ 0.0043 at 1e7, decaying
≈ n^{−0.38} — empirically σ² → 0, but this is the *unproven* content.

**The mean does not rescue it.** Σ_N E_N = (4/3)Σ_N(n−3) − 2Σ_N C(N) − Σ_N D0(N)
(atg T3, exact); Σ_N C, Σ_N D0 are order-statistics with only the trivial
0 ≤ C,D0 ≤ n−3 bound, so the mean of e_N is **itself open** (atg §4), and even a
favorable constant mean leaves Cantelli needing σ² → 0.

## 6. The hypothesis left (exact statement)

**H23-L2 (L²-over-N second-moment hypothesis).**
  Σ_{even N≤X} E_N² = o(X³/log⁴X),
equivalently M_long(X) = o(Σ_{N≤X} r(N)²): the disjoint-window (lag-|h|≥3)
autocorrelation of the Goldbach gap chain, summed over N, matches its i.i.d./model
prediction to o(1) relative error.

- **Sufficient for the desk:** H23-L2 + Thm 4 ⇒ |B(X)| = o(X) ⇒ almost-all H2.3.
- **Implied by GCH / S-FLUC** (|E_N| ≪ n^{1/2+ε}, ε<1/2 ⇒ Σ E_N² ≪ Σ n^{1+2ε}
  = o(X³/log⁴X)) — so H23-L2 is no stronger than the hypothesis already on the desk,
  and it is the sharp averaged form of it.
- **Not implied by:** Σ r(N)², GTZ 8–16-prime linear-system counts (which sit at
  X⁵/log⁸X and X³/log⁴X respectively, the trivial/wrong scale), SW/BV/MV, GRH
  (the fixed-N walls W1/W2 of hpe_notes §5 are unchanged by summing over N).
- **Equivalence.** H23-L2 ⟺ (global H2.3 in L² form) ⟺ the LSR-2 level-2 statement
  averaged over N. This is the same wall W2 the atg route hit, restated in the
  second-moment language; the second-moment route produces **no reduction of depth**.

## 7. Moment inputs used (unconditional, with citations)

1. **Σ_{N≤X} n(N) = #{p+q ≤ X} ~ c₁X²/log²X** — PNT / classical Goldbach pair count
   (c₁ = half the twin-prime-type constant; e.g. Vaughan, *The Hardy–Littlewood
   Method*, 2nd ed. (1997), Ch. 3). Used for Σ n in Thm 2.
2. **Σ_{even N≤X} r(N)² = (c₂+o(1))X³/log⁴X** — the classical second moment of the
   Goldbach representation function (4-prime equation p+q=p′+q′ via the circle
   method). Unconditional since **Estermann, "On the representations of a number as
   the sum of two primes", Proc. London Math. Soc. (2) 44 (1938) 159–179**; clean
   modern treatment in Vaughan (1997) and Hua, *Additive Theory of Prime Numbers*
   (1965). This is the level-1 moment the disjoint-block decoupling uses, and it is
   *exactly* the trivial scale (Thm 3).
3. **Σ_{N≤X} C(n(N),4) = α∞·Πα_p·X⁵/log⁸X(1+o(1))** (atg T1) — the all-4-tuples
   (8-prime) count, finite complexity ≤3, unconditional by Green–Tao–Ziegler
   (arXiv:math/0606088, Def 1.5/Lemma 1.6/Cor 1.7/Thm 1.8) + GTZ 2012/GT 2012. This
   is the "8–16-prime GTZ count" the brief cites for the disjoint part — and it sits
   **X²/log⁴X ≈ 3×10⁷ (2²⁰) above** the window scale, so it certifies nothing about
   Σ_N E_N² (atg §2 T6).
4. **Montgomery–Vaughan almost-all r(N)** (Acta Arith. 27 (1975) 353–370): r(N) =
   (1+o(1))C₂·Π_{p|N,odd}(p−1)/(p−2)·N/log²N off ≪ X^{1−δ}, C₂ = 0.6601618… — supplies
   the denominator n(N) ≫ N/log²N in the transfer (2).
5. **Reflected Selberg uniform 12-prime bound** (u24 Lemma 1) — available but **not
   needed** for the second-moment short-range (Thm 2 already closes it).

*Negative status (lit2/REPORT.md, audited 2020–2026):* no located theorem gives
growing-shift binary/tuple correlation at span ≪ log²N (fixed-h only unconditionally;
all-h only under Siegel-exceptional, Matomäki–Merikoski 2021). This is precisely what
M_long(X) = o(Σ r(N)²) would require, so H23-L2 is open.

## 8. Bottom line

1. **Exact transfer.** Σ_N E_N² = M_short + M_long (Thm 1); |B(X)| ≤ (225/16)Σ E_N²/n²
   (Thm 4). Almost-all H2.3 ⟸ Σ_N E_N² = o(X³/log⁴X).
2. **Provable:** M_short ≪ X²/log²X = o(X³/log⁴X) (Thm 2, trivial); M_long ≪ Σ r(N)²
   ≪ X³/log⁴X (Thm 3, classical). Together: Σ_N E_N² ≪ X³/log⁴X ⇒ |B(X)| ≪ X — the
   **trivial** Chebyshev density O(1).
3. **The gap is a factor n̄ ≈ X/log²X** between the fluctuation scale (X²/log²X) and
   the level-1 scale (X³/log⁴X). Closing it = proving the disjoint-window second
   moment is o(Σ r(N)²) = the level-2 wall W2 in L²-over-N form. Averaging over N
   does **not** convert this to a level-1 moment: the consecutiveness/exclusion factor
   is infinite-complexity and survives Σ_N (atg T5); the only level-1 decoupling (all
   4-tuples, GTZ) sits 10⁷–10⁹ above the target scale.
4. **Verdict: NEEDS HYPOTHESIS Y = H23-L2** (Σ_{N≤X} E_N² = o(X³/log⁴X)), which is
   exactly S-FLUC/GCH in L²-over-N form and no weaker than the desk. The second-moment
   route is a **restatement**, not a reduction: it sharpens H2.3 into a clean
   variance-vanishing statement and proves the short-range part is free, but the
   long-range part remains the open W2 wall. **Not provable from Σ r(N)² + GTZ + GRH.**

## 9. Files

* `REPORT.md` — this report. (Analysis is analytic; no new numerics were needed —
  all measured anchors are quoted from h23scan/hpe_notes/lsr, which are row-exact
  against the desk.)
