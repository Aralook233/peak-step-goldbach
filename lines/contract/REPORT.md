# hpe-contract report: TV-stability of the peak map (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\contract`. **No submission.**  Question studied: if a
gap sequence's consecutive-`d` pair law is within TV distance δ of the
exchangeable (i.i.d.-empirical) law, how close is the **step image's** pair law to
its exchangeable law — and does the round-0 `E_N`/S-window propagate to all rounds
`t < (1+log₂ N)/5`?

## Verdict — NEGATIVE, in two independent senses

1. **The peak map is not exchangeability-preserving.** Even a *perfectly i.i.d.*
   input maps to a *Markov* image whose pair law sits at TV **0.0414** (exact) from
   its own exchangeable law for the alphabet {2,4,6}.
2. **The map on pair laws is not even a function — Lipschitz constant +∞.** Two
   gap processes with *identical* consecutive-`d` pair laws (TV = 0) have image pair
   laws at TV distance **Δ ≈ 0.27** (exact lower bound 0.0165). The input pair law
   does not determine the image pair law.
3. **Hence the round-0 condition does not propagate.** F46(j, k=j+8) satisfies the
   full round-0 set (with `E_N/n = +0.25` margin) yet violates S-upper at round 1 by
   `2j−40 = Θ(n/10)` and S-lower at round 2; the real set G(2270) satisfies round 0
   (`E_N/n = +0.138`) but fails round-1 S-upper.

---

## 1. Exact image law of i.i.d. input (Part 1)

**Setup.** gaps `g` i.i.d. with marginal μ on a finite alphabet A of positive
integers; peak at interior gap index `j` ⇔ `g[j-1] < g[j] > g[j+1]`
⇔ `d[j] > 0 > d[j+1]`, `d[j] = g[j]-g[j-1]`; step keeps left endpoints, new gaps =
block sums between consecutive peaks.

**Thm 1 (renewal block law — exact).** The image is a *stationary* sequence with
marginal `B_μ` given by the renewal over relation-states {DOWN, FLAT, UP}:

```
ρ   = Σ_a μ(a) F(a)² ,   F(a) = P(g < a)          (peak density)
σ(a,b) = μ(a) μ(b) F(a) / ρ ,  a > b              (peak-state law)
block sum = a + b + Σ(internal gaps) − v_closing
```

where the scan terminates when an UP state `(u,v)` draws `y < v` (peak at `v`); the
closing peak gap `v` is subtracted (it belongs to the next block).  Verified:
`E[block sum] = 21.6 = E[gap]·E[block length]` (Wald, exact), `E[block length] =
5.4 = 1/ρ`, `ρ = 5/27` for uniform {2,4,6}; direct-engine marginal TV vs `B` =
0.0067 over 2.2M blocks.

**Thm 2 (the image is NOT iid — a genuine finding).** Consecutive blocks share the
closing peak gap, so the image is a **Markov chain in the follower-gap state**, not
an i.i.d. renewal.  Its pair law is **not** `B⊗B`:

```
TV( image pair law , B⊗B ) = 0.0414   (exact, uniform {2,4,6})
E[A' A'] = -0.3205  (= -1/3 + 0.0129),  not exactly -(n'-3)/3.
```

The rank-symmetry value `-1/3` holds for *i.i.d.* block sums; the Markov persistence
shifts the round-1 model value by `+0.0129·(n'-3)`.  (Engine cross-check:
`E[A'A'] = -0.3209` on the actual image, matching the chain to 4 digits.)

**Multi-round.** Iterating: `ρ_t = P(peak)` under the round-`t` marginal; the model
S-window `5m_t ≤ 2n_t`, `n_t ≤ 5m_t` holds at **every** round in the i.i.d. model
with the *same* margins (marginal stays "rank-random"), i.e. the model propagates
trivially — but only the model.

## 2. TV-Lipschitz constant (Part 2) — infinite

**Thm 3 (non-identifiability).** For any alphabet with ≥ 3 values there exist two
stationary gap processes with **identical** consecutive-`d` pair laws but different
image pair laws.  Explicit pair over {2,4,6} (value `v` ↦ gap `2v+2`):

* `P` = i.i.d. uniform;
* `Q` = period-4 "cyclic-sum": within each block of 4 fresh `X₁..X₄ ~ Unif(ℤ/3)`,
  `g₁=X₁+X₂, g₂=X₂+X₃, g₃=X₃+X₄, g₄=X₄+X₁` (mod 3).

Every consecutive `g`-triple of `Q` is **uniform** on {2,4,6}³ (verified exactly,
both inside and across blocks), so `Q`'s `d`-pair law = `P`'s = the exchangeable law:
**TV_in = 0 exactly.**  But `Q`'s 4-tuples satisfy `g₁−g₂+g₃−g₄ = 0 (mod 3)`, so the
peak map (a ≥ 4-block functional) differs:

```
Δ = TV(P_image pair law, Q_image pair law) = 0.2651   (MC, 6.6M pairs)
exact lower bound: |P(peak pair at distance 2): P − Q| = 0.0165.
```

**Corollary (Lipschitz = +∞).** For the mixture `(1−ε)P + εQ`, the input `d`-pair
law is *frozen* for every ε (both components identical), while the image pair law
moves at rate Δ·ε.  The directional derivative of the image pair law along `Q−P`
is Δ/0 = **+∞**: the map is not a contraction, and in fact is not a well-defined
function on `d`-pair laws.  Structural cause: the round-1 image pair law is a
functional of the round-0 **(t+2)-block** law, while the round-0 pair law controls
only **3-blocks** (`d`-pairs) — one level is consumed per round, so a pair-level δ
controls round t ≥ 1 not at all.

## 3. Per-round error budget (Part 3) — no propagation

**Model side (positive but vacuous):** in the i.i.d. model the S-window holds at
every round with the same constants (Thm 2).  Transferring it needs the pair-law TV
hypothesis **at round t itself** (TV ≤ 2/15 (U) / 4/15 (L) *on the round-t `d`-pair
law*), which is exactly the per-iterate clause of `HpeInput` — no round-0-only
discharge exists.

**Sharpest counterexample family (admissible, palindromic, even, round-0-valid):**
`F46(j, k=j+8)` (`h = primorial(n)`, blocks `B4=[h+2,h,h−2,h]`,
`B6=[h+2,h,h,h,h−2,h]`; list `(B4,B6)^j · B4^(k−j) · h+2 · mirror`):

| quantity | closed form | fails when |
|---|---|---|
| `n` | `20j+66` | — |
| `m, E` (round 0) | `4j+15`, `4j` | round 0 all-valid ∀j |
| `n'` = `m` | `4j+15` | — |
| `m', b', E'` (round 1) | `2(j−1)`, `2(j−2)`, `13` | — |
| **U' deficit** `15b'−n'` | `26j−75` | j ≥ 3 |
| **S-upper' deficit** `5m'−2n'` | **`2j−40`** | **j ≥ 21** |
| L' deficit `5E'+30−n'` | `80−4j` | j ≤ 19 |
| S-lower' deficit `n'−5m'` | `25−6j` | j ≤ 4 |
| round 2 | `m''=1` (flat collapse) | **S-lower'' fails ∀ j ≥ 4** |

All closed forms engine-verified exactly (symbolic in `h`).  `j=21 (n=486)` kills
S-upper' (`5·40 = 200 > 2·99 = 198`); `j=20 (n=466)` kills U' alone (L' and S-upper'
hold with equality); round 2 collapses to `m''=1` and kills S-lower.  The S-upper'
deficit `2j−40 = (n−66)/10 − 40` is **unbounded** (`≈ n/10`), so round-0 validity
does not even bound the round-1 S-deficit by `o(n)`.

**Unconditional real-G(N) refutation** (numpy sieve, exact):

| N | round-0 | E_N/n | round-1 verdict |
|---|---|---|---|
| 2270 | all valid | **+0.138** | **S-upper' fails** (`5m'=45>2n'=44`), U' fails |
| 672 | all valid | +0.030 | **S-lower' fails** (`n'=21>5m'=10`), L' fails |
| 1560 | all valid | +0.125 | propagates (all valid) |
| 4834 | U fails (desk) | −0.347 | (known round-0 wall) |
| 2¹⁶..2²⁰ | S-walls hold, **U-clause fails** | −0.007..−0.022 | S-walls still hold |

Note: at large N the S-walls hold (`m/n ≈ 0.33`) but the HpeInput U-clause
`15b ≤ n` is *itself false* at round 0 (`b/n ≈ 2/15 ⇒ 15b/n ≈ 2`), so the operative
round-0 hypothesis is the `E_N`/S form — which nevertheless does not propagate
(N=2270, F46).

## 4. Bottom line

Conditional on **H2.3 / E_N at round 0 only**, the answer to "do all rounds
`t < (1+log₂ N)/5` satisfy the S-bounds automatically" is **NO**, with explicit
constants and both an admissible and a real-data witness:

* round-1 S-upper can fail by `2j−40 = Θ(n/10)` from a round-0-valid admissible
  sequence (F46), and by `+1` on the actual G(2270);
* round-2 S-lower fails by `n''−5m''` from the flat collapse;
* the map has infinite TV-Lipschitz constant at the pair level (Thm 3), so no
  δ-quantitative transfer from round 0 to round t ≥ 1 is possible at all.

The *only* positive transfer is Thm 2's model statement (the S-window holds in the
i.i.d. model at every round with the same constants), which is exactly why the
per-iterate `HpeInput` clauses cannot be discharged by any round-0-only hypothesis
— confirming the glue module's design decision that the t>0 clauses are genuinely
per-iterate.

## Files

* `peakmap.py` — exact engine (step operator, invariants n,m,b,E,S,C,W,E_N), Thm-4/
  I11/I4 self-verified on 20k random lists + WITNESS + G(24).
* `image_law.py` — Part 1: exact renewal block law + DOWN-chain image pair law
  (TV 0.0414), E[A'A'] = −0.3205, engine cross-checks (Wald, marginal TV, E[A'A']).
* `lipschitz.py` — Part 2: Q (period-4 cyclic-sum) with identical `d`-pair law,
  Δ = 0.2651, exact lower bound 0.0165, Lipschitz = +∞.
* `budget.py` — Part 3: F46/F4 symbolic round-by-round closed forms + deficits,
  real G(N) multi-round tables.
