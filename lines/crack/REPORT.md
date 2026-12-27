# hpe-crack — interior anatomy of ρ_N(d) + the averaged crack B(X) = Σ b(N)

Workdir `F:\GoldBach\hpe_work\crack`. **No submission.** Reads `..\MISSION.md`,
`..\l2prob\REPORT.md`, `..\delta\REPORT.md`. Scripts: `anatomy.py` (ρ_N(d) histogram +
𝔖(N,d) + window placement, 2^16..2^20), `part2.py` (wall-b ratio + B(X) denominator).

---

## 0. Verdict up front

**NO CRACK.** The averaged route is blocked twice, and the second block is *fatal before it
starts*: the wall's sufficient form `b ≤ n/15` is **false in the mean** — `b(N) = 2n/15·(1+o(1))`,
which is **2× the threshold**, at *every* sampled N (both N≡0 and N≢0 mod 3). There is no
"sparse set" to hide in; Markov/Chebyshev on the nonnegative b(N) gives the vacuous
`P[b ≥ n/15] ≤ 2`. The reduction of `B(X) = Σ b(N)` lands on a **12-prime (6+6) star
correlation** (6th moment of r(N)), which is level-3, and the pairing fails exactly where the
brief predicted — *but the deeper reason is magnitude, not just pairing*.

The wall survives for a **different** reason than the sufficient form: the slack lives in
`c` (`c ≈ n/5 ≪ (n−1)/3`), and the true averaged statement is the **deviation** `E_N = o(n)`
(the exchangeable equidistribution `c = n/5, b = 2n/15, m = n/3`), which is level-2/GCH and
is untouched by any average over N.

---

## 1. Interior anatomy of ρ_N(d) — the correction first

**ρ_N(d) = #{s : s, s+d, N−s, N−s−d prime} = |G(N) ∩ (G(N) − d)|** (the d-fold self-intersection
of the Goldbach set; gpy's reflected 4-tuple; Bilokon's "Goldbach intersection geometry").

**Finding 0 (corrects l2prob §1).** `Σ_d ρ_N(d) = n(n−1)/2`, **not** `n−1`. Verified exactly at all
five N (e.g. 2^20: 35,934,003 = 8478·8477/2, `MATCH`). The l2prob report conflated ρ_N(d) (the
*unrestricted* pair count, mass n(n−1)/2 = Θ(n²) = Θ(N²/log⁴N)) with the **consecutive gap
profile** `g(d) = #{i : g_i = d}` (mass n−1 = Θ(n)). They are different objects:

| object | definition | mass | scale |
|---|---|---|---|
| ρ_N(d) | all pairs at distance d | n(n−1)/2 | Θ(N²/log⁴N) |
| g(d) | consecutive pairs at gap d | n−1 | Θ(N/log²N) |

The gap n² → n is **the consecutiveness rigidity** (l2prob §4a): a factor n of reduction that no
fixed-offset sieve produces. This is the *point* where the carrier fails to single out windows.

### 1.1 Support (mod-6 lattice, exact)

For N = 2^k (N ≢ 0 mod 3): every **consecutive** gap is ≡ 0 mod 6, with ≤ 2 exceptions iff
3 ∈ G(N) (perfectoid's exact statement, reproduced: 2^20 has `{0: 8475, 2: 2}`). The ρ_N(d)
**support** is likewise concentrated on d ≡ 0 mod 6 — all top-8 gaps at every N are ≡ 0 mod 6
(e.g. 2^20: 87780, 30030, 13650, 60060, 27720, 20790, 7140, 39270). Reason: for d ≢ 0 mod 6
the 4 offsets {0, d, N, N−d} cover ℤ/3, killing the local factor (𝔖(N,2)=0 except the a=3
exceptional solution, ρ_N(2)=2 at 2^20).

### 1.2 Shape d ↦ 𝔖(N,d) and where ρ_N(d) tracks it

`ρ_N(d) ≈ 𝔖(N,d)·N/log⁴N` with `𝔖(N,d) = Π_p (1−ν_p/p)(1−1/p)^{−4}`, `ν_p = #{0,−d,N,N−d} mod p`.
Measured ratios `ρ_N(d)/(𝔖·N/log⁴N) = 1.2–1.6` (O(1), the reflected-4-tuple degeneracy: the 4
points are 2 mirrored twin-pairs, not 4 independent primes). The **top-ρ_N gaps are the smooth
(primorial-like) d** — e.g. 87780 = 2²·3·5·7·11·19, 30030 = 2·3·5·7·11·13, 60060, 27720,
20790 — exactly where 𝔖(N,d) peaks. ρ_N(d) is the "divisor-structure" function of d.

### 1.3 Anatomy table (2^16..2^20)

| N (2^k) | n | Σρ_N(d) | #supp d | max ρ_N | top gap d (ρ) | b5pp (wall b) | b5pp/n | b5pp/(2n/15) |
|---|---|---|---|---|---|---|---|---|
| 65536 | 870 | 378015 | 10734 | 182 | 4200(182) | 112 | 0.1287 | 0.966 |
| 131072 | 1498 | 1121253 | 21618 | 322 | 5460(322) | 207 | 0.1382 | 1.036 |
| 262144 | 2628 | 3451878 | 43432 | 486 | 10920(486) | 342 | 0.1301 | 0.976 |
| 524288 | 4734 | 11203011 | 87076 | 810 | 30030(810) | 642 | 0.1356 | 1.017 |
| 1048576 | 8478 | 35934003 | 182924 | 1284 | 87780(1284) | 1158 | **0.1366** | **1.024** |

**Where the windows sit.** The 5 gaps of a +−+− window are *not* random gaps: their ρ_N values
average **~2.3×** the mean positive-ρ_N (2^20: window-gap ρ̄ = 454.8 vs all-positive-ρ̄ = 196.4).
The alternation windows live at the **popular (smooth, high-𝔖) gaps** — they are a *refinement
of the divisor structure*, not a new component of it. This is the concrete sense in which the
"order content is the whole game": the windows are a *selection rule on the already-computed ρ_N
histogram*, and no fixed-offset sum of ρ_N can reproduce that selection.

---

## 2. The averaged crack — exact reduction and provability verdict

### 2.1 Magnitude (the fatal obstruction, independent of any reduction)

`b(N)` (wall's b = b5pp = peak-graph edge count) is **Θ(n) = 2n/15·(1+o(1))**. Confirmed:
b5pp/n → 0.1366 = 2/15 (b5pp/(2n/15) = 1.024 @ 2^20), while `n/15 = 0.0667`; so **b5pp = 2.05·(n/15)**.
(The both-orientation total b5pp+b5vp ≈ 4n/15 = 0.27n is *not* the wall's b — the peak graph
uses only +−+− edges; l2prob's "b" is b5pp.)

Therefore `B(X) = Σ_{even N≤X} b(N) ≈ (2/15)·Σ_N r(N) = (2/15)·#{prime pairs p+q≤X}`.
Measured denominator at X=2^20: `Σ_N r(N) = 3,648,166,520` ordered pairs (heuristic
X²/(2log²X)=2.86e9, ratio 1.275 = the singular-series constant). So

> **B(X) ≈ 4.86·10⁸  @ X=2^20,  and  B(X) = Θ(X²/log²X),  NOT o(X²/log⁴X).**

The brief's target `o(X²/log⁴X)` rests on the (already-corrected-false) premise `b = o(n)`:
`b=o(n) ⟹ B=o(Σn)=o(X²/log²X)`, and the log⁴ normalization comes from the reflected 4-tuple.
Since `b = Θ(n)`, the averaged U-wall **`b(N) ≤ n(N)/15 a.e.` is FALSE** — its negation holds at
every N (0.128–0.138 at all five N, both mod-3 classes). There is no sparse set; the census's
"two flat/alternating failure families" are irrelevant here because *nothing is failing* — the
sufficient form is simply the wrong target.

### 2.2 Exact identity (the reduction, honest form)

Each window at N is **6 consecutive elements** `s_{i−1}<…<s_{i+4}` (5 gaps
`g_{i−1}<g_i>g_{i+1}<g_{i+2}>g_{i+3}`), i.e. 6 primes p₁<…<p₆ with (i) p_j prime, (ii) N−p_j
prime (mirrors), (iii) alternating gaps, (iv) **consecutiveness**. Summing over N:

```
B(X) = Σ_{p₁<…<p₆≤X, gaps alternate}  #{even N≤X : N−p_j prime ∀j, and p₁..p₆ consecutive in G(N)}.
```

The inner `#{N : N−p_j prime ∀j}` is a **6-tuple (k=6) prime correlation in N** (shifted pattern
N−p₁,…,N−p₆). So B(X) is a sum over 6-prime patterns of a 6-prime correlation = a **12-prime
(6 chain + 6 mirror) additive configuration**, a *6-ray star* (6 pairs {p_j, N−p_j} sharing the
common sum N): 12 primes, 6 relations p_j+q_j=N (5 independent), complexity 6.

*(Note: the brief's "5-element chain / 10-prime" undercounts by one element — 5 gaps span 6
elements, hence 6+6 = 12 primes. The verdict is unaffected.)*

### 2.3 Where the reduction fails — at the pairing

**Try 1 (drop consecutiveness → fixed-prime correlation).** Upper-bounding by unrestricted
6-chains gives `B(X) ≤ Σ_N C(r(N),6) ~ Σ_N r(N)⁶/720` = the **6th moment of r(N)** = a 12-prime
star of order **X⁷/log¹²X** — a factor ~X⁵ *above* the truth (X²/log²X), and no theorem gives it
(ternary Goldbach is 3-prime complexity-2; BV is level-of-distribution 1/2 for the *2*-prime
correlation; gpy already showed the *4*-prime reflected tuple needs M₄≤4.6<6, blocked). Useless
even if it existed.

**Try 2 (keep consecutiveness → order statistic).** `B(X) = Σ_N n(N)·frac_alt(N)` where
`frac_alt(N) = b(N)/(n(N)−5) → 2/15` is the **exchangeable-model order statistic** (level-2,
`E_N = o(n)`). The consecutiveness indicator is a *negative* condition over an interval (∄ r with
N−r prime between p_j, p_{j+1}) — it is the **gap statistic itself**, not expressible as a fixed
finite sum of prime indicators. This is exactly l2prob §1 / chen §3.1 / gt: the order content is
irreducible.

**The pairing, precisely:** to express a window as O(1) prime conditions one must name the 6
mirrors q_j = N−p_j as *distinct primes sharing one N* — a 6-ray star (12 primes), which forces
the 6th moment Σr(N)⁶. The consecutiveness is what collapses X⁷/log¹² → X²/log², and it does so
by *destroying* the additive reduction (the "gap" between consecutive representations is not a
fixed-offset event). The reduction therefore **fails at the pairing**: either you pay the 12-prime
star (level-3, unreachable, and order-X⁷ wrong), or you keep the gap statistic (level-2, the wall
itself).

### 2.4 Provability verdict

**NO.** `B(X) = o(X²/log⁴X)` is **not** provable from ternary Goldbach + Mikawa's union-gap bound
+ BV, for three independent reasons:

1. **It is false.** `B(X) = Θ(X²/log²X)`; the target is 1/log²X smaller than the truth. The
   sufficient form b ≤ n/15 fails in the mean by 2×.
2. **Wrong tool.** Mikawa's "union-gap" bound governs gaps in the *even-Goldbach sequence*
   (which even N are 2-prime sums) — a different object (MISSION §46/§60). The fixed-N fiber
   G(N)'s internal gaps are untouched by Mikawa/Pintz/Lu; only the *small-gap* (existence)
   direction exists (Tsuda/Akeno), and it is the *opposite* direction from anti-alternation.
3. **Level mismatch.** The reduction needs a 12-prime (6+6) star = 6th moment of r(N) =
   level-3; ternary Goldbach is 3-prime, BV is level-1, and the pairing (6 mirrors at one N) is
   precisely where the 6th moment enters.

---

## 3. Crack status of the wall

**No crack; the averaged route is closed.** Two independent bars:

- **(A) Magnitude.** `b = Θ(n) = 2n/15` (not o(n)), so the sufficient form `b ≤ n/15` is false
  in the mean, 2× over, at every N — no sparse set, no Markov/Chebyshev saving. The "averaged
  U-wall" is not merely unprovable; its conclusion is false.
- **(B) Reduction.** `B(X)`'s exact identity is a 12-prime (6+6) star correlation (6th moment of
  r(N), order X⁷/log¹²X when unrestricted), level-3, unreachable from ternary Goldbach + Mikawa
  + BV; the reduction fails at the pairing (6 mirrors sharing one N), and the consecutiveness
  that would collapse it is the level-2 order statistic `E_N = o(n)` itself.

**What the wall actually needs** (consistent with all 17+ prior lines): not `b ≤ n/15`, but the
*joint* exchangeable equidistribution `c = n/5 + o(n)` **and** `b = 2n/15 + o(n)` — equivalently
`m = n/3 + o(n)`, `E_N = o(n)`. The slack in `c ≤ (n−1)/3` (which is `2n/15`, exactly b's excess
over n/15) is what the wall consumes. That joint statement is level-2 (binary correlation /
S-FLUC / GCH), and averaging over N buys nothing toward it: Σ_N b(N) is an O(1)-constant
multiple of Σ_N r(N) whose *constant* (2/15 vs 1/15) is the level-2 content, and Σ_N r(N) itself
is provable (PNT) — the average is easy, the constant is the wall.

**Deliverables:** `anatomy.py` (ρ_N histogram + 𝔖(N,d) + window placement, exact, 2^16..2^20),
`part2.py` (wall-b ratio + B(X) denominator), this report. All numerics exact (sieve + FFT
autocorrelation + integer pair count); no proof claimed.
