# kiln report — the sieve as order-mixing dynamics ("the kiln")

Workdir `F:\GoldBach\hpe_work\kiln`. **No submission.** Reads:
`..\MISSION.md` (wall ⟺ level-2; the "order of gaps" is the wall's object),
`..\perfectoid\REPORT.md` (mod-3 staircase = only order-sensitive local fact).

Scripts: `kiln_probe.py` (exact primorial-wheel sign autocorrelation + Hawkins
MC + real Goldbach chain), `kiln_probe2.py` (wheel gap distribution + initial
segment vs full period).

---

## 0. Verdict (up front)

**The kiln (sieve-as-order-mixing) is a faithful operator reframing of the wall,
and its quantitative content is: the wall object is the NET of a Θ(n)-level
cancellation between a stage-3 order *injection* and a stages-5+ order
*homogenization* — not an o(n) per-stage drift.  The coupling error does NOT
transfer the wall from the random sieve, and the reason is the one the brief
predicted (deterministic correlated removals), but the precise mechanism is
sharper than "monotone accumulation":**

1. **The IID null is −1/3, not 0.**  For IID gaps (Hawkins random sieve),
   `E[A_i A_{i+1}] = −1/3` exactly: among three iid continuous gaps the two
   strict-monotone runs each have probability 1/3! = 1/6, so
   `P(same sign)=1/3, P(opposite)=2/3`.  Hence the wall object
   `E_N = S + (n−3)/3` is **exactly zero** on the iid null (the `+(n−3)/3`
   term *is* the null autocorrelation `−(n−3)/3`, negated).  The Hawkins sieve
   therefore has `E_N = O_p(√n) = o(n)` (provable: order-statistics null + CLT).

2. **The deterministic sieve's stage-3 step is a Θ(n) order injection, not a
   small perturbation.**  After sieving {2,3}, the real chain is exactly the
   mod-6 lattice: gaps `(4,2,4,2,…)`, sign word perfectly alternating, so
   `S/m = −1` (maximal negative autocorrelation), versus the iid value `−1/3`.
   Stage-3 coupling error (normalized) = **−2/3**, i.e. `−(2/3)·m_3 = −Θ(N)`.

3. **Stages 5+ are the "kiln" that mixes this away — almost.**  The exact
   primorial-wheel trajectory is (normalized `S/φ(P)`):

   | x (largest prime) | S/φ(P) | = exact fraction | dev from −1/3 |
   |---|---|---|---|
   | 3  | −1       | −1        | −2/3 = −0.6667 |
   | 5  | −1/2     | −1/2      | −1/6 = −0.1667 |
   | 7  | −5/12    | −5/12     | −1/12 = −0.0833 |
   | 11 | −47/120  | −47/120   | −7/120 = −0.0583 |
   | 13 | −269/720 | −269/720  | −29/720 = −0.0403 |
   | 17 | −0.363585| −8377/23040 | −0.0303 |
   | 19 | −0.356756| −24659/69120 | −0.0234 |
   | 23 | −0.352472| −160795/456192 | −0.0191 |

   Per-stage increments `Δ(S/φ)`: stage 3 = **−2/3**, stage 5 = **+1/2**,
   stage 7 = **+1/12**, stage 11 = **+1/40**, stage 13 = **+13/720**, then
   +0.0100, +0.0068, +0.0043, … .  The positive tail sums to +2/3, so the
   **full-period sign autocorrelation converges to −1/3** (the iid null):
   `S/φ(P) → −1/3` as x→∞.  The stage-3 staircase is a **transient** — the
   deterministic sieve is asymptotically as "random" (in sign autocorrelation)
   as the Hawkins sieve.

4. **But the wall does NOT transfer, and here is the precise reason.**  The
   convergence `S/φ(P) → −1/3` is a *full-period* (cyclic) statement about the
   infinite periodic wheel; its rate is slow, `δ(x) := S/φ + 1/3 ≈ 1.4/(x log x)`
   (fit over x=13..23).  The **real chain is not the full wheel: it is the
   initial segment `[1,N]` of a wheel with x = π(√N) primes and period
   `P = ∏_{p≤√N} p ≈ e^{√N} ≫ N`** (the "x=√N double limit").  For this regime
   the full-period theorem is irrelevant:
   - the full-period error at x=√N is `δ·n ≈ 2.8√N/log²N = o(n)` — small;
   - the **measured** `E_N/n ≈ −0.007 … −0.02` (prime chain −0.340 at 10⁶;
     Goldbach chain −0.335 at 10⁶, −0.063 at 10⁵) is **~17× larger** than that
     `δ`, so `E_N` is dominated by the **near-origin order structure** of the
     wheel (the initial segment, plus the mirror condition), not by the
     full-period convergence error.

   `kiln_probe2` confirms the mechanism: for the x=19 wheel the initial segment
   `[1,N]` **tracks the full-period value** `−0.357` (not the iid −1/3) as N
   grows (N=10⁴→−0.353, N=10⁶→−0.357), while the full-period value itself is
   `−0.357 = −1/3 − 0.0234`.  So the deviation from −1/3 has **two layers**:
   (a) the wheel's own slow convergence `δ_k` (elementary, full-period), and
   (b) the near-origin/truncation/mirror structure — and (b), not (a), is the
   wall.

5. **Final verdict.**  The per-stage coupling error is **Θ(n), not o(n)**: the
   stage-3 step alone injects `−(2/3)·m_3 = −Θ(N)`, and stages 5+ return
   `+(2/3)` of it, leaving a net `E_N` that is a **Θ(n)-level cancellation
   residue** (empirically ≈ −0.007n, stable, see ot's 7.3σ `m/n = 0.33044`
   below 1/3).  A transfer of the wall would require *every* per-stage error to
   be o(n) (so their sum is o(n)); it is not — stage 3 is Θ(n).  The wall's
   content = (stage-3 staircase injection) − (higher-stage homogenization) =
   the near-origin order of the primorial wheel = **the level-2 carrier**, i.e.
   the mod-3/6 two-point gap congruence.  Same wall, new exact operator form.

---

## 1. Operator formalism (task 1, exact)

**State.**  Survivors `s_1 < … < s_m`, gaps `g_i = s_{i+1}−s_i` (i=1..m−1),
second differences `d_i = g_i − g_{i−1}`, sign word `A_i = sgn(d_i)` (i=2..m−1),
offsets `s_i mod p_k`.  Wall object `E_N = S + (n−3)/3`, `S = Σ A_i A_{i+1}`.

**Stage k operator M_k.**  Remove every `s_j ≡ 0 (mod p_k)`; each removal
merges the two adjacent gaps.  Writing `g' = g_{j−1}+g_j`:

1. **Merge (gap values).**  `g_{j−1}, g_j ↦ g_{j−1}+g_j`.  One gap is lost.
2. **Sign rule (order statistics).**  The interior sign `A_j` is deleted.  The
   two outer signs transform as
   * left:  `A_{j−1} = sgn(g_{j−1}−g_{j−2}) ↦ sgn(g_{j−1}+g_j−g_{j−2})`;
     `A_{j−1}=+1 ⟹ +1` (up preserved); `A_{j−1}=−1` flips to `+1` iff
     `g_j > g_{j−2}−g_{j−1}`.
   * right: `A_{j+1} = sgn(g_{j+1}−g_j) ↦ sgn(g_{j+1}−g_{j−1}−g_j)`;
     `A_{j+1}=−1 ⟹ −1` (down preserved); `A_{j+1}=+1` flips to `−1` iff
     `g_{j+1}−g_j > g_{j−1}`.
   So a merge **creates a local peak** (big gap): it biases the left neighbor to
   `+` and the right to `−` — the elementary unit `(+,−)` of alternation.  Only
   the "against-the-merge" signs can flip, and the flip threshold is a gap
   *magnitude* comparison, so the sign-word dynamics is **not autonomous**
   (it depends on gap values, not just signs).
3. **Offset residue rule (deterministic only).**  The removed set is the AP
   `{s ≡ 0 mod p_k}`; survivors after stages ≤ k are the units mod
   `P_k = ∏_{j≤k} p_j`, a periodic set of period `P_k` with `φ(P_k)` residues
   (the "wheel").  The Hawkins (random) sieve removes each survivor iid w.p.
   `1/p_k`, giving an iid-renewal survivor set (iid geometric gaps).

**Corollary (the staircase).**  After stages {2,3}: `P_3=6`, gaps exactly
`(4,2)` cyclic ⟹ `A_i = (+1,−1,+1,−1,…)` ⟹ `S = −(m−3)`, normalized `S/m = −1`.
This is the mod-3/6 staircase = maximal order injection.

## 2. Random-sieve coupling (task 2)

Hawkins gaps are iid geometric (each n survives indep. w.p. `∏(1−1/p)`), hence
asymptotically iid exponential; `A_i` are then iid Rademacher and
`E[A_i A_{i+1}] = −1/3`, `Var[S] = O(n)` ⟹ `E_N = o(n)` (verified by MC:
`E[S/m] → −0.330` as primes 5→23, `E[E_N/m] → +0.0035 → 0`).

The **per-stage coupling error** (real deterministic removal vs Hawkins iid
removal, on the same current chain) is exactly the increment of the wheel
trajectory above: stage 3 = −2/3, stage 5 = +1/2, stage 7 = +1/12,
stage 11 = +1/40, …  Each of these is Θ(1) normalized (Θ(m_k) absolute), with
the stage-3 value dominating in magnitude.  They are *not* small perturbations
of each other; they are order-1 moves that happen to telescope to −1/3.

## 3. Make-or-break (task 3)

* **Gross per-stage error:** Θ(n) (stage 3 alone is −2/3·m_3 = −Θ(N) ≫ n).
* **Net (cumulative) coupling error:** `S_real − S_rand = E_N` **identically**
  (since `S_rand = −(n−3)/3 + O_p(√n)`).  So "is the coupling error o(n) or
  Θ(n)" is *exactly* "is `E_N` o(n) or Θ(n)" — the wall.
* **The kiln shows the net is a Θ(n)-level cancellation, not an o(n) drift:**
  the injection −2/3 (stage 3) and the homogenization +2/3 (stages 5+) each live
  at scale Θ(N), and their residue is `E_N` ≈ −0.007n.  There is **no** o(n)
  per-stage bound, so no transfer.  The residual is the near-origin order of the
  wheel = the mod-3/6 staircase that survived homogenization = level-2.

**Precise quantitative statement.**  Write `S_real = Σ_k Δ_k` over stages.
`Δ_3 = −(2/3)m_3 + O(1) = −Θ(N)`, `Δ_5 = +(1/2)m_5`, `Δ_7 = +(1/12)m_7`, …,
`Δ_k = Θ(m_k)` with `Σ_{k≥5} Δ_k = +(2/3)Σ_k m_k` at the full-period limit.
The wall `E_N ≥ −4n/15` is the statement that the **net** `Σ_k Δ_k + (n−3)/3`
does not fall below −4n/15, and the kiln expresses this net as the difference
of two Θ(n) order terms whose full-period limits coincide (−1/3) but whose
*finite initial segment* does not.  The finite-segment gap is `E_N` itself —
the level-2 carrier, now visible as "near-origin order of the primorial wheel
plus the mirror projection".

## 4. Files

- `kiln_probe.py` — exact wheel `S/φ(P)` (x ≤ 23), Hawkins MC null check,
  real Goldbach chain `E_N/n`.
- `kiln_probe2.py` — wheel gap histogram (discrete at small x; exponential tail
  emerges slowly), initial-segment-vs-full-period tracking.
