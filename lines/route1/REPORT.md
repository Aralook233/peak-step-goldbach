# Route ① report — the "leftover sentence": weakest single-statistic sufficient conditions for the two walls (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\route1`. **No submission.** Briefing read: MISSION.md,
newtool/REPORT.md, atg/REPORT.md, prove_b/REPORT.md, newtool/hpe-epsilon/{hpe_notes,hpe_items}.md.

## 0. Verdict (up front)

**The two walls ARE single-statistic conditions, and they cannot be weakened.**
Every candidate statistic in the requested family that is (i) true on the real
G(N) data is either (ii) impossible to make strictly weaker than H2.3 (because
**H2.3 is exactly the U-wall, up to exact constants** — no weaker closing
hypothesis exists at all, for any family), or (iii) provably insufficient: the
magnitude/moment statistics (Σd², Σ|d|, TV, max|d|, maxgap, range, M_{r,s})
are **sign-blind or amplitude-blind**, and for each of them there are exact
palindromic even gap sequences that satisfy the condition while sitting at the
S-extremes −(n−3) (alternation ⇒ kills the U-wall) or n−5 (unimodal ⇒ kills
the L-wall). The only members of the family that close a wall are the wall
restatements themselves (S, C, m, E_N, E) — tautologies with exact constants.
The "leftover sentence" of route ① therefore exists and is sharp: **the
palindromic structure halves the degrees of freedom (Lemma 1: S = 2·S_half −
1_{d_k≠0}) but does not move the S-extremes; the one fact G(N) has beyond pure
combinatorics is the S-fluctuation itself — S ≈ −n/3, i.e. H2.3 / S-FLUC — and
no single statistic strictly weaker than that can close either wall.**

All identities below were verified **0 violations**: on all 59,969 even
N ∈ [64, 120000] and at 2^20 (scripts at the end).

---

## 1. Setup (desk convention, = newtool/dfpeak.py)

N even; G(N) = {s_1 < … < s_n} = {p ∈ [3, N−3] : p, N−p prime} (full antipodal
set, n = r(N) both orientations); gaps g_i = s_{i+1} − s_i (i = 1..n−1, all
even); d_i = g_i − g_{i−1} (i = 2..n−1); A_i = sign(d_i); S = Σ_{i=2}^{n−2}
A_i A_{i+1}; C = #turnings (A_i A_{i+1} = −1); D0 = #(A_i = 0 or A_{i+1} = 0);
B = A_2 − A_{n−1}; T1, T0 tie counts; **W = 3 − B + 2T1 + T0** = O(1 + T).

**The walls (Thm 4 of newtool, exact):**
> **5m ≤ 2n ⟺ S ≥ −3n/5 − W ⟺ C + D0/2 ≤ 4n/5 − 3/2 + W/2**   (U-wall)
> **5m ≥ n  ⟺ S ≤  n/5 − W ⟺ C + D0/2 ≥ 2n/5 − 3/2 + W/2**   (L-wall)

**H2.3 (hpe_items) with exact constants:** E_N := S + (n−3)/3 satisfies
E_N ≥ −4n/15 − 1 − W and E_N ≤ 8n/15 − 1 − W. Direct arithmetic:
E_N ≥ −4n/15 − 1 − W ⟺ S ≥ −3n/5 − W and E_N ≤ 8n/15 − 1 − W ⟺ S ≤ n/5 − W.
**Hence H2.3 ⟺ (U-wall ∧ L-wall) ⟺ the desk, exactly, term for term.**
(Re-verified per N, 0 violations, 59,969 instances.)

## 2. Lemma 1 — the palindromic halving (exact)

For G(N) the gap sequence is a palindrome (g_j = g_{n−j}), so d is
skew-symmetric: **d_i = −d_{n+1−i}**, hence **A_i = −A_{n+1−i}** (including
zeros), and the products mirror exactly: P_i := A_i A_{i+1} = P_{n−i}
(i = 2..n−2). With n = 2k the position k is the only fixed point and
P_k = A_k A_{k+1} = −A_k² = −1_{d_k ≠ 0}. Consequently

> **Lemma 1 (halving).** For any palindromic gap sequence (n = 2k):
> **S = 2·S_half − 1_{d_k≠0},  S_half := Σ_{i=2}^{k−1} A_i A_{i+1}**,
> and **S ≡ −1_{d_k≠0} (mod 2)**. The walls become conditions on the half-
> sequence alone: S_half ∈ [−3k/5 − (W − 1_{d_k≠0})/2, k/5 − (W − 1_{d_k≠0})/2].

*Proof.* A_{n+1−i} = sign(g_{n−i} − g_{n+1−i}) = sign(g_{i−1} − g_i) = −A_i;
P_{n−i} = A_{n−i}A_{n+1−i} = (−A_{i+1})(−A_i) = P_i; the sum over i = 2..n−2
doubles the pairs {i, n−i} with fixed point i = k, where P_k = −A_k².
*Verified:* 0 violations on all even N ∈ [64, 120000] (palindromicity,
skew-symmetry, Lemma 1, parity) and at 2^20 (n = 8478, S = −2931,
S_half = −1465 = −0.3456k, d_k ≠ 0).

## 3. Theorem A — the S-range: combinatorics alone decides nothing

**Thm A.** For EVERY palindromic even gap sequence (ties allowed, any gap
values), with n = 2k:

> **−(n−3) ≤ S ≤ n−5**,  both bounds attained (tie-free):
> S = −(n−3) ⟺ alternation (gaps 2,4,2,4,…; equivalently d_i = ±2 alternating);
> S = n−5 ⟺ unimodal (g = 2,4,…,2k−2, 2k, 2k−2, …, 2).

*Proof.* Each P_i ≥ −1 and there are n−3 products, with alternation attaining
all −1 (palindromic since n is even; W = 1, B = 2). For the maximum:
S = 2Σ_{i=2}^{k−1}P_i + P_k with P_k = −1_{d_k≠0}: if d_k ≠ 0 then
ΣP_i ≤ k−2 ⇒ S ≤ 2k−5 = n−5; if d_k = 0 then P_{k−1} = A_{k−1}·0 = 0 ⇒
S ≤ 2(k−3) + 0 = n−6. Attained by the unimodal palindrome (W = 1, B = 2).
*Certificates:* DP over ALL palindromic even sequences (gaps ≤ M, n ≤ 16,
ties allowed) reproduces minS = −(n−3) (argmin = alternation) for every M ≥ 4
and maxS → n−5 as M grows (the M-bounded max is smaller only because the
unimodal extremizer needs max gap = n).

**Corollary (non-vacuity).** For n ≥ 12 the wall window
[−3n/5 − W, n/5 − W] is a proper subinterval of [−(n−3), n−5] (W ∈ {1,3,5}
tie-free): both walls are genuine constraints on palindromic even sequences.
The U-wall is exactly "not too alternating", the L-wall exactly "not too
monotone" — and the two extremal violators are explicit:

| family | gaps | S | W | U-wall (S ≥ −3n/5−W) | L-wall (S ≤ n/5−W) |
|---|---|---|---|---|---|
| alternation d = ±2 | 2,4,2,4,… | −(n−3) | 1 | **fails for all n ≥ 12** | holds |
| unimodal d = ±2 | 2,4,…,2k,…,2 | n−5 | 1 | holds | **fails for all n ≥ 8** |

## 4. Theorem B — sign-blind statistics cannot imply either wall

A statistic X is **sign-blind** if it is a function of the |d|-sequence only
(covers: Σ|d_i|^p for all p, TV(g) = Σ|d_i|, max|d_i|, #nonzero, #ties/D0,
and the even-even mixed sums Σ|d_i|^r|d_{i+1}|^s, r,s even — the latter because
the re-signings below preserve the ORDER of the |d|-values, hence all adjacent
pairs).

**Thm B (re-signing).** Let g be any palindromic even gap sequence with
|d|-sequence c_i = |d_i|. Then
> **g_alt** (d'_i = c_i·(−1)^i) and **g_uni** (d'_i = +c_i for i ≤ k, −c_i for
> i ≥ k+1) are palindromic even gap sequences with the **same |d|-sequence
> pointwise**, and exactly
> **S(g_alt) = −(n−3) + D0**,   **S(g_uni) = n − 5 − D0 + 2·1_{d_k=0}**.

*Proof.* Skew-symmetry of d' is built in (n even), so integration gives a
palindrome; all |d|'s preserved; each product P'_i is −1 iff c_i c_{i+1} > 0
(alt) resp. +1 iff i ≤ k−1 and c_i c_{i+1} > 0 (uni); summing with
P_k = −1_{c_k>0} and D0 = #(c_i c_{i+1} = 0) gives the formulas.
*Verified:* formulas hold with 0 violations on all 29,968 even N ∈ [64, 60000)
with n ≥ 1.

**Consequence — impossibility.** If X is sign-blind and true on the data gap
sequence of G(N), then X is true on both re-signings of that data. At 2^20:
data S = −2931, D0 = 332 ⇒ **S(g_alt) = −(8478−3) + 332 = −8143 < wallU =
−5331.8 (U-wall violated)** and **S(g_uni) = 8478 − 5 − 332 + 0 = 8141 >
wallL = 1450.6 (L-wall violated)** — both palindromic, even, positive,
same |d|-sequence as G(2^20). Hence **no sign-blind single statistic that is
true on data can imply the U-wall or the L-wall.** (Amplitude stress: the
alternating re-signing also satisfies Σd² ≥ data-Σd² and maxgap ≤ data-maxgap
with amplitude a = 164 — so even data-calibrated magnitude constraints do not
help: certificate Σd² = 2.28×10⁸ ≥ 2.27×10⁸, maxgap 166 ≤ 990, S = −8475.)

## 5. Theorem C — mixed moments M_{r,s} cannot imply either wall

**Thm C.** For any r, s ≥ 1 and any threshold B (any parities): no condition
"M_{r,s} ≤ B" or "M_{r,s} ≥ B" implies either wall on palindromic even
sequences.

*Proof.* (Upper threshold "≤ B", U-wall): alternation with |d| ≡ 2 has
M_{r,s} = (−1)^{r+s}·2^{r+s}·(n−3) ≤ B for all large n when r+s odd (and
= +2^{r+s}(n−3) ≤ B when r+s even, any n with B ≥ 2^{r+s}(n−3)) while
S = −(n−3) violates U. (Upper threshold, L-wall): the unimodal |d| ≡ 2
sequence has |M_{r,s}| = O(2^{r+s}n) (exactly 2^{r+s}(n−5) for r+s even,
−2^{r+s} for r+s odd), so M_{r,s} ≤ B for all n ≤ B/2^{r+s} + O(1), and
S = n−5 violates L. (Lower threshold "≥ B", both
walls): amplitude injection — alternation/unimodal with |d| ≡ a gives
|M_{r,s}| = a^{r+s}(n−3−O(1)) → ∞ with a, while S stays at −(n−3) / n−5.
Even the **data-true** refined condition "M_{1,1} ≤ −(1/2)·Σ|d_i d_{i+1}|"
(measured M_{1,1}/V_{1,1} = −0.7504 at 2^20, also M_{1,3}/V_{1,3} =
M_{3,1}/V_{3,1} = −0.9128) is insufficient: alternation ±2 has
M/V = −1 and violates U; the unimodal palindrome with two mirrored huge
opposite-sign pairs (g_j = g_{n−1−j} = 2+a, a → ∞) has M/V → −1, S = n−13,
and violates L (both certificates computed exactly, palindromic).

## 6. Theorem D — gap-value statistics: the only sufficient thresholds are false on data

For statistics that depend on the gap VALUES (maxgap, range, span — not
sign-blind, since they see the integration shift):

**Thm D (tie-free case, W ∈ {1,3,5}).**
(i) maxgap ≤ 3 (all gaps = 2) ⇒ S = 0 ⇒ U-wall holds; the L-wall still fails
(all-ties sequence: W = n, 0 > n/5 − n).
(ii) maxgap ≤ 4 ⇒ alternation forced ⇒ S = −(n−3): L holds, **U fails** for
n ≥ 12.
(iii) maxgap ≤ 6 (gaps ⊆ {2,4,6}) ⇒ no two consecutive +1-products possible ⇒
#(+1) ≤ #(−1) ⇒ **S ≤ −1 (parity) ⇒ L-wall holds for all n**; U still fails
(alternation ⊆ {2,4}).
(iv) maxgap = 8: tie-free L-violators exist (DP certificate: n = 16,
S = 3 > n/5 − 1 = 2.2, gaps 2,4,6,4,2,4,6,8,6,4,2,4,6,4,2).
With ties, L fails even for maxgap = 2 (all-equal gaps). All DP certificates
exhaustive (all palindromic sequences, gaps ≤ M, n ≤ 16, with and without
ties).

**Data test:** at 2^20 maxgap = 990; among all 59,968 even N ∈ [64, 120000)
only 1 has maxgap ≤ 6. Every gap-magnitude threshold that suffices for a wall
is false on the real data by ≥ 150×. Even the data-maxgap constraint itself
does not close the L-wall: the **sawtooth palindrome** (triangle wave of
period 2R, R = 494: gaps 2,4,…,990,…,2, mirror-symmetric) has maxgap = 990 =
data maxgap, C = 17, **S = 8441 ≫ wallL = 1694.6** — a palindromic even
L-violator inside the data's own gap range. (U-analog: alternation ±2, maxgap 4.)

**Moment-threshold closure attempts (exact constants, all false on data):**
"Σd² ≤ 12n/5 + 4W" forces enough ties to give S ≥ −3n/5 − W (U-wall);
"Σd² ≤ 4n/5 − 4W" (resp. "TV ≤ 2n/5 − 2W") forces D0 ≥ 4n/5 − O(W) (L-wall).
At 2^20 these thresholds are 20,347 / 5,802 / 2,900 vs the data values
2.27×10⁸ / 9.86×10⁵ — false by 1.1×10⁴ / 3.9×10⁴ / 340×, and any larger
threshold admits the explicit violators of §3–4. So these conditions are
sufficient but never true on data.

## 7. Theorem E — the walls are the weakest sufficient conditions (main verdict)

**Thm E.** (i) S is itself a single statistic; the two walls are exactly the
single-statistic thresholds **S ≥ −3n/5 − W** (U) and **S ≤ n/5 − W** (L),
each exactly equivalent (Thm 4) to its (C, D0)-form, to its E_N-form
(E_N ≥ −4n/15 − 1 − W resp. E_N ≤ 8n/15 − 1 − W — the two halves of H2.3),
and (L-side) to prove_b's run-length form E ≤ n/5 − 6 (tie-free).
(ii) Since H2.3 ⟺ U-wall ∧ L-wall exactly (per N, re-verified), **any
hypothesis that closes the desk implies H2.3; consequently no condition
strictly weaker than H2.3 can close the desk — for ANY family of conditions,
single-statistic or not.** (If H2.3 ⇒ X and X ⇒ desk ⟺ H2.3 then X ⟺ H2.3.)
This answers task item (ii) definitively: it is a theorem that such a
condition does not exist, not merely that one was not found.
(iii) The only strictly-stronger-than-the-wall sufficient conditions inside
the family are wall restatements: "C ≥ 2n/5 − 3/2 + W/2" ⟹ L-wall (true on
data: C/n = 0.6531), "C ≤ 4n/5 − 3/2 + W/2" ⟺ U-wall, "m ≥ n/5" ⟺ L,
"D0 ≥ 4n/5 − 3 + W" ⟹ L-wall (false on data: D0/n = 0.039). No D0 upper
threshold implies U (alternation has D0 = 0; D0 ≤ 4n/5 − 3 + W is only
necessary for U).

**Scorecard (single statistic, palindromic even sequences):**

| condition | implies U? | implies L? | true on data? |
|---|---|---|---|
| S ≥ −3n/5 − W (≡ H2.3 lower half) | ⟺ (exact) | — | ✓ margin 0.283n @2^20 (5.2×) |
| S ≤ n/5 − W (≡ H2.3 upper half) | — | ⟺ (exact) | ✓ margin 0.517n @2^20 (19×) |
| C ≤ 4n/5 − 3/2 + W/2 | ⟺ | — | ✓ |
| C ≥ 2n/5 − 3/2 + W/2 | — | ⟹ (strictly stronger) | ✓ |
| m ≥ n/5 ; E ≤ n/5 − 6 | — | ⟺ | ✓ |
| Σd² ≤ 12n/5+4W (U) / ≤ 4n/5−4W (L) | ✓ | ✓ (resp.) | ✗ off 1.1×10⁴ / 3.9×10⁴ |
| TV ≤ 6n/5+2W (U) / ≤ 2n/5−2W (L) | ✓ | ✓ (resp.) | ✗ off 10³ |
| maxgap ≤ 3 (U) / ≤ 6 tie-free (L) | ✓ | ✓ (resp.) | ✗ off ≥150× (1/59,968 N) |
| Σd², TV, max|d| lower bounds | ✗ (Thm B/C) | ✗ | ✓ but no force |
| M_{r,s} ≤/≥ B, any r,s | ✗ (Thm C) | ✗ | — (incl. M ≤ −½V, true but void) |
| D0 ≥ 4n/5 − 3 + W | ✗ | ⟹ (strictly stronger) | ✗ (D0/n = 0.039) |

## 8. Data and the failure census

Real G(N), full-set convention (n = 8478 at 2^20; prove_b's tables are the
half-set, n = 4239 — same ratios, same failure status):

| N | n | m/n | S/n | E_N/n | C/n | D0/n | Σd²/n | Σ|d|/n | max|d| | maxgap | M11/V11 | marginU | marginL |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2^16 | 870 | 0.321 | −0.339 | −0.0069 | 0.640 | 0.055 | 8.6e3 | 67.9 | 294 | 342 | — | 0.317 | 0.483 |
| 2^18 | 2628 | 0.330 | −0.355 | −0.0221 | 0.653 | 0.047 | 1.7e4 | 93.5 | 534 | 594 | — | 0.280 | 0.520 |
| 2^20 | 8478 | 0.329 | −0.3457 | −0.0125 | 0.653 | 0.039 | 2.7e4 | 116.3 | 930 | 990 | −0.750 | 0.283 | 0.517 |
| 2^22 | 27410 | 0.329 | −0.338 | −0.0050 | 0.655 | 0.028 | — | — | — | — | — | 0.282 | 0.518 |

(margins = distance of S to the respective wall, in units of n; hpe_notes'
worst-case margins over 507 large samples: 5.2× (U) / 19× (L) in E_N-form,
reproduced by their numbers [−0.0511, +0.0278] vs [−0.2667, +0.5333].)

**Failure census (exact recomputation):** all even N ∈ [64, 2·10^5], full-set:
90 lower-failures (5m < n) and 17 upper-failures (5m > 2n), **all with
N ≤ 5188 and n ≤ 125**; half-set convention with n ≥ 30 reproduces prove_b's
13 lower / 2 upper exactly (largest 4078; upper 4834, 5188). Every failure,
under every convention, sits exactly on its S-wall via Thm 4 (**0 mismatches**
on the whole sweep; eqU/eqL/eqH23 verified on all 59,969 even N ≤ 120000):
e.g. 4834: S = −84 < wallU = −76 (pure alternation, W = 1); 5188: S = −83 <
−71.8; 4078: S = −26 > wallL = −26.8 (tie-laden, W = 47). The multi-round
census file (compute/failures_1e6.json, 302 rows, t ∈ {0,1,2}, N ≤ 31624)
is consistent: its 118 t = 0 rows equal the full-set t = 0 failures for
N ∈ [4, 31624].

## 9. Bottom line (the answer to route ①)

1. **Structure first:** palindromicity makes d skew-symmetric and halves the
problem: S = 2S_half − 1_{d_k≠0} (Lemma 1, exact; parity corollary S ≡
−1_{d_k≠0} mod 2). The walls are statements about S_half alone.
2. **Combinatorics decides nothing:** for palindromic even gap sequences
S ranges over the full interval [−(n−3), n−5] (Thm A), with alternation and
unimodal as the exact extremizers — and these two families are the *only*
obstructions: the U-wall says "not alternating", the L-wall says "not
monotone", in the exact quantitative sense of Thm 4.
3. **The weakest sufficient conditions ARE the walls.** U: S ≥ −3n/5 − W —
exactly H2.3's lower half; L: S ≤ n/5 − W — exactly H2.3's upper half; both
together: H2.3 = the desk, exactly. Hence (Thm E(ii)) no strictly weaker
condition exists in any family; (ii) is impossible by exact equivalence, not
by lack of search.
4. **Every other candidate in the family provably fails** (Thm B, C, D with
exact certificates): sign-blind statistics are immune to re-signing
(S_alt = −(n−3)+D0, S_uni = n−5−D0+2·1_{d_k=0}, both realized on the data's
own |d|-sequence at 2^20: −8143 and +8141 vs the walls −5332 / +1451);
mixed moments are amplitude-blind; gap-value thresholds that do suffice are
false on data by 10²–10⁴×.
5. **The leftover sentence (route ①'s deliverable), stated exactly:** the one
fact G(N) has beyond palindromicity + evenness is the sign-fluctuation itself:
**S sits at the Eulerian value −n/3 (measured −0.3457n @2^20) instead of the
extremes −(n−3) / n−5** — i.e. |E_N| ≤ (4/15 − δ)·n (S-FLUC of hpe_notes =
H2.3), with margins 0.283n / 0.517n at 2^20 (worst-case 5.2× / 19×). It is a
single-statistic window on S, it closes both walls by Thm 4, and by Thm E(ii)
nothing weaker can: **the best sufficient condition is H2.3 itself; the
strongest possible statement of route ① is that this is a theorem, and the
leftover sentence is exactly the pair of wall inequalities re-centered at
−n/3.**

## 10. Files

* `route1_verify.py` — palindromic structure, Lemma 1, Thm 4/H2.3 equivalences
(0 violations, 59,969 N + 2^20), counterexample families, DP certificates,
re-signing certificates at 2^20, candidate-statistic tables, census check.
* `route1_verify2.py` — census structure, tie-free DP thresholds, sawtooth
violator, parity, maxgap census, M/V conditions, re-signing formulas.
* `reconcile3.py` — fast per-N failure sweep (full/half conventions, n-filters;
reproduces prove_b's 13/2 exactly).
* `final_data.py` — tables at 2^16..2^22.
Run with `py -3 <file>` (Python 3.13 + numpy; same definitions as
newtool/dfpeak.py).
