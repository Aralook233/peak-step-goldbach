# hpe-m1 — direct attack on the magnitude-weighted wall M1 (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\m1`. **No submission.** Inputs read: combo3/REPORT.md
(M1 = Σ|d_p|sgn(d_p)sgn(d_{p+1}), M1/TV ≈ −0.51 vs exchangeable −1/3), xterm/REPORT.md
(X = (4/q)M1 − (4/q²)P, I5: M1 = TV − |d₂| − 2Σ_turn|d_p| − Σ_tie|d_p|, q=2D+1),
anticone/REPORT.md (TV/(nD) ≤ 2μ/D, TV/(nD)→0), perfectoid/REPORT.md (d ∈ 6ℤ etc).
Scripts: `m1_split.py` (identities + threshold + split), `m1_threshold_check.py`.

---

## 0. Verdict (up front)

**Two findings, one decisive:**

**(A) M1 is NOT the wall's binding object.** Solving E_N ≥ −4n/15 for M1 gives
M1 ≥ M1\* = −q(3n−5)/20 − q·SDD + P/q. With the *actual* (near-exchangeable) SDD,
**M1\* = −1.07 to −1.57 · TV, i.e. BELOW the trivial bound −TV**. So the trivial
M1 ≥ −TV already discharges M1's entire role in the wall; M1 could sit at its
worst admissible value and the wall would still hold. The wall's blocker is the
**4·SDD term** (pure-sign cot-weight), whose only unconditional bound is
−4L_q²n ≈ −16…−25n against the needed −0.267n — a 19.3n gap that lives entirely
in SDD, not M1.

**(B) M1/TV = −0.51 is a two-layer phenomenon, and the anti-correlation lives
exclusively in the large-|d| layer.** The split (threshold T = μ = mean gap):

| layer | TV share (2^16→2^22) | sign average M1_layer/TV_layer |
|---|---|---|
| small (|d_p| ≤ μ) | 0.286–0.297 | **−0.304 … −0.320 ≈ −1/3** (exchangeable) |
| large (|d_p| > μ) | 0.703–0.713 | **−0.578 … −0.612** (anti-correlated) |

The small layer sits exactly at the exchangeable −1/3 (matching bethe's
m(mmax) = −1/3 + 1/(3mmax²) direction: slightly *less* negative). The large layer
carries the entire deviation −0.18 below −1/3, and at T = 4μ the top ~8% of TV
mass has sign average −0.54…−0.74. This is padic's "isolated anti-correlated
peaks" made quantitative.

**Verdict on the direct question ("is ANY unconditional improvement over
M1 ≥ −TV possible?"): NO** — and it does not matter, because the wall never asks
for it. (i) Over palindromic-even sequences, uniform alternation d=(H,−H,H,…)
gives M1 = −(n−3)H ≈ −TV, so −TV is sharp at level-1. (ii) The admissibility
run-cost lemma caps *run length* (~ln N), but a word can stack ~n/ln N short
alternating runs with cheap same-sign separators, so it yields no constant-factor
improvement on the *weighted* M1. (iii) The empirical −0.51 is the level-2
(joint magnitude/sign) carrier and is not provable unconditionally. **But this is
irrelevant to the wall: the wall needs M1 ≥ −1.5TV (trivial), not M1 ≥ −0.51TV.
The "magnitude-weighted wall" is a misnomer for the provable statement — M1
carries the *bias* (why E_N ≈ −0.005n < 0), while the *provable wall*
E_N ≥ −4n/15 is carried by 4·SDD.**

---

## 1. Exact relation (TASK 1) — how M1 enters E_N

Setup (desk convention, verified 0 violations): N even, G(N) = {s₁<…<s_n},
g_i = s_{i+1}−s_i (palindromic, even), d_i = g_i − g_{i−1} (i=2..n−1),
A_i = sgn(d_i), TV = Σ|d_i|, D = max|d_i|, q = 2D+1.

> **E_N = 4·SDD + (4/q)·M1 − (4/q²)·P + (n−3)/3**  (exact, `S = 4·SDD + X`, X=(4/q)M1−(4/q²)P)

with **M1 = Σ_{p=2}^{n−2} d_p sgn(d_{p+1}) = Σ_p |d_p| A_p A_{p+1}**, P = Σ_p d_p d_{p+1},
SDD = Σ_p D_q(d_p)D_q(d_{p+1}), D_q(x) = sgn(x)/2 − x/q. Substituting the exact I5
(verified True at every N = 2^16..2^22):

> **E_N = 4·SDD + (4/q)·TV − (4/q)·|d₂| − (4/q)·2Σ_turn|d_p| − (4/q)·Σ_tie|d_p| − (4/q²)·P + (n−3)/3.**

The M1-part of X is (4/q)M1 = (4/q)TV − (4/q)|d₂| − (4/q)·2Σ_turn|d_p| − (4/q)Σ_tie|d_p|;
its **sign carrier** is the turning-weighted term −(4/q)·2Σ_turn|d_p| (the only piece
not expressible sign-blindly; P is sign-blind by the energy identity I1).

**Wall threshold.** The upper wall m ≤ 2n/5 ⟺ E_N ≥ −(4n/15 + 1 + W) (MISSION/l2prob).
Solving E_N ≥ −4n/15 for M1 (exact, using 4n/15 + (n−3)/3 + 1 = 3n/5):

> **E_N ≥ −4n/15  ⟺  M1 ≥ −q(3n−5)/20 − q·SDD + P/q.**
> **E_N ≥ −(4n/15+1+W)  ⟺  M1 ≥ −q(3n/5+W)/4 − q·SDD + P/q.**

Computed (m1_threshold_check.py):

| N | M1\* (actual SDD) | M1\* (trivial SDD) | actual M1 | trivial 4SDD/n |
|---|---|---|---|---|
| 2^16 | **−1.07 ·TV** | +7.84 ·TV | −0.50·TV | −16.5n |
| 2^20 | **−1.52 ·TV** | +14.10·TV | −0.51·TV | −23.0n |
| 2^22 | **−1.57 ·TV** | +14.41·TV | −0.50·TV | −24.5n |

- With the **actual** SDD, M1\* ≤ −TV, so **M1 ≥ −TV is already sufficient**; the wall
  leaves M1 completely free.
- With the **trivial** SDD bound (SDD ≥ −(n−3), i.e. −4L_q²n), M1\* ≈ +14·TV — the wall
  would demand M1 ≥ +14·TV (impossible). **The entire 19.3n deficit is in SDD**, and
  M1's trivial bound contributes only (4/q)TV/n ≈ 0.25n (secondary).

---

## 2. Split attack (TASK 2) — small vs large layer

M1 = Σ_{|d_p|≤T}|d_p|A_pA_{p+1} + Σ_{|d_p|>T}|d_p|A_pA_{p+1} = M1_small + M1_large.

**Small layer (provable content).** Trivial |M1_small| ≤ TV_small. The exchangeable
mean is −(1/3)TV_small; bethe's finite-alphabet m(mmax)=−1/3+1/(3mmax²) with
mmax=T/2 predicts a *positive* correction (slightly less negative). Measured
M1_small/TV_small = −0.304…−0.320 at T=μ (vs −1/3), i.e. the small layer sits at the
exchangeable value with the expected (positive) finite-alphabet+tie offset.
**Caveat:** "provably ≈ exchangeable" is NOT unconditional — bethe's m is a model
(iid-uniform half-gaps), and OT showed the real chain is only *approximately*
second-order exchangeable (W1 slowly decaying, not strict). The small layer being
at −1/3 is itself a level-2 fact, not a level-1 theorem.

**Large layer (the carrier).** Trivial |M1_large| ≤ TV_large. No unconditional
improvement: a single anti-correlated large pair contributes −|d_p| and nothing
prevents many such pairs from concentrating the anti-correlation (uniform
alternation realizes M1_large = −TV_large). The anti-correlation −0.58…−0.74 is the
level-2 carrier (padic: large gaps = isolated anti-correlated peaks).

**Rankin-mirror count (explicit).** #{p : |d_p| > T} ≤ 2·#{gaps > T/2} ≤ 2·span/(T/2)
= 4(N−6)/T (positive gaps, span = N−6); each large |d_p| needs a large gap-jump, and
its mirror −d_{n+1−p} doubles the count. For T=μ this is ≤ 4(n−1) (vacuous); for
T=4μ it is ≤ (N−6)/μ ≈ n (still not o(n)). The *observed* count is much smaller
(#large = 132/8475 = 1.6% at T=4μ, 2^20), but **the fewness is empirical, not
span-provable** — and even a provable count bound would not bound the anti-correlated
*mass* Σ_{large}|d_p|A_pA_{p+1}, because the large events can carry all of TV_large.

---

## 3. Computation (TASK 3) — where −0.51 comes from

Split table at T = μ, 2μ, 4μ, 8μ (μ = mean gap = (N−6)/(n−1)); full table in
`m1_split.py` output. Key numbers (M1_layer/TV = contribution to M1/TV; the two
columns sum to M1/TV):

| N | μ | M1/TV | T=μ: M1_sm/TV · M1_lg/TV | T=4μ: M1_lg/TV_lg (top ~8% TV) |
|---|---|---|---|---|
| 2^16 | 75.4 | −0.502 | −0.090 · −0.412 | −0.543 |
| 2^18 | 99.8 | −0.525 | −0.085 · −0.441 | −0.544 |
| 2^20 | 123.7 | −0.507 | −0.095 · −0.412 | −0.736 |
| 2^22 | 153.0 | −0.503 | −0.088 · −0.415 | −0.617 |

Per-layer deviation from exchangeable −1/3 (sum = total deviation −0.17…−0.20):

> dev_small (T=μ) = **+0.003 … +0.009** (small layer AT or ABOVE exchangeable);
> dev_large (T=μ) = **−0.175 … −0.200** (large layer carries the ENTIRE anomaly).

So **−0.51 = −1/3 + (large-layer excess)**, with the small layer exactly exchangeable.
As T rises the "large" layer shrinks and its sign average deepens (−0.58 → −0.74 at
T=4μ), i.e. the anti-correlation concentrates on the top of the |d|-tail — the
isolated large anti-correlated peaks.

---

## 4. Deliverables (TASK 4)

1. **Exact decomposition.** E_N = 4·SDD + (4/q)TV − (4/q)|d₂| − (4/q)2Σ_turn|d_p|
   − (4/q)Σ_tie|d_p| − (4/q²)P + (n−3)/3 (exact; I5 verified True ∀N).
2. **Wall threshold.** M1 ≥ −q(3n−5)/20 − q·SDD + P/q (for E_N ≥ −4n/15), and
   **M1\* ≤ −TV with the actual SDD** ⇒ M1 is not binding.
3. **Split table.** small layer −0.30…−0.32 (exchangeable), large layer −0.58…−0.74
   (anti-correlated); the −0.51 = −1/3 + (large-layer excess ≈ −0.18).
4. **Best provable bound per part.** Small: |M1_small| ≤ TV_small (sharp; no
   unconditional −1/3). Large: |M1_large| ≤ TV_large (sharp; uniform alternation).
   Total: **M1 ≥ −(TV − |d₂|), sharp, no unconditional improvement.**

**Verdict.** The M1 target does **not** admit any unconditional improvement over
M1 ≥ −TV (uniform alternation saturates it; the run-cost lemma does not improve the
weighted object; the −0.51 is level-2). **But the wall never needs it**: the needed
M1-bound is M1 ≥ −1.5·TV (trivial), while the binding object is 4·SDD (trivial bound
−4L_q²n ≈ −19.6n vs needed −0.267n). The correct "wall object" is the **pure-sign
cot-weight 4·SDD (H2.3 / S-FLUC)**, not M1; M1 is the carrier of the *empirical bias*
(−0.005n), which is a strictly finer, and harder, statement than the wall.

## 5. Files

- `m1_split.py` — identities (S=4SDD+X, I5) + wall threshold M1\* + split table
  (T = μ,2μ,4μ,8μ) at 2^16..2^22, all exact-integer identity checks.
- `m1_threshold_check.py` — M1\* under actual vs trivial SDD (the "SDD is the
  blocker, not M1" computation).
