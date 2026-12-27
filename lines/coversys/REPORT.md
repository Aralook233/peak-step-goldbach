# coversys report — Erdős–Selfridge covering-system probe of the U-bad templates

Workdir `F:\GoldBach\hpe_work\coversys`. **No submission.** Delegated by `lead`.

Reads MISSION.md, cover/REPORT.md, sat/REPORT.md. All arithmetic exact (Python 3.13,
arbitrary-precision ints). Scripts: `probe.py`, `probe2.py`.

---

## 0. Verdict (up front)

**The covering obstruction the lead hoped for does NOT exist as a new tool.**
The covering-system question collapses identically onto *admissibility* (level-1),
which the campaign has already fully resolved:

* A template is **killed by finite moduli** ⟺ it is **non-admissible** (some prime `q`
  has every residue class of the offset set `T mod q` of multiplicity ≥ 2 → every
  placement puts ≥ 2 distinct offsets ≡ 0 mod q, one of them forced composite by the
  pin argument). This is exactly cover/REPORT.md §1's IMPOSSIBLE certificate.

* A template is **cover-free** ⟺ it is **admissible** (`k_q := |T mod q| < q` for every
  prime `q`). For an admissible template no finite set of composite-forcing residue
  classes — **distinct moduli or not** — can catch every placement. The obstruction
  the lead proposed ("distinct moduli covering system kills an admissible template")
  is **impossible**, by an elementary CRT/density argument (§4); Erdős–Selfridge is a
  red herring here (§5).

Consequently the **sharpest word `[2,10,2,10,2,4,2,10,2,10,2]` is cover-free**, and
its realization remains a genuine k-tuple / level-2 (GCH) statement. The
`(2,10,4,10)^j` family is covered, but *only because it is non-admissible* (single
modulus `q=3`), i.e. it is level-1, not a new one-sided tool.

---

## 1. Objects

Gap word `g` (even positive gaps), offsets `T = {0, T_1, …, T_L}` = prefix sums,
`n = L+1`, `span = Σg`. Template *realizes* iff infinitely many `(s₀, N)` make all
`s₀+T_j` and `N−s₀−T_j` prime. For a prime `q`:

* **single-hit** class of `s₀`: `a ≡ −T_j mod q` for some `j` (forces `s₀+T_j ≡ 0 mod q`,
  composite unless the value *is* the prime `q`).  Residue set `K_q = {−T_j mod q}`,
  size `k_q = |T mod q|`.
* **double-hit** class: `a` with `#{j : T_j ≡ −a mod q} ≥ 2` (forces ≥ 2 offsets ≡ 0 mod q,
  one composite).  Residue set `K₂_q`.

Three levels per prime `q`:
1. **killed at q**: `K₂_q = ℤ/q` (every class multiplicity ≥ 2) — cannot realize.
2. **pinned at q**: `k_q = q` but `K₂_q ⊊ ℤ/q` (every placement pins exactly one offset
   ≡ 0 mod q, rescuable only if that offset is the prime `q` itself).
3. **free at q**: `k_q < q` — admissible at `q`.

---

## 2. Exact results (q ≤ 97, and q > span verified)

### 2a. Sharpest U-bad word `[2,10,2,10,2,4,2,10,2,10,2]`

`n=12, span=56, m=5, 5m=25 > 2n=24` (U-bad), palindromic, even.

* `k_q` for primes ≤ 97: `3:2, 5:4, 7:5, 11:8, 13:9, 17..97:12`.
  For every prime `q > 56` the 12 offsets are distinct mod `q`, so `k_q = 12 < q`.
  **⇒ `k_q < q` for EVERY prime `q`. The template is admissible at every prime.**
* No `q ≤ 97` has single-hit full cover (`k_q=q`) or double-hit kill (`K₂_q=ℤ/q`).
  Max `K₂_q = 4 < q` (at q=5, 11).
* **Cover-freedom certificate (explicit):** free residue `a_q mod q` (smallest) exists for
  every `q ≤ 97`; the CRT combination gives the admissible placement class
  `s₀ ≡ 524150995963197747698417114604852437 (mod primorial(97))`, with minimal
  non-negative representative **`s₀ = 5395097`**. Its 12 offset values
  `[5395097, 5395099, 5395109, 5395111, 5395121, 5395123, 5395127, 5395129,
  5395139, 5395141, 5395151, 5395153]`
  are all coprime to every prime ≤ 97 (verified). Singular series (k-tuple HL constant)
  **`𝔖 = 56751.8`** (positive, finite) — the k-tuple heuristic predicts positive density.

### 2b. `(2,10,4,10)^j` family  (cascade base cycle; sat/REPORT §3)

Exact double-hit killing primes per `j`:

| j | n | span | m | U-bad | single-hit-full @ | **double-hit KILLED @** |
|---|---|---|---|---|---|---|
| 1 | 5 | 26 | 1 | no | 3 | — |
| 2 | 9 | 52 | 3 | no | 3 | **3** |
| 3 | 13 | 78 | 5 | no | 3,5 | **3** |
| 4 | 17 | 104 | 7 | **yes** | 3,5 | **3,5** |
| 5 | 21 | 130 | 9 | **yes** | 3,5,7,11 | **3,5,7** |
| 8 | 33 | 208 | 15 | **yes** | 3,5,7,11,17 | **3,5,7,11** |
| 12 | 49 | 312 | 23 | **yes** | 3,5,7,11,17,23,29 | **3,5,7,11,17,23** |

**Every `j ≥ 2` is killed at the single modulus q=3** (and more primes as `j` grows).
These words are **non-admissible**, hence can never realize — but by the level-1 pin
machinery, not by any multi-modulus covering system. (The cascade counterexample
`[2,10,4,10]^2+[2]`, n=10, is also double-hit killed at q=3.)

### 2c. Cycle `(2,8,2,8,4,6)`  (hpe-rl witness, rate 5)

`n=7, span=30, m=2`, not U-bad as a single word, not palindromic. **Pinned at q=3**:
`k₃ = 3 = q` (single-hit full cover: offsets mod 3 = {0,1,2}) but `K₂₃ = 2 < 3`
(not double-hit). Every placement has one offset ≡ 0 mod 3, rescuable only as the pin.

---

## 3. The covering question, formulated precisely

A *covering system* for `T` is a finite set `{(q_i, a_i)}` with `a_i ≡ −T_{j(i)} mod q_i`
such that every placement `s₀` lies in some `a_i mod q_i` (single-hit) — or, in the
pin-correct sense, `a_i ∈ K₂_{q_i}` (double-hit) and the classes cover the *admissible*
placements. Two readings:

**R1 (cover all of ℤ, single-hit).** Theorem (§4): impossible for any admissible `T`.

**R2 (cover the admissible placements, double-hit).** The double-hit killing classes
`K₂_q` are, by definition, *disjoint* from the admissible set `A_q = ℤ/q \ (K₂_q ∪ (N+K₂_q))`.
So a covering of admissible placements exists iff `A = ∩_q A_q` is empty iff `T` is
**non-admissible**.  R2 ≡ admissibility, verbatim.

Both readings give: **sharp word = cover-free; (2,10,4,10)^j (j≥2) = covered ⟺ non-admissible.**

---

## 4. Cover-freedom theorem (elementary; no Erdős–Selfridge needed)

**Theorem.** Let `T ⊂ ℤ` be finite with `0 ∈ T`, and `k_q = |T mod q|` for prime `q`.
If `k_q < q` for every prime `q` (admissible), then **no** finite collection of residue
classes `a_i mod q_i` (any moduli `q_i ≥ 2`, distinct or repeated, composite or prime)
with `a_i ≡ −T_{j(i)} mod q_i` covers ℤ.

*Proof.* For each modulus `q_i` pick a prime factor `p_i | q_i`; then `a_i mod q_i ⊆ a_i mod p_i`
and `a_i mod p_i ∈ K_{p_i}`. The union over all classes is contained in
`∪_p ∪_{a∈K_p} (a mod p)` over the finitely many primes `p` present. For pairwise-coprime
(prime) moduli the uncovered density is `∏_p (1 − r_p/p)` with `r_p ≤ k_p < p`, a finite
product of positive factors, hence `> 0`. So the union has density `< 1` and cannot cover ℤ. ∎

Consequence: **a "distinct-moduli covering obstruction beyond admissibility" is
impossible — cover-freedom = admissibility.** The one-sided tool does not exist.

---

## 5. Erdős–Selfridge: the correct modern facts (and why it is a red herring)

Correct statements (verified against primary sources):

* **Mirsky–Newman–Davenport–Rado:** an *exact* (disjoint) covering system has its two
  largest moduli equal (`m_{k-1}=m_k`); hence no exact cover with distinct moduli.
* **Hough 2015 (Annals of Mathematics):** the least modulus of a *distinct* covering
  system is **at most 10¹⁶** — the minimum modulus is **bounded**, not "arbitrarily
  large". Improved to **≤ 616,000** by Balister–Bollobás–Morris–Sahasrabudhe–Tiba.
* **Erdős–Selfridge odd-covering problem: OPEN** (Erdős problem #7). Erdős offered $25
  for a proof none exists (he believed one does); Selfridge $2000 for an explicit odd
  distinct cover (he believed none). Partial: Berger–Felzenbaum–Fraenkel (lcm has ≥ 6
  distinct prime divisors); recent kernel-checked work pushes lcm > 10000 with a
  "seven-prime obstruction"; a 2025 result shows **distinct square-free moduli force an
  even modulus**.
* Distinct-moduli covers **do exist** with even moduli (Krukenberg: least modulus 5,
  largest 108; Dalton–Trifonov 2019: least 4 ⟹ largest ≥ 60, etc.).

Why irrelevant to *this* question: (i) the moduli that force composites are **primes**,
and distinct primes are pairwise coprime, so the elementary §4 density argument already
decides it — the deep odd-covering problem concerns **arbitrary composite** odd moduli,
which for a *single template* only produce finer classes (`a mod q ⊆ a mod p`), never
covering more than the primes. (ii) The lead's recollection "distinct-moduli coverings
have arbitrarily large least modulus" is **backwards** — Hough proved the least modulus
is bounded ≤ 10¹⁶; and "min modulus ≥ 3·2ᵏ" matches no standard result (the real
statements are the Dalton–Trifonov least/largest-modulus lower bounds above).

---

## 6. Bottom line

1. **`[2,10,2,10,2,4,2,10,2,10,2]` is cover-free.** `k_q < q` for every prime `q`; no
   finite covering system (distinct moduli or otherwise) can force a composite offset at
   every placement. Explicit cover-freedom certificate: admissible placement `s₀ = 5395097`
   with all 12 offsets coprime to every prime ≤ 97; k-tuple singular series `𝔖 = 56751.8 > 0`.
2. **The covering obstruction = admissibility (level-1).** "Covered ⟺ non-admissible",
   "cover-free ⟺ admissible" — a genuine *distinct-moduli* obstruction *beyond*
   admissibility is provably impossible (§4), so this is **not** a new one-sided tool.
3. **`(2,10,4,10)^j` (j≥2) is covered** (killed at q=3), but as non-admissible level-1
   words — consistent with (and explained by) the campaign's pin machinery.
4. **Verdict:** realization of the sharpest U-bad word is a **k-tuple / level-2 (GCH)
   problem**, exactly as the campaign already concluded from struct/wild2/prove_b/newtool/
   sat/srate. The covering-system line is now closed: it contributes no new obstruction.

## 7. Files
* `probe.py`, `probe2.py` — exact single/double-hit, admissibility, CRT witness, threshold scans.
* `REPORT.md` — this report.
