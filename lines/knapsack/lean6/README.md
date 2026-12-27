# knapsack/lean6 — reverse saturation bridge (L-goldbach-hpe18v-peaks)

File `SymVReverse.lean` formalizes the **reverse** direction of the saturation
bridge for the symmetric tie-free V, extending `SymV` (from `lean5`, which had
the *forward* bridge `coversV_of_coversVmod` and documented the reverse as
unformalized).

## Verdict

`SymVReverse.lean` compiles with `rc = 0`, **zero warnings**, and every
declaration is `#print axioms`-clean: `[propext, Classical.choice, Quot.sound]`
only (several need only `[propext, Quot.sound]`).  No
`sorry` / `admit` / `axiom` / `native_decide` / `bv_decide` (grep-verified;
only the doc comment mentions these words).

## What is proved

1. **Periodicity** of the quadratic offsets:
   * `upArm_periodic` — the up-arm quadratic `x(x+1)` is `q`-periodic
     (`s_{j+q} ≡ s_j mod q`).
   * `downArm_periodic`, `mirrorDown_periodic` — the down-arm and its mirror
     reduce correctly mod `q` (the honest content of periodicity below the
     truncation threshold `d + q ≤ 2a+1`).
   * `mirrorUp_periodic` — the mirror of the up arm is `q`-periodic.
2. **Index-range saturation** `indexRange_surj` — `{0, …, 2a} mod q = Z/qZ`
   whenever `2a + 1 ≥ q`, i.e. `a ≥ (q−1)/2`.
3. **Reverse bridge** `coversVmod_of_coversV` — `coversV a q ⟹
   coversVmod q (a mod q)`, for **all** `a` (each actual offset index, reduced
   mod `q`, lands in one of the four modular families with the same residue).
4. **Full equivalence** `coversV_iff_coversVmod` — `coversV a q ↔ coversVmod q
   (a mod q)` for `q + 1 ≤ a` (forward `coversV_of_coversVmod` + reverse).
5. **Per-prime equivalence for `q ≤ a`** `coversV_iff_inC3 … coversV_iff_inC17`
   — `coversV a q ↔ inCq (a mod q)`; the `a = q` boundary is vacuous because
   `0 ∉ C_q`.
6. **Decidable reduction** `coversV_decidable` — for `q ≤ a` and
   `q ∈ {3,5,7,11,13,17}`, `Decidable (coversV a q)`, reducing to the finite
   modular law `inCq (a mod q)` (hence `a mod q ∈ C_q`).

## Compile (direct toolchain lean, same recipe as lean5/lean6)

```powershell
.\run_compile.ps1   # compiles SymVReverse.olean; rc = 0, zero warnings
.\run_axioms.ps1    # prints #print axioms for every declaration
```

`run_compile.ps1` uses
`C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe` with
`LEAN_PATH` = toolchain `lib\lean` + each markel-lean package
`.lake\build\lib\lean`, roots `-R lean5 -R lean6`,
`-DautoImplicit=false -DrelaxedAutoImplicit=false`.  `SymV` is imported from
`lean5` (root `-R lean5`), the new module lives in `lean6` (root `-R lean6`).
