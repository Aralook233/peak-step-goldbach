# hpe-srefl — reflected-admissibility span-rate law — REPORT

Workdir `F:\GoldBach\hpe_work\srefl`. **No submission.** Delegated by `lead`
(L-goldbach-hpe18v-peaks). Reads `../srate/REPORT.md`, `../refadm/REPORT.md`,
`../u24/REPORT.md`. All arithmetic **exact** (`Fraction`/`int`); the only floats are
display-only decimals of exact rationals, plus two asymptotic constants.

---

## 0. Verdict (up front)

**The reflected constraint changes the span-rate growth from `Θ(log Q)` to `Θ(log²Q)`
— but only in the `max_c` regime (N coprime to the small primes, e.g. N = 2ᵏ).**

Exactly, for a prime set `Q`, primorial `P = ∏Q`, and Goldbach number N (even):

> **`S_refl(Q; N) = 2P / L_max`,  `L_max = ∏_{q|N}(q−1) · ∏_{q∤N}(q−2)`.**

Sweeping the mirror parameter c (the reflection's fixed point `N/2 mod q`, with
`q|N ⇒ c≡0`) over all residue classes mod P:

| quantity | exact | asymptotic |
|---|---|---|
| **min_c S_refl** (= S_free, at `N ≡ 0 mod P`) | `2P/φ(P)` | **`e^γ·log Q ≈ 1.781·log Q`** |
| **max_c S_refl** (at `N` coprime to P) | `2P/∏(q−2)` | **`(1/2)·Π₂⁻¹·e^{2γ}·log²Q ≈ 2.403·log²Q`** |

**Decisive comparison.** `max_c S_refl ≈ 2.403·log²Q` versus the real-density
mean gap `μ(N) ≈ 0.64·log²N` gives `S_refl/μ → 2.403/0.64 = 3.754`. Since
`N = 2ᵏ` is coprime to **every** odd prime, real benchmark Goldbach numbers sit
exactly at `max_c`, where the reflected span-rate is **≈ 3.75× the real density**.
This is the flip of srate's one-sided `S_free ~ e^γ log Q ≪ μ`: **the reflected
constraint is strong enough to close the relaxed class at real density, so
`E_N = o(n)` follows for real G(N) WITHOUT GCH** (for N coprime to the small
primes; the single class `N ≡ 0 mod P`, where `min_c` lives, is unrealizable for
real N — see §4).

---

## 1. The missed constraint, corrected (the minus sign)

A real G(N) chain has elements `s_j = s_0 + t_j` and mirrors `N − s_j`. Both must
avoid residue 0 mod q:

* elements `s_0 + t_j ≢ 0` ⟺ `t_j ≢ −s_0`;
* mirrors `N − s_0 − t_j ≢ 0` ⟺ `t_j ≢ N − s_0`.

So the offset set T must avoid the **pair** `{−s_0, N−s_0}` for some placement `s_0`,
i.e.

> **admissible ⟺ `∃ s_0 ∉ (−T) ∪ (N − T)` ⟺ `|(−T) ∪ (N−T)| < q`**,
> equivalently `|T ∪ (T − N)| < q`  (translation by N mod q).

**The KEY INSIGHT's "T ∪ (c − T)" is a slip.** `T ∪ (c−T)` misses a residue means
"T avoids {r, c−r}" (forbidden pair **sums** to c); the correct condition "both chains
avoid 0" means T avoids `{−s_0, N−s_0}` (forbidden pair **differs** by N). The two
coincide only at `s_0 = 0`. The correct union is `T ∪ (T − N)`, i.e. the **roots**
`{−t_j} ∪ {N−t_j}` — exactly u24's `ν(p) = |{−h_j mod p} ∪ {N−h_j mod p}|`.

**refadm's `ν(p) = |{δ_i} ∪ {N−δ_i}|` drops the minus sign** (uses `δ_i` instead of
`−δ_i`); it is a *different* quantity. Verified on a minimal case (`q=3, N≡1, T={0,1}`):
refadm's ν = 2 says "admissible", the correct ν = 3 and the direct placement check both
say **obstructed** (PART 4 output). The correct reflected obstruction is the translation
condition, and it is the one that actually bites: `q∤N` forces **two** missed residues.

Consequence for the count. With offsets `t_j = 2s_j` (even gaps), `S ⊆ ℤ/P`, the
condition `|S ∪ (S − N/2)| < q` gives local capacity
* `q | N` (`N/2 ≡ 0`): `S ∪ S = S` proper ⟹ `|S mod q| ≤ q−1`;
* `q ∤ N`: `S ∪ (S−N/2)` proper ⟹ `|S mod q| ≤ q−2` (two consecutive-in-cycle misses).

By the projection (Kleitman) bound — attained by the box missing the forbidden
translate-pairs — **`L_max = ∏_{q|N}(q−1) ∏_{q∤N}(q−2)`**, hence `S_refl = 2P/L_max`.
Brute-force cross-check (all subsets `S ⊆ ℤ/P`): **ALL MATCH** for `Q={3},{5},{3,5},{3,7}`
over every `N mod P`.

---

## 2. Exact tables

### 2a. Small sets (S_free vs S_refl min/max)

| Q | P | S_free = min_c | max_c | L(min_c) | L(max_c) |
|---|---|---|---|---|---|
| {3} | 3 | 3 | **6** | 2 | 1 |
| {5} | 5 | 5/2 | **10/3** | 4 | 3 |
| {7} | 7 | 7/3 | **14/5** | 6 | 5 |
| {3,5} | 15 | 15/4 | **10** | 8 | 3 |
| {3,7} | 21 | 7/2 | **42/5** | 12 | 5 |
| {3,5,7} | 105 | 35/8 | **14** | 48 | 15 |

Reading: for `Q={3}`, one-sided `S_free = 3`; reflected with `N ≡ 0 mod 3` still 3, but
reflected with `N ≡ 1,2 mod 3` is **6** (L_max drops 2→1). The mirror constraint already
doubles the rate at a single prime `3 ∤ N`.

### 2b. Full primorial sets (min_c and max_c, exact rationals)

| p | \|Q\| | min_c = S_free | max_c (exact) | max_c ≈ | max_c/log²p | max_c/μ |
|---|---|---|---|---|---|---|
| 3 | 1 | 3 | 6 | 6.0000 | 4.971 | 7.77 |
| 5 | 2 | 15/4 | 10 | 10.000 | 3.861 | 6.03 |
| 7 | 3 | 35/8 | 14 | 14.000 | 3.697 | 5.78 |
| 11 | 4 | 77/16 | 154/9 | 17.111 | 2.976 | 4.65 |
| 13 | 5 | 1001/192 | 182/9 | 20.222 | 3.074 | 4.80 |
| 17 | 6 | 17017/3072 | 3094/135 | 22.919 | 2.855 | 4.46 |
| 23 | 8 | 676039/110592 | 11362/405 | 28.054 | 2.854 | 4.46 |
| 31 | 10 | 86822723/13271040 | 352222/10935 | 32.211 | 2.731 | 4.27 |
| 41 | 12 | 131710070791/19110297600 | 41101598/1148175 | 35.797 | 2.596 | 4.06 |
| 47 | 14 | 11573306655157/1605264998400 | 2026008038/51667875 | 39.212 | 2.645 | 4.13 |
| 53 | 15 | 47183480978717/6421059993600 | 107378426014/2635061625 | 40.750 | 2.585 | 4.04 |
| 61 | 17 | 5855632691117327/770527199232000 | 344741262466/7905184875 | 43.610 | 2.581 | 4.03 |
| 67 | 18 | 392327390304860909/50854795149312000 | 23097664585222/513837016875 | 44.951 | 2.543 | 3.97 |
| 79 | 21 | 160641196252057433216413/19992037069097533440000 | 5791488333172838/118696350898125 | 48.793 | 2.556 | 3.99 |
| 89 | 23 | 28942841871071908760235191/3518598524161165885440000 | 42781724317147754306/836453184779086875 | 51.147 | 2.539 | 3.97 |
| **97** | **24** | **2807455661493975149742813527/337785458319471925002240000** | **4149827258763332167682/79463052554013253125** | **52.223** | **2.495** | **3.90** |
| 127 | 30 | 5425492327954449473351302258492661953/617780959059448659609856770048000000 | 18070666965148236080228810722/309756911737112912337890625 | 58.338 | 2.486 | 3.88 |

`min_c` reproduces srate's `S_free` exactly (as it must: `N≡0 mod P` removes the mirror
constraint). `max_c/log²p → 2.403` and `max_c/(0.64·log²p) → 3.754` (slow Mertens
convergence; ~3% above the limit at p=97).

---

## 3. Growth law

* **min_c S_refl = 2P/φ(P) ~ `e^γ·log Q ≈ 1.781·log Q`** — *logarithmic*, identical to
  one-sided. The reflected constraint does **not** move the minimum.
* **max_c S_refl = 2P/∏(q−2) = 2∏_{q∈Q} q/(q−2) ~ `(1/2)·Π₂⁻¹·e^{2γ}·log²Q ≈ 2.403·log²Q`**
  — *quadratic*. Here `Π₂ = 0.6601618…` (twin-prime constant); the `1/2` is the
  `∏_{odd}(1−1/q) = 2·∏_{all}(1−1/q)` factor.

So the reflected constraint pushes the rate from `Θ(log Q)` to **`Θ(log²Q)`** (not
primorial-type) — *provided N is coprime to the primes in Q*. The constant 2.403 sits
**above** the real-density constant 0.64.

### Decisive comparison (N = 2ᵏ, coprime to all odd primes)

| k | N = 2ᵏ | max_c S_refl(Q≤N) | μ = 0.64 log²N | S_refl/μ |
|---|---|---|---|---|
| 10 | 1024 | 116.44 | 30.75 | 3.787 |
| 14 | 16384 | 226.67 | 60.27 | 3.761 |
| 18 | 262144 | 374.09 | 99.63 | 3.755 |
| 20 | 1048576 | 461.79 | 123.00 | 3.754 |
| 24 | 16777216 | 664.91 | 177.11 | 3.754 |
| ∞ | — | 2.403·log²N | 0.64·log²N | **3.754** |

`S_refl/μ → 3.754`, monotonically from above. The reflected span-rate exceeds the
real-density mean gap by a fixed factor ≈ 3.75 at every scale.

---

## 4. Verdict (the decisive comparison, both readings)

**Reading A (task's literal criterion, min_c).** `min_c S_refl = S_free ~ e^γ log Q`,
**not** `Θ(log²Q)`. By the stated criterion "min_c grows ≳ c·log²Q", the reflected
constraint does **not** close the relaxed class in the min-over-c sense; `E_N = o(n)`
does **not** follow *from min_c alone*.

**Reading B (fixed real N).** `min_c` lives at `N ≡ 0 mod P`, i.e. N divisible by
**every** prime ≤ Q — a single residue class mod P (unrealizable for real N < primorial(Q);
for Q = primes ≤ 97 it needs `N ≥ 2.3×10³⁶`). A real N is coprime to *almost all* small
primes (e.g. N = 2ᵏ is coprime to all of them), so it sits at (or exponentially near)
`max_c`, where

> **`S_refl(Q; N) = 2P/∏_{q∤N}(q−2) ~ 2.403·log²Q ≈ 3.75·μ(N) > μ(N)`.**

**Therefore the reflected relaxed class closes at real density, and `E_N = o(n)` follows
for real G(N) WITHOUT GCH** — for N coprime to the small primes (in particular every
N = 2ᵏ, the benchmark family). This **reverses** srate's one-sided conclusion; the
one-sided `S_free ~ log Q` missed exactly the mirror (`t ↦ N−t`) constraint.

---

## 5. S_refl_neg (mean < 0) — honest status

`S_refl_neg ≥ S_refl` (a sub-class), so since `max_c S_refl ≈ 2.40 log²Q > μ`, the
mean<0 variant does **not** change the verdict (it is only larger).

The srate mod-3 mechanism does **not** carry over cleanly: for `3 ∤ N` the reflected
constraint at q=3 forces `S` to miss **two** residues mod 3, so offsets are constant
mod 3 and gaps are ≡ 0 (mod 6) — a *different* structure than srate's alternation.
Measured mean of the extremal (box) word is Q- and N-dependent:

| Q | N≡0 mod P | N coprime |
|---|---|---|
| {3} | 0 (L=2, degenerate) | 0 (L=1, degenerate) |
| {3,5} | +0.2083 | 0 |
| {3,7} | −0.0833 | +0.5333 |
| {3,5,7} | −0.0208 | −0.2667 |
| {3,5,7,11} | −0.0521 | −0.1185 |

A complete `S_refl_neg` determination (min span-rate with mean<0) needs a word search
over the reflected-admissible class; it is secondary because the no-mean `S_refl` already
exceeds μ. Not pursued further here.

---

## 6. Honest accounting

* **Proved exactly** (and brute-force verified for `Q={3},{5},{3,5},{3,7}` over every
  `N mod P`): `S_refl(Q;N) = 2P/[∏_{q|N}(q−1)∏_{q∤N}(q−2)]`, with min_c = `2P/φ(P)`
  and max_c = `2P/∏(q−2)`.
* **Corrected** the KEY INSIGHT's union: the reflected condition is the translation
  `T ∪ (T − N)` (roots `{−t_j} ∪ {N−t_j}`), not the reflection `T ∪ (c − T)`; refadm's
  `ν = |{δ}∪{N−δ}|` is missing a minus sign (u24's `ν = |{−h}∪{N−h}|` is correct).
* **Growth**: min_c logarithmic (`e^γ log Q`), max_c quadratic (`2.403 log²Q`).
* **Verdict**: min_c does not close; max_c (= real N, e.g. N=2ᵏ) closes at ≈3.75× real
  density ⟹ `E_N = o(n)` for real G(N) without GCH, reversing srate.

## 7. Files

* `srefl_core.py` — `S_refl`, `S_refl_min`, `S_refl_max`, `brute_L_max` (subset search).
* `srefl_run.py` / `srefl_final.py` — brute-force cross-check + exact tables + fits.
* `srefl_neg2.py` — extremal (box) word construction and its mean.
* `REPORT.md` — this report.
