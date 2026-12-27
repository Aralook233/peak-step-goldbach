# GTZ-IE attack on the AVERAGE over N of the consecutive-4-window sums

Workdir `F:\GoldBach\hpe_work\gtzie`. **No submission.** Briefings read:
`atg/REPORT.md`, `lsr/REPORT.md`, `level3/REPORT.md`, `u24/REPORT.md`,
`newtool/hpe-epsilon/hpe_notes.md`. All constants computed with the math engine.

## 0. Verdict (up front)

**DEAD as a proof route — but for a sharper reason than ATG's, and the lead's
free-variable IE is a *correct refinement* of ATG §3(iii), not a repeat of it.**

1. **The lead's plan avoids ATG's fixed-offset wall.** ATG §3(iii) expanded the
   consecutiveness exclusion at *fixed gap-shapes* (base elements `t, t+a, t+a+b, …`
   = fixed offsets = affinely-dependent/infinite-complexity systems). The plan
   instead leaves `p1<p2<p3<p4` and the interior `r`'s as **free variables** summed
   over `N ≤ X`. In this free setting **each IE term is a nondegenerate
   finite-complexity GTZ system** (complexity `3+k`), provable *today* for every
   fixed `k` — no degeneracy, no pointwise `r(N)`. This is a genuine improvement.

2. **But the route then dies at the scale gap, not the degeneracy.** Each IE term
   has GTZ main term `Θ(X^{5+k}/log^{8+2k}X)` (correction: the dilation power is
   `5+k`, not `5`). The `k=0` (decoupled all-tuples) term is
   `X³/log⁶X = 1.62×10¹¹` (`/24 = 6.77×10⁹`) times the true window sum
   `Θ(X²/log²X)`. The IE series is therefore a **divergent alternating series
   whose terms grow from `10²⁰` to `10²³⁷⁰` and must cancel to `5.7×10⁹`** — the
   cancellation is the whole content and is exactly the open joint-gap law (GCH/W2).

3. **No cutoff + Selberg tail rescues it** (§4): the tail is not "small", it must
   *cancel*; the reflected Selberg bound controls mass, not ζ-phase cancellation.

4. **The explicit main term is not GTZ-attainable** (§5): the averaged window sum's
   main term is the empirical (data-dependent) decoupled prediction
   `Σ_N n·Ĝ(−a)Ĝ(a−b)Ĝ(b)` at scale `X²/log²X`, invisible to any `𝔖·X^d/log^t`.

5. **Uniformity needed vs published (§6):** GT 2010 / GTZ 2012 GI(s) / GT 2012 MN(s)
   are all *fixed-complexity*. The route needs uniform-in-complexity *and*
   power-savings-in-the-convex-body GTZ — neither exists — *and even then* the
   scale gap means the endpoint is GCH, not a GTZ consequence.

Bottom line: **provable-today = the exact IE identity + each `T_k`'s GTZ asymptotic
(fixed k); needs-named-uniformity = uniform-in-`s` GTZ (not the actual blocker);
DEAD = the averaged H2.3/L3-defect asymptotic** (the blocker is the `X³/log⁶X`
scale gap = divergent alternating IE series = the joint-gap law itself).

---

## 1. The IE identity (exact)

N even; `G(N) = {p ∈ [3,N−3] : p, N−p prime}`, `n = r(N) = |G(N)|`. The
consecutive-4-window sum (hpe_notes §1.1) is a sum over consecutive 4-tuples:

    L3(a,b) = Σ_{i} ζ^{a d_i + b d_{i+1}}
            = Σ_{(x1<x2<x3<x4) consecutive in G(N)} ζ^{ c1 x1 + c2 x2 + c3 x3 + c4 x4 },

`c = (a, b−2a, a−2b, b)`, `Σ c_j = 0` (so the balanced form `v = x − N/2` is
clean; the weight is a fixed character once the modulus `q = 2D+1` is fixed).

**Def.** `(p1<p2<p3<p4) ∈ G(N)` is *consecutive* ⟺ no `r ∈ G(N)` with
`p1 < r < p4`, `r ∉ {p2,p3}`.

**Prop 1 (exact IE).**
`1_{consec}(p1,p2,p3,p4) = Σ_{R ⊆ (p1,p4)∩ℤ∖{p2,p3}} (−1)^{|R|} ∏_{r∈R} 1_{r∈G(N)}
 = Σ_{k≥0} (−1)^k Σ_{p1<r1<…<rk<p4, r_i∉{p2,p3}} 1_{r1,…,rk ∈ G(N)}`.

Finite sum (`k ≤ p4−p1−3`); `r ∈ G(N)` ⟺ `r` and `N−r` prime. Exact; no error.

Hence, averaged over N:

    Σ_{even N≤X} L3(a,b;N) = Σ_{k≥0} (−1)^k T_k ,   (**)

    T_k = Σ_{N≤X} Σ_{p1<p2<p3<p4} Σ_{p1<r1<…<rk<p4, r_i≠p2,p3}
          ζ^{c·p} · 1_{p_j, N−p_j, r_i, N−r_i  all prime ∀ j,i}.

---

## 2. The k-th term is a finite-complexity GTZ system (exact)

For fixed `k`, `T_k` counts prime values of a linear system:

* **Free variables:** `(p1,p2,p3,p4, r1,…,rk, N) ∈ ℤ^{5+k}` — `d = 5+k`.
* **Linear forms (t = 8+2k):** `ψ_j = p_j (j=1..4)`, `ψ_{4+i} = r_i (i=1..k)`,
  `ψ'_j = N − p_j (j=1..4)`, `ψ'_{4+i} = N − r_i (i=1..k)`.
* **Nondegenerate:** no two forms are affinely dependent. In particular the would-be
  binary pair `p_j` and `N−p_j` have linear parts `(+1)·e_j` and `(−1)e_j + 1·e_N`
  — *not* parallel, because `N` is a free variable (this is the entire difference
  from the fixed-N / fixed-offset wall).
* **Complexity:** `s = t − d = (8+2k) − (5+k) = 3+k` (finite). For `k=0` this is
  ATG's T1 (complexity 3, `Θ(X⁵/log⁸X)`).
* **Convex body:** the order constraints `{0<p1<p2<p3<p4<N≤X, p1<r1<…<rk<p4,
  r_i∉{p2,p3}}` form a convex polytope dilated by `X` (GTZ handles convex bodies).

**Prop 2 (GTZ, per fixed k).** Unconditionally (GT 2010 Main Theorem; GI(s), MN(s)
for all s by GTZ 2012 / GT 2012), for each fixed `k`:

    T_k = 𝔖_k · X^{5+k} / log^{8+2k}X · (1 + o(1)),

`𝔖_k = β∞(k)·Π_p β_p(k)` the singular series (`β∞` = sorted-chamber volume including
the `1/k!`; `β_p` = p-adic local densities, supported on the mirror-admissible
lattice, u24 §2). **No pointwise `r(N)` enters anywhere.**

**Correction to the plan's step (2):** the dilation power is `X^{5+k}`, not `X⁵`.
The `r`'s range over the *full* interval `(p1,p4)` whose length is a free variable
up to `N` (the IE is over *all* 4-tuples, not just consecutive ones), so their
volume contribution is `X^k`, not `(log²N)^k`. The log-power `8+2k` is correct.

---

## 3. The main-term series does not converge usefully (the scale gap)

The true object has magnitude (weight is unimodular, so `|L3| ≤ n−3`):

    Σ_{N≤X}(n(N)−3) ~ c₁·X²/log²X  = 5.72×10⁹  at X=2²⁰.

The `k`-th GTZ main term, with `z = X/log²X`:

    T_k ~ 𝔖_k X^{5+k}/(k! log^{8+2k}X) = [X⁵/log⁸X] · z^k/k! ,   z = 5456.18 (X=2²⁰).

| quantity | value at X=2²⁰ |
|---|---|
| `T_0` (decoupled all-tuples, ATG T1) | `X⁵/log⁸X = 9.29×10²⁰` |
| true window sum `Σ_N(n−3)` | `X²/log²X = 5.72×10⁹` |
| ratio `T_0 / Σ(n−3)` | `X³/log⁶X = 1.624×10¹¹` |
| ratio with chamber `1/24` | `6.768×10⁹` (= ATG T6 ✓) |
| term growth `T_{k+1}/T_k` | `z/(k+1) = 5456/(k+1)` |
| max |`T_k`| at `k≈z` | `e^z/√(2πz) = 10^2369.6` |

Consequences:

1. **Divergence.** The terms grow monotonically up to `k ≈ z = 5456`, where
   `|T_k| ≈ 10^2370`, then decay. The "main-term series" `Σ_k (−1)^k T_k` is a
   divergent alternating series with ~2370-digit terms.
2. **Its formal limit is wrong.** If `𝔖_k` were constant, `Σ_k (−1)^k z^k/k! =
   e^{−z} ≈ 0` — but the true sum is `X²/log²X ≫ 0`. So the GTZ leading terms do
   **not** resum to the answer; the answer is a sub-leading correction.
3. **Mechanism (exact).** Consecutive windows live in the *small-span* sub-chamber
   `p4−p1 = 3 gaps ~ log²N`; this sub-chamber is a fraction
   `(log²X/X)³ = 6.16×10⁻¹²` of the 4-tuple chamber. GTZ's leading term integrates
   the uniform density over the *full* chamber (span up to `N`), so it sees only the
   large-span tuples; the small-span residue `X²/log²X` sits at relative depth
   `log⁶X/X³ = 6.16×10⁻¹²` inside the `o(1)` error. Capturing it requires error
   `o(log⁶X/X³) = o(6×10⁻¹²)` — a secondary-term / power-savings statement far
   beyond GTZ, and (by the exact reduction to `S`) *equivalent* to the joint-gap law.

This is ATG's T5/T6 "scale gap" re-derived through the IE lens: the window sum is
Θ(X²/log²X), the all-tuples (decoupled) object is Θ(X⁵/log⁸X), and IE is exactly
the statement that the difference is a divergent alternating series of the higher
terms — the same `X³/log⁶X ≈ 6.8×10⁹` wall, now at the level of the averaged object.

---

## 4. Cutoff K = c·loglog N and the Selberg tail — fails

`loglog(2²⁰) = 2.63`, so `K = c·loglog N ~ 3–5`. But `T_K ~ z^K/K! ~ 5456⁴/24
≈ 3×10¹⁴ ≫ 5.7×10⁹`, and the tail `Σ_{k>K} (−1)^k T_k` is *not* small: its leading
term alone exceeds the entire target. The reflected Selberg upper bound (u24 Lemma 1)
is pointwise per offset set, `R_k(δ) ≪ 𝔖(δ)·N/log^{2k}N`, uniform in `δ`; summed
over offset sets it reproduces the huge scale `X^{5+k}/log^{8+2k}`. It bounds the
*mass* of tuples, not the ζ-phase *cancellation* that `T`'s smallness is made of
(level3 §3a; the lsr §3 twin-cluster counterexample shows level-1 flatness is
compatible with maximal level-2 defect). No `K` makes the tail negligible relative
to `X²/log²X`, because the tail is not small — it must cancel, and the required
cancellation (10¹¹ relative) is the open joint-gap law. **Step (3) fails.**

---

## 5. The explicit main term is not GTZ-attainable

The target main term for the averaged window sum is the decoupled i.i.d. prediction

    Σ_{N≤X} n(N)·μ(a,b;N),   μ = Ĝ(−a)Ĝ(a−b)Ĝ(b),

where `Ĝ` is the **empirical** gap Fourier transform of each `G(N)` — a
data-dependent, order-statistic quantity at scale `X²/log²X`. It is *not* of GTZ
form `𝔖·X^d/log^t`. GTZ can only produce the decoupled all-tuples object (`k=0`,
`X⁵/log⁸`) with a clean constant; the coupled (consecutive) object's main term is
invisible to it (scale gap, §3). Therefore "state the AVERAGE H2.3 theorem with
constants" reduces to **restating GCH in averaged form**, not to a theorem:

> **Averaged H2.3 (= averaged S-FLUC, the endpoint).** For all `a,b`,
> `Σ_{N≤X} L3(a,b;N) = Σ_{N≤X} n(N)μ(a,b;N) + o(Σ_N n(N))` —
> i.e. `Σ_{N≤X} E_N = o(Σ_N n(N))` and `Σ_N(C + D0/2) ≤ (4/5+o(1))Σ_N n(N)`
> (ATG T3/T4 exact identities). This is **equivalent to** the joint-gap law / GCH
> in averaged form; it is not a consequence of any GTZ theorem.

---

## 6. Which GTZ uniformity is needed, and does the literature cover it?

To make the IE series usable one needs, jointly:

* **(U1) Uniformity in complexity** `s = 3+k` for `k` up to `K = c·loglog N` (and,
  for the full window, up to `~log²N`). Published results are all **fixed-s**:
  GT 2010 Main Theorem (any *fixed* finite s), GTZ 2012 GI(s) (fixed s), GT 2012
  MN(s) (fixed s). **No uniform-in-s bound with s → ∞ exists. NOT covered.**
* **(U2) Power-savings / secondary-term in the convex body**, sufficient to isolate
  the small-span sub-chamber at relative depth `log⁶X/X³`. GTZ gives the leading
  term with `o(1)` *relative* error only. **NOT covered** (and not in the direction
  of any published refinement).
* **(U3) The cancellation itself.** Even granting (U1)+(U2), `Σ_k (−1)^k T_k` must
  cancel to relative accuracy `6×10⁻¹²`. This is **not a GTZ uniformity at all**:
  it is exactly the joint-gap law (GCH / W2 / averaged S-FLUC), the open statement
  the route was trying to prove. GRH does not close it (level-1 only, hpe_notes §2.2).

**Precise hypothesis-vs-conclusion:** GT 2010/GTZ 2012/GT 2012 conclude the
asymptotic *for each fixed finite-complexity system*; the averaged window sum is a
*series over an unbounded family* of such systems with an alternating sign, and its
convergence is a *cancellation statement about the joint gap law*, not a statement
about any single system. The published theorems give `T_k` for fixed `k`; they give
nothing about `Σ_k (−1)^k T_k` beyond the identity (**).

---

## 7. Bottom line

1. **Exact reduction delivered.** Prop 1 (IE identity) is exact; Prop 2 gives each
   `T_k` as a finite-complexity (`3+k`) GTZ system with main term
   `𝔖_k X^{5+k}/log^{8+2k}X`, provable today for fixed `k`, no pointwise `r(N)`,
   no fixed-offset degeneracy (the free-`N` setting kills the binary wall).
2. **The lead's plan is a genuine refinement of ATG §3(iii)**: it replaces the
   fixed-offset (infinite-complexity) expansion by a free-variable (finite-complexity)
   one. This part is correct and worth recording.
3. **The route still dies**, now at the scale gap: the IE series is a divergent
   alternating series (terms `10²⁰ → 10²³⁷⁰`) that must cancel to `5.7×10⁹`; the
   answer is a `6×10⁻¹²`-relative sub-leading (small-span) residue, equivalent to
   the joint-gap law. No cutoff + Selberg tail, and no published (or strengthened)
   GTZ, isolates it.
4. **Verdict: DEAD (proof route).** Averaged H2.3 / averaged L3·SDD-defect is a
   restatement of GCH (averaged S-FLUC), not a consequence of IE + GTZ. The
   endpoint `provable-today` is only the identity + fixed-`k` asymptotics; the
   `X³/log⁶X ≈ 1.6×10¹¹` gap is irreducible and identical to ATG's T6, lsr's W2,
   level3's GCH, and u24's deficit.

## 8. Constants (math engine)

`log(2²⁰)=13.8629`, `log⁶=7.098×10⁶`, `X³=1.153×10¹⁸`, `X³/log⁶=1.624×10¹¹`,
`/24=6.768×10⁹`, `X/log²=5456.18`, `X⁵/log⁸=9.293×10²⁰`, `X²/log²=5.721×10⁹`,
`log⁶/X³=6.156×10⁻¹²`, `max|T_k| (k≈5456)=10^2369.6`.
