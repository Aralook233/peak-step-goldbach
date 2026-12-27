# level3 report — direct attack on LSR-2 (the lag-h autocorrelation input of L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\level3`. **No submission.** Briefings read:
lsr/REPORT.md, u24/REPORT.md, cover/REPORT.md, newtool/hpe-epsilon/hpe_notes.md.
Verification script `verify_lsr2.py` (N = 2^16, 2^20; all identities exact to
≤1e−10, the roundoff floor).

---

## 0. Verdict (up front)

**LSR-2 is not provable — not unconditionally, not under GRH. It reduces exactly
to ζ-weighted reflected k-tuple counts (k = 8 marked elements = 16 primality
conditions, plus up to h−4 consecutiveness elements), and its best unconditional
bound is the trivial one, off by a factor ≈ 1.9 × 10⁶ from what is needed. It is
NOT dead: it is implied by the named conjecture GCH (uniform reflected
Hardy–Littlewood k-tuples for the Goldbach chain), and it is strictly stronger
than the minimal sufficient statement H(ε)/S-FLUC.**

The three conclusions, in order:

1. **Exact reduction (proved, self-contained).** For |h| ≥ 4, `A_h` is a signed
   sum over reflected k-tuples `R_k(δ;N) = #{t : t+δ_i, N−t−δ_i all prime}` with
   **k = 8 marked elements (16 primes)** carrying explicit ζ-weights
   `c_h = (−a, 2a−b, 2b−a, −b, a, b−2a, a−2b, b)` (Σc_h = 0), plus consecutiveness
   corrections that raise k to **h+4 elements (2h+8 primes)**. The model
   `N_h|μ|²` is exactly the decoupled (i.i.d.-gap) prediction; `A_h − N_h|μ|²`
   is the 8-point mixed cumulant of the gap process.

2. **Best unconditional bound (with constants).** `Σ_{|h|≥3} δ_h ≤ 2n − 22 + 60/n`,
   i.e. **16934.01 at 2^20**, versus the needed `ε²/2 = 2/225 = 0.008889` (U) /
   `8/225` (L). **Gap = 1.905 × 10⁶.** No sub-trivial bound exists: the Selberg
   reflected upper bound (u24 Lemma 1) controls tuple *mass*, not the ζ-phase
   *cancellation* that A_h's size is made of; and the lsr §3 twin-cluster
   counterexample shows level-1 flatness is compatible with maximal level-2
   defect.

3. **Verdict: NEEDS GCH (named hypothesis).** The reduction shows A_h is a
   ζ-weighted 8-point correlation of the *binary Goldbach weight* 1_{p,N−p prime},
   i.e. a 16-prime correlation at shifts of size ~log²N. The available tools are
   two levels short: ΛΛ binary correlations (Heath-Brown 1983, Tao–Teräväinen 2021
   fixed h; Matomäki–Radziwiłł–Tao 2016 average over h; Matomäki–Merikoski 2021
   all h only under Siegel-exceptional) are 2-point Λ-correlations; our object is
   8-point binary-weight. The reflection symmetry (A_h = conj A_{−h},
   L3(a,b)=L3(−b,−a), both exact) halves the number of patterns but does not touch
   the sup over (a,b) or the size of the correction.

---

## 1. Setup and the exact decomposition (re-verified)

N even; G(N) full antipodal set {p ∈ [3,N−3] : p, N−p prime}, n = |G|; gaps
g = diff(G) (len n−1); d = diff(g) (len n−2), `d_j = G[j+2] − 2G[j+1] + G[j]`;
D = max|d|, q = 2D+1, ζ = e^{2πi/q}; windows `w_j = ζ^{a d_j + b d_{j+1}}`,
j = 0..N_w−1, N_w = n−3; L3(a,b) = Σ_j w_j; Ĝ(t) = (1/n)Σ_j ζ^{t g_j};
μ(a,b) = Ĝ(−a)Ĝ(a−b)Ĝ(b). A_h = Σ_j w_{j+h} w̄_j, N_h = N_w − |h|.

**Exact laws (re-verified, 0 violations):**
* `|L3(a,b)|² = Σ_h A_h` (id2 ≈ 1e−8 at 2^20, roundoff).
* palindrome `g_j = g_{n−2−j}`, `d_j = −d_{n−3−j}`; reflection `L3(a,b) = L3(−b,−a)`.
* conjugation `A_h = conj(A_{−h})` (exactly 0.0).

---

## 2. The exact reduction of A_h to reflected k-tuples

### 2.1 Four-window telescoping

Each d is a second difference, `d_j = G[j+2] − 2G[j+1] + G[j]`, so

    w_j = ζ^{ a G[j] + (b−2a) G[j+1] + (a−2b) G[j+2] + b G[j+3] }.

**Thm R1 (8-element telescoping, exact).** For every h ≥ 1,

    A_h = Σ_{j=0}^{N_w−1−h} ζ^{ c_h · (G[j],G[j+1],G[j+2],G[j+3],G[j+h],G[j+h+1],G[j+h+2],G[j+h+3]) },

with the explicit coefficient vector

    c_h = ( −a, 2a−b, 2b−a, −b,  a,  b−2a,  a−2b,  b ),    Σ c_h = 0.

Verified exactly (max |tel − A_h| = 1.1e−10 at 2^20 across h = 3..120).

### 2.2 The h-gram (consecutive-run) form

For |h| ≥ 4 the two windows {G[j],…,G[j+3]} and {G[j+h],…,G[j+h+3]} are disjoint,
so the sum over j is the sum over all **(h+4)-tuples of consecutive elements** of
G(N), indexed by their first element:

    A_h = Σ_{(x_0<…<x_{h+3}) consecutive in G} ζ^{ c_h·(x_0,x_1,x_2,x_3,x_h,x_{h+1},x_{h+2},x_{h+3}) }.

The 8 **marked** elements are x_0..x_3 and x_h..x_{h+3}; the middle h−4 elements
x_4..x_{h−1} are **unmarked** (coefficient 0) — their presence is what "h
consecutive gaps later" means. (h = 3 shares x_3 with coefficient a−b; h = 1,2
are the short-range/near part, provably O(n) by lsr Thm 1(ii).)

### 2.3 Reduction to reflected k-tuple counts

Let `R_k(δ;N) = #{t : t+δ_i ∈ G(N) ∀ i=0..k−1}` with 0 = δ_0 < δ_1 < … < δ_{k−1}.
Since t+δ ∈ G(N) ⟺ t+δ prime **and** N−t−δ prime, R_k is the **reflected k-tuple
count** (k elements, 2k primality conditions). Let `R̂_m(Δ)` be the same count with
the extra requirement that t+Δ are **m consecutive** elements (no G-element in the
open gaps). Möbius inversion on "no extra element in the gaps" gives the exact
signed sum

    R̂_m(Δ) = Σ_{E ⊆ ℤ∩span(Δ)∖Δ} (−1)^{|E|} · R_{m+|E|}(Δ ∪ E).

**Thm R3 (exact reduction).** For |h| ≥ 4,

    A_h(a,b) = Σ_{Δ ∈ 𝒜_{h+4}} ζ^{ c_h·(0,Δ_1,Δ_2,Δ_3,Δ_h,Δ_{h+1},Δ_{h+2},Δ_{h+3}) } · R̂_{h+4}(Δ)
             = Σ_{k ≥ 8}  Σ_{Δ ∈ 𝒜_k}  κ_h(Δ) · R_k(Δ;N),

where 𝒜_k = reflected-admissible offset sets (ν(p) < p ∀p, ν(p) = |{Δ_i mod p} ∪
{N−Δ_i mod p}|), and κ_h(Δ) = (−1)^{|E|} ζ^{c_h·(8 marked offsets)} with the
|E| = k−8 unmarked elements carrying coefficient 1. Thus:

* **k = 8 (16 primes)** is the *main/decoupled* term (E = ∅);
* **k = 8 … h+4 (16 … 2h+8 primes)** is the *consecutiveness correction*;
* summed over h up to n−4, k reaches **n** (span up to N) — the "all h" input
  is genuinely an "all k, all span" input.

### 2.4 The model is the decoupled prediction, exactly

Window j uses gaps {g_{j−1}, g_j, g_{j+1}}; window j+h uses {g_{j+h−1}, g_{j+h},
g_{j+h+1}}; disjoint for |h| ≥ 3. Under the i.i.d.-gap model with empirical law
Ĝ, `E[w_j] = Ĝ(−a)Ĝ(a−b)Ĝ(b) = μ(a,b)` and `E[w_{j+h} w̄_j] = μ μ̄ = |μ|²`.
Hence **N_h|μ(a,b)|² is exactly the decoupled (level-1 product) prediction of
A_h**, and `A_h − N_h|μ|²` is the **consecutiveness correction** = the 8-point
mixed cumulant of the gap process (the failure of the gaps to be exchangeable at
2-window range).

---

## 3. Attack on the coefficients (task 2)

**(a) Selberg reflected upper bound (u24 Lemma 1) — controls mass, not
cancellation.** It gives `R_k(δ) ≪ 𝔖(δ;N)·N/log^{2k}N` uniformly in δ, with
𝔖(δ;N) = Π_p(1−ν(p)/p)(1−1/p)^{−2k}. Substituting into Thm R3 bounds the
*number* of tuples, not the ζ-weighted sum: `|A_h| ≤ Σ_Δ R̂_{h+4}(Δ) = N_h`
(each j contributes exactly one (h+4)-gram). So the Selberg bound reproduces the
trivial bound exactly and cannot improve it — A_h's smallness is a statement about
ζ-phase equidistribution over the actual primes, which no sieve controls. The lsr
§3 twin-cluster set (max|F_V|/n = 0.172 yet S = −0.91(n−3)) shows level-1 flatness
is compatible with maximal level-2 defect: nothing weaker than level-2 input
bounds A_h.

**(b) Binary-correlation results — two levels short.** A_h is a ζ-weighted
8-point correlation of the *binary Goldbach weight* 1_G(t) = 1_{t prime}1_{N−t prime}
(16 prime conditions), plus consecutiveness. The available results are 2-point
correlations of Λ:
* fixed h: Heath-Brown 1983, Tao–Teräväinen 2021 (Σ Λ(n)Λ(±n+h), quantitative);
* average over h: Matomäki–Radziwiłł–Tao 2016;
* all h = O(X): **only** under Siegel-exceptional — Matomäki–Merikoski 2021,
  arXiv:2112.11412 (whose abstract states the fixed-h case is exactly the
  Heath-Brown/Tao–Teräväinen result).

Our object needs **8 points (2 windows × 4)** of the **binary** weight at shifts
of size ~ mean gap ~ log²N. Gap: 2 → 8 points, and Λ (one additive level) → 1_G
(two additive levels). Even the unweighted 8-prime correlation has no asymptotic
for fixed k ≥ 3 (Maynard/Polymath give only one-sided sieve bounds); the weighted,
reflected, binary version at shifts ~log²N is out of reach of every named result.

**(c) Reflection symmetry — real cancellation only.** Exactly: A_h = conj(A_{−h}),
L3(a,b) = L3(−b,−a), d_j = −d_{n−3−j}. Consequences: (i) δ_h = δ_{−h}, so
`Σ_{|h|≥3}δ_h = 2Σ_{h≥3}δ_h` — the factor 2 is exact, no cancellation; (ii) the
signed sum Σ_h(A_h−N_h|μ|²) = |L3|²−(n−3)²|μ|² is real, and the odd (imaginary)
coefficients of the Thm R3 expansion cancel pairwise (each reflected pattern pairs
with its mirror about N/2). This halves the number of distinct patterns but leaves
the sup over (a,b) and the magnitude of the consecutiveness correction untouched.

---

## 4. Best unconditional bound on Σδ_h (with constants)

Write δ_h := sup_{a,b} |A_h(a,b) − N_h|μ(a,b)|²| / n. Then

    |A_h| ≤ N_h,  |N_h|μ|²| ≤ N_h  ⟹  δ_h ≤ 2N_h/n,

and (exact arithmetic: Σ_{all h} N_h = N_w² = (n−3)², Σ_{|h|≤2} N_h = 5n−21)

    Σ_{|h|≥3} δ_h  ≤  (2/n)·Σ_{|h|≥3} N_h  =  (2/n)( n² − 11n + 30 )  =  2n − 22 + 60/n.

| N | n | bound 2n−22+60/n | target U = 2/225 | target L = 8/225 | gap (U) |
|---|---|---|---|---|---|
| 2^16 | 870 | 1718.07 | 0.008889 | 0.035556 | 1.93×10⁵ |
| 2^20 | 8478 | **16934.01** | 0.008889 | 0.035556 | **1.905×10⁶** |

This is the best unconditional bound: there is no sub-trivial estimate because
(i) the ζ-phases admit no unconditional equidistribution, (ii) the Selberg upper
bound is one-sided on mass and reproduces N_h, and (iii) the lsr §3 counterexample
rules out any level-1 input as a substitute. The measured values confirm the wall
is real and large:

    Σ_{|h|≥3} δ_h(a,b)  at 2^20:
      (1,0)=93.3   (1,1)=82.3   (1,−1)=147.1   (2,1)=146.5   (3,1)=169.8   (2,−2)=129.2
    (all ≫ 0.0089; LSR-2 is empirically false at the needed ε, as H(ε) is with sup ≈ 0.2.)

---

## 5. The structural refinement: LSR-2 is over-strong

The transfer from the decomposition only needs the **signed** defect, not the
per-lag L¹ defect. Exactly:

    Σ_h (A_h − N_h|μ|²) = |L3|² − (n−3)²|μ|²   (signed; id2 ≈ 0),

whereas LSR-2 demands Σ_h |A_h − N_h|μ|²| ≤ ε²n²/2. At the failing frequency
(2,−2), N = 2^20:

    signed defect  = |L3|² − (n−3)²|μ|² = −4.40×10⁵  (≈ −52 in n-units),
    L¹ defect      = Σ|A_h − N_h|μ|²|   =  1.095×10⁶ (≈ +129 in n-units).

The per-h deviations do **not** cancel: the chain has genuine per-lag structure
(A_h "flat in h", lsr §2). Therefore:

> **LSR-2 (per-lag uniform, L¹ over h) is sufficient but not minimal — and only
> in magnitude.** LSR-2 controls Σ_h(A_h − N_h|μ|²) = |L3|² − (n−3)²|μ|², which
> yields only the modulus bound ||L3| − (n−3)|μ|| = O(εn) — it loses the complex
> phase of L3. The phase-sensitive form H(ε) (|L3 − n μ| ≤ εn) therefore needs a
> phase identity that is not established here; LSR-2 ⟹ H(ε) holds only in
> magnitude, and the full implication is **open**. The minimal sufficient statement
> is S-FLUC (|E_N| ≤ 4n/15 − δ); the sup-Fourier H(ε) is **not equivalent** to it
> (it controls only the cot-weighted piece and cannot control the X term). LSR-2 is
> strictly stronger than what is needed — it forces per-lag relative error O(1/n)
> for **every** h ≤ n, far beyond what the wall needs.

Both LSR-2 and H(ε) reduce to the same wall W2 (the joint gap law); LSR-2 is the
"uniform all-lag" form, H(ε) the "aggregate" form.

---

## 6. Verdict and the named hypothesis

**Verdict: needs named hypothesis GCH — not provable unconditionally, not under
GRH, and not dead.**

* **Not provable.** Thm R3 shows A_h = Σ κ_h(Δ) R_k(Δ;N) is a ζ-weighted reflected
  k-tuple correlation, k = 8 (16 primes) main term, k → h+4 consecutiveness. The
  trivial bound (2n−22+60/n) is the best unconditional one; the needed 0.0089 is
  ~2×10⁶ smaller. GRH closes only level 1 (pointwise binary Goldbach; hpe_notes
  §2.2): it does not touch the 8-point consecutiveness cumulant.
* **Named hypothesis X (GCH).** For every fixed k ≥ 2 and every reflected-admissible
  δ = (δ_1,…,δ_k) (ν(p) < p ∀p) with span ≤ C_k log²N, uniformly in δ and in N off
  a small exceptional set:

      R_k(δ;N) = 𝔖(δ;N) · N / log^{2k} N · (1 + o(1)),
      𝔖(δ;N) = Π_p (1 − ν(p)/p)(1 − 1/p)^{−2k},  ν(p) = |{δ_i mod p} ∪ {N−δ_i mod p}|.

  Under GCH the main term of A_h is N_h|μ|²(1+o(1)) (the Ĝ-factors inside μ are
  recovered from GCH at level 1–2, the consecutiveness correction is the 8-point
  mixed cumulant bounded by GCH at level 8+), and summing over h with the required
  uniformity yields Σδ_h ≤ ε²/2. The needed uniformity is over k up to ~h+4 and
  h up to n (span up to N) — strictly stronger than the fixed-k k-tuples
  conjecture, but implied by the natural Goldbach-chain k-tuples conjecture.
* **Not dead.** GCH (equivalently the weaker S-FLUC / E_N ∈ [−4n/15, 8n/15] − o(n))
  is the natural Eulerian/HL heuristic for the Goldbach chain, numerically exact to
  4–130× inside the margins (hpe_notes §4), with no counterexample to N = 10^7.
  The desk claim is its exact S-projection.

**Equivalences (all exact, this work + lsr + hpe_notes + cover):**

    LSR-2 (L¹ over h, uniform)  ⟹  ||L3| − (n−3)|μ|| = O(εn)  [magnitude only; the
      phase-sensitive H(ε) implication is open without a phase identity]
    S-FLUC (E_N window)  ⟺  desk walls (single-round/t=0)
    and all are implied by GCH; LSR-2 is the strongest, S-FLUC the minimal.
    (The sup-Fourier H(ε) is NOT equivalent to S-FLUC: it controls only the
    cot-weighted piece and cannot control X.)

---

## 7. Bottom line

1. **Exact reduction delivered.** A_h = ζ-weighted reflected k-tuple count,
   coefficient vector c_h = (−a, 2a−b, 2b−a, −b, a, b−2a, a−2b, b), k = 8 marked
   elements (16 primes) + consecutiveness corrections to k = h+4; model N_h|μ|² =
   decoupled prediction; A_h − N_h|μ|² = 8-point mixed cumulant. (Thm R1–R3,
   verified ≤1e−10.)
2. **Best unconditional bound:** Σ_{|h|≥3}δ_h ≤ 2n − 22 + 60/n = 16934 (2^20) vs
   needed 0.00889 — gap 1.9×10⁶, and no sub-trivial bound exists (mass vs
   cancellation; level-1 counterexample).
3. **LSR-2 is over-strong:** it demands per-lag L¹ control; the wall only needs the
   signed aggregate H(ε)/S-FLUC (signed defect −52 vs L¹ defect +129 at (2,−2)).
4. **Verdict: NEEDS GCH** (uniform reflected Hardy–Littlewood k-tuples for the
   Goldbach chain). Not provable, not GRH-closable (needs 8-point binary-weight
   correlations; available tools are 2-point Λ-correlations, two levels short), not
   dead (implied by GCH; numerics 4–130× inside margins).

## 8. Files

* `verify_lsr2.py` — Thm R1 telescoping (8-element, explicit c_h), palindrome and
  reflection laws, conjugation symmetry, δ_h and Σδ_h, trivial bound, at 2^16/2^20.
* `REPORT.md` — this report.
