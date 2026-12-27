# hpe-rl — telescoping potential Φ for the U-wall — report

Workdir `F:\GoldBach\hpe_work\rl`. No submission. Delegated by `lead`
(L-goldbach-hpe18v-peaks). All arithmetic exact (`fractions.Fraction`).

## 0. Verdict (up front)

**The potential search succeeds and CORRECTS the automaton report's threshold
picture.** The min-mean cycle is **−2/3**, attained by **every fully alternating-sign
word** (up,down,up,down — *not* only the 2-gap constant alternation the report §4
analyzed). The cover fact does **not** delete these at moderate Gmax: for prime set
`Q={3,5}` an admissible negative cycle exists at Gmax=6 (mean −1/4) and an
**even-length full alternation at Gmax=8, mean −2/3, span-rate 5** — well inside real
density. Consequence: **the potential Φ certifies `E_N ≥ −εn` with ε* = 2/3 for
Gmax ≥ 8 (Q={3,5}), which FAILS the U-wall (needs ε ≤ 4/15).** The wall cannot be
crossed by a potential until `primorial(Q) ≫ real max-gap`, i.e. only in the real-G
regime (Q ~ N) where the CRT constraint span-kills every alternating cycle.

---

## 1. Setup reproduced (Karp, exact)

Weight of transition `(a,b)→(b,c)`: `w = sgn(b−a)·sgn(c−b) + 1/3`.
Unconditional graph, exact Karp min/max cycle mean:

| Gmax | states | min-mean | max-mean |
|---|---|---|---|
| 4..60 | 4..900 | **−2/3** (always) | 1/3 → 19/15 → 4/3 |

`min-mean = −2/3` is the strict alternation; `max-mean → 4/3` (monotone sawtooth).
This reproduces automaton REPORT §2 exactly.

## 2. The correction — "alternation" = alternating *sign*, not constant 2-gap

For a cyclic word `g_1..g_L`, `w_i = A_i A_{i+1}+1/3`, `A_i = sgn(g_{i+1}−g_i)`.
If the **sign sequence alternates** (`+,-,+,-,…`, any gap values), then every
`A_i A_{i+1} = −1`, so `mean(w) = −2/3` **regardless of the actual gap sizes**.
The report's §4 "constant alternation `(a,b,a,b,…)`" is a strict special case.
Examples (all mean −2/3, exact):

* `(6,8,6,10)`  — max-gap 10, admissible (Q={3,5})
* `(2,8,2,8,4,6)` — max-gap **8**, admissible (Q={3,5}), **span-rate 30/6 = 5**
* `(2,8,2,8,2,8)` — 2-gap `(2,8)`, fundamental Δ'=10, **inadmissible** (3∤10)

## 3. Correct admissibility (free s_1)

A periodic word is unbounded cover-fact-admissible iff, for its **fundamental period**
(sum Δ'), every odd `q ≤ Q` divides Δ' (else drift covers every residue class) and
over one period some residue class is hit ≤ 1 time (free `s_1` avoids two zeros).
This is `final.py §5`'s test; `admissible_auto.py`'s "`s_0≡0` fixed" folding is the
*wrong* (stricter) convention and over-deletes alternation.

## 4. ε*(Gmax, Q) curve  (ε* = −min admissible cycle mean = tight wall-slack)

| Q (odd primes) | primorial(Q) | ε*(Gmax) |
|---|---|---|
| {3} | 6 | 0 (Gmax≤2), **2/3** (Gmax≥4, `(2,4)` span-rate 3) |
| {3,5} | 30 | 0 (Gmax≤4), **1/4** (Gmax=6), **2/3** (Gmax≥8) |
| {3,5,7} | 210 | 0 for Gmax below threshold ≈ (needs Δ≡0 mod 210, span-rate ≥ 210/L) |

Witnesses (exact, verified):
* Gmax=6, Q={3,5}: `(2,6,4,6,2,6,4,6,6,6,6,6)`, Δ=60, mean **−1/4**.
* Gmax=8, Q={3,5}: `(2,8,2,8,4,6)`, Δ=30, mean **−2/3**, span-rate 5.
* Gmax=8, Q={3,5}: `(4,8,4,8,6)`, Δ=30, mean **−4/15** (odd-length alternation =
  exactly the U-wall constant).
* Gmax=6, Q={3,5}: `(4,6,4,6,4,6)` mean −2/3 but **inadmissible** (2-gap `(4,6)`, Δ'=10, 3∤10).

## 5. U-wall verdict (the third confirmation)

The potential `Φ(next)−Φ(state) ≤ w + ε` is feasible ⟺ min cycle mean ≥ −ε, giving
`E_N ≥ −ε n + O(boundary)`. The U-wall `E_N ≥ −4n/15` needs ε ≤ 4/15 ≈ 0.2667.

* **Q={3,5}, Gmax ≤ 6**: ε* = 1/4 < 4/15 → potential certifies the wall (even beats it).
* **Q={3,5}, Gmax ≥ 8**: ε* = 2/3 = 0.667 > 4/15 → **wall FAILS**. The alternating-sign
  cycle `(2,8,2,8,4,6)` (span-rate 5) fits real density and blocks every ε < 2/3.

So **no potential can cross the threshold** for Q={3,5}: the alternation cycles at
span-rate ≈ 5–7.5 (the task's "8–40" range, same order) sit inside real density.

## 6. Phase transition (threshold) — three-way comparison

* **Pump bound** (bounded-gap theorem, sufficient): `P/φ(P) ≈ e^γ log Q ≈ 1.78 log Q`
  ⇒ ε* = 0 for `Gmax < 1.78 log Q`. For Q=5 this is ≈ 0.93 — **exponentially loose**.
* **Report's §4 constant-alternation min-span**: `primorial(Q)/2 + 1` (16 for Q=5) —
  **an overestimate**, it only prices the *2-gap* alternation's *span*, not the
  varying-gap alternating-sign word.
* **Actual (this work)**: 6 for Q={3,5} (first admissible negative cycle), with
  ε* = 2/3 already at Gmax=8. The real obstruction is the **CRT constraint
  Δ ≡ 0 mod primorial(Q)**, whose strength is `primorial(Q)` (span-rate `primorial(Q)/L`),
  not `P/φ(P)`.

## 7. Real G(N) (unchanged conclusion, corrected mechanism)

For real G(N), Q ~ N (all primes ≤ N/2), so `primorial(Q) ~ e^Q → ∞`. An admissible
alternating-sign cycle needs `Δ' ≡ 0 mod primorial(Q)`, i.e. span-rate
`≥ primorial(Q)/L → ∞`, density → 0. Hence **at real density ε* = 0, E_N = o(n)**.
This confirms the report's close **through the CRT constraint**, but the "negative
cycle" that must be span-killed is the general *alternating-sign* word, not only the
constant 2-gap alternation. The single open bridge (report §8) is unchanged:
"negative mean ⟹ the chain contains a long alternating-sign stretch" — still the
finite-state face of S-FLUC/H2.3.

## 8. Task-4 answer (surprise check)

No "breakthrough" surprise: ε* = 2/3 appears **at or below** the naive threshold
(8 < 16 for Q={3,5}), i.e. the naive threshold was an overestimate, not a barrier to
cross. The potential cannot be tightened below ε = 2/3 for Q={3,5} beyond Gmax=8,
so no U-wall via potential at small Q. The only regime where the potential gives the
wall (ε ≤ 4/15) is `Gmax ≤ 6` (Q={3,5}) or large Q at real density (ε* = 0).

## Files
`potential.py` (graph+Karp+LP potential extraction), `threshold*.py` (threshold /
ε-curve search), `verify.py` (single-witness checks, the definitive numbers above).
