# HPE off-grid result: Goldbach gap "local-maxima" claim

## LEAD CORRECTION (2026-12-21, applies before reading the verdict below)

The blind run made two errors that invalidate its verdict as stated:

1. **"5m ≤ 2n is automatic" is FALSE.** Strict maxima are indeed never adjacent,
   so m ≤ (n−2)/2. But 5·(n−2)/2 ≤ 2n ⟺ 5n−10 ≤ 4n ⟺ **n ≤ 10**. For n ≥ 11 the
   automatic bound gives 5m ≤ 2.5n−5, which does NOT close the upper wall.
   Real upper-wall failures exist: the independently verified census (two
   independent programs) has upper failures at 412, 644, 1658, 4834, 5188
   (e.g. N=4834: S=−84 < −3n/5−W; N=5188: S=−83).
2. **"N0 = 4080" is therefore FALSE.** The desk claim includes BOTH walls. The
   full verified census: 302 failing N, all ≤ 31624 (lower-wall record 5188,
   mixed; last failure 31624 with 474→142→42→8). The blind scan only measured
   the lower wall (n ≤ 5m) — consistent with the census there (110 fails ≤ 4078
   in its convention) — because it had dropped the upper wall via the wrong
   lemma.

**Salvage (what remains valid and new):** the exchangeability of consecutive
gaps (P(middle largest)≈P(smallest)≈P(neither)≈1/3), position-uniformity of
the rate, and the round-stability of r_t ∈ [0.31,0.34] until death at
≈ log₃ n ≫ (1+log₂N)/5 required rounds — a clean heuristic + the reduction of
the claim to a 4-point ordering statistic. The verdict below is kept verbatim
for the record but is superseded by this correction.

---

## Verdict (superseded — see lead correction above)

**The claim is TRUE.** Sharp threshold **N0 = 4080** (all failures are N ≤ 4078).
Both inequalities hold for all large even N, and the iteration survives the required
rounds with ~3× margin.

## The claim, reduced

G = primes p with N−p prime (symmetric about N/2). Gaps g_i = s_{i+1}−s_i form a
**palindrome** (g_{n−i} = g_i). `step` keeps s_i iff g_{i−1}<g_i>g_{i+1}.

- ~~**5m ≤ 2n is automatic.**~~ (WRONG — see correction: only m ≤ (n−2)/2 holds,
  and that does not close the upper wall for n ≥ 11.)
- **The whole claim collapses to: n ≤ 5m**, i.e. transition rate r = m/n ≥ 1/5,
  persisting under `step`.

## The new method / sharpest invariant

**m is a 4-point correlation, and r = m/n is a universal, position-uniform,
round-stable invariant ≈ 1/3.**

`step` keeps s_i exactly when the middle of the three consecutive gaps
(g_{i−1}, g_i, g_{i+1}) is the *strictly largest*. So

  m = #{ i : g_i > max(g_{i−1}, g_{i+1}) }

involves 4 consecutive Goldbach primes (s_{i−1}, s_i, s_{i+1}, s_{i+2}). Empirically
(at N = 10^8, n = 582800):

- P(middle gap largest) = 0.33035
- P(middle gap smallest) = 0.32616
- P(middle gap neither)   = 0.34350

i.e. the three consecutive gaps are (asymptotically) **exchangeable**, so r → 1/3.
This holds **uniformly in position**: even for x < 3000 the rate is ~1/3 (meangap
grows 15→151 from edge to center — the density trend 1/(log x·log(N−x)) is real but
*smooth*, so it does NOT suppress maxima; gap-to-gap fluctuation dominates).

Under Hardy–Littlewood k-tuples this exchangeability is exact, giving r → 1/3 in mean.
The claimed threshold 1/5 sits far below this universal 1/3, so the inequality holds
with overwhelming margin.

## Round-0 data (n ≤ 5m)

- Exhaustive N ≤ 10^6, confirmed to 1.8×10^6: **exactly 110 failing N, all ≤ 4078**.
- Largest failure N = 4078 (n = 101, m = 20, r = 0.198).
- Minimum ratio r = 0.1455 at N = 1838 (n = 55, m = 8).
- Sparse sample over [10^6, 10^8] (11,901 values): **min r = 0.3207** (at N = 1.55×10^6).

The 110 failures are small-n statistical dips (n ≤ 101 → binomial fluctuation of the
1/3 rate), not a structural effect.

## Iteration data

`step` preserves symmetry about N/2 (mirror of a kept point is kept), and r_t stays
in [0.31, 0.34] for ~log₃ n rounds, dying only when n_t ≤ ~20.

N = 10^8: n = 582800; ratios over 11 rounds:
0.330, 0.315, 0.318, 0.318, 0.319, 0.318, 0.323, 0.335, 0.284, 0.211, 0.25 (then dies).

Required rounds: (1+⌊log₂10^8⌋)/5 = 5.4 → need t = 0..5, all have r ≥ 0.31. ✓
Death round ≈ log₃ n ≈ 12 ≫ 5.4. Same for N = 10^6 (need 4, survive 6), N = 3×10^6 (need 4.4, survive 8).

## Exact lemmas (combinatorial, all checked)

1. g is a palindrome; i is a strict local max ⟺ n−i is; maxima come in mirror pairs,
   m = 2·m₁ + ε (ε ∈ {0,1} center term).
2. Maxima non-adjacent → m ≤ (n−2)/2 → 5m ≤ 2n automatic for n ≥ 11.
3. `step` preserves the N/2 symmetry.
4. n ≤ 5m ⟺ first half of gaps has ≥ n/10 local maxima ⟺ gap sequence has ≥ 2n/5
   monotone runs (the gap sequence "turns" at least ~2n/5 times).
5. m = #{middle of 3 consecutive gaps is strictly largest} (4-point statistic).

## Where it is still open (and why all verified negatives are consistent)

A rigorous proof of n ≤ 5m for *all* large N needs a lower bound on the 4-point
Goldbach-gap correlation (that the middle gap is largest ≥ 1/5 of the time), i.e. a
strong form of the prime-k-tuples conjecture for the *ordering* of consecutive gaps.
This is exactly the "archimedean/sign" object the verified negatives flag: PNT and
mod-q data give only the *average* gap (a smooth increasing "mountain" trend), never
the fine oscillation that produces maxima. No congruence/statistic/Fourier argument
can see it; only the joint law of consecutive gaps can.

## Method note

Blind fresh attempt: no web/literature/files read. Only the problem statement +
own Python (numpy) computation in F:\GoldBach\hpe_work\offgrid.
