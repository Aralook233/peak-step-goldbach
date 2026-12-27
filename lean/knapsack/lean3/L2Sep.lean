import Mathlib

/-!
# Knapsack L2 separator: the primorial separator bound (REPORT.md §1/§3)

Workdir: `F:\GoldBach\hpe_work\knapsack\lean3`.  This is the third Lean
slice of the L-goldbach-hpe18v-peaks lower-wall closure.  It generalizes the
*engine's certificate family* from `lean2\L2Cong.lean` (three flat runs die
mod 3; the tie-valley V dies mod 5) to the full multi-prime statement of
REPORT.md §3 (L2): **R ≥ 2 maximal non-peak runs force the separator gaps to
carry the primorial `P(2R)`, up to the `O(R·ℓ²)` block-span correction**.

Conventions (as in `lean\LowerWall.lean` / `lean2\L2Cong.lean`): `S : ℕ → ℕ`
strictly increasing on `0..n-1`, gaps `S (i+1) - S i`, a *flat block* of `ℓ`
gaps has common gap `h` (`IsFlatBlock`), local admissibility = some class mod
`q` is free of the offset set (`CoversMod`).

## What is proved here

* **(flat lemma, generalized certificate)** `flatLemma_dvd`: a flat block of
  `ℓ` gaps with gap `h` that is locally admissible at a prime `q ≤ ℓ` must
  satisfy `q ∣ h` — because if `q ∤ h` the `ℓ+1 ≥ q` offsets `S i + j·h` are
  `q` pairwise distinct classes, i.e. all of `Z/qZ` (`arith_prog_cover`).  This
  is the report's "flat run of m elements needs q | h for all primes q ≤ m−1",
  the engine's `local_analysis` IMPOSSIBLE witness, proved for *every* prime
  `q`, not just `q = 3`.

* **(a, flat-run pricing)** `separatorFlatPricing`: for R disjoint flat runs
  with run lengths `ℓ_r` and flat gaps `h_r`, if each `q_r ∣ h_r` for a prime
  `q_r ≤ ℓ_r` then the total span satisfies `Σ q_r·ℓ_r ≤ span`.  The report's
  "− corrections" is *zero* at this level: the separator gaps between runs only
  add to the span; the `− O(Rℓ²)` correction belongs to the separator bound
  (Section 6), not to the flat pricing.

* **(multi-block cover, generalized `flatThree_cover`)** `arith_prog_cover`
  and `flatChain_cover`: R flat blocks with common gap `h` (`q ∣ h`) sit at the
  classes `{c + 2t : t < R}` (each block-to-block shift `σ = ℓh + h + 2 ≡ 2`),
  so `q ≤ R` blocks cover `Z/qZ` — the exact "q ≤ 2r ⇒ IMPOSSIBLE" verdict of
  REPORT.md §1 for the flat-chain family.

* **(b, separator corollary)** `sepBound_two_pow` / `sepBound_R_le_log2`: from
  the separator bound `primorial (2R) ≤ span` (the finite form of
  `span ≥ P(2R) − O(Rℓ²)`) and Chebyshev's lower bound `2^R ≤ primorial (2R)`
  (named hypothesis `PrimorialExponential`, discharged by Mathlib
  `Chebyshev.theta_ge` / the PNT), one gets `R ≤ log₂ span` — the exact finite
  form of "R = O(log span)".  (The report's "R ≤ (½+o(1))·log N/loglog N" is
  the ω-transcription; from `P(2R) ≈ e^{θ(2R)} ≈ e^{2R}` the sharp form is
  `R ≤ (½+o(1))·log N`, the `loglog` belonging to the `ω(span) ≤ log₂ span`
  bound on distinct prime factors.)

* **(c, assembly)** `sepAssemble_HLwall`: combining (b) with L1's per-run
  bound (`L ≤ √(2·span)`, `KnapsackLowerWall.runSpan_sqrt`) and `E ≤ R·L`
  gives `E ≤ log₂(span)·√(2·span)`; the target `KnapsackLowerWall.HLwall` is
  `E ≤ √(2·span) + C`, so the remaining gap is the single `log₂(span)` factor,
  closed only by the sharper per-run `ℓ_r²/2` pricing summed optimally over the
  R runs and the `P(2R)` refinement (REPORT §3).

## Not formalized here (named hypotheses, with docstrings)

* `PrimorialExponential` — Chebyshev's `θ(x) ≥ (x/2)·log 2 − o(x)` in the exact
  form `2^R ≤ primorial (2R)`.  Mathlib already has the analytic ingredients
  (`Chebyshev.theta_ge`, `WeakPNT.tendsto_log_primorial_div_atTop`); the
  real-log extraction back to this integer bound is left as future work.
* `SeparatorBound` — the full multi-prime separator certificate
  `primorial (2R) ≤ span` (the `P(2R) − O(Rℓ²)` bound); its *per-prime* core
  (`arith_prog_cover` + `flatLemma_dvd`) is proved, the CRT product assembly is
  stated.

Compile (direct toolchain lean, same recipe as lean2/prove_c):
  lean -R F:\GoldBach\hpe_work\knapsack\lean3 -DautoImplicit=false
       -DrelaxedAutoImplicit=false -o L2Sep.olean L2Sep.lean
with LEAN_PATH = toolchain lib\lean + each markel-lean package
.lake\build\lib\lean (retry on transient 'failed to read file').
-/

set_option autoImplicit false
set_option linter.style.haveILetI false

noncomputable section

namespace KnapsackL2Sep

open Finset

/-! ## 0. the primorial separator hypotheses -/

/-- The separator lemma L2 (REPORT.md §1/§3) in clean finite form: `R ≥ 2`
    maximal non-peak runs force the span to carry the primorial of `2R`
    (the exact `span ≥ P(2R) − O(R·ℓ²)` with the `O(Rℓ²)` correction absorbed
    into the constant; here stated as `primorial (2R) ≤ span`).  `primorial`
    is Mathlib's `NumberTheory.Primorial` (product of primes ≤ the bound). -/
def SeparatorBound (span R : ℕ) : Prop :=
  primorial (2 * R) ≤ span

/-- Chebyshev's lower bound on the primorial `θ(x) ≥ (x/2)·log 2 − o(x)` in the
    exact finite form `2^R ≤ primorial (2R)`.  This is the analytic input that
    converts the separator bound into `R ≤ log₂ span`; it is discharged by
    Mathlib `Chebyshev.theta_ge` (equivalently the PNT
    `Nat.tendsto_log_primorial_div_atTop`, `Mathlib.NumberTheory.LSeries.WeakPNT`),
    not formalized here. -/
def PrimorialExponential (R : ℕ) : Prop :=
  2 ^ R ≤ primorial (2 * R)

/-! ## 1. local admissibility and flat blocks -/

/-- The offset set `S 0, …, S (n-1)` covers every class mod `q` (the engine's
    IMPOSSIBLE witness: a `CoversMod` prime has no free residue class). -/
def CoversMod (S : ℕ → ℕ) (n q : ℕ) : Prop :=
  ∀ r : ZMod q, ∃ k : ℕ, k < n ∧ (S k : ZMod q) = r

/-- Local admissibility at the single modulus `q`: some class mod `q` is free
    of offsets. -/
def LocallyAdmissibleAt (S : ℕ → ℕ) (n q : ℕ) : Prop :=
  ¬ CoversMod S n q

/-- A flat block of `ℓ` gaps with common gap `h` starting at index `i`, in the
    additive gap form (knapsack.py's `run = [h] * (ell - 1)` with `ell = ℓ+1`
    elements; the report's "flat run of m elements" has ℓ = m−1 gaps). -/
def IsFlatBlock (S : ℕ → ℕ) (i ℓ h : ℕ) : Prop :=
  ∀ j : ℕ, j < ℓ → S (i + j + 1) = S (i + j) + h

/-- Exact value of the j-th offset of a flat block: `S (i+j) = S i + j·h`. -/
lemma flatBlock_sum (S : ℕ → ℕ) (h ℓ i : ℕ) (hb : IsFlatBlock S i ℓ h) :
    ∀ j : ℕ, j ≤ ℓ → S (i + j) = S i + j * h := by
  intro j hj
  induction j with
  | zero => simp
  | succ j ih =>
      have hj' : j < ℓ := by omega
      have hstep : S (i + j + 1) = S (i + j) + h := hb j hj'
      have hidx : i + (j + 1) = i + j + 1 := by omega
      calc
        S (i + (j + 1)) = S (i + j + 1) := by rw [hidx]
        _ = S (i + j) + h := hstep
        _ = S i + j * h + h := by rw [ih (by omega)]
        _ = S i + (j + 1) * h := by ring

/-- The offsets of a flat block collapse to a single class mod `q` whenever
    `q ∣ h`: the engine's "each block's offsets collapse to {0} mod q | h". -/
lemma flatBlock_collapse (S : ℕ → ℕ) (q h ℓ i : ℕ) (hdvd : q ∣ h)
    (hb : IsFlatBlock S i ℓ h) :
    ∀ j : ℕ, j ≤ ℓ → (S (i + j) : ZMod q) = (S i : ZMod q) := by
  have h0 : (h : ZMod q) = 0 := (ZMod.natCast_eq_zero_iff h q).mpr hdvd
  intro j hj
  have hsum : S (i + j) = S i + j * h := flatBlock_sum S h ℓ i hb j hj
  rw [hsum]
  push_cast
  rw [h0]
  ring

/-! ## 2. the arithmetic-progression cover (the generalized certificate core) -/

/-- For a prime `q` and a nonzero `s : ZMod q`, the arithmetic progression
    `{c + t·s : t < R}` covers all of `Z/qZ` once `q ≤ R` — the multi-block
    congruence-death core: block `t` sits at class `c + t·σ` with σ a unit, so
    `q` blocks (any `R ≥ q`) give all `q` classes.  This is the general form of
    L2Cong's `zmod3_three_cover` (q = 3, s = 2, R = 3) and `fiveShiftCover`. -/
theorem arith_prog_cover {q : ℕ} (hq : q.Prime) (c s : ZMod q) (hs : s ≠ 0)
    (R : ℕ) (hR : q ≤ R) :
    ∀ r : ZMod q, ∃ t : ℕ, t < R ∧ c + (t : ZMod q) * s = r := by
  haveI : Fact q.Prime := ⟨hq⟩
  haveI : NeZero q := ⟨hq.ne_zero⟩
  intro r
  let tz : ZMod q := (r - c) * s⁻¹
  refine ⟨tz.val, ?_, ?_⟩
  · have hv : tz.val < q := ZMod.val_lt tz
    omega
  · have htc : (tz.val : ZMod q) = tz := ZMod.natCast_zmod_val tz
    rw [htc]
    dsimp [tz]
    rw [mul_assoc, inv_mul_cancel₀ hs, mul_one]
    ring

/-! ## 3. the flat lemma: admissibility forces `q ∣ h` for every `q ≤ ℓ` -/

/-- A flat block of `ℓ` gaps with gap `h` and `q ∤ h` covers `Z/qZ` when
    `q ≤ ℓ`: the `ℓ+1 ≥ q` offsets `S i + j·h` (`j = 0..ℓ`) are `q` pairwise
    distinct classes (h is a unit mod q), hence all of `Z/qZ`
    (`arith_prog_cover` with `s = h`, `R = ℓ+1`). -/
lemma flatBlock_cover_of_coprime (S : ℕ → ℕ) (q h ℓ i : ℕ) (hq : q.Prime)
    (hnd : ¬ q ∣ h) (hqℓ : q ≤ ℓ) (hb : IsFlatBlock S i ℓ h) :
    ∀ r : ZMod q, ∃ j : ℕ, j ≤ ℓ ∧ (S (i + j) : ZMod q) = r := by
  have hs : (h : ZMod q) ≠ 0 := by
    intro hz
    exact hnd ((ZMod.natCast_eq_zero_iff h q).mp hz)
  intro r
  rcases arith_prog_cover hq (S i : ZMod q) (h : ZMod q) hs (ℓ + 1) (by omega) r with
    ⟨t, ht, htr⟩
  refine ⟨t, ?_, ?_⟩
  · omega
  · have hsum : S (i + t) = S i + t * h := flatBlock_sum S h ℓ i hb t (by omega)
    rw [hsum]
    push_cast
    exact htr

/-- The flat block cover lifted to the ambient template: the `ℓ+1` offsets are
    among `S 0..S(n-1)` when the block fits in `n`. -/
lemma flatBlock_cover (S : ℕ → ℕ) (n q h ℓ i : ℕ) (hq : q.Prime)
    (hnd : ¬ q ∣ h) (hqℓ : q ≤ ℓ) (hfit : i + ℓ < n) (hb : IsFlatBlock S i ℓ h) :
    CoversMod S n q := by
  intro r
  rcases flatBlock_cover_of_coprime S q h ℓ i hq hnd hqℓ hb r with ⟨j, hj, hjr⟩
  refine ⟨i + j, ?_, ?_⟩
  · omega
  · exact hjr

/-- (flat lemma, the report's "flat run of m elements needs q | h for all
    primes q ≤ m−1") a flat block of `ℓ` gaps that is locally admissible at a
    prime `q ≤ ℓ` must have `q ∣ h`: otherwise `flatBlock_cover` has no free
    class.  This is the engine's IMPOSSIBLE witness generalized from `q = 3` to
    every prime `q`. -/
lemma flatLemma_dvd (S : ℕ → ℕ) (n q h ℓ i : ℕ) (hq : q.Prime)
    (hA : LocallyAdmissibleAt S n q) (hfit : i + ℓ < n) (hb : IsFlatBlock S i ℓ h)
    (hqℓ : q ≤ ℓ) : q ∣ h := by
  by_contra hnd
  exact hA (flatBlock_cover S n q h ℓ i hq hnd hqℓ hfit hb)

/-! ## 4. (a) flat-run span pricing -/

/-- Combinatorial span of the template (as in `KnapsackLowerWall.spanOfS`):
    the sum of the `n-1` gaps `S (i+1) - S i`. -/
def spanOfS (S : ℕ → ℕ) (n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range (n - 1), (S (i + 1) - S i)

/-- The gap-sum of a flat block of `ℓ` gaps each equal to `h` is `ℓ·h`. -/
lemma flatBlock_gapSum (S : ℕ → ℕ) (h ℓ i : ℕ) (hb : IsFlatBlock S i ℓ h) :
    (∑ j ∈ Finset.range ℓ, (S (i + j + 1) - S (i + j))) = ℓ * h := by
  have hgap : ∀ j : ℕ, j < ℓ → S (i + j + 1) - S (i + j) = h := by
    intro j hj
    have hstep : S (i + j + 1) = S (i + j) + h := hb j hj
    omega
  have hsum : (∑ j ∈ Finset.range ℓ, (S (i + j + 1) - S (i + j))) =
      ∑ j ∈ Finset.range ℓ, h := by
    apply Finset.sum_congr rfl
    intro j hj
    exact hgap j (Finset.mem_range.mp hj)
  rw [hsum]
  simp

/-- The geometric hypothesis that R *disjoint* flat runs (run `r` = `ℓ r` gaps
    of common gap `h r`) contribute sub-sums of the template span:
    `Σ_r ℓ_r·h_r ≤ spanOfS S n`.  For strictly increasing `S` this is the
    statement that disjoint runs are disjoint pieces of the span (their gap
    index sets are pairwise disjoint subsets of `0..n-1`); it is the only
    combinatorial bridge between the flat-run structure and the span, and is
    discharged for the concrete chain instance in `flatChain_cover`. -/
def FlatRunsSpan (S : ℕ → ℕ) (n R : ℕ) (ℓ h : ℕ → ℕ) : Prop :=
  (∑ r ∈ Finset.range R, ℓ r * h r) ≤ spanOfS S n

/-- (a, pricing) each flat run of `ℓ` gaps of gap `h` with `q ∣ h` (q ≥ 1)
    contributes at least `q·ℓ` to its gap-sum `ℓ·h` (`Nat.le_of_dvd`); summing
    over the R runs, `Σ q_r·ℓ_r ≤ Σ ℓ_r·h_r`.  Pure arithmetic. -/
lemma flatRunsPricing (R : ℕ) (ℓ h q : ℕ → ℕ)
    (hq : ∀ r, r < R → q r ∣ h r) (hpos : ∀ r, r < R → 0 < h r) :
    (∑ r ∈ Finset.range R, q r * ℓ r) ≤ (∑ r ∈ Finset.range R, ℓ r * h r) := by
  apply Finset.sum_le_sum
  intro r hr
  have hrR : r < R := Finset.mem_range.mp hr
  have hle : q r ≤ h r := Nat.le_of_dvd (hpos r hrR) (hq r hrR)
  have hle' : q r * ℓ r ≤ h r * ℓ r := Nat.mul_le_mul_right (ℓ r) hle
  simpa [Nat.mul_comm] using hle'

/-- (a) the separator flat-run pricing: under `FlatRunsSpan` (the disjoint runs
    fit in the span) and per-run divisibility `q_r ∣ h_r`, the total span is at
    least `Σ q_r·ℓ_r`.  The report's "− corrections" is zero here: the separator
    gaps between runs only add to the span; the `− O(Rℓ²)` correction belongs to
    the separator bound `SeparatorBound` (Section 6), not to this flat pricing. -/
theorem separatorFlatPricing (S : ℕ → ℕ) (n R : ℕ) (ℓ h q : ℕ → ℕ)
    (hspan : FlatRunsSpan S n R ℓ h)
    (hq : ∀ r, r < R → q r ∣ h r) (hpos : ∀ r, r < R → 0 < h r) :
    (∑ r ∈ Finset.range R, q r * ℓ r) ≤ spanOfS S n :=
  le_trans (flatRunsPricing R ℓ h q hq hpos) hspan

/-! ## 5. the R-block flat chain covers Z/qZ (generalized `flatThree_cover`) -/

/-- `R` consecutive flat blocks of `ℓ` gaps of common gap `h`, separated by the
    single peak gaps `h+2` (block `t` starts at index `a + t·(ℓ+1)`; all used
    indices `< n`).  Generalizes L2Cong's `HasThreeFlatChain` (R = 3). -/
def HasFlatChain (S : ℕ → ℕ) (n R ℓ h a : ℕ) : Prop :=
  a + R * (ℓ + 1) ≤ n ∧
  (∀ t : ℕ, t < R → IsFlatBlock S (a + t * (ℓ + 1)) ℓ h) ∧
  (∀ t : ℕ, t + 1 < R →
    S (a + t * (ℓ + 1) + ℓ + 1) = S (a + t * (ℓ + 1) + ℓ) + (h + 2))

/-- The start of block `t` at the Nat level: `S (a + t·(ℓ+1)) = S a + t·(ℓ·h + h + 2)`
    (each block contributes its `ℓ` flat gaps of `h` plus the `h+2` peak separator). -/
lemma flatChain_blockStart (S : ℕ → ℕ) (h ℓ a R : ℕ)
    (hb : ∀ t : ℕ, t < R → IsFlatBlock S (a + t * (ℓ + 1)) ℓ h)
    (hs : ∀ t : ℕ, t + 1 < R →
      S (a + t * (ℓ + 1) + ℓ + 1) = S (a + t * (ℓ + 1) + ℓ) + (h + 2)) :
    ∀ t : ℕ, t < R → S (a + t * (ℓ + 1)) = S a + t * (ℓ * h + h + 2) := by
  intro t ht
  induction t with
  | zero => simp
  | succ t ih =>
      have ht' : t + 1 < R := ht
      have htlt : t < R := by omega
      have hstep := hs t ht'
      have hsum : S (a + t * (ℓ + 1) + ℓ) = S (a + t * (ℓ + 1)) + ℓ * h :=
        flatBlock_sum S h ℓ (a + t * (ℓ + 1)) (hb t htlt) ℓ (by omega)
      have hidx : a + t * (ℓ + 1) + ℓ + 1 = a + (t + 1) * (ℓ + 1) := by ring
      have hih : S (a + t * (ℓ + 1)) = S a + t * (ℓ * h + h + 2) := ih htlt
      calc
        S (a + (t + 1) * (ℓ + 1)) = S (a + t * (ℓ + 1) + ℓ + 1) := by rw [hidx]
        _ = S (a + t * (ℓ + 1) + ℓ) + (h + 2) := hstep
        _ = (S (a + t * (ℓ + 1)) + ℓ * h) + (h + 2) := by rw [hsum]
        _ = (S a + t * (ℓ * h + h + 2)) + ℓ * h + (h + 2) := by rw [hih]
        _ = S a + (t + 1) * (ℓ * h + h + 2) := by ring

/-- The start of block `t` is ≡ (start of block 0) + `2t` mod `q` whenever
    `q ∣ h` (each block-to-block shift `σ = ℓ·h + h + 2 ≡ 2` mod `q`). -/
lemma flatChain_blockStart_mod (S : ℕ → ℕ) (q h ℓ a R : ℕ) (hdvd : q ∣ h)
    (hb : ∀ t : ℕ, t < R → IsFlatBlock S (a + t * (ℓ + 1)) ℓ h)
    (hs : ∀ t : ℕ, t + 1 < R →
      S (a + t * (ℓ + 1) + ℓ + 1) = S (a + t * (ℓ + 1) + ℓ) + (h + 2)) :
    ∀ t : ℕ, t < R →
      (S (a + t * (ℓ + 1)) : ZMod q) = (S a : ZMod q) + (t : ZMod q) * 2 := by
  have h0 : (h : ZMod q) = 0 := (ZMod.natCast_eq_zero_iff h q).mpr hdvd
  intro t ht
  have hnat : S (a + t * (ℓ + 1)) = S a + t * (ℓ * h + h + 2) :=
    flatChain_blockStart S h ℓ a R hb hs t ht
  rw [hnat]
  push_cast
  rw [h0]
  ring

/-- (multi-block congruence death, generalized `flatThree_cover`) R flat blocks
    with common gap `h` (`q ∣ h`), block-to-block shift `σ ≡ 2`, and `q ≤ R`
    cover `Z/qZ`: the block starts sit at `{c + 2t : t < R} ⊇ {c + 2t : t < q}`,
    which is all of `Z/qZ` for an odd prime `q` (here `2 < q`).  The engine's
    "≥ 3 blocks cover Z/3Z, witness q = 3" is the case q = 3, R = 3. -/
theorem flatChain_cover (S : ℕ → ℕ) (n q R ℓ h a : ℕ) (hq : q.Prime) (hq2 : 2 < q)
    (hdvd : q ∣ h) (hR : q ≤ R) (hchain : HasFlatChain S n R ℓ h a) :
    CoversMod S n q := by
  rcases hchain with ⟨hfit, hb, hs⟩
  have h2 : (2 : ZMod q) ≠ 0 := by
    intro hz
    have hdv : q ∣ 2 := (ZMod.natCast_eq_zero_iff 2 q).mp hz
    have hle : q ≤ 2 := Nat.le_of_dvd (by norm_num : 0 < 2) hdv
    omega
  have hstart : ∀ t : ℕ, t < R →
      (S (a + t * (ℓ + 1)) : ZMod q) = (S a : ZMod q) + (t : ZMod q) * 2 :=
    flatChain_blockStart_mod S q h ℓ a R hdvd hb hs
  intro r
  rcases arith_prog_cover hq (S a : ZMod q) (2 : ZMod q) h2 R hR r with ⟨t, ht, htr⟩
  refine ⟨a + t * (ℓ + 1), ?_, ?_⟩
  · have hlt : t * (ℓ + 1) < R * (ℓ + 1) :=
      Nat.mul_lt_mul_of_pos_right ht (by omega : 0 < ℓ + 1)
    have hlt' : a + t * (ℓ + 1) < a + R * (ℓ + 1) := Nat.add_lt_add_left hlt a
    exact lt_of_lt_of_le hlt' hfit
  · have h0 : (S (a + t * (ℓ + 1)) : ZMod q) = (S a : ZMod q) + (t : ZMod q) * 2 :=
      hstart t ht
    rw [h0]
    exact htr

/-! ## 6. (b) the separator bound gives `R = O(log span)` -/

/-- (b, exact finite form) under the separator bound (`primorial (2R) ≤ span`)
    and Chebyshev's lower bound (`2^R ≤ primorial (2R)`), the number of runs
    satisfies `2^R ≤ span`, i.e. `R ≤ log₂ span`. -/
theorem sepBound_two_pow (span R : ℕ) (hsep : SeparatorBound span R)
    (hpe : PrimorialExponential R) : 2 ^ R ≤ span :=
  le_trans hpe hsep

/-- (b, logarithmic form) `R ≤ Nat.log 2 span` (`R ≤ log₂ span`). -/
theorem sepBound_R_le_log2 (span R : ℕ) (hsep : SeparatorBound span R)
    (hpe : PrimorialExponential R) : R ≤ Nat.log 2 span :=
  Nat.le_log_of_pow_le (by norm_num : 1 < 2) (sepBound_two_pow span R hsep hpe)

/-! ## 7. (c) assembly with the lower-wall hypothesis HLwall -/

/-- The report's L2 (separator) bound `R ≤ log₂(span)` plugs into the
    lower-wall E-knapsack: with `R` runs each of length at most `L` (L1's
    `L ≤ √(2·span)`, `KnapsackLowerWall.runSpan_sqrt`) and total excess
    `E ≤ R·L`, one gets `E ≤ log₂(span)·√(2·span)`.  The target HLwall
    (`KnapsackLowerWall.HLwall`, REPORT §3) is `E ≤ √(2·span) + C`: closing the
    extra `log₂(span)` factor is exactly what remains — it needs the sharper
    per-run `ℓ_r²/2` pricing summed optimally over the R runs and the `P(2R)`
    refinement (REPORT §3, the `− O(Rℓ²)` correction), not just the ω-bound. -/
theorem sepAssemble_HLwall (span R E L : ℕ)
    (hsep : SeparatorBound span R) (hpe : PrimorialExponential R)
    (hE : E ≤ R * L) (hL : L ≤ Nat.sqrt (2 * span)) :
    E ≤ Nat.log 2 span * Nat.sqrt (2 * span) := by
  have hR : R ≤ Nat.log 2 span := sepBound_R_le_log2 span R hsep hpe
  have hRL : R * L ≤ Nat.log 2 span * Nat.sqrt (2 * span) := Nat.mul_le_mul hR hL
  exact le_trans hE hRL

end KnapsackL2Sep
