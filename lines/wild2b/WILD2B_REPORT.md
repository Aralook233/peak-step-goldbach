# wild2b — wild-idea assault on H2.3 (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\wild2b`. **No submission.** Reads FINAL_STATUS.md §6/§5.9–§5.13,
propdense/REPORT.md, padic/REPORT.md, contract/REPORT.md. All quantities use the desk
convention (FULL set G(N), gap palindrome, n = r(N)). H2.3 (single round, t=0):

> **E_N := S + (n−3)/3 ∈ [−(4n/15 + 1 + W), 8n/15 − 1 − W]**
> ⇔ **S ≥ −3n/5 − W** (U wall, 5m≤2n) **∧ S ≤ n/5 − W** (L wall, 5m≥n).

Anchor 2^20 (reproduced exactly): n=8478, m=2791 (0.3292), C=5537 (0.6531),
S=−2931 (−0.3457), D0=332, W=157, ties=170, b=1158, E_N=−106.0.

---

## A1 — discrete Gauss–Bonnet with boundary defect

**Exact statement (falsified).** *"E_N + 4n/15 is a sum of nonnegative geometric
(curvature) terms + an O(W) boundary defect, so the U-wall is a pure
palindrome/curvature theorem."*

**Verified exact identities (0 violations, 2^20 + 2 t=4 extremes):**
- I0 total curvature: Σ d_i = 0 (palindrome ⇒ closed gap loop).
- Antisymmetry A_j = −A_{m−1−j}; winding **m − m_v = (B + D0 − 2T1 − T0)/2** = 45
  (I3) is *pure boundary/tie defect* — the discrete Gauss–Bonnet statement.
- **Mirror-pair decomposition (new):** S = 2·S_half + center = 2·(−1465) + (−1) = −2931.
  Each mirror pair contributes 2·A_iA_{i+1} ∈ {−2,0,+2}; #flip-pairs = 2768 = C/2.

**Deficit (exact).** E_N + 4n/15 = 8n/5 − 4 − 2C − D0. Over mirror pairs the only
negative pieces are the flip-pairs (−4/5 each) — so the "nonnegative geometric terms"
are **empty**. Pure alternation g=2,4,2,4,…,2 (a palindrome, all-odd s, Σd=0) attains
S = −(n−3), i.e. E_N + 4n/15 = −2n/5 + 2 < −2 = −(1+W_alt) for n > 10. **Exact deficit
2n/5 − 4**: n=30 → 8, n=8478 → 3387.2.

**Verdict: fails, reduces to H2.3/Dickson.** Gauss–Bonnet yields only I0/antisymmetry/
I3 (all exact); the "boundary defect" that must be killed is the mirror alternation
count C/2, whose exclusion is the 12-prime Dickson pattern (CorU). No curvature identity
closes the U wall.

## A2 — step-CA Lyapunov / entropy potential

**Exact statement (falsified).** *"There is a nontrivial potential Φ (span/n/TV/energy/
maxgap) with Φ(step S) ≤ c·Φ(S), c<1 fixed, forcing the [1/5,2/5] window."*

**2^20 per-round ratios (t+1)/t:**

| potential | ratios across rounds |
|---|---|
| n | 0.329, 0.306, 0.317, 0.328, 0.292, 0.308 |
| span | 1.000, 0.997, 0.995, 0.986, 0.966, 0.769 |
| TV (Σ\|d\|) | 0.611, 0.788, 0.946, 0.892, **1.288**, 0.747 |
| energy (Σg²) | 2.195, 2.931, 3.078, 2.911, 3.346, 2.114 |
| maxgap | 1.600, 2.250, 2.753, 2.991, 2.668, 2.681 |

- **span is NOT strict** (top rounds ratio ≈ 1.00–0.97; only shrinks 1048570→762528 in 6
  rounds). **TV is non-monotone** (increases 0.946→1.288). **energy and maxgap strictly
  grow** (the CA *coarsens* gaps: maxgap 990→209820). The only strictly decreasing
  potential is n, at rate exactly the retention ratio m/n — i.e. the entropy
  H_t = log n_t has decrement log(m_t/n_t), **the wall quantity itself**.
- h23scan: 0 failures over ~5.0M (t≤4) + ~413K (t≤5); every reported retention ratio
  m/n ∈ [0.32, 0.35] (2^24..2^30), margins min(5m−n)=440, min(2n−5m)=246 at t=4.

**Verdict: fails / reduces to H2.3.** No independent Lyapunov potential exists; the span
identity cannot force the window (span ~constant). Confirms contract (Lipschitz=+∞) and
propdense ("span barely shrinks"). The per-round S-bounds are irreducible per-iterate
clauses = H2.3.

## A3 — third-difference 2-adic / Lucas structure

**Exact statement (new identities, then falsified as closure).** e_i = d_{i+1}−d_i =
s_{i+2} − 3s_{i+1} + 3s_i − s_{i−1} (third finite difference, coefficients −(−1)^k C(3,k)).

**New exact congruences (0 violations on all 8475 third-differences @2^20):**
- mod 2: e_i ≡ 0 (all C(3,k)≡1, four odd primes → even).
- **mod 3 (Lucas: C(3,1)=C(3,2)=3≡0): e_i ≡ s_{i+2} − s_{i−1} (mod 3)** — middle terms
  collapse, a genuine binomial-coefficient cancellation.
- mod 4 (3≡−1): e_i ≡ s_{i+2} + s_{i+1} − s_i − s_{i−1} (mod 4).

**Sign-blindness (falsifies closure).** Replacing s → s + 12·k (k ∈ [−4000,4000])
preserves the mod-3 and mod-4 residue histograms **exactly**, yet S = −2931 → −2834 and
the sign word A changes in 53% of positions. The mod-3/mod-4 data is low-bit; sign(d_i)
is high-bit. So the congruences cannot pin A (or S).

**Verdict: reduces to padic's dichotomy → R_3rd = E_N.** Exact low-bit structure, no
n-scale control; the archimedean spacing law (H2.3) is untouched.

## A4 — tie/peak trade-off + sieve 3-AP bound

**Exact statement (falsified).** *"∃ universal c>0 : m + c·T ≥ n/5 for every Goldbach
gap sequence (T = #ties = #3-term-AP starts)."*

Exhaustive N ∈ [64, 50000] (24968 Ns; contains all 302 failures ≤ 31624):
min (m + cT − n/5)/n = **−0.0750** (c=1,2,5) at **N=84 (n=16, m=2, T=0)** and −0.0889
(c=0.5) at N=488 (n=18, m=1, T=2). The failure is a **tie-free monotone run** (T=0), so
no c works.

**Sieve (the 3-AP upper bound is useless):** #3-term-APs of primes ≤ N vs n(N):

| N | #3APs | n | #3APs/n |
|---|---|---|---|
| 2^12 | 16170 | 106 | 152.5 |
| 2^14 | 153109 | 302 | 507.0 |
| 2^16 | 1666777 | 870 | 1915.8 |
| 2^18 | 17362597 | 2628 | 6606.8 |

#3APs ~ N²/log³N (van der Corput), so #3APs/n ~ N/log N → ∞. The plain sieve bound
T ≤ #3APs is **ω(n)**, useless for the T = o(n) the L-wall needs; that needs the mirrored
6-prime count = **Dickson**.

**Verdict: fails, reduces to knapsack + Dickson.** Ties do NOT trade for peaks (monotone
failures); the L-wall = monotone-run span pricing (knapsack, log₂ open) + tie control
(Dickson).

## A5 — NEW method: path-graph spectral certificate S = Aᵀ B A

**Exact statement.** S = Σ A_i A_{i+1} = Aᵀ B A, where B is the path-graph adjacency
(off-diagonal 1) on m = n−2 curvature nodes. Verified exactly: S = −2931 = Aᵀ B A.

**Bounds obtained.** λ_min(B) = 2cos(πm/(m+1)) → −2, ‖A‖² = 8306, so the spectral bound
S ≥ λ_min‖A‖² = **−16612**; the wall needs S ≥ −3n/5 − W = **−5332** (3.1× gap). The
sharp antisymmetric (palindrome-compatible) range of S is **[−(m−1), m−1] = [−(n−3), n−5]**
with pure alternation (S = −8475) and unimodal (S = n−5) as extremizers — antisymmetry is
**compatible with alternation**, so even the sharp bound S ≥ −(n−3) = −8475 sits 1.59×
below the wall.

**Verdict: reduces to Dickson.** The path-graph spectrum computes S exactly but no bound
better than −(n−3) (antisymmetry-compatible); the wall S ≥ −3n/5 is equivalent to
excluding near-alternation = 12-prime Dickson pattern. Deficit 2n/5 − 3 = 3387 @2^20.

---

## Bottom line

All five wild routes land on the **same single wall** (H2.3 = S-FLUC = GCH), each adding
one new exact object but no new independent input:
- A1: mirror-pair S = 2S_half + center; exact alternation deficit **2n/5 − 4**.
- A2: span/TV/energy/maxgap are **not** Lyapunov functions; only n decays (at m/n).
- A3: new **mod-3 Lucas collapse** e_i ≡ s_{i+2}−s_{i−1} (mod 3) + mod-4 form; sign-blind.
- A4: trade-off **false** (N=84, T=0); #3APs/n → ∞.
- A5: S = Aᵀ B A exact; antisymmetric spectral range [−(n−3), n−5] vacuous for the wall.

No new closure; consistent with §6 minimal-missing-theorem. The U-wall remains Dickson
(alternation/12-prime); the L-wall remains knapsack (log₂ factor) + Dickson (ties).

## Files

- `core.py` — desk-convention G(N), gap_stats, step CA, per-round stats.
- `check.py` — 2^20 anchor reproduction (exact match to FINAL_STATUS/padic).
- `attacks.py` — A1/A2/A3/A5 on the anchor.
- `script2.py` — A4 exhaustive + sieve, A3 sign-blindness, h23scan t=4 extremes.
- `final.py` — A3 large perturbation, A1 exact deficit, wall margins.
