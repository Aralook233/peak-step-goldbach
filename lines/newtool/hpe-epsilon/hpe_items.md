# 配方单 — itemized hypotheses for the level-2 need (hpe_items.md)

Extends hpe_notes.md. The desk claim (5m ≤ 2n and 5m ≥ n for all large even N)
follows from Thm 4 (exact) once the needed input is granted. This file splits
that input into four individually falsifiable items, each with an exact
statement, its measured main/error/correlation split, and a status:
[P] provable, [E] empirically false as stated, [O] open.

Setup as in hpe_notes.md: G(N) full antipodal set, n = r(N), gaps g_i,
d_i = g_i − g_{i−1}, D = max|d_i|, q = 2D+1, ζ = e^{2πi/q}, Ĝ(t) = (1/n)Σ ζ^{t g_j},
L3(k,l) = Σ_{i=2}^{n−2} ζ^{k d_i + l d_{i+1}}, S = Σ sign(d_i)sign(d_{i+1}),
W = 3 − B + 2T1 + T0 = O(1 + #ties).

---

## H2.1 — twisted level-1 binary sums at modulus q = 2D+1   [O]

**Statement.** For every large even N: sup_{(a,q)=1} |T(a) − n·c_q(a)/φ(q)| ≤ ε₁n,
where T(a) = Σ_{p+q=N} ζ^{a p} = Σ_{s∈G(N)} ζ^{a s} (the level-1 twisted binary
Goldbach sum) and c_q(a) = μ(q/g)φ(q)/φ(q/g), g = gcd(a,q), is the Ramanujan sum.

**Main term (exact formula).** n·c_q(a)/φ(q). This is where pointwise r(N)
enters: the circle-method main term is r(N)·c_q(a)/φ(q)·(1+o(1)), and n = r(N)
is the exact count — to *prove* the formula one needs the binary Goldbach
asymptotic in a single AP mod q, q = 1 being Goldbach itself.

**Measured (main/error split).**
| N | q | main scale n/φ(q) | max_a |T(a)−main|/n | trivial bound π(N)/n |
|---|---|---|---|---|---|
| 1e5 | 625 | 3.24 | 0.0596 | 5.92 |
| 1e6 | 1381 | 7.83 | 0.0271 | 7.27 |
| 2^20 | 1861 | 4.56 | 0.0348 | 9.68 |
| 2^23 | 2881 | 17.99 | 0.0315 | 11.32 |
| 1e7 | 3085 | 31.50 | 0.0103 | 8.56 |
| 9699690 | 733 | 339.3 | 0.0055 | 2.60 |

The error decays as ≈ 2.8/√n (fluctuation-size — the main term is right in
the mean), but it exceeds the main-term scale n/φ(q) by a factor
≈ 2.8·φ(q)/√n ≈ 56 at 2^20 — the binary minor-arc wall, quantified: any
ε₁ ≪ 1/φ(q) statement is unproved; the provable bounds are only
|T(a)| ≤ π(N) (Cauchy–Schwarz) unconditionally and ≪ q N^{1/2+ε} under GRH
(Hardy–Littlewood 1923). **Status: OPEN** (contains pointwise r(N)); GRH
suffices; BV/SW/MV do not (q-average / prime-side only — hpe_notes.md §2.2).

## H2.2 — consecutive 3-4-window correlation at growing shifts ~log²N   [O; sup-form E]

**Statement (sup-form, as in REPORT.md).** sup_{|k|,|l| ≤ 2D+1} |L3(k,l) −
n Ĝ(k)Ĝ(l−k)Ĝ(−l)| ≤ ε₂n (task framing: ε₂ = 0.033/0.067).

**Measured (correlation content).**
* **ε₂ = 0.21–0.24 uniformly** for N = 10^5…10^7 (0.212 at 1e6, 0.198 at
  2^20, 0.211 at 2^21, 0.221 at 2^23, 0.211 at 1e7, 0.233–0.237 at the
  primorial/highly-composite samples; min 0.141; small-N spikes to 0.70).
  The argmax is at the LOW-frequency asymmetric pair (2,−2) (lsr §2/§5;
  99.7% far-window level-2 correlation) — the earlier high-frequency
  attribution (max(|k|,|l|)>D/2 for 55%) is superseded; the failure is
  systematic (flat in N, not a 1/√n fluctuation: emax·√n grows), driven by
  the chain's lag-1 gap dependence, which the i.i.d.-with-empirical-law
  model does not reproduce.
* The LOW-frequency region — the only region the cot-weighted reduction
  actually consumes — matches: |L2(1)|/n = 0.753–0.944 = the model's
  prediction n|Ĝ(1)|² at q_obs; the (1,0)-frequency discrepancy is 1.6%.
* **Decoupling anchors.** At q = N/2+1 (REPORT.md's modulus): the decoupled
  triple sum exceeds the consecutive sum by 268× (1e5), 988× (2^20 ✓
  reproduces REPORT.md), 1700× (1e6), 2460× (2^21), 9950× (2^23), 22495×
  (1e7) — dropping consecutiveness gains ≈ n/8.6 and grows with N; L2(1)/n =
  0.9987→1.0000 there (vacuous). At the informative modulus q_obs the ratio
  is erratic (0.01–205) and |L2(1)|/n = 0.75–0.94 — the level-1 sums are
  √n-to-n/q-sized there, so the decoupled object is not even a usable proxy:
  **the consecutive content IS the content.**
* TV(empirical pair law, i.i.d.-empirical-law model) = 0.35–0.45 at large N
  (vs 0.133 needed for the naive TV transfer); TV vs geometric model 0.43–0.94.

**Status: the sup-form at ε₂ = 0.033/0.067 is EMPIRICALLY FALSE** (needs
ε₂ ≈ 0.21–0.24, a 6–7× failure); the report's "ratios 1.000" verification was
at the vacuous modulus. The correct, still-open object is the fixed-shift-HL
analogue: the pair law matches the model in its low-frequency and sign
projections (measured 1–3%), which is all the reduction uses (hpe_notes.md
§2.4).

## H2.3 — the S-fluctuation   [O; the operative hypothesis — empirically true, ≥5× margin]

**Statement (single-round / t=0 form).** For all large even N:  **E_N := S + (n−3)/3 ≥ −(4n/15 + 1 + W)
and E_N ≤ 8n/15 − 1 − W.**  (The Eulerian centering S_model = −(n−3)/3 is
EXACT for any continuous exchangeable gap law — sign exchangeability, no
number theory. By Thm 4 this statement is exactly the **single-round (t=0)**
desk claim re-centered; it is the minimal hypothesis, and no weaker one closes
the single-round desk claim. The full frozen desk claim additionally requires
this inequality for **every iterate S_t = stepᵗ G(N) (all t < k/5)** — the
per-iterate HpeInput clauses, whose propagation is open.)

**Measured.** E_N/n = −0.063 (1e5), −0.002 (1e6), −0.013 (2^20), −0.021
(2^21), −0.007 (2^23), +0.003 (1e7), −0.006 (N=9699690), +0.028 (2e5); range
over all 507 big samples: [−0.0511, +0.0278] vs the allowed window
[−0.2667−o(1), +0.5333−o(1)] — margin 5.2× (upper) / 19× (lower).
Decomposition at q_obs: E_N = 4Δ_cot + ΔX (exact, identity-verified 0
violations), Δ_cot = SDD − SDD_model, ΔX = X − X_model with
X = (2/q)Σ[d_i sign(d_{i+1})+d_{i+1} sign(d_i)] − (4/q²)Σ d_i d_{i+1}
(an O(n) term at q_obs — Thm 5's O(1) collapse is q = N/2+1-only). Each piece
is individually model-matched: at 1e5, 4Δ_cot/n = −0.030, ΔX/n = −0.033
(X/n = −0.180, X_model/n = −0.147 — direct-summation cross-check); for
N ≥ 1e6 both pieces ≤ 1.6%.

**Status: OPEN** (needs GCH-type input — a Goldbach-chain analogue of the
Hardy–Littlewood k-tuples / Gallagher heuristics, under which
|E_N| ≪ n^{1/2+ε}; not provable from SW/BV/MV/GRH — walls W1, W2 of
hpe_notes.md §5). Empirically true with wide margins and 0 violations up to
1e7; falsifiable per N by exact computation.

## H2.4 — D(N) ≤ C log²N (Cramér-type regularity)   [O; empirically D ≈ 0.7(log N log log N)²]

**Statement.** D(N) = max|second difference| ≤ C log²N for all large even N
(then H2.1–H2.3 are needed only at the polylog modulus q = 2D+1).

**Measured.** D/log²N = 3.62 (1e6), 4.84 (2^20), 5.94 (1e7), max 6.77 over
the sweep; the clean empirical law is **D ≈ 0.7·(log N · log log N)²**
(D/(logN·loglogN)² = 0.70 at 2^20, 0.77 at 1e7, range [0.33, 0.80]) — so
D/log²N drifts up like 0.7(log log N)² ≈ 7.7 at 1e7. q = 2D+1 ≤ 3193 at 1e7;
max gap ≈ D (maxgap/log²N ≤ 7.0); maxgap ≤ q fails for some N (gaps fold mod
q — harmless for the torus sums). Least-squares on log D vs log log N gives
slope ≈ 3.6 over N ∈ (1e6, 1e7] — the log²-fit alone is unstable; the
(logN·loglogN)² fit is stable.

**Status: OPEN** — no unconditional bound better than D ≤ max gap ≤ N/2−3
exists (any N^{1−δ} bound needs short-interval binary Goldbach for fixed N;
cf. Chirre–Valås Hagen arXiv:2512.23534, Halupczok arXiv:1212.4406 for the
known, strictly weaker, short-interval statements). Empirically true with
C = 8 on the (logN·loglogN)² scale; the strict log² form requires the
loglog² drift to stop (currently consistent with C = 10).

---

## Combination

Thm 4 (exact): desk ⟺ bounds on S.  H2.3 is the end-to-end statement.
H2.1 + H2.2 are the two mechanisms that would prove H2.3 (H2.1: the decoupled
level-1 factors, main term r(N)·c_q(a)/φ(q) — where pointwise r(N) enters,
error wall q·log N; H2.2: the consecutive-window correction — level ≥ 2,
shift-scale wall O(1) vs log²N). H2.4 keeps the modulus polylog. Note:
H2.1 + H2.2 do NOT by themselves imply H2.3 — the X-term at q_obs (sign·
magnitude mixed moments) escapes the Fourier control (measured
model-matched to ≤ 3%) — so H2.3 remains the honest single-item bridge, with
H2.1/H2.2/H2.4 as its falsifiable sub-mechanisms.

Status summary: H2.1 [O, main-term-true, GRH-suffices]; H2.2 [O, sup-form E —
falsified at ε₂ = 0.033, needs ε₂ ≈ 0.22; low-frequency projections true];
H2.3 [O, operative, empirically true with 5.2×/19× margins]; H2.4 [O,
empirically true at (logN loglogN)² scale].  All four are per-N exactly
computable and falsifiable; scripts: hpe_epsilon.py (sweeps), hpe_items.py
(H2.1/H2.2/H2.4 measurements), results in results/*.jsonl.
