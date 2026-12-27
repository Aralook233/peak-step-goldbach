# Spectral Weil transfer — attack on W_GB (≡ GCH) via Kuznetsov / DI

Workdir `F:\GoldBach\hpe_work\kuznetsov`. Briefings read: `fqlift/W_GB_blueprint.md`,
`level3/REPORT.md`, `rhnote/uniform_h_second_moment.md`, `h23mom/REPORT.md`,
`newtool/hpe-epsilon/hpe_items.md`, `rephase/REPORT.md`. **No submission.**

## 0. Verdict (up front)

**The "Spectral Weil transfer" is a correctly-stated program, but it does not reduce the
depth of W_GB: it exchanges GCH (all-k reflected k-tuples) for a *strictly stronger* scalar
spectral estimate S_GB that is (i) on a non-automorphic weight (the binary Goldbach weight
`1_G`), (ii) at the square-root exponent δ=1/2 that *no* Kuznetsov/DI result achieves even for
the divisor function (best: δ=1/3, DI 1982), and (iii) at all orders k → O(log²N) that the
bilinear spectral method does not touch. Verdict: NEEDS-NEW-WORK.** The reduction (task 1) is
exact and clean; the spectral plan (task 2) is reachable-in-principle only at bounded k with
δ ≤ 1/3; the closing scalar S_GB (task 3) is falsifiable and quantified (δ_GB = 1/2 − ε,
uniformity H = N^{1/2}, all k ≤ O(log²N)) and sits **5.8× beyond** the known δ=1/3 at N=1e7;
the numerics (task 4) confirm the main term is the *reflected* singular series (with a genuine
mod-p obstruction the un-reflected theory lacks) but show **no observable power saving** at
accessible N.

---

## 1. Task 1 — the reduction, made precise (exact)

**Binary weight.** For even N, set `1_G(v) = 1_P(N/2+v)·1_P(N/2−v)` (v ∈ ℤ). Then
`1_G(−v) = 1_G(v)` (even in v) and `1_G(v)=1` ⟺ `N/2+v ∈ G(N)` in balanced coordinates.
G(N) = {p : p, N−p prime}.

**Reflected k-tuple count.** `R_k(δ;N) = #{t : t+δ_i ∈ G(N), i=1..k}`, `0=δ_0<δ_1<…<δ_{k−1}`.
Since `t+δ ∈ G(N) ⟺ t+δ prime ∧ N−t−δ prime`, with `t = N/2+v`:

```
R_k(δ;N) = Σ_v  Π_{i=0}^{k−1} 1_P(N/2+v+δ_i)·1_P(N/2−v−δ_i)
         = Σ_v  Π_{i=0}^{k−1} 1_G(v+δ_i)
         = Σ_v 1_P(N/2+v)1_P(N/2−v) · Π_{j=1}^{k−1} 1_P(N/2+v+δ_j)1_P(N/2−v−δ_j).   (⋆)
```

**(⋆) is the claimed k-fold shifted convolution**: one free variable v, k factors of the
*single* binary weight, 2k primality conditions. The reflection `p ↔ N−p` is *inside* `1_G`
(the evenness), which is what collapses the naive 2k independent prime variables to one
variable v. **Rank (number of summation variables) drops 2k → 1; degree (number of prime
factors) stays 2k.** This rank/degree distinction is the crux of §2–§3.

**Reflected singular series.** `𝔖_k(δ;N) = Π_p (1 − ν(p)/p)(1 − 1/p)^{−2k}`,
`ν(p) = |{δ_i mod p} ∪ {N−δ_i mod p}|` (the reflection folds N into the residues — this is
*not* the un-reflected 2k-prime series). δ is **reflected-admissible** iff ν(p) < p ∀p, which
is exactly `𝔖_k(δ;N) ≠ 0`.

**Consecutiveness correction (level3 Thm R3) is untouched.** The wall object `A_h` (hence
`L3(a,b)`, hence `4·SDD`) reduces to `Σ_{k≥8} Σ_{Δ} κ_h(Δ) R_k(Δ;N)` with `κ_h` a ζ-phase
(`Σc_h=0`); the E=∅ term is k=8 (16 primes) and the Möbius-inversion correction raises k to
h+4. So the *all-k, all-span* hierarchy enters verbatim: the spectral route must bound R_k for
**k up to O(log²N)**, not merely k=2.

---

## 2. Task 2 — the spectral path, planned (and its two hard walls)

**The dictionary (Weil II over F_q ↔ Kuznetsov over ℚ), applied to the binary weight.**

1. **Smooth + major-arc open.** Replace `1_P` by a smooth weight; open each prime indicator by
   its major-arc decomposition `S(α) = Σ_p e(αp) = (μ(q)/φ(q))W(η) + E` (rhnote Lemma 3.1,
   Siegel–Walfisz). The *diagonal* (q,q) part yields the main term `𝔖_k(δ;N)·N/log^{2k}N`
   (the product of expected densities — this is what rhnote §4 does at k=2). The *off-diagonal*
   (q≠q′ and minor arcs) is the fluctuation, and it is here that the classical circle method
   stalls at `log^{−A}` (Siegel–Walfisz ineffectivity, rhnote §10–11).

2. **Spectral lift of the off-diagonal.** The off-diagonal is a shifted convolution
   `Σ_{m−n=h} a_m b_n` (or its additive-character twist `Σ a_m b_n e(αm)`). The Kuznetsov
   trace formula + Deshouillers–Iwaniec spectral large sieve bound it with **power saving in
   the shift h**, the ℚ-avatar of Weil's square-root cancellation. This is the *only* mechanism
   that gives power saving (δ>0) rather than log-powers for shift-uniform sums; it is exactly
   the mechanism the wall needs and LSR-2 (magnitude) cannot deliver (rephase: signed cot-Re).

3. **Uniformity reachable in principle.** The DI machinery is uniform in `h ≤ H` with
   `H = X^{1/2}` (the diagonal/off-diagonal split in the spectral large sieve tolerates
   `H ≤ X^{1/2}`); this *is* far inside the needed span `≤ C_k log²N`. So the **uniformity
   range is fine in principle**.

**Wall A (degree, the fatal one).** Kuznetsov/DI bounds **bilinear** shifted convolutions
`Σ_{m−n=h} a_m b_n` (degree 2), and by iteration a **bounded** degree. The reflected object
`R_k = Σ_v Π_i 1_G(v+δ_i)` has degree **2k** (k binary weights = 2k prime indicators), and the
consecutiveness correction needs **k → O(log²N)**. A k-fold (all-k) spectral large sieve is the
function-field `SS Thm 1.3 = all-k Chowla` engine itself — over ℚ there is **no** k-fold
Kuznetsov/DI theorem for unbounded k. The reflection reduces *rank* (2k variables → 1), not
*degree* (still 2k). This is exactly the "no finite k suffices" decoupling wall of the
blueprint, and the spectral route does not remove it.

**Wall B (weight, the fatal one).** `1_G` is **not** an automorphic coefficient (nor a divisor
function, nor a Hecke eigenvalue). Kuznetsov applies to the Fourier coefficients of GL(2)
forms / to τ via the identity `τ = 1*1`; the "automorphic Goldbach" statement
(`1_G = μ-convolution of automorphic data`) is wide open. The passage `1_P → Λ/log` (partial
summation) destroys the automorphic structure. So step 2 of the blueprint is a *program*, not
a theorem, and it is not obviously weaker than GCH.

**Known exponents (honest comparison).**

| result | weight | exponent δ (error X^{1−δ+ε}) | notes |
|---|---|---|---|
| Deshouillers 1982 / DI 1982 | τ(n)τ(n+h) | **δ = 1/3** (X^{2/3+ε}) | first power saving, Kuznetsov |
| Blomer–Harcos 2008 | λ_f λ_g shifted | spectral decomposition, θ-aspect (θ=1/9, Kim–Sarnak) | no δ=1/2 |
| Michel–Venkatesh 2010 | subconvexity via shifted conv. | 0<δ<1/2 | no square-root |
| Holowinsky 2010 | sieve + shifted conv. | bounded degree | no all-k |
| **needed (S_GB)** | **binary weight 1_G, all k** | **δ = 1/2 − ε** | **open, beyond DI** |

Square-root δ=1/2 for *any* non-trivial weight's shifted convolution is open even for τ (DI
gives 1/3); for the non-automorphic binary weight at unbounded k it is strictly beyond every
named result.

---

## 3. Task 3 — the exact closing scalar S_GB, falsifiable with constants

**S_GB (Spectral Weil bound for the binary weight).** There is `δ_GB > 0` and `C ≥ 0` such
that, for every even N, every k with `2 ≤ k ≤ K(N) = ⌊C log²N/2⌋+4`, and every
reflected-admissible δ with `span(δ) ≤ C_k log²N`, the off-diagonal (spectral) part of the
k-fold shifted convolution satisfies

```
| Σ_v Π_{i=0}^{k−1} 1_G(v+δ_i)  −  𝔖_k(δ;N)·N/log^{2k}N |  ≤  C_k · N^{1−δ_GB} (log N)^{O(k)}.
```

**The scalar content is the single exponent δ_GB** (uniformity H=N^{1/2} and the k-range being
structural). **Target value: δ_GB = 1/2 − ε.**

**Budget check against ε_per ≈ 0.006 (numbers from math_execute, exact):**

* `n = r(1e7) ≈ 1.32·1e7/log²(1e7) = 50 810` (measured 8478 at 2^20).
* cot-kernel ℓ¹ norm `‖c‖₁ = 4L_q²`, `L_q = (1/π)ln(2D+1)`, `q = 2D+1 ≈ 3193` at 1e7 ⟹
  `L_q = 2.568`, `‖c‖₁ = 26.386`.
* per-frequency budget `ε_per = ε_U/‖c‖₁ = 0.1231/26.386 = 0.00467` (blueprint's "≈0.006"
  uses a slightly larger L_q; same order).
* **needed exponent** `δ_GB ≥ ln(‖c‖₁/ε_U)/ln n = ln(214.4)/ln(50810) = 0.4954 ≈ 1/2` at 1e7.
* **δ=1/3 (DI's best for τ)** gives relative error `n^{−1/3} = 0.0270`, cot-summed
  `26.4·0.0270 n = 0.71 n ≫ 0.123 n` — **insufficient by 5.8×**.
* **δ=1/2** gives `n^{−1/2} = 0.00444`, cot-summed `26.4·0.00444 n = 0.117 n < 0.123 n` —
  **sufficient, margin 1.05×** (or more, since the spectral large sieve bounds the cot-weighted
  sum *directly*, absorbing the cot into the character and avoiding the ‖c‖₁ factor).
* asymptotically `δ_threshold = ln(214.4)/ln n → 0`, so **any fixed δ>0 closes it at N→∞**;
  but the operative N≈1e7 regime needs **δ=1/2 exactly** (δ=1/3 first suffices only at N≳10^10,
  where `n^{−1/3}·‖c‖₁ ≈ 0.123`).

**Falsifiability.** S_GB is per-(k,δ,N) computable: `R_k` is a finite count, `𝔖_k` a
convergent product. A single (N,δ) with relative error exceeding `ε_per ≈ 0.005` at N≈1e7 (or
aggregate `|4·SDD − model| > 0.123n`) refutes it. **The numerics below already bound the
reachable regime and show no power saving is visible at N ≤ 10^6.**

---

## 4. Task 4 — numerical sanity experiment (done, `numeric_diag_offdiag.py`, `numeric_largeN.py`)

**Setup verified.** `1_G` even in v; `R_k(δ)=R_k(−δ)`; `R_k = Σ_v Π 1_G(v+δ_i)` exact.
**Reflected singular series verified structurally**: `𝔖_k = 0` ⟺ some `ν(p)=p`, i.e. a
residue class is fully covered. The **mod-3 obstruction is real and new**: for k=2, δ=(0,h),
N≡0 (mod 3) blocks h≡±1 (mod 3) (`𝔖₂(0,h;N)=0`, R₂=0 forced) — e.g. N=120 h=2,4,10 blocked at
p=3; h=6,30 admissible. The un-reflected 2k-prime singular series has *no* such N-dependence;
this N-fold is the signature of the reflection and is **correctly** predicted by ν(p) = |{δ}∪{N−δ}|.

**Main-term scale is right, pointwise convergence is NOT visible.** For admissible (N,h):

| N | h | R₂ | 𝔖₂ | main = 𝔖₂N/log⁴N | ratio R₂/main |
|---|---|---|---|---|---|
| 1e4 | 6 | 34 | 10.89 | 15.1 | 2.25 |
| 1e5 | 6 | 106 | 12.93 | 73.6 | 1.44 |
| 1e6 | 6 | 710 | 10.49 | 287.9 | 2.47 |
| 1e6 | 30 | 706 | 20.54 | 563.7 | 1.25 |
| 1e6 | 210 | 1254 | 41.19 | 1130.6 | 1.11 |

Ratios are O(1) (main term scale correct — the "spectral main term matches 𝔖_k" at the level
of *order*), but they do **not** converge to 1: `off/main ∈ [0.11, 1.7]` at 1e6 with a noisy
"δ_eff" fit (−0.14, 0.18, 0.25 across h). This is the honest numerical wall: the pointwise
reflected 2-tuple count fluctuates around 𝔖₂·N/log⁴N by O(1) relative at accessible N, because
(a) pointwise r(N) itself (level-1) only obeys the HL main term up to `log^{−A}` (rhnote §11.3
documents exactly this ratio ≈1.69 at X=1e5, drift ~8.1/log), and (b) the reflected 𝔖₂(h;N)
itself fluctuates with N (it is N-dependent). **No spectral power saving δ>0 is observable at
N ≤ 1e6** — consistent with the wall, not with a δ=1/2 engine.

**Higher k sparse at accessible N.** Admissible k=3: N=1000, δ=(0,30,60), R₃=2 vs main 3.23
(ratio 0.62). k=4: δ=(0,30,60,90), R₄=0 at N=1000. The asymptotic N/log^{2k}N is invisible
below N~1e6 for k≥3 (main term ~1–3 configurations).

---

## 5. Task 5 — verdict

**S_GB is: needs-new-work** (not provable-today, and *not* even "needs-a-named-spectral-result",
because no named spectral result is *sufficient*).

* **provable-today?** No. The reduction to a rank-1 k-fold convolution is exact (task 1), but
  the closing bound needs δ=1/2 on a weight (binary `1_G`) that is not automorphic, at all
  orders k→∞. Today's Kuznetsov/DI delivers δ=1/3 for τ (a *different, easier* weight) at
  bounded degree. Even a *verbatim binary-weight analogue of DI* (δ=1/3) fails the budget by
  5.8× at N=1e7.
* **needs-named-spectral-result?** No single named result closes it: DI (δ=1/3, τ),
  Blomer–Harcos (θ-aspect, cusp forms), Michel–Venkatesh (subconvexity), Holowinsky (sieve)
  are each at least one of {wrong weight, wrong exponent, bounded k}. The *weakest named result
  that would imply S_GB* is a **square-root (δ=1/2) shifted-convolution bound for the binary
  Goldbach weight, uniform in shift ≤ N^{1/2}, all k ≤ O(log²N)** — a hypothesis that does not
  exist in the literature and is *strictly stronger* than DI's τ-result; in fact it is
  equivalent in depth to W_GB/GCH itself (the k→∞ requirement is the all-k Chowla engine).
* **needs-new-work?** Yes. The only genuinely new lever this route offers is the *form*: a
  **single exponent δ_GB = 1/2 − ε** with a **single uniformity (H=N^{1/2})**, replacing the
  infinite family {R_k}_k. That is a clean, falsifiable conjecture (S_GB above), but it is a
  *restatement at the arithmetic level*, not a reduction: the reflection lowers rank but not
  degree, and Kuznetsov lowers neither. The honest conclusion matches the blueprint's own
  "Honest obstruction" — the "automorphic Goldbach" step and the all-k spectral large sieve
  are both open and neither is easier than the target.

**Bottom line.** The Spectral Weil transfer is a *correct dictionary* and produces a *correct,
falsifiable scalar conjecture* S_GB (δ_GB=1/2−ε, H=N^{1/2}, all k), which the numerics confirm
is set up on the right (reflected) singular series and the right main-term scale; but S_GB is
**strictly beyond every named spectral result** (δ=1/2 vs DI's δ=1/3, on a non-automorphic
weight, at unbounded k), so attacking W_GB this way **needs new work**, not a citation.

## 6. Files

* `numeric_diag_offdiag.py` — k=2..4 reduction, reflected singular series, mod-p obstruction,
  evenness/symmetry, small-N main-term vs off-diagonal.
* `numeric_largeN.py` — k=2 at N=1e4..1e6: main-term scale, off/main, δ_eff fit; admissible
  k=3/k=4 examples.
* `REPORT.md` — this report.
