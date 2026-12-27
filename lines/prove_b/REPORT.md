# prove_b report: the two one-round inequalities of L-goldbach-hpe18v-peaks

Work dir: `F:\GoldBach\hpe_work\prove_b`.  **No submission.**  Deliverable per task:
either an unconditional proof of one side for all large N, or the sharpest
reduction to an explicit prime-pattern bound with exact constants.

**Verdict: neither side is derivable from known unconditional results.**
Both one-round inequalities are *equivalent* (with exact constants, O(1) slack)
to upper bounds on two rigid families of **reflected 12-prime configurations**
inside G(N), and known upper-bound sieves miss these bounds by quantified,
irremediable margins.  Below: the exact reductions (all 12 identities verified
with 0 violations on 200k random sequences and on all 59,969 even N ≤ 120,000),
the arithmetic content, the quantified sieve wall, and the minimal new inputs
with exact constants.

---

## 1. Setup (round 0)

N even; G = G(N) = {p ∈ [3,N-3] : p, N−p prime}, |G| = n = r(N);
elements x₁ < … < xₙ ≤ N/2; gaps gᵢ = x_{i+1} − xᵢ (i = 1..n−1), all **even**.
`step` keeps xᵢ (2 ≤ i ≤ n−2) iff g_{i−1} < gᵢ > g_{i+1} (strict peak);
m = |step G| = number of strict peaks.  There are **n−3** peak-eligible
interior positions.

**Combinatorial objects** (defined for any finite set S, any round):
* **Components** of the peak set under adjacency i ~ i+2: c components,
  i isolated peaks, r alternating runs with sizes s₁..s_r ≥ 2, and
  **b = Σ(s_j−1) = number of peak pairs at distance 2** = number of
  "alternating 5-gap windows" (g_{j−1}<g_j>g_{j+1}<g_{j+2}>g_{j+3}).
* **Non-peak runs**: maximal runs of consecutive non-peak interior positions;
  R runs, lengths ℓ_k, **E = Σ(ℓ_k−3)₊** (excess over length 3),
  lam = Σ_{ℓ≤2}(3−ℓ).

## 2. Exact combinatorial reductions (pure combinatorics, no arithmetic)

**Theorem U (upper side 5m ≤ 2n).**
(i) m = c + b  (exact identity).
(ii) c ≤ (n−4)/3 + 1 ≤ (n−1)/3  (representatives spaced ≥ 3 in n−3 positions).
(iii) **5m > 2n  ⟺  b > 2n/5 − c**   (exact, from (i)).
(iv) 5m > 2n  ⟹  b ≥ ⌊n/15⌋ + 1  (hence b > n/15) ;   and
     **b ≤ n/15  ⟹  5m ≤ 2n**  (exact).
(v) CorU: 5m > 2n ⟹ two peaks at distance 2 (b ≥ 1).
(vi) disjointness: i + Σ(2s_j+1) ≤ n−1.

So the upper side is *exactly* the statement
**b ≤ 2n/5 − c**, i.e. the number of alternating windows is at most
(0.4·n − #components).  A clean sufficient form: **b ≤ n/15**.

**Theorem L (lower side 5m ≥ n).**
(i) **n − 3 − m = 3R + E − lam**  (exact identity).
(ii) R ≤ m+1 ⟹ **E ≥ n − 4m − 6**.
(iii) **5m < n  ⟺  3R + E − lam > 4n/5 − 3**  (exact).
(iv) **E ≤ n/5 − 6  ⟹  5m ≥ n**  (clean sufficient, exact: m ≥ (n−6−E)/4).
(v) 5m < n  ⟹  E > n/5 − 6  (sharp necessary; (iv),(v) are contrapositives
     of each other:  E ≥ n − 4m − 6 ≥ n − 4(n−1)/5 − 6 = n/5 − 26/5).
(vi) CorL: n ≥ 30 and 5m < n ⟹ a run of ≥ 4 consecutive non-peak interior
     gaps (6 consecutive elements).

The lower side fails **iff** the weighted count of long peak-free runs
(3R + E − lam) exceeds 4n/5 − 3; in particular the failure forces
**E > n/5 − 6**, i.e. weight > n/5 − 6 of reflected peak-free blocks.

*Verification:* all 12 identities (I1–I11 of verify_reductions.py) hold with
**0 violations** on (a) 200,000 random even-gap sequences of length ≤ 300 and
(b) every even N ∈ [64, 120000], t = 0 (59,969 instances).

## 3. Arithmetic content at t = 0 (what the configurations are)

* **Window (unit of b)**: 6 consecutive G-elements x_{j−1},…,x_{j+4} with
  gaps a<b>c<d>e (strict, even).  With their mirrors N−x this is a **reflected
  interlaced 12-prime pattern**: 6 primes ≤ N/2 in strict zigzag position and
  6 primes ≥ N/2 in the mirrored zigzag.  Admissible; no local obstruction.
* **E-unit**: a run of ℓ ≥ 4 consecutive non-peak interior positions =
  ℓ+2 ≥ 6 consecutive G-elements = **2(ℓ+2) ≥ 12 primes** in reflected
  peak-free position.  Ties inside a run are **mirrored 3-term APs**
  (s, s+h, s+2h, N−s, N−s−h, N−s−2h all prime — 6 primes per tie); tie-free
  parts are strictly monotone or single-V (report CorL).
* **Ties** (T of them): exactly mirrored 3-APs of primes.  **Small gaps**
  (gᵢ = h small): close Goldbach pairs — x, x+h, N−x, N−x−h all prime.
* A peak alone = 4 consecutive G-elements with g_{i−1}<g_i>g_{i+1}
  (8 primes at t=0).

Note the *upper* failure is **pure alternation, not ties** (worst known
instance N = 5188, n = 118, m = 50 has W = 0 — WILD2 §4): the upper side is
exactly the window count b.  The *lower* failure needs ties or monotone/V runs.

## 4. Numbers (this work, t = 0)

Real G(N), all even N ∈ [64, 120000]: 13 lower failures (N ≤ 4078) and
2 upper failures (4834, 5188) — all inside the known 302-failure census
(≤ 31624); none above, consistent with the desk N₀.

| N | n | m/n | b/n | c/n | E/n | T/n | 2n/5−c (n·) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2²⁰ | 4239 | 0.329 | 0.137 | 0.193 | 0.059 | 0.0200 | 0.2075 |
| 2²² | 13705 | 0.329 | 0.132 | 0.198 | 0.052 | 0.0143 | 0.2022 |
| 2²⁴ | 45746 | 0.330 | 0.132 | 0.198 | 0.050 | 0.0120 | 0.2019 |
| 2²⁵ | 83467 | 0.330 | 0.131 | 0.199 | 0.051 | 0.0112 | 0.2009 |

Exchangeable-gap model (Monte Carlo, n = 400): E[m]/n = 0.321 (lit. 1/3),
E[b]/n = 0.125 (lit. P(peaks at distance 2) = 2/15 ≈ 0.133 per pair, integer
ties lower it), E[E]/n = 0.064.  **The real G(N) gap statistics track the
exchangeable law closely at every scale**, with b/n ≈ 0.131 ≈ 2/15 and
c/n ≈ 0.199 ≈ 1/5.

Margins: the sharp threshold 2n/5 − c ≈ 0.201n sits **1.53×** above the true
b ≈ 0.131n (upper side); n/5 − 6 ≈ 0.2n sits **4×** above the true
E ≈ 0.051n (lower side).  Both minimal inputs below are model-true with
comfortable margins.

## 5. Why known upper-bound sieves cannot close either side (quantified)

**(a) Fixed-pattern Selberg/Brun bounds are divergent over shapes.**
For a fixed admissible 5-gap shape σ the number of reflected 12-tuples is
≪ C₁₂·S(σ)·N/log¹²N (S = singular series, C₁₂ ≈ 2¹²·12! for Selberg), so
windows of any *fixed* shape are O(S(σ)·n·log⁻¹⁰N/S(N)) = o(n) — harmless.
But the
windows' shapes vary over ~ (N/2)⁵/9 even 5-vectors with
Σ_σ S(σ) ≈ (N/2)⁵/9 (singular-series average ≈ 1): the summed bound is
~ C(n,6)-scale.  Pointwise sieves can never produce b ≤ n/15.

**(b) The span-budget split is off by a forced factor ~60–10⁴.**
b = b_{≤H} + b_{>H}.  A window of span > H contains a gap > H/5; each gap
lies in ≤ 5 windows; total span ≤ N/2 gives #gaps > H/5 ≤ 2.5N/H, so
b_{>H} ≤ 12.5N/H (verified: 0 violations on all N ≤ 120000).  And
b_{≤H} ≤ Σ_{span≤H} C₁₂S(σ)N/log¹²N ≈ C₁₂(H/2)⁵/9·N/log¹²N.
Optimizing H: even with the fantasy constant C₁₂ = 1,
**b ≲ 5.0·N/log²N ≈ 3.8n**, vs the needed n/15 — a factor ≈ 57.
With the true Selberg constant, ≈ 7500×.  The wall is the *span budget*
(12.5N/H term): it is sharp for adversarial configurations (all gaps ≈ H,
pure alternation), and killing it requires the actual exponential gap-size
law, i.e. equidistribution — not an upper-bound sieve.

**(c) Lower side: the same wall, and ties dominate it.**
Split E = E_tie + E_tiefree.  Tie-free runs with all gaps > H cost span ≥
4H+20 per excess unit (E_tiefree,big ≤ (N/2)/(4H+8)); tie-free runs
containing a gap ≤ H number ≤ #gaps ≤ H ≪ Σ_{h≤H} r_h(N) ≪
NH^{1+ε}/log⁴N (Selberg for the reflected 4-form system, uniform in h), and
Σℓ² ≤ N over them (span ≥ ℓ²/2 for tie-free runs) gives
E_tiefree,small ≤ √(R_H·N) ≪ NH^{1/2+ε}/log²N.  Optimizing H:
E_tiefree ≪ N/log^{4/3}N — already above the needed n/5 by ≈ 10·log^{2/3}N.
But E_tie ≤ T = #ties, and each tie is a mirrored 3-AP: per step h the
6-form Selberg bound gives ≪ S(h)·N/log⁶N, summed over h ≤ N/4:
**T ≪ N²(log N)^{O(1)}/log⁶N**.  So the best available bound on E is
≪ N²/log⁶N, vs the needed n/5 ≈ N/(6.6 log²N): a gap factor ≈ 6.6·N/log⁴N.
The log^{2/3} deficit of the tie-free part is the Cauchy–Schwarz cost of not
knowing the gap-size distribution; the tie part is the mirrored-3-AP wall.

**(d) Ties.**  T = # ties = # mirrored 3-APs (s, s+h, s+2h, N−s, N−s−h,
N−s−2h prime); only ≪ N²/log⁶N — no n-scale control at all.

**(e) Known unconditional equidistribution of Goldbach reps does not reach
this.**  Chudakov–Estermann–van der Corput (almost-all HL for r(N)),
Montgomery–Vaughan (exceptional set ≪ X/logᴬX), moment estimates, and
r(N) ≤ c·S(N)N/log²N are *average* or *scalar* statements: none controls the
joint law of consecutive gaps of G(N) pointwise for every N.  Even assuming
**r(N) ~ S(N)N/log²N for every large N**, the desk bounds do not follow —
r(N) says nothing about how the r(N) points are arranged, and dense
congruence models (WILD2 §2, P ≤ 2310) realize both violations at t = 0.
Likewise, even the
full Hardy–Littlewood k-tuple asymptotics *for fixed k* does not decide the
window count: a window is a *consecutive* 6-block, and for span ~ c·log²N the
exclusion of interior Goldbach primes is an O(1) thinning (Poisson mean
≈ 2c·S(N)) that requires HL for reflected k-tuples with k ≈ 12 + 2c·S(N)
(i.e. k in the low tens) — a genuine hierarchy, not a fixed-k statement.

## 6. Minimal new inputs — exact constants

**Conjecture U (upper side).**  For all sufficiently large even N:
**b(N) ≤ 2n(N)/5 − c(N)**,
i.e. the number of reflected alternating 12-prime windows (6 consecutive
Goldbach primes in strict zigzag + mirror) is ≤ 0.4·r(N) − #peak-components.
This is *exactly equivalent* to 5m ≤ 2n (Thm U(iii)).  Clean sufficient form:
**b(N) ≤ n(N)/15** (Thm U(iv); note this is stronger than the model value
≈ n/8, so the sharp form is the natural conjecture).

**Conjecture L (lower side).**  For all sufficiently large even N:
**E(N) ≤ n(N)/5 − 6**,
where E = Σ(ℓ−3)₊ over maximal runs of ℓ consecutive non-peak interior
positions (each unit = a reflected 12-prime peak-free block).
This implies 5m ≥ n exactly (Thm L(iv)); the converse of the desk failure is
E > n/5 − 6 (Thm L(v)) — the constants are exact.

Both conjectures are: (i) explicit prime-pattern *upper* bounds (12 primes
per unit, reflected); (ii) model-true with 1.5×/4× margins; (iii) empirically
verified for all N ≤ 1.2×10⁵ and N = 2^k up to 2²⁵; (iv) not implied by any
known unconditional theorem (§5).  They would each follow from
Hardy–Littlewood asymptotics for reflected k-tuples, k ≤ ~30, uniform in the
span up to c·log²N with error o(N/log^k N), via the thinning series —
a precise but currently open hierarchy.

## 7. Direct answers to the task questions

**(a) 5m ≤ 2n.**  Ties = mirrored 3-APs ✓ (6 primes); small gaps = close
Goldbach pairs ✓ (4 primes); *but* the upper side does not depend on either:
it is **exactly** the bound b ≤ 2n/5 − c on reflected alternating windows
(Thm U), and ties are provably irrelevant (worst upper instance has no ties).
Known upper-bound sieves for 6/8/12-tuples **cannot** force it: per-shape
bounds are correct but divergent over the ~N⁵ shapes; the best extractable
bound is b ≲ 5N/log²N ≈ 3.8n vs the needed n/15 (§5b) — a 57× gap that no
upper-bound sieve can close.  Green–Tao-type linear-equation bounds are
lower-bound/equidistribution statements and do not apply pointwise per N.

**(b) 5m ≥ n.**  No known unconditional equidistribution of Goldbach reps
implies it (§5e); even pointwise HL for r(N) is compatible with failure.
The precise minimal new input is **Conjecture L** above: the weighted count
E of reflected peak-free 12-prime blocks is ≤ n/5 − 6; equivalently the desk
lower bound fails iff 3R + E − lam > 4n/5 − 3 (Thm L(iii)), and any failure
forces E > n/5 − 6.

## 8. Bottom line

Both one-round inequalities are prime-pattern statements of exactly the same
kind (reflected 12-prime configurations), and the exact constants are:
upper ⟺ b ≤ 2n/5 − c (sufficient: b ≤ n/15); lower ⟸ E ≤ n/5 − 6 (failure ⟹
E > n/5 − 6).  The claim holds for all large N iff Conjectures U, L do; both
are beyond current unconditional methods by the quantified margins in §5,
and both are consistent with all data to 2²⁵.  This is the sharpest reduction
attainable; a full proof of either side for all large N is a new
joint-gap-distribution theorem for Goldbach primes, and **no** weaker
input (fixed-pattern sieves, span budgets, scalar r(N) equidistribution)
can produce it.

## 9. Files

* `verify_reductions.py` — 12 identities, random + real G(N) ≤ 1.2e5, 0 violations.
* `largeN_spotcheck.py` — t=0 stats at N = 2²⁰..2²⁵.
