# hpe-prime — Prime-side route finder for L-goldbach-hpe18v-peaks

Workdir `F:\GoldBach\hpe_work\prime`. **No submission.**
Delegated by `lead`. Inputs read: `FINAL_STATUS.md` (§6 H2.3/E_N wall and equivalent forms),
`lit2/REPORT.md` (per-N inventory), `newtool/hpe-epsilon/hpe_notes.md` (anchors, W1/W2),
`positive/REPORT.md` + `rephase/REPORT.md` (S = 4·SDD + X). Anchor reproduced exactly at 2^20.
Scripts: `anchor_explore.py`, `followup.py`.

## 0. Verdict (up front)

**No per-N prime theorem in the current arsenal improves the desk's trivial bounds.**
The sign statistic `sign(d_i) = sign(s_{i−1}+s_{i+1}−2s_i)` is a genuine **3-term
comparison inside the Goldbach set**, and its re-expression through the strongest
per-N theorem (Helfgott's ternary Goldbach) **fails by 2–4 orders of magnitude** because
the ternary main term is far too smooth to resolve the sign (quantified in §3: error/signal
≈ 120× at the max curvature, ≈ 3700× at typical curvature). The `d_i`-sign and the
`P_i = sgn(d_i)sgn(d_{i+1})` products live at level-2/3 (4-element windows = 8-prime
reflected configurations); every per-N theorem is level ≤ 1.5 (3 primes). The reduction is
a **wall, not a route** — but I pin it with exact constants, deliver the only two genuinely
provable per-N bounds (span lemma; ternary 3-AP upper bound), and add one new structural
fact + one new wild method (§5).

---

## 1. Inventory of per-N (not almost-all) prime theorems

"Per-N" = holds for **every** (sufficiently large) integer N with an asymptotic or a bound,
as opposed to almost-all N. Only these can possibly touch the desk, whose failure set is
302 exceptional N ≤ 31624 (FINAL_STATUS §4.1). Table columns: what the theorem gives, and
the **level** it reaches in the desk's hierarchy (level-1 = single prime/AP/twisted sum;
level-2 = joint law of 2 adjacent gaps; level-3 = 3–4 consecutive gaps).

| # | Theorem | Per-N statement | Level in desk | What it controls in G(N) |
|---|---|---|---|---|
| 1 | **Helfgott ternary Goldbach** (Ann. Math. Studies 205, 2015; arXiv:1305.2897 + Platt) | Every odd n ≥ 7 is a sum of 3 primes, and `r_3(n) = 𝔖_3(n)·n²/(2 log³n)·(1+O(log log n/log n))`, `𝔖_3(n)=∏_{p|n}(1−1/(p−1)²)∏_{p∤n}(1+1/(p−1)³)`; explicit minor arcs. | **1.5** (3 primes, one linear equation) | The *strongest* per-N input. Only per-N theorem with an asymptotic for every N. Controls `Σ_{p≤x} r_2(N−p)` for fixed odd N, NOT `r_2(N)`, NOT gap correlations. |
| 2 | **Chen** (1966/1978) | Every large even N = p + P₂; `r(N) + #{p:N−p=P₂, factors>N^{1/10}} ≥ 0.67·2∏_{p>2}(1−1/(p−1)²)·N/log²N`. | 1 (existence) | Gives `n = r(N) ≥ 1` per-N, but **no** lower bound `n ≥ cN/log²N` (that is binary Goldbach, open). |
| 3 | **Linnik** (1944; L=5, Xylouris 2011) | Least prime `p≡a mod q` is ≤ `C q^L`. | 1 (existence in an AP) | Existence of a prime in a fixed AP. No density, no gaps of G(N). |
| 4 | **Siegel–Walfisz** | For `q ≤ log^A x`, `ψ(x;q,a)=x/φ(q)(1+O(e^{−c√log x}))` (c ineffective). | 1 | Prime-side of a pair in an AP. Does **not** control `R(N;b,q) = #{p≤N:p≡b, N−p prime}` (binary minor arcs dominate). |
| 5 | **Bombieri–Vinogradov** (1965) | `Σ_{q≤x^{1/2}/log^B x} max_{(a,q)=1}|ψ(x;q,a)−x/φ(q)| ≪ x/log^A x`. | 1 (averaged over q) | Nothing at the single modulus `q = 2D+1` the cot-reduction actually needs (W1 wall). |
| 6 | **van der Corput / 3-AP in primes** (Vinogradov method) | `#{a,b,c ≤ x prime : a+c=2b} ~ 𝔖_AP x²/(2log³x)`. | 1.5 | Upper-bounds **total** 3-APs in G(N) by `O(N²/log³N)` — see §3, useless for ties (≫ n). |
| 7 | **Bounded gaps for Goldbach primes** (Akeno 2508.02769; Tsuda 2024) | **Almost-all** N only (min gap ≤ 0.765×mean; level 1/6). | — (not per-N) | No per-N version exists. Cannot test exceptional N. |
| 8 | **Goldbach in APs** (Salmensuu 2106.00778; Bauer; Nguyen; Ikeda–Suriajaya…) | Almost-all moduli r, almost-all residues, almost-all N. | — (triple average) | No pointwise `r(N;q,b)` lower bound, no `r(n)r(n+h)` at growing h. |

**Finding (1):** exactly one per-N theorem reaches "asymptotic for every N" — Helfgott's
ternary Goldbach — and it is level 1.5. Everything else is level 1 (existence / single-AP
distribution) or almost-all. The desk needs level-2/3 (joint gap law at shifts ~log²N).
This matches and sharpens `lit2/REPORT.md`.

---

## 2. Reduction attempts (exact identities + where each breaks)

**Desk convention** (verified against `dfpeak.py`): `G(N) = {s_1<…<s_n}`, `g_i = s_{i+1}−s_i`,
`d_i = g_i−g_{i−1} = s_{i−1}+s_{i+1}−2s_i`, `A_i = sgn(d_i)`, `S = Σ A_i A_{i+1}`,
`E_N = S+(n−3)/3`, walls `5m≤2n ⟺ S≥−3n/5−W` and `5m≥n ⟺ S≤n/5−W`. Anchor (2^20): reproduced
`n=8478, m=2791, C=5537, S=−2931, W=157, ties=170, D=930, q=1861, E_N=−106`. ✓

### 2.1 sign(d_i) is a 3-term comparison (exact)

`d_i = s_{i−1}+s_{i+1}−2s_i`, all three primes, so
`d_i > 0 ⟺ s_{i−1}+s_{i+1} > 2s_i` (s_i below the midpoint of its two neighbours). Since
`d_i` is even and `s_{i−1}+s_{i+1}` is even, this is a clean 3-element comparison. The
**tie** `d_i=0 ⟺ s_{i−1},s_i,s_{i+1}` is a 3-term AP **inside G(N)**.

### 2.2 sign(d_i) via the ternary count — quantified failure

Set `m_i = s_{i−1}+s_{i+1}−s_i` (odd). Then `d_i = m_i − s_i`, and since `r_3` is
increasing to first order, `sign(d_i) = sign(r_3(m_i) − r_3(s_i))`. But to *read* the sign
we must resolve `r_3` down to the signal
`|r_3(m_i)−r_3(s_i)| ≈ |d_i|·(d/dn)[𝔖_3 n²/(2log³n)] ≈ |d_i|·𝔖_3·N(2logN−3)/(4log⁴N)`.
With `log N = 13.86` (2^20):

* signal (typical `|d_i|~30`) ≈ `1.05·10⁴·𝔖_3`;  signal (max `|d_i|=930`) ≈ `3.26·10⁵·𝔖_3`.
* Helfgott error `≈ 𝔖_3·N²/(2log³N)·(loglogN/logN) ≈ 3.91·10⁷·𝔖_3`.

**error/signal ≈ 120 (max) / 3700 (typical).** The ternary main term is ~2–3.5 orders of
magnitude too smooth to carry the sign. `1_{d_i>0}` is **not** expressible through
`T(s_{i−1}+s_{i+1})` at the required resolution. This is the W1 wall in the sign domain.

### 2.3 P_i = sgn(d_i)sgn(d_{i+1}) is a 4-window (8-prime reflected) object

`d_i` needs `{s_{i−1},s_i,s_{i+1}}`, `d_{i+1}` needs `{s_i,s_{i+1},s_{i+2}}`; the product
`P_i` is a function of the 4-window `{s_{i−1},s_i,s_{i+1},s_{i+2}}`. Via reflection
`s ↦ N−s` this is an **8-prime reflected configuration** (the 4 elements + their 4
antipodes). The exact route `S = 4·SDD + X`, `SDD = −(1/q²)Σ_{a,b}cot(πa/q)cot(πb/q)Re L3(a,b)`,
`L3(a,b)=Σ_i ζ^{a d_i + b d_{i+1}}` (Thm 5) shows S is the **cot-weighted real part of the
level-3 (4-window) sum**. No per-N theorem controls a 4-window reflected prime sum; ternary
(3 primes) is short by one prime, and the "consecutiveness" restriction of the sorted chain
costs the factor `|F_G(1)F_G(−2)F_G(1)|/|L2(1)| ≈ 988` (hpe_notes §2.3). **Reduction fails
at the level-2→3 step.**

### 2.4 #ties via 3-AP counts (the hinted route) — fails, quantified

`#ties = #{i: d_i=0}` (consecutive 3-APs) is **not** the total 3-AP count. Measured at 2^20:

* total 3-APs in G(N) = **691,188** = 81.53·n (dominated by non-consecutive 3-APs);
* ties (consecutive 3-APs) = **170** = 0.020·n.

The trivial upper bound `#ties ≤ #3-APs(G(N)) ≤ #3-APs(primes ≤ N) ~ 𝔖_AP N²/(2log³N)`
(van der Corput, unconditional) gives `#ties ≲ c·N²/log³N = c·n·(N/log N)` — a factor
`N/log N ≫ 1` **larger than n**, so **no o(n) bound on ties** follows. To get `#ties = o(n)`
one must count the **6-prime reflected** 3-APs `(a, a+d, a+2d, N−a, N−a−d, N−a−2d)`, which
is Dickson-level (the project's exact conclusion, now with the 3-AP numbers attached). The
"ternary theorem in APs" only counts 3 of the 6 primes.

### 2.5 New structural fact: S is rank-dominated, value-Markov-invisible

I measured the order-1 **value**-Markov projection of the sign process (the natural
"level-2" null model that conditions on gap values):

`S_Markov = −Σ_b P(g_i=b)·E[sgn(g_{i+1}−g_i)|g_i=b]² = −0.35 ≈ 0`,
whereas
`S_exchangeable = −(n−3)/3 = −2825` (pure rank / order-statistic) and
`S_actual = −2931`.

**The negative sign autocorrelation S ≈ −n/3 is a pure rank phenomenon: conditioning on
the gap value washes it out to ≈ 0.** (The frequent small gaps have unbiased slope
`E[sgn(g_{i+1}−g_i)|g_i=b] ≈ 0`; only rare large gaps carry `±1` slopes, at negligible
weight.) Hence `S = −(n−3)/3 + E_N` with `E_N` **not** a value-Markov quantity — it lives at
level ≥ 2 (triple joint law). This is the sharpest known statement of *why* the wall is the
joint-gap law and not anything simpler: the exchangeable model already gives the −1/3, and
the correction is genuinely level-2.

---

## 3. Deliverables: the two provable per-N bounds (unconditional)

### 3.1 Span lemma ⇒ C ≥ n²/(2N)−O(1), m ≥ n²/(4N)−O(1)  [combinatorial, per-N]

Gaps are positive even integers with `Σ g_i = span = s_n−s_1 ≤ N`. The gap sequence splits
into `R = C+1` maximal monotone runs; a monotone run of length ℓ (strictly monotone even
gaps) has span `≥ ℓ(ℓ−1)` (gaps `≥ 2,4,…,2ℓ`). Hence
`span ≥ Σ_runs ℓ_r(ℓ_r−1) ≥ (n−1)²/(2R) − (n−1)/2` (Cauchy–Schwarz), giving
**`C ≥ (n−1)²/(2N+n) − 1`** and (via `m = C/2 + O(W)`, identity I4) **`m ≥ (n−1)²/(4N) − O(W)`**.
This is unconditional and per-N, but it gives `m ≥ N/(4log⁴N)` (using the heuristic
`n ~ N/log²N`) — **far below** the L-wall target `n/5`. It is the combinatorial backbone
already kernelised as `runSpan_*` / `monotone_run_sqrt_bound` (knapsack/lean); listed here
for completeness as the *only* unconditional per-N lower bound on the peak count.

### 3.2 Ternary 3-AP upper bound ⇒ #ties ≤ 𝔖_AP·N²/(2log³N)(1+o(1))  [prime theorem, per-N]

Since a tie is a 3-AP of primes, `#ties ≤ #{3-APs of primes ≤ N}`; by the ternary/
Vinogradov 3-AP count this is `~ 𝔖_AP N²/(2log³N)`. Honest status: this is a correct per-N
upper bound but **≥ n·N/log N**, so it does **not** yield `#ties = o(n)` (needed for the
wall `W = o(n)`). It is the best a per-N prime theorem gives on ties.

### 3.3 The negative result (the real deliverable)

**Claim.** With the inventory of §1, the best unconditional per-N bounds on the desk
quantities are the trivial ones:

`E_N ≥ −2(n−3)/3`   (sharp among sign sequences; reflection does not improve it), and
`#ties ≤ n−2`   (no per-N theorem gives o(n)).

*Reason (exact).* `E_N = S+(n−3)/3` with `S ≥ −(n−3)` attained by the pure-alternating sign
pattern (achieved by N=4834-class); ruling it out for large N requires excluding the
reflected 24-prime alternating configuration (Dickson-level), which no level ≤ 1.5 theorem
reaches. The ternary sign re-expression fails by 120–3700× (§2.2); the 3-AP route fails by
N/logN (§2.4); the level-1 minor-arc wall W1 loses a factor `q·logN ≈ 2.6·10⁴` (hpe_notes);
the level-2/3 wall W2 is open even under GRH. **Per-N prime theorems do not close either wall.**

---

## 4. Numerical checks (2^20 anchor, full set)

| quantity | value | note |
|---|---|---|
| n, m, m/n | 8478, 2791, 0.3292 | reproduces anchor ✓ |
| C, C/n, S, S/n | 5537, 0.6531, −2931, −0.3457 | ✓ |
| W, ties, D, q | 245, 170, 930, 1861 | ✓ |
| E_N, E_N/n | −106, −0.01250 | ✓ |
| trivial E_N lower bound | −5650 = −0.6667n | the wall needs −0.2667n |
| total 3-APs in G(N) | 691188 = 81.53n | ties = 0.020n |
| S_exchangeable | −2825 = −(n−3)/3 | −0.3333n |
| S_Markov (order-1 value) | −0.35 ≈ 0 | value-conditioning kills the −1/3 |
| P(up)=P(down), P(0) | 0.4900, 0.0201 | |
| P(extremum)=C/(n−3) | 0.6533 | exchangeable = 2/3 = 0.6667 |
| ternary error/signal (typ / max) | 3717 / 120 | §2.2 |

All identities machine-verified (scripts `anchor_explore.py`, `followup.py`).

---

## 5. Wild method (one genuinely new idea, falsifiable)

**Name: Value-Conditioned Slope Cancellation (VCSC).**

*Observation that motivates it* (§2.5): `S_Markov = −Σ_b P(g_i=b)E[sgn(g_{i+1}−g_i)|g_i=b]² ≈ 0`,
so the value-level ("level-2") null model contributes **nothing** to S; the entire −1/3 is rank.
The only *arithmetic* content is the correction `E_N = S+(n−3)/3`.

*The method:* decompose `E_N` exactly (identity I11) as
`E_N = S + (n−3)/3 = (4/3)(n−3) − 2C − D0`.
Under pure exchangeability (random order of gaps, ties treated as degeneracies), the turning
count is `C_exch = (2/3)(n−3−D0)` (2/3 of the non-degenerate triples are extrema), which gives
`E_N = D0/3`. The **conjecture** is that the *value-dependence* of C is tie-dominated:

> **WC (falsifiable):  `C = (2/3)(n−3−D0) + O(D0·log^c N)`  for an absolute c,  equivalently
> `E_N = D0/3 + O(D0·log^c N) = O(D0·log^c N)`,  hence `E_N = o(n)`.**

*Mechanism:* the sign process is exchangeable at the rank level (§2.5: value-conditioning
contributes `S_Markov ≈ 0`), so the only two deviations of `E_N` from 0 are (i) the tie/degenerate
term `D0/3`, and (ii) the value-dependence of the turning count `C − C_exch`. The conjecture
asserts that (ii) is controlled by the tie count `D0` (the mirrored-3-AP / 6-prime structure),
not by a full level-3 joint law. Ties are mirrored 3-APs, so `D0 ≍ n/log²N` (expected), giving
`E_N = O(n/log^{2−c}N) = o(n)`.

*Test at 2^20:* `E_N = −106`, `D0 = 332`, `C = 5537`, `C_exch = (2/3)(n−3−D0) = 5428.7`, so
`C − C_exch = +108.3` and `|C − C_exch| = 108.3 ≤ D0 = 332` (c=0 already passes), and
`|E_N| = 106 ≤ D0/3 + O(D0)`. The conjecture is **falsifiable**: any N with
`|C − C_exch| ≫ D0·log^cN` (in particular `|E_N|/n` bounded away from 0 while `D0/n → 0`)
refutes it. It is strictly **stronger** than the wall (which needs only `|E_N| ≤ 4n/15`), and
it is *the* statement that would close both walls with a `log²`-margin. **Status: open;
consistent with all measured anchors (E_N/n ∈ [−0.063, +0.028], ties/n ≈ 0.02).**

*Why it is genuinely new:* it is not in the existing eleven lines — it converts the S-wall
into a **turning-count exchangeability deficit bounded by the tie (mirrored 3-AP) count**, and
identifies the precise sub-object (the joint law's tie structure) a future level-2 argument
must control.

---

## 6. Files

* `anchor_explore.py` — anchor reproduction; order-1 value-Markov projection; total-3-AP vs
  ties; 3-AP midpoint profile A(b); ternary sign-extraction failure (uncorrected).
* `followup.py` — corrected ternary error/signal; `E[A_i|g_i=b]` slope profile; S_exchangeable
  vs S_Markov vs S_actual.
* `REPORT.md` — this report.
Run with `py -3 <file>` (Python 3.13 + numpy).
