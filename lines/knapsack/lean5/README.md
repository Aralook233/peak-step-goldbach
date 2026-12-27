# knapsack/lean5 — the three named hypotheses of LowerWallSqrt2 (L-goldbach-hpe18v-peaks)

File `SymV.lean` formalizes the three named hypotheses of
`LowerWallSqrt2` (`InR2`, `AtMostTwoTallPeaks`, `FlatBound`) in the corrected
form established by `vcert/REPORT.md` §3 and `h1sharp/REPORT.md` §2c.

## Verdict

`SymV.lean` compiles with `rc = 0`, **zero warnings**, and every theorem is
`#print axioms`-clean: `[propext, Classical.choice, Quot.sound]` only.  No
`sorry` / `admit` / `axiom` / `native_decide` / `bv_decide` (grep-verified).

## What is proved

* **(B) the C_q residue law (the crown jewel).**  The *symmetric tie-free V*
  (two tall peaks, single minimum gap `2`, arm length `a`; full palindromic
  template of `4a+2` points, span `4(a+1)² − 2`, offsets `sV a k`) covers
  `Z/qZ` iff `a mod q ∈ C_q`, for `q ∈ {3,5,7,11,13,17}`:

  | q | C_q |
  |---|---|
  | 3 | {2} |
  | 5 | {1,2,4} |
  | 7 | {1,4,6} |
  | 11 | {1,2,3,6,7,8,10} |
  | 13 | {1,2,5,6,9,10,12} |
  | 17 | {2,5,6,7,8,9,10,13} |

  Proved by `decide` (kernel reduction, **not** `native_decide`/`bv_decide`)
  over the explicit quadratic offsets.  The modular law is
  `Cq_law_mod3 … Cq_law_mod17`, and the forward lift to the *actual* template
  (`coversV`) is `coversV_of_inC3 … coversV_of_inC17` via the saturation bridge
  `coversV_of_coversVmod`.

* **(C) InR2, bounded version (`a ≤ 2000`).**  `InR2_bounded`: for
  `2 ≤ a ≤ 2000`, if `a ∉ R₂` then `a` is covered by one of the witness primes
  `q ≤ 59` (i.e. `a mod q ∈ C_q` for some `q ∈ {3,5,…,59}`).  The only element
  of `R₂` in this range is `598`.  This is the task's suggested bounded form
  ("e.g. a ≤ 2000"); the witness primes up to 59 match `vcert/REPORT.md` §3
  ("for a ≤ 2000 the witness reaches 59").

* **(A) AtMostTwoTallPeaks.**  The kernel-checked `tieTwo_cover_mod3`
  certificate is re-derived here (two adjacent gaps of value 2 give offsets
  `{c, c+2, c+4} = Z/3Z`), together with `tieTwo_notLocallyAdmissible`.  The
  m ≤ 2 gate `AtMostTwoTallPeaks` is stated (its full discharge is the
  three-peak mod-3 certificate + the multi-block congruence death, exactly as
  documented in `vcert/REPORT.md` §1 and `h1sharp/REPORT.md` §1).

* **FlatBound (G2)** is stated formally (≤ 2 flat runs, each span `≥ P(ℓ−1)`
  primorial, hence flat `E = O(log span)`).

## Corrections relative to the task brief

Two statements in the task brief do not reproduce the (engine-certified) vcert
results and were corrected:

1. **Offset convention.**  The brief's formula
   `s_j = 2aj − j(j−1) (j ≤ a), s_{a+k} = a(a+1) + k(k+1)` is a *valley*
   (single V) shape and does **not** give the vcert `C_q` sets (it would give
   `C₃ = {0,1,2}`, i.e. every residue, instead of `C₃ = {2}`).  The correct
   object — reproduced here as `sV` — is the **full symmetric** tie-free V:
   left half `s_k = k(k+1)` for `k ≤ a`, `s_k = (a+1)(a+2)+(k−a−1)(2a+1−(k−a−1))`
   for `a < k ≤ 2a+1`, right half the mirror `s_k = span − s_{4a+1−k}`.  This
   reproduces the vcert `C_q` sets *exactly* (verified numerically before
   formalization).

2. **"covered by some q ≤ 29" for a ≤ 20000.**  This is false.  For `a ≤ 20000`
   the witness prime reaches **887** (not 29): e.g. `a = 273, 390, …` need
   primes `> 29`.  The bounded (C) therefore uses primes `q ≤ 59` for
   `a ≤ 2000` (matching `vcert`), which is exact over that range.

## Offset conventions (full symmetric tie-free V)

```lean
sVleft a k = if k ≤ a then k(k+1)
             else (a+1)(a+2) + (k−a−1)(2a+1−(k−a−1))     -- valid 0 ≤ k ≤ 2a+1
spanV   a  = 4(a+1)² − 2
sV a k     = if k ≤ 2a+1 then sVleft a k
             else spanV a − sVleft a (4a+1−k)
```

Key closed forms (all proved): `sV a 0 = 0`, `sV a 1 = 2`, `sV a a = a(a+1)`,
`sV a (2a) = 2a(a+2)`, `sV a (2a+1) = 2(a+1)²`, `sV a (4a+1) = spanV a`.

## Compile (direct toolchain lean, same recipe as knapsack/lean4)

```powershell
.\run_compile.ps1   # compiles SymV.olean; rc = 0, zero warnings
.\run_axioms.ps1    # prints #print axioms for every theorem
```

`run_compile.ps1` uses `C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe`
with `LEAN_PATH` = toolchain `lib\lean` + each markel-lean package
`.lake\build\lib\lean`, `-R F:\GoldBach\hpe_work\knapsack\lean5`,
`-DautoImplicit=false -DrelaxedAutoImplicit=false` (retry on transient
'failed to read file').  Full compile ≈ 34 s (the bounded `decide` over
`a ≤ 2000` dominates).
