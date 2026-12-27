# lsr report — long/short-range decomposition of the level-3 error (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\lsr`. **No submission.** Briefings read:
cover/REPORT.md, newtool/hpe-epsilon/hpe_notes.md, u24/REPORT.md, knapsack/REPORT.md,
padic/REPORT.md. Numerics: `lsr2.py` / `final.py` (N = 2^16, 2^20, exact),
`counterexample.py`. Identities verified exactly (id2 ≈ 1e-8); anchors reproduce
the desk (n = 8478, S = −2931, D = 930, q = 1861 at 2^20).

## 0. Verdict (up front)

**The long/short decomposition is exact, and it isolates the wall as a
LONG-RANGE (level-2) phenomenon. It does NOT close the wall, and no level-1
input of any strength can close it: the level-1 route is DEAD; the needed input
is level-2 (uniform all-shift binary correlation).**

1. **Exact split.** `|L3(a,b)|² = Σ_h A_h`, `A_h = Σ_j w_{j+h} w̄_j` (lag-h
   autocorrelation of the window sequence `w_j = ζ^{a d_j + b d_{j+1}}`).
   Near (`|h| < r`, overlapping windows) is provably `O(r n)` and measured
   small; Far (`|h| ≥ r`, disjoint windows) is level-2.

2. **The sup-form failure is ~100% long-range and at LOW frequency.** At 2^20
   the sup `emax = 0.198` is attained at **(k,l) = (2,−2)** — an asymmetric
   low-frequency pair — and the discrepancy there is **99.7% FAR** (disjoint
   windows). The far autocorrelation A_h is **flat in h**: the far defect
   `D_far(r) = Σ_{|h|≥r}(A_h − N_h|μ|²)` is Θ(n²)-scale and ≈ 99% of it sits at
   `|h| ≥ 40` (no correlation length). "Optimize r" is degenerate: r* = 1, no gain.

3. **Far part is level-2, not level-1.** `A_h = Σ_j ζ^{Σ_t c_t(v_{j+h+t}−v_{j+t})}`,
   `c = (a, b−2a, a−2b, b)`, is the lag-h **binary correlation** of the balanced
   chain V. Level-1 equidistribution — already ε₁ ≈ 0.013 at 2^20 — does NOT
   control it: a counterexample has max|F_V|/n ≤ 0.17 yet S = −0.91(n−3) (a
   U-wall violation).

4. **Verdict: NEEDS LEVEL-2 INPUT.** The wall is the uniform all-shift binary
   correlation (H2.3 S-FLUC / uniform reflected HL k-tuples) — wall W2, open
   unconditionally and not closed by GRH. Short-range needs only local
   congruence + span (already in hand).

---

## 1. Decomposition theorem (exact)

Desk convention (hpe_notes.md): G(N) full antipodal set, n = r(N), gaps
g = diff(G) (len n−1), d = diff(g) (len n−2, d_i = g_i − g_{i−1}), D = max|d|,
q = 2D+1, ζ = e^{2πi/q}. Windows `w_j = ζ^{a d_j + b d_{j+1}}`, j = 0..N_w−1,
N_w = n−3, `L3(a,b) = Σ_j w_j`. Ĝ(t) = (1/n)Σ_j ζ^{t g_j}; i.i.d. gap mean
`μ(a,b) = Ĝ(−a)Ĝ(a−b)Ĝ(b)` (|μ| is the convention-free scale; the report's
model M = n Ĝ(a)Ĝ(b−a)Ĝ(−b) = n conj μ is its conjugate).

**Thm 1 (long/short decomposition).** With `A_h = Σ_j w_{j+h} w̄_j` and
`N_h = N_w − |h|`:

  (i)   `|L3(a,b)|² = Σ_{h=−(N_w−1)}^{N_w−1} A_h`   **(exact; id2 ≈ 1e-8)**.

  (ii)  **Short-range.** For r ≥ 1,
        `|Σ_{|h|<r}(w_j−μ)(w̄_{j+h}−μ̄)| ≤ (2r−1)N_w(1+|μ|)²` (combinatorial).
        Measured near part is ≪ this bound (local structure is benign).

  (iii) **Long-range.** For |h| ≥ 3 the windows are disjoint and
        `A_h = Σ_j ζ^{Σ_{t=1}^4 c_t(v_{j+h+t} − v_{j+t})}`, c = (a, b−2a, a−2b, b):
        the **lag-h binary correlation** of the balanced chain (level-2).

  (iv)  **Long-range defect.** `D_far(r) := Σ_{|h|≥r}(A_h − N_h|μ|²)` is the exact
        level-2 content (convention-free: uses |μ|²). The i.i.d. model holds iff
        A_h ≈ N_h|μ|² for all h ⟺ D_far small.

The reflection symmetry of the palindrome gives the exact law
`L3(a,b) = L3(−b,−a)` (verified; e.g. |L3(1,3)| = |L3(3,1)|), and both μ and
conj μ satisfy the same law — the model-centering convention does not change the
defect scale |μ|².

---

## 2. Numerics (N = 2^20, n = 8478, q = 1861)

Anchors reproduce the desk. Level-1 sums are already near-GRH:
|F_V(t)|/n ∈ {0.005, 0.007, 0.009, 0.013, 0.014} for the non-zero window
coefficients c_j.

Discrepancy `R = L3 − (n−3)μ`, near/far split of |R|² (near = |h|<1 diagonal is
shown at r=1):

| (a,b) | |R|/n | near(r=1) | far(r=1) | far share | D_far(r=1) |
|---|---|---|---|---|---|
| (1,0)  | 0.002 | 2093 | −1773 | (cancels) | 1.3e5 |
| (1,1)  | 0.000 | 2056 | −2043 | (cancels) | 2.6e4 |
| (2,2)  | 0.000 | 5117 | −5111 | (cancels) | 2.4e4 |
| (1,−1) | 0.109 | 4592 | **+856202** | 0.995 | 2.4e5 |
| (2,1)  | 0.111 | 4572 | **+879193** | 0.995 | 1.4e5 |
| (3,1)  | 0.155 | 6720 | **+1730745** | 0.996 | 2.6e5 |
| **(2,−2)** | **0.198** | 7856 | **+2811608** | **0.997** | 2.2e5 |

At the model-true frequencies (1,0),(1,1),(2,2) near and far have opposite signs
and cancel to ~0; at the failing asymmetric frequencies the discrepancy is a
**positive far (disjoint-window) excess**, 99.5–99.7% long-range. `(2,−2)` is the
sup-form argmax: emax = 0.198 = sup|L3 − n μ|/n, **a low-frequency pair**, not a
high-frequency one.

**No correlation length.** far-defect(r) for (1,−1): 477458 (r=1) → 472908 (r=40):
99% of the level-2 defect sits at |h| ≥ 40. The window sequence has persistent
correlation across the whole chain — this is why no threshold r closes the wall
and why fixed-h inputs are insufficient (one needs all h up to n).

**Optimized split.** far is flat in r and near grows ~ r, so the bound
|R| ≤ √(near + far) is minimized at r = 1 and gives |R| = 0.11n … 0.198n at the
failing frequencies — far above the cot-weighted target ε ≈ 1/(15 L_q²) ≈ 0.015
and above the sup-form target 2/15 = 0.133 at the argmax. No r closes it.

---

## 3. Counterexample: level-1 flat ⇏ wall (the level-1 route is dead)

**Lemma (level-1 does not imply level-3).** For every large n, q there is an
antipodal set V ⊂ Z/qZ, |V| = n, with max_{t≠0}|F_V(t)|/n arbitrarily small
(O(√n)/n) yet S(V) = −(n−3) (U-wall violation).

*Construction.* Twin clusters {u_j, u_j+2} at equidistributed u_j, reflected
antipodally: gaps alternate (2, large, 2, large, …), d_i alternates sign, so
S = −(n−3) − O(1); while F_V(t) = (1+ζ^{2t})F_U(t) + (1+ζ^{−2t})F̄_U(t) = O(√n).

*Verified:* n = 400, S = −365 = −0.91(n−3) (Eulerian −0.33n), max|F_V|/n = 0.172,
mean = 0.034. So the brief's level-1 input `|Σ_{s∈G} e(as/q)| ≤ ε₁n` for any
ε₁ > 0 is **compatible with the wall failing**: **no level-1 input closes either
wall.**

---

## 4. What input suffices (exact statement)

To close via this decomposition one needs the **level-2** statement:

> **(LSR-2):** for all (a,b) and all |h| ≥ 3,
> `|A_h(a,b) − N_h·|μ(a,b)|²| ≤ δ_h·n` with `Σ_{|h|≥3} δ_h ≤ ε²/2`,
> i.e. the lag-h binary correlation of the Goldbach chain matches its i.i.d.
> prediction uniformly in h.

Equivalently (hpe_notes.md): H2.3 S-FLUC `E_N := S + (n−3)/3 ∈
[−(4n/15+1+W), 8n/15−1−W]`, or uniform reflected HL k-tuples. This is wall W2:
open unconditionally, fixed h only (Heath-Brown 1983, Tao–Teräväinen 2021), all h
only under the Siegel-exceptional assumption (Matomäki–Merikoski 2021). GRH does
not close it. The short-range part needs nothing beyond local congruence + span
(knapsack/cover), already in hand.

---

## 5. Bottom line

1. **Exact decomposition** (Thm 1, id2 ≈ 0): |L3|² = Σ_h A_h; near O(r n)
   provable / far level-2.
2. **The wall is long-range**: sup-form emax = 0.198 at (k,l) = (2,−2), 99.7% of
   the discrepancy in the disjoint-window (far) part; A_h is flat (no correlation
   length, 99% of the defect at |h| ≥ 40), so r-optimization is degenerate
   (r* = 1) and closes nothing.
3. **Level-1 route is dead**: the far part is a level-2 binary correlation;
   level-1 flatness (ε₁ ≈ 0.013 at 2^20) is compatible with S = −(n−3)
   (counterexample).
4. **Needed input**: level-2 (LSR-2 / H2.3 S-FLUC / uniform reflected HL
   k-tuples), constant ε²/2 — the same wall W2, now as a uniform all-shift
   binary-correlation bound with exact constants.

## 6. Files

* `lsr2.py` — Thm 1 identities, near/far split, far defect, autocorrelation
  profile, level-1 sums, cot-weighted SDD (N = 2^16, 2^20).
* `final.py` — report-convention sup argmax + near/far at N = 2^20.
* `argmax.py` — FFT sup argmax (superseded by final.py).
* `counterexample.py` — level-1-flat / level-3-maximal antipodal set.
* `lsr.py` — first draft (superseded).
* `REPORT.md` — this report.
