# Uniform closed-form certificates for the V-death lemmas — report

Workdir `F:\GoldBach\hpe_work\vcert`. **No submission.** Reads
`..\vdeath\REPORT.md` + `..\vdeath\VDeath.lean` (the two named hypotheses),
`..\knapsack\lean2\L2Cong.lean` (ZMod cover conventions), `..\template\core.py`
(the local-admissibility engine), `..\logstrip\exp1.py`/`exp2.py` (the engine
families).

## 0. Verdict (up front)

The two named hypotheses are **half-discharged and half-falsified**:

* **The `a ≡ 2 (mod 3)` case and the three-peak family now have a uniform,
  kernel-checked closed-form certificate** (new file `TieFreeVCert.lean`,
  `rc = 0`, zero warnings, axioms exactly `[propext, Classical.choice,
  Quot.sound]`):
  - `tieFreeV_cover_mod3` — a tie-free V-run (single minimum gap) with arm
    length `a ≡ 2 (mod 3)` has offsets `{s_0, s_1, s_{2a}} = {0, 2, 2a(a+2)} =
    {0, 2, 1} = Z/3Z` (since `2a(a+2) ≡ 1 mod 3`).  This replaces the engine's
    per-case `(2,2) → 3`, `(8,8) → 3` witnesses by one closed form.
  - `tieTwo_cover_mod3` — two adjacent gaps of value 2 give `{c, c+2, c+4} =
    Z/3Z`; the **three-peak family always contains such a tie** (last descending
    gap `2` followed by central valley gap `V = 2`), so **three-peak dies mod 3
    uniformly** (engine: `3peak → 3`, 24389/24389 cases).

* **The general "uniform cover for all arm lengths" claim is FALSE.**  For
  `a ≢ 2 (mod 3)` the witness prime genuinely moves through `5,7,11,13,17,19,
  23,29,…`, and there are **sporadic locally-admissible (no covering prime)
  cases** that resist any cover certificate.  These are the residual cases
  (§4).  For the task's verification range `a,b ≤ 60` they are few; at larger
  `a` they are sparse but persistent (≈ 0.1 % density).

## 1. The families (engine-exact, matching `exp1.py`/`exp2.py`)

| report name | gap sequence | = engine |
|---|---|---|
| tie-free V-run (middle, symmetric) | `[2,4,…,2a,2a+2,2a,…,4,2] ++ mirror` | `(2,2)→3,(3,3)→pin,(4,4)→5,(8,8)→3` |
| single peak + V-arms | `[2a,2a−2,…,2,4,…,2a, 2a+2] ++ mirror` (asym: arms `(a,b)`) | `exp1 single_peak_V_arms`, `m=3→7,m=4→5` |
| two-peak (central valley `C=4`) | `up + [P1] + down + [4] ++ mirror` | `exp2 two_peak` |
| three-peak (central peak) | `up + [P1] + down + [2] + up + [Pc] ++ mirror` | `exp2 three_peak` |

The tie-free V-run (single minimum gap of value 2, arm length `a` on each side)
has left-half offsets `s_k = k(k+1)` for `k ≤ a` and
`s_k = (a+1)(a+2) + (k−a−1)(2a+1−(k−a−1))` for `a < k ≤ 2a`; in particular
`s_0 = 0`, `s_1 = 2`, `s_{2a} = 2a(a+2)` (all kernel-checked in `TieFreeVCert.lean`).

## 2. The closed-form certificate (`a ≡ 2 mod 3`)

```
s_0 = 0,  s_1 = 2,  s_{2a} = 2a(a+2).
a ≡ 2 (mod 3)  ⟹  a+2 ≡ 4 ≡ 1 (mod 3)  ⟹  2a(a+2) ≡ 2·2·1 = 4 ≡ 1 (mod 3).
⟹  {0, 2, 2a(a+2)} = {0, 2, 1} = Z/3Z.
```

Lean (compiled, axioms standard):

```
theorem tieFreeV_cover_mod3 (a : ℕ) (ha : 1 ≤ a) (ha2 : (a : ZMod 3) = 2) :
    ∀ r : ZMod 3, ∃ k : ℕ, k ≤ 2*a ∧ (tieFreeVOffset a k : ZMod 3) = r

theorem tieTwo_cover_mod3 (S) (n i) (hfit : i+2 < n) (hT : HasTieTwo S i) :
    CoversMod S n 3
```

The same `a ≡ 2 (mod 3) ⟹ q = 3` certificate holds verbatim for the symmetric
single-peak V-arms family (the `exp1` `m ≡ 2 (mod 3)` rows).

## 3. Where the witness prime lives for `a ≢ 2 (mod 3)`: the residue sets `C_q`

For a prime `q`, the symmetric tie-free V offset set covers `Z/qZ` **iff
`a mod q ∈ C_q`**, where `C_q ⊆ Z/qZ` is a finite residue set (verified stable:
coverage mod `q` depends only on `a mod q`).  First few:

| q | C_q |
|---|---|
| 3 | {2} |
| 5 | {1,2,4} |
| 7 | {1,4,6} |
| 11 | {1,2,3,6,7,8,10} |
| 13 | {1,2,5,6,9,10,12} |
| 17 | {2,5,6,7,8,9,10,13} |

Hence the witness prime is exactly the **least prime `q` with `a mod q ∈ C_q`**
— a closed-form function `q(a)` (a "least prime avoiding the bad residues"),
not a fixed small set: for `a ≤ 2000` the witness reaches `59`, for `a ≤ 20000`
it reaches `1867`.  There is **no uniform prime** (`a = 3` is covered only by
`q = 11`; `a = 10` only by `11,13,17,…`).

## 4. Exhaustive verification (`core.local_analysis`, `Q = n` complete)

**`a,b ≤ 60`** (3481 pairs each for the 2-parameter families):

| family | IMPOSSIBLE | PINNED | ADMISSIBLE (residual) |
|---|---|---|---|
| single-peak V-arms (asymmetric `(a,b)`) | 3470 | 0 | **11** |
| two-peak (central valley) | 3478 | 0 | **3** |
| three-peak (central peak), `a,b,c ≤ 30` | 24389 | 0 | **0** (all `q=3`) |
| tie-free V-run (middle, symmetric `a=2..60`) | 58 | 1 (`a=3`, `r=11`) | 0 |

**Residual cases (locally admissible — no covering prime — genuine):**

* single-peak V-arms, asymmetric: `(2,6),(2,11),(2,27),(2,32),(2,39),(2,41),
  (2,60),(3,41),(4,41),(21,3),(29,2)`.  (The symmetric `a=b=m` sub-family has
  **no** residual up to `m = 5000`.)
* two-peak: `(18,2),(33,2),(48,2)` — all `b = 2`, `a ≡ 0 (mod 3)`
  (`a = 63,81,144,…` continue the pattern).
* tie-free V-run (middle): **none for `a ≤ 60`**; sporadic at larger `a`:
  `598, 2035, 2838, 3960, 5740, 6253, 7495, 7990, 8470, 8970, 9438, 9585,
  13645, 15400, 15673, 17440, 18445, 19078, 19140` (19 of `2..20000`).

**Pinned case.**  The tie-free V-run `a = 3` is covered (`q = 11`) *and* pinned:
the singleton class `{s_0}` forces `r = 11`, and `r + s_i` are all prime
(`N = 2·11 + 62 = 84`, `G(84)` = the 14 offsets `11,13,17,23,31,37,41,43,47,53,
61,67,71,73`).  So `a = 3` is the one case where a cover exists but the run is
still realizable through the pin — the reason the report marked it "pinned".

## 5. What this means for H1

* H1 (V-death) as a **uniform** statement is **false**: a tie-free V-run bounded
  by a peak is *not always* locally inadmissible.  The residual cases of §4 are
  exact counterexamples.
* The **true** content is the closed-form `q = 3` certificate (arm `≡ 2 mod 3`),
  the three-peak `q = 3` certificate, and the residue law `a mod q ∈ C_q ⟺
  cover`, with the residual set as the (sparse) complement.
* Note on `exp2 two_peak`: its "central valley" `C = 4` is actually a **central
  peak** (`2 < 4 > 2`), so the "two-peak" family is really a short-central-peak
  3-peak shape, and its residual cases `(a ≡ 0 mod 3, b = 2)` are the degenerate
  ones where the two tall peaks dominate and the tiny central bump is locally
  admissible.  The *correct* "two peaks + central tie-free valley" shape is the
  "middle tie-free V" family of §1, which is the one covered by
  `tieFreeV_cover_mod3`.

## 6. Files

* `TieFreeVCert.lean` — the kernel-checked certificates (`tieFreeVOffset`,
  `tieFreeV_s0/s1/s2a`, `HasTieFreeV`, `tieFreeV_cover_mod3`, `tieFreeV_cover`,
  `tieFreeV_notLocallyAdmissible`, `HasTieTwo`, `tieTwo_cover_mod3`,
  `tieTwo_notLocallyAdmissible`).  `rc = 0`, zero warnings, axioms standard.
* `run_compile.ps1` / `run_axioms.ps1` — the compile + axiom-check recipe.
* `AxiomsProbe.lean` — `#print axioms` (all five theorems: `[propext,
  Classical.choice, Quot.sound]`).
* `verify_final.py` — the exhaustive `a,b ≤ 60` verification (this section's
  tables).
* `verify_exhaustive.py`, `verify_multipeak.py`, `residual_scan.py`,
  `fast_residual.py`, `fast_residual2.py`, `Cq_structure.py`, `residue_analysis.py`,
  `symbolic_cover.py`, `dump_families.py`, `middle_tiefree_V.py`,
  `scan_witnesses.py`, `cover_profile.py`, `large_scan.py` — the analysis trail.
