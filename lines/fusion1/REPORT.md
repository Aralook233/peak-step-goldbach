# hpe-fusion1 — lattice ε* + conditional entropy (Fusion ① 格-势-熵) — REPORT

Workdir `F:\GoldBach\hpe_work\fusion1`. **No submission.** Reads MISSION.md,
perfectoid/REPORT.md, rl/REPORT.md, compress/REPORT.md, sat/REPORT.md, srate/REPORT.md.
All arithmetic exact (`fractions.Fraction`).

## 0. Verdict (up front)

1. **Exact reduction (proved + machine-verified).** In the lattice class
   (`N ≢ 0 mod 3`, every interior gap `≡ 0 mod 6`) the mod-3 cover-fact is
   **automatically satisfied** (all chain elements `≡ r mod 3`, `r ≠ 0`, so
   "at most one ≡0 mod 3" holds with zero hits). Hence

   > **`lattice(Q)` ⟺ `free(Q \ {3})` with `Gmax` scaled ×3** (gap `6m` vs `2m`),
   > identical sign structure and identical admissibility (mod 5,7,…).

2. **The ε* table is shifted by exactly ×3, as predicted — but the intermediate
   values are new and the rl report's Gmax-4/6 entries are WRONG.**

3. **Conditional entropy:** the 6ℤ constraint does **not** reduce the sign entropy
   below `log 3`. The lattice class already has maximal topological entropy
   (`p(L) → 3^L`) and metric rate `H2 ≈ 0.99–1.05 bits`; the mixed class
   (`N ≡ 0 mod 3`) is marginally *lower* (`H2 ≈ 0.94–0.97 bits`) because the mod-3
   alternation adds a sliver of structure.

4. **Verdict (task 4):** at real scale the lattice class carries **ε* = 2/3** — the
   full alternation at span-rate 9–15 fits `μ ≈ 0.64 log²n`, so **no potential with
   ε ≤ 4/15 exists in the lattice class; the wall persists.** The ×3 shift raises the
   threshold (6 → 18 for the most-constrained case) but is irrelevant at real Gmax.

---

## 1. The exact reduction

Gap word `g_i = 6·m_i` (lattice) vs `g_i = 2·m_i` (free), `m_i ∈ {1,…,M}`.
`A_i = sgn(g_{i+1}−g_i)` depends only on the order of the `m_i`; `Δ = 6Σm` vs
`2Σm`; offsets `t_i ≡ 6·(partial sums)` vs `2·(partial sums)` (mod q) — multiply
by 6 vs 2, both bijections mod `q ≥ 5`. Mod 3: lattice `Δ ≡ 0 mod 3` and offsets
`≡ 0 mod 3` always (miss residues 1,2) ⟹ auto-admissible. So the two problems are
identical under `m_i ↔ m_i`, with `Gmax_lattice = 3·Gmax_free`.

## 2. ε*(Gmax) exact (ε* = −min admissible cycle mean; wall needs ε* ≤ 4/15)

### FREE class (gaps = 2m, Gmax = 2M)

| Q′ | G=2 | G=4 | G=6 | G≥8 |
|---|---|---|---|---|
| ∅ | 0 | **2/3** | 2/3 | 2/3 |
| {3} | 0 | **2/3** | 2/3 | 2/3 |
| {5} | 0 | **8/21** | 2/3 | 2/3 |
| {7} | 0 | **4/9** | 2/3 | 2/3 |
| {3,5} | 0 | **4/15** | **2/3** | 2/3 |
| {5,7} | 0 | **7/33** | **2/3** | 2/3 |

Witnesses (m-values; free gaps = 2·m):
- {5}, G=4: `(1,1,2,1,2,1,2)` L=7, Σ=10, mean −8/21.
- {7}, G=4: `(1,2,1,2,1,2,1,2,2)` L=9, Σ=14, mean −4/9.
- {3,5}, G=4: `(1,1,2,1,2,1,2,1,2,2)` L=10, Σ=15, mean −4/15.
- {5,7}, G=4: `(2,2,2,1,2,2,1,2,1,2,1,2,1,1,2,1,2,2,2,1,2,1)` L=22, Σ=35, mean −7/33.
- {5}, G=6: `(2,3)` = (4,6); {7}: `(1,2,1,3)` = (2,4,2,6); {3,5}: `(1,2,1,2,1,3,2,3)` = (2,4,2,4,2,6,4,6); {5,7}: `(1,2,1,3,1,3,1,3,2,3,2,3,2,3,2,3)` L=16, Σ=35 — all mean −2/3.

### LATTICE class (gaps = 6m, Gmax = 6M) = free(Q\{3}) with Gmax×3

| Q | G=6 | G=12 | G=18 | G≥24 |
|---|---|---|---|---|
| {3} | 0 | **2/3** | 2/3 | 2/3 |
| {3,5} | 0 | **8/21** | 2/3 | 2/3 |
| {3,5,7} | 0 | **7/33** | 2/3 | 2/3 |

## 3. Threshold where ε* first exceeds 4/15 (exact)

| class | Q / Q′ | ε* > 0 | ε* > 4/15 |
|---|---|---|---|
| free | {3} | 4 | 4 |
| free | {5} | 4 | **4** (8/21) |
| free | {5,7} | 4 | **6** (7/33 < 4/15 at G=4) |
| free | {3,5} | 4 | **6** (4/15 at G=4 is *equal*, then 2/3) |
| lattice | {3} | 12 | **12** |
| lattice | {3,5} | 12 | **12** (8/21) |
| lattice | {3,5,7} | 12 | **18** (7/33 < 4/15, then 2/3) |

**The ×3 shift is exact:** lattice threshold = 3 × free(Q\{3}) threshold.
`{3}: 4→12`, `{3,5}: 4→12` (via free {5}), `{3,5,7}: 6→18` (via free {5,7}).

## 4. Corrections to rl/REPORT.md (important)

The rl report's free-class ε* table is **wrong at Gmax=4 and Gmax=6** for Q={3,5}:

- rl: `ε*=0 at Gmax≤4` → **actual: ε* = 4/15** (witness `(2,2,4,2,4,2,4,2,4,4)`).
- rl: `ε*=1/4 at Gmax=6` → **actual: ε* = 2/3** (full alternation
  `(2,4,2,4,2,6,4,6)`, m=`(1,2,1,2,1,3,2,3)`, Σ=15, admissible mod {3,5}).

Consequence: the U-wall potential for free Q={3,5} fails **at Gmax=6**, not 8, and
only *matches* (ε*=4/15) — not beats — the wall at Gmax=4. The "threshold 6" that
the task cites is correct **as a number** (ε* first exceeds 4/15 at Gmax=6) but the
ε* there is 2/3, not 1/4.

## 5. Mixed class (N ≡ 0 mod 3) — task 2

`gaps ∈ {0,2,4} mod 6` **= all even gaps** (every even integer is ≡0,2,4 mod 6), so
the mixed class **is** the free class (same alphabet, same plain admissibility for
N≡0 mod q). **ε*(mixed) = ε*(free) exactly.** The genuinely new object is the
*lattice* class (mod-3 auto), a proper restriction.

## 6. Conditional entropy (task 3)

Sign chain `A_i = sgn(g_{i+1}−g_i)`, order-k conditional entropies (bits), and factor
complexity p(L):

| N | class | n | H0 | H1 | H2 | p(12)/3^12 |
|---|---|---|---|---|---|---|
| 2^16 | lattice | 868 | 1.1548 | 1.0632 | 1.0526 | 715 |
| 2^18 | lattice | 2626 | 1.1410 | 1.0370 | 1.0150 | 1699 |
| 2^20 | lattice | 8476 | 1.1217 | 1.0274 | 1.0123 | 3584 |
| 2^22 | lattice | 27408 | 1.0938 | 1.0053 | 0.9920 | 6569 |
| 65538 | mixed | 1856 | 1.0923 | 0.9973 | 0.9715 | 1229 |
| 262146 | mixed | 5320 | 1.0652 | 0.9845 | 0.9743 | 2378 |
| 1048578 | mixed | 16886 | 1.0434 | 0.9509 | 0.9414 | 3720 |
| 4194306 | mixed | 56092 | 1.0478 | 0.9598 | 0.9488 | 6656 |

(Anchor 2^20 matches compress exactly: n=8476, H0/H1/H2, p(12)=3584.)
Gap residues mod 6: lattice = `{0}` (2^16, 2^18) or `{0,2}` (2^20, 2^22 — the ≤2
boundary exceptions when `3 ∈ G(N)`), matching perfectoid §2d. Mixed = `{0,2,4}`.

**Answer:** the 6ℤ constraint does **not** reduce sign entropy below log 3.
Both classes track `p(L) → 3^L` (topological entropy `log 3`, maximal). The lattice
metric rate is *not lower* than mixed (H2 0.99–1.05 vs 0.94–0.97). The 6ℤ constraint
binds gap *magnitudes* (multiples of 6), not the sign *pattern* (invariant under the
rescale `m ↦ 6m`), so the sign chain stays maximally complex — whereas the *relaxed*
chain's mod-3 staircase (srate §3) forces alternation and would collapse entropy; the
real lattice chain has no such forced alternation.

## 7. Verdict at real scale (task 4)

The admissible full alternations in the lattice are:

- Q={3}: `(6,12)` — **span-rate 9**, Gmax=12.
- Q={3,5}: `(12,18)` — span-rate 15, Gmax=18 (Δ'=30 ≡0 mod5; mod3 auto).
- Q={3,5,7}: `(6,12,6,18,6,18,6,18,12,18,12,18,12,18,12,18)` — span-rate 13.125,
  Gmax=18 (Σ=210 ≡0 mod5,7).

All have **ε* = 2/3 > 4/15** and span-rate ≤ 15, far below the real mean gap
`μ ≈ 0.64 log²n` (≈52 at n=8478, growing as log²n) and the real max gap `5.1 log²N`
(≈980 at N=2^20). Hence at real scale the lattice class carries no potential with
ε ≤ 4/15: the alternation is span-available. **The ×3 shift raises the threshold but
the (6,12)/(12,18)-type alternation still fits real density — the wall persists in the
lattice class.** (At real Q ~ N the CRT constraint span-kills alternation, ε* → 0, as
rl/srate already established; the lattice restriction alone does not close the class.)

## Files
`fusion1_compute.py` (reduction + curves), `fusion1_verify.py`, `fusion1_verify2.py`,
`fusion1_verify3.py` (exact witness search), `fusion1_entropy.py` (entropy tables).
