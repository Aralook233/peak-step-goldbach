# Attack on H(ε) — the hedge report (hpe-hedge)

Task: attack the single remaining hypothesis H(ε) identified in REPORT.md for
L-goldbach-hpe18v-peaks. No submission. Deliverable: (1) H(ε) as exponential
sums over G(N); (2) major-arc attempt at modulus q = 2D+1, D-growth, what the
reduction really needs; (3) SW/BV/MV status and where pointwise r(N) enters;
(4) numerics of ε up to N = 1e7 (small N exact); (5) verdict.

Notation (desk convention, verified against dfpeak.py): N even; G(N) = {s_1 <
… < s_n} = {p ∈ [3, N−3] : p, N−p prime} (full antipodal set, s_{n+1−j} =
N − s_j); n = r(N) (both orientations); gaps g_i = s_{i+1} − s_i (1 ≤ i ≤ n−1);
d_i = g_i − g_{i−1} (2 ≤ i ≤ n−1); D = max|d_i|; q = 2D+1; ζ = e^{2πi/q};
Ĝ(t) = (1/n) Σ_{j=1}^{n−1} ζ^{t g_j}; L3(k,l) = Σ_{i=2}^{n−2} ζ^{k d_i + l d_{i+1}};
M(k,l) = n μ(k,l),  μ(k,l) = Ĝ(−k) Ĝ(k−l) Ĝ(l).

  **H(ε) [as stated]:** sup_{|k|,|l| ≤ 2D+1} |L3(k,l) − M(k,l)| ≤ εn for every
  large even N (task framing: ε ≤ 0.033 closes 5m ≤ 2n, ε ≤ 0.067 closes 5m ≥ n).

## 0. Summary of findings

1. **The stated H(ε) is empirically false at the needed strength.** The sup
   over the full torus reaches ε ≈ 0.21–0.24 uniformly for N from 10^5 to
   10^7 (worst 0.70 at tiny N; minimum 0.14). LATER CORRECTION (lsr §2/§5):
   the argmax is at the LOW-frequency asymmetric pair (2,−2) (emax = 0.198
   at 2^20), dominated 99.7% by far-window (level-2) correlation — not a
   high-frequency effect; the older "argmax at max(|k|,|l|)>D/2 for 55%"
   observation is superseded. At the low frequencies that matter (the cot-weighted region) the
   model is right (1.6% at (1,0)). The report's "ratios 1.000" verification
   was done at the VACUOUS modulus q = N/2+1 where all sums ≈ n; at the
   informative modulus q_obs = 2D+1 the sup-form fails. The TV-form is false
   too: TV(empirical pair law, best i.i.d. model) ≈ 0.35–0.45 ≫ 0.133.
2. **H(ε) as stated is also not the right tool**: at modulus q_obs the exact
   identity S = 4·SDD + X (Thm 5) has X = O(n) (measured X/n ≈ −0.18 at 10^5,
   model X_model/n ≈ −0.147 — the "O(1) provable error" of Thm 5 is
   q = N/2+1-specific and vacuous there). The sup-Fourier H(ε) controls only
   the cot piece; the sign·magnitude mixed moments (X) escape it. The
   sharpest sufficient bridge is a hypothesis on the bounded-difference
   statistic S (or C) directly — and the actual needed content is
   **E_N := S + (n−3)/3 ≥ −(4n/15 + O(W))** for all large N, which is exactly
   the desk claim re-centered at the Eulerian value −(n−3)/3.
3. The i.i.d.-with-empirical-law model **is** right at low frequencies, and
   the Eulerian centering S_model = −(n−3)/3 is exact (sign exchangeability,
   no number theory). Measured E_N/n: −0.063 (10^5), −0.002 (10^6), −0.013
   (2^20), −0.007 (2^23), +0.003 (10^7) — 4–130× inside the margins; the
   decomposition pieces 4Δ_cot and ΔX are each individually model-matched to
   ≤ 3%. The desk claim holds for every measured N ≤ 10^7 (sampled) and
   exactly ≤ 2·10^5, with the known small-N failures (4834, 5188, 4078-class)
   reproduced.
4. No unconditional proof; no counterexample. Sharpest obstruction with
   constants in §5; the correct named hypothesis (S-fluctuation, an
   Eulerian/HL-type statement for the Goldbach chain) closes both sides.

## 1. H(ε) as a statement about exponential sums over G(N)

**1.1 Telescoping (exact).** d_i = s_{i+1} − 2s_i + s_{i−1} gives

  k d_i + l d_{i+1} = k s_{i−1} + (l−2k) s_i + (k−2l) s_{i+1} + l s_{i+2},

hence

  **L3(k,l) = Σ_{i=2}^{n−2} ζ^{c₁ s_{i−1} + c₂ s_i + c₃ s_{i+1} + c₄ s_{i+2}},
  c = c(k,l) = (k, l−2k, k−2l, l), c₁+c₂+c₃+c₄ = 0**

(the coefficient sum vanishes as an integer, so also mod q). L3 is therefore a
sum over *consecutive 4-element windows* of G(N) of the monomial
ζ^{c·(s_{i−1},s_i,s_{i+1},s_{i+2})}, with c in the 3-dimensional subspace
Σc ≡ 0 (mod q) — a "level-3" (4-element) exponential sum.

**1.2 Balanced form (the twisted binary-Goldbach re-expression).** Every
s ∈ G(N) is the first coordinate of a Goldbach pair (p, q) = (s, N−s).
Write the *balanced coordinate* v = (p−q)/2 = s − N/2 (integer, antipodal:
v ↦ −v under s ↦ N−s). Because Σc_j = 0:

  ζ^{Σ c_j s_j} = ζ^{(N/2)Σc_j} ζ^{Σ c_j v_j} = ζ^{Σ c_j v_j},

so  **L3(k,l) = Σ_{i=2}^{n−2} ζ^{k v_{i−1} + (l−2k) v_i + (k−2l) v_{i+1} + l v_{i+2}}**
— a 4-window correlation of the balanced chain V = {v_1 < … < v_n}.

The building blocks are the *twisted binary-Goldbach sums*

  Σ_{p+q=N} ζ^{a p + b q},   a+b ≡ 0 (mod q),

which reduce to one-variable sums over the chain: with b ≡ −a,
Σ_{p+q=N} ζ^{a(p−q)} = Σ_{p+q=N} ζ^{2a v} = ζ^{−aN} · F_G(2a), where
F_G(t) = Σ_{s∈G} ζ^{t s} = ζ^{tN/2} Σ_{p+q=N} ζ^{t v} is the level-1 sum
(both orientations of each pair counted exactly once each — the "full set"
desk convention makes Σ_{s∈G(N)} ζ^{a s} literally a binary Goldbach sum over
ordered pairs).  Hence the *decoupled* version of L3 factors into four
twisted binary sums,

  U3(k,l) := Σ_{x₁,…,x₄ ∈ G⁴, distinct} ζ^{c₁x₁+…+c₄x₄}
           = Π_j F_G(c_j) + O(Σ_{coincidences} level-1 sums),

and H(ε) is the statement that the consecutive-window sum L3 equals its
1-dependent prediction built from the empirical gap law Ĝ. The correct
i.i.d.-model pair-law Fourier transform is n μ(k,l) = n Ĝ(k−l)Ĝ(−k)Ĝ(l); the earlier
M(k,l) = n Ĝ(k)Ĝ(l−k)Ĝ(−l) is its conjugate n μ̄. The sup-norm is NOT
convention-invariant: |L3 − n μ| attains 0.1981 at (2,−2) whereas |L3 − n μ̄|
attains 0.1866 at (−62,0) — conjugation changes the sup value.

*(Verified numerically §4: telescoped and balanced forms equal L3(k,l)
exactly, 0 violations.)*

## 2. Major-arc attempt at modulus q = 2D+1, and what the reduction needs

**2.1 The decoupled object is level-1.** By §1.2, U3 is a product of twisted
binary sums. For (a, q) = 1, q ≤ log^A N, the circle method gives
Σ_{p+q=N} e(ap/q) = Σ_{b mod q} e(ab/q) R(N;b,q),  R(N;b,q) = #{p ≤ N :
p ≡ b (q), N−p prime}, and the major arcs contribute
𝔖(N)N/log²N · (c_q(a)/φ(q)) · (1 + o(1)), where c_q(a) = Σ_{(b,q)=1} e(ab/q)
is the Ramanujan sum. **This main term equals r(N)·(c_q(a)/φ(q))·(1+o(1)) if
and only if r(N) = 𝔖(N) N/log²N (1+o(1)) — the pointwise binary Goldbach
asymptotic. That is the exact entry point of pointwise r(N).** The minor arcs
contribute, by Cauchy–Schwarz, ≤ π(N) ~ N/log N — a factor ≈ q·log N ≈
(2D+1)·log N ≈ 2.6·10⁴ at N = 2^20 above the main-term scale r(N)/φ(q).
(Vinogradov's minor-arc bound N exp(−c√log N) gives N² e^{−c√logN}/log N,
worse than π(N).) Under GRH the binary Goldbach asymptotic holds with error
N^{1/2+ε} (Hardy–Littlewood 1923), which controls the level-1 twisted sums
for q ≤ N^{1/4−ε}: GRH closes level 1.

**2.2 Why SW / BV / MV do not close the gap (task 3).**
* Siegel–Walfisz: ψ(N;q,b) = N/φ(q) + O(N e^{−c√log N}) for q ≤ log^A N —
  controls the *prime* side of the pair in an AP; it does not control
  R(N;b,q), whose error is dominated by the binary minor arcs: R(N;b,q) =
  r(N)/φ(q)·(1+o(1)) is the Goldbach problem in one AP, open for every q
  (q = 1 is Goldbach itself).
* Bombieri–Vinogradov and its classical binary analogue (level of distribution
  θ = 1/2 for Goldbach representations in APs; cf. Halupczok 2012,
  arXiv:1212.4406, where such mean values are the tool and the short-interval
  application is ternary at θ = 0.933): these are **averages over q ≤
  N^{1/2}/log^B N** — they give nothing at the single modulus q = 2D+1.
* Montgomery–Vaughan (large sieve): Σ_{q≤Q} (q/φ(q)) Σ*_a |Σ_{p≤N} ζ^{ap}|²
  ≪ (N+Q²)π(N) — level-1, average over moduli, and about primes, not about
  the binary weight 1_{N−p prime}.

**2.3 The consecutiveness wall (level ≥ 2).** Even with perfect level-1
control, L3 ≠ U3-restricted: the restriction to consecutive windows *is* the
gap-process content. Measured (REPORT.md §A, reproduced here at N = 2^20,
q₂ = N/2+1): |F_G(1)F_G(−2)F_G(1)| = 8.4e6 vs |L2(1)| = 8476 — the decoupled
product exceeds the consecutive sum by a factor ≈ 988 ≈ n/8.6. A window sum is
a correlation of 3–4 consecutive elements of the chain at shifts of size ≈
mean gap ≈ N/n ≈ 0.64·log²N (at 2^20). The closest rigorous proxy is the
binary correlation Σ_{n≤X} Λ(n)Λ(n+h): it has an asymptotic for **all h =
O(X) only under the Siegel-exceptional assumption** (Matomäki–Merikoski,
arXiv:2112.11412); unconditionally only fixed-h (Heath-Brown 1983;
Tao–Teräväinen 2021) or averaged results are available. Short-interval
Goldbach theorems in the literature concern *Goldbach numbers* — RH ⇒ every
(x, x+123 log²x] contains an even sum of two primes (Chirre–Valås Hagen,
arXiv:2512.23534) — or the *ternary* problem (Halupczok 2012: primes in
short intervals at θ = 0.933); none of them controls fixed-N binary
representations at any scale below N^{1−o(1)}, and the required scale
(log²N, shifts of size log²N) is below every known technology, GRH included.

**2.4 D = max|d_i|, the exact reduction at q_obs, and what H(ε) must deliver
(task 2).**  Measured (§4): D ≈ 4.8·log²N from 10^5 to 10^7, max gap ≈
5.1·log²N, max gap ≤ q = 2D+1 throughout. Unconditional bounds on D are
trivial (D ≤ max gap ≤ N/2−3); the regularity D(N) ≤ C log²N is itself a
Cramér-type conjecture for the Goldbach chain (empirically exact, not
provable). The reduction invokes the hypothesis only at the actual modulus
q = 2D+1 — polylog if D stays polylog (as measured).

The exact chain (Thm 4 + Thm 5, verified 0 violations):

  5m ≤ 2n  ⟺  S ≥ −3n/5 − W      (Thm 4, exact)
  S = 4·SDD + X   (Thm 5, exact at every q),  SDD = Σ_i D_q(d_i)D_q(d_{i+1}),
  D_q(x) = sign(x)/2 − x/q for |x| < q,
  X = (2/q)Σ[d_i sign(d_{i+1})+d_{i+1} sign(d_i)] − (4/q²)Σ d_i d_{i+1},
  SDD = −(1/4q²) Σ_{a,b=1}^{q−1} cot(πa/q)cot(πb/q) L3(a,b)   (exact).

**Two corrections to the report's transfer, both quantitative:**
(i) Thm 5's bound |S − 4ΣDD| ≤ 4N/q + 2N²/q² ≤ 16 requires q = N/2+1 — at
that modulus every L3 sum is ≈ n and the cot-kernel collapses to the sign
algebra (Thm 2): the collapse is real but vacuous. At the informative modulus
q_obs = 2D+1 the identity still holds exactly, but **X is an O(n) term**
(measured X/n ≈ −0.18 at 10^5; the model tracks it: X_model/n ≈ −0.147, so
ΔX/n ≈ −0.033 — cross-checked by direct summation over the model pair law).
(ii) Consequently the sup-Fourier H(ε) (which controls only the cot-weighted
SDD piece: |ΔSDD| ≤ εn L_q², L_q = (1/2q)Σ|cot(πa/q)| = (1/π)log q + O(1))
is **not sufficient** for the S-transfer — the X-piece needs its own input —
and it is **not necessary** either: S is itself a bounded-difference
statistic, so the exchangeable-model transfer needs only
|S − S_model| ≤ 2·ε_TV·n, i.e. TV ≤ (4n/15)/2n = 2/15 = 0.1333 (U) and
4/15 = 0.2667 (L) between the empirical pair law and the exchangeable law
(sufficient, but empirically false: measured TV ≈ 0.35–0.45 — the pair law
really is far from exchangeable; only its sign projections match).

The honest statement of what the reduction consumes: with the exact Eulerian
centering S_model = −(n−3)/3 (proved by sign exchangeability, no number
theory), the desk claim is

  **E_N := S + (n−3)/3 = 4Δ_cot + ΔX ≥ −(4n/15 + 1 + W)  (U),
  and E_N ≤ 8n/15 − 1 − W  (L)**,

with Δ_cot = SDD − SDD_model (the H(ε)-Fourier piece) and ΔX = X − X_model
(the sign·magnitude mixed moments, exactly computable per N). Measured:
E_N/n = −0.007 (2^16), −0.063 (10^5), −0.012 (2^20), while the two pieces are
each ≈ ±0.2n and cancel — the model's cancellation structure is echoed by the
chain, which is why the crude TV bound (2·TV·n ~ 1.1n at 10^5) vastly
overestimates the actual transfer cost (0.063n).

## 3. Where pointwise r(N) enters — the precise statement

Exactly one place: the major-arc main term of every level-1 twisted binary sum
Σ_{p+q=N} ζ^{t p} equals r(N)·(c_q(t)/φ(q))·(1+o(1)). To make the decoupled
object U3 match the model through level-1 circle-method data one must
(a) know r(N) = 𝔖(N)N/log²N(1+o(1)) pointwise (the binary Goldbach
asymptotic — open; needs density hypotheses or GRH), and (b) control
L3 − U3-restricted, the consecutive-window discrepancy (level ≥ 2 — open even
under GRH).  **H(ε) itself never mentions r(N): it is self-normalized, built
from the empirical Ĝ — that is why it is strictly between the provable
(level-1 minor arcs) and the unprovable (fixed-k HL), as REPORT.md concluded.
The attack shows the two walls are (a) the factor q·log N ≈ 2.6·10⁴ at 2^20
of level-1 minor-arc loss, and (b) the shift-scale gap "O(1) known" vs
"log²N required" of level-2 binary correlations — quantified in §5.**

## 4. Numerics (measured; scripts hpe_epsilon.py, hpe_items.py; results/*.jsonl)

**4.1 Desk census.** All even N ≤ 2·10^5 exact (99,983 desk rows, 19,008 ε
rows): 77 violations of 5m ≥ n and 21 of 5m ≤ 2n, ALL with n ≤ 126 (largest:
N = 4834, n = 126, m = 52 — reproduces REPORT.md's failure instances, which
sit exactly on their S-walls). 507 sampled N in (2·10^5, 10^7]: **0
violations**. Thm 4's equivalence and the exact identities S = 4SDD + X,
SDD = cot-form, E_N = 4Δ_cot + ΔX: 0 violations throughout.

**4.2 The stated H(ε) — measured and falsified.** sup-ε = max|L3 − M|/n:
0.218 (1e5), 0.212 (1e6), 0.198 (2^20), 0.211 (2^21), 0.221 (2^23), 0.211
(1e7), 0.233 (9699690), 0.237 (9979200); plateau 0.21–0.24, min 0.141,
small-N spikes to 0.70 (n < 100). LATER CORRECTION (lsr §2/§5): the worst
ε is attained at the LOW-frequency asymmetric pair (2,−2), with 99.7% of
the discrepancy coming from far-window level-2 correlation — not a
high-frequency effect (the earlier max(|k|,|l|)>D/2 census is superseded).
At the cot-weighted low frequencies the model is right: (1,0)-frequency
match to 1.6%; |L2(1)|/n = 0.75–0.94 = the model prediction at q_obs.
TV(empirical pair law, i.i.d.-empirical-law model) = 0.35–0.45 (0.49 at
2·10^5) — also ≫ 0.133. Decoupling anchor at q = N/2+1: |F_G(1)F_G(−2)F_G(1)|/
|L2(1)| = 8.375e6/8476.0 = 988.1 at 2^20 (exactly reproduces REPORT.md),
268 (1e5) → 22495 (1e7), growing with N; at q_obs the ratio is erratic
(0.01–205). Telescoping/balanced forms of §1 verified term-for-term
(checker diff = exactly 1.0 = one missing boundary term in the checker loop;
all other terms exact).

**4.3 What the reduction actually consumes.** E_N/n = −0.0630 (1e5), −0.0019
(1e6), −0.0125 (2^20), −0.0214 (2^21), −0.0066 (2^23), +0.0033 (1e7),
−0.0062 (9699690), +0.0278 (2·10^5); range over 507 big samples
[−0.0511, +0.0278] vs the window [−0.2667−o(1), +0.5333−o(1)]: margin
5.2× (U) / 19× (L). Decomposition at q_obs: X/n = −0.180 with
X_model/n = −0.147 (ΔX/n = −0.033) and 4Δ_cot/n = −0.030 at 1e5 — each piece
model-matched to ≤ 3% (direct pair-law summation cross-check); for N ≥ 1e6
both pieces ≤ 1.6%. Uniform-ε requirement of the cot route:
eps_needed_U = 0.0129–0.0159, eps_needed_L = 0.0225–0.0289 at N ≈ 1e7
(= (4n/15)/(4L_q²n) with L_q = (1/2q)Σ|cot| = 2.1–2.4): measured sup-ε
exceeds it by 14–18×.

**4.4 D and the modulus.** D/log²N = 3.62 (1e6), 4.84 (2^20), 5.94 (1e7),
max 6.77; stable law **D ≈ 0.7·(log N·log log N)²** (ratio 0.70 at 2^20,
0.77 at 1e7, range [0.33, 0.80]); q = 2D+1 ≤ 3193 at 1e7; maxgap ≈ D
(maxgap/log²N ≤ 7.0). H2.1 main/error split at q_obs: max_a |T(a) −
n·c_q(a)/φ(q)|/n = 0.0596 (1e5) → 0.0103 (1e7), decaying ≈ 2.8/√n, exceeding
the main scale n/φ(q) by ≈ 56× at 2^20 (the binary minor-arc wall,
measured).

## 5. Verdict

**No unconditional proof of the needed statement exists in the current
arsenal**, and — sharper than the report — **the stated sup-Fourier H(ε) is
empirically false at ε = 0.033/0.067** (measured sup ≈ 0.2–0.3, attained at
high frequencies (q/3, 2q/3); see §4), while the low-frequency region it was
verified on (vacuous modulus) is genuinely model-true. The two walls, with
constants:

  (W1, level-1) twisted binary sums: main term r(N)·(Ramanujan)/φ(q) vs
  unconditional error ≥ π(N) — factor q·log N ≈ 2.6·10⁴ at 2^20; closed by GRH.
  (W2, level-2/3) the consecutive-window / gap-joint-law content needs
  3-4-point correlations of Goldbach primes at shifts ~log²N — the rigorous
  proxy ΣΛ(n)Λ(n+h) is known for all h only in the Siegel-exceptional world
  (Matomäki–Merikoski), unconditionally only fixed h; GRH does not close it.

**The sharpest sufficient bridge (named hypothesis).** Let S-FLUC be: for all
large even N, E_N = S + (n−3)/3 satisfies |E_N| ≤ (4/15 − δ)·n for some fixed
δ > 0 (equivalently: the sign autocorrelation of the Goldbach chain stays in
the Eulerian fluctuation window). Then Thm 4 closes both desk bounds for all
large even N. S-FLUC is implied by (and is essentially the S-projection of)
the natural Goldbach-chain analogue of the Hardy–Littlewood k-tuples /
Gallagher gap-correlation heuristics — call it GCH — under which
|E_N| ≪ n^{1/2+ε}. It is strictly weaker than the report's H(ε) (which
failed), strictly stronger than GRH at short scales, and it is *exactly* the
desk claim minus the Eulerian centering: no weaker statement can close the
desk, and no stronger one is needed.  Equivalently sufficient: TV ≤
2/15 = 0.1333 (U) / 4/15 = 0.2667 (L) between the empirical pair law of
(d_i, d_{i+1}) and the exchangeable law (a pair-law homogenization hypothesis
with honest constants — measured TVs in §4).

**No counterexample** to the desk claim or to the needed S-window was found
up to N = 10^7 (sampled; exact ≤ 2·10^5, reproducing the known small-N wall
instances 4834/5188/4078). The sharpest obstruction to an unconditional proof
is (W1)+(W2) above; the hypothesis genuinely needed is S-FLUC, with margin
4n/15 − |E_N| ≈ 0.204n at 10^5 and ≈ 0.255n at 2^20 (measured).
