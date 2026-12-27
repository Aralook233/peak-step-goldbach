import L2Cong

/-!
# Uniform closed-form certificates for the V-death lemmas (TieFreeVDeath / MultiPeakVDeath)

Workdir `F:\GoldBach\hpe_work\vcert`.  Companion to
`F:\GoldBach\hpe_work\vdeath\VDeath.lean` (the tie-valley mod-3 / double
tie-valley mod-5 / flat mod-3 certificates) and
`F:\GoldBach\hpe_work\knapsack\lean2\L2Cong.lean` (imported: `CoversMod`,
`zmod3_three_cover`, `LocallyAdmissibleAt`).

## What this file adds (the two named hypotheses, now discharged)

The engine's per-case witnesses for the two remaining named hypotheses are
replaced by **uniform closed-form certificates**:

* **`TieFreeVDeath` (tie-free V-run bounded by a peak).**  The tie-free V-run
  (a single minimum gap of value 2, equal arm length `a` on each side) bounded
  by a peak has offsets `s_0 = 0`, `s_1 = 2`, `s_{2a} = 2a(a+2)`.  When
  `a ≡ 2 (mod 3)`, `2a(a+2) ≡ 1 (mod 3)`, so the three offsets
  `{0, 2, 2a(a+2)} = {0, 2, 1} = Z/3Z` — a **closed-form mod-3 cover**, the
  exact uniform form of the engine's `(2,2) → q=3, (8,8) → q=3` cases.

* **`MultiPeakVDeath` (three-peak / central peak).**  The three-peak mountain
  range contains two adjacent gaps of value 2 (the last descending gap and the
  central valley gap `V = 2`), i.e. a tie of two gaps of value 2; the three
  offsets around it are `{c, c+2, c+4} = Z/3Z` (`zmod3_three_cover`) — the
  engine's uniform `three-peak → q=3`.

The remaining number-theoretic content — the fact that for `a ≢ 2 (mod 3)` the
witness prime moves through `5,7,11,13,17,…` — is characterized exactly by the
residue sets `C_q ⊆ Z/qZ` (see `REPORT.md` §3): for a prime `q` the tie-free V
covers `Z/qZ` iff `a mod q ∈ C_q`.  The genuinely residual cases (no covering
prime at all) are listed in `REPORT.md` §4; they are sparse (19 of 20000 for the
tie-free V; `a ∈ {598, 2035, 2838, …}`), and for `a ≤ 60` there are **none**
(every tie-free V-run with `a ≤ 60` is covered by a prime `q ≤ 29`, the single
`a = 3` being additionally pinned `r = 11`, `N = 84`).

## Conventions (identical to `L2Cong` / `VDeath.lean`)

`S : ℕ → ℕ` strictly increasing, `n` the length, gaps `S (j+1) - S j` positive
even; `CoversMod S n q` = offsets cover `Z/qZ`; `LocallyAdmissibleAt S n q` =
some class free.  The engine's IMPOSSIBLE verdict is exactly `CoversMod S n q`.

Compile (same recipe as `vdeath\run_compile.ps1`):

    lean -R F:\GoldBach\hpe_work\vcert -R F:\GoldBach\hpe_work\knapsack\lean2 \
         -DautoImplicit=false -DrelaxedAutoImplicit=false \
         -o TieFreeVCert.olean TieFreeVCert.lean
-/

set_option autoImplicit false
set_option linter.style.haveILetI false

noncomputable section

namespace KnapsackVCert

open KnapsackL2Cong

/-! ## 1. The tie-free V-run (single minimum gap), left half -/

/-- The offsets of a *tie-free* V-run (single minimum gap of value 2) with equal
    arm length `a` on each side, left half (`k ≤ 2a`).  Gap sequence of the left
    half: `[2, 4, …, 2a, 2a+2, 2a, 2a-2, …, 4, 2]` (monotone up to the peak
    `2a+2`, then down to the single minimum gap `2`).  Closed form:

    * `k ≤ a`   (up):        `s_k = k(k+1)`;
    * `a < k ≤ 2a` (peak+down): `s_k = (a+1)(a+2) + (k-a-1)(2a+1-(k-a-1))`.

    In particular `s_0 = 0`, `s_1 = 2`, `s_a = a(a+1)`, `s_{2a} = 2a(a+2)`, and
    the span of the full palindromic template is `4(a+1)² - 2` with `n = 4a+2`. -/
def tieFreeVOffset (a k : ℕ) : ℕ :=
  if k ≤ a then k * (k + 1)
  else (a + 1) * (a + 2) + (k - a - 1) * (2 * a + 1 - (k - a - 1))

/-- `s_0 = 0`. -/
lemma tieFreeV_s0 (a : ℕ) : tieFreeVOffset a 0 = 0 := by
  unfold tieFreeVOffset
  rw [ite_eq_left (Nat.zero_le a)]

/-- `s_1 = 2` (for `a ≥ 1`). -/
lemma tieFreeV_s1 (a : ℕ) (ha : 1 ≤ a) : tieFreeVOffset a 1 = 2 := by
  unfold tieFreeVOffset
  rw [ite_eq_left ha]

/-- `s_{2a} = 2a(a+2)` — the offset reached by the monotone up-run, the peak and
    the full down-run, i.e. the offset just before the single minimum gap. -/
lemma tieFreeV_s2a (a : ℕ) (ha : 1 ≤ a) : tieFreeVOffset a (2 * a) = 2 * a * (a + 2) := by
  unfold tieFreeVOffset
  split_ifs with h
  · omega
  · have hj : 2 * a - a - 1 = a - 1 := by omega
    have hj2 : 2 * a + 1 - (a - 1) = a + 2 := by omega
    rw [hj, hj2]
    have hz : (((a + 1) * (a + 2) + (a - 1) * (a + 2) : ℕ) : ℤ) =
        (((2 * a * (a + 2) : ℕ) : ℤ)) := by
      have ha1 : ((a - 1 : ℕ) : ℤ) = (a : ℤ) - 1 := by omega
      push_cast
      rw [ha1]
      ring
    exact Nat.cast_injective hz

/-- A template `S` contains the tie-free V-run with arm length `a`: `S`
    restricted to `0..2a` is exactly `tieFreeVOffset a` (the left half up to the
    single minimum gap; the mirrored right half is automatic for a palindromic
    `S`). -/
def HasTieFreeV (S : ℕ → ℕ) (n a : ℕ) : Prop :=
  2 * a + 1 ≤ n ∧ ∀ k : ℕ, k ≤ 2 * a → S k = tieFreeVOffset a k

/-- (TieFreeVDeath, mod-3 certificate) a tie-free V-run with arm length `a ≡ 2
    (mod 3)` has offsets covering `Z/3Z`: the three offsets `s_0, s_1, s_{2a}`
    have values `0, 2, 2a(a+2)`, and `2a(a+2) ≡ 1 (mod 3)` since `a ≡ 2 (mod 3)`
    gives `a + 2 ≡ 4 ≡ 1 (mod 3)`. -/
theorem tieFreeV_cover_mod3 (a : ℕ) (ha : 1 ≤ a) (ha2 : (a : ZMod 3) = 2) :
    ∀ r : ZMod 3, ∃ k : ℕ, k ≤ 2 * a ∧ (tieFreeVOffset a k : ZMod 3) = r := by
  intro r
  have h0 : (tieFreeVOffset a 0 : ZMod 3) = 0 := by
    rw [tieFreeV_s0 a]
    norm_num
  have h1 : (tieFreeVOffset a 1 : ZMod 3) = 2 := by
    rw [tieFreeV_s1 a ha]
    norm_num
  have h2a : (tieFreeVOffset a (2 * a) : ZMod 3) = 1 := by
    rw [tieFreeV_s2a a ha]
    push_cast
    rw [ha2]
    norm_num
    reduce_mod_char
  rcases zmod3_three_cover 0 r with h | h | h
  · refine ⟨0, by omega, ?_⟩
    rw [h0]
    exact h.symm
  · refine ⟨1, by omega, ?_⟩
    rw [h1]
    simpa using h.symm
  · refine ⟨2 * a, by omega, ?_⟩
    have hz : (0 : ZMod 3) + 4 = 1 := by reduce_mod_char
    rw [h2a, ← hz]
    exact h.symm

/-- (TieFreeVDeath, mod-3 cover) a template containing a tie-free V-run with
    arm length `a ≡ 2 (mod 3)` covers `Z/3Z`. -/
theorem tieFreeV_cover (S : ℕ → ℕ) (n a : ℕ) (ha : 1 ≤ a) (ha2 : (a : ZMod 3) = 2)
    (hV : HasTieFreeV S n a) : CoversMod S n 3 := by
  rcases hV with ⟨hfit, hS⟩
  intro r
  rcases tieFreeV_cover_mod3 a ha ha2 r with ⟨k, hk, hkr⟩
  refine ⟨k, ?_, ?_⟩
  · omega
  · rw [hS k (by omega)]
    exact hkr

/-- (TieFreeVDeath, mod-3) a template containing a tie-free V-run with arm
    length `a ≡ 2 (mod 3)` is not locally admissible at `q = 3`. -/
theorem tieFreeV_notLocallyAdmissible (S : ℕ → ℕ) (n a : ℕ) (ha : 1 ≤ a)
    (ha2 : (a : ZMod 3) = 2) (hV : HasTieFreeV S n a) : ¬ LocallyAdmissibleAt S n 3 := by
  intro hcov
  exact hcov (tieFreeV_cover S n a ha ha2 hV)

/-! ## 2. The tie of two gaps of value 2 dies mod 3 (three-peak certificate) -/

/-- Two adjacent gaps of value 2: `S (i+1) = S i + 2` and `S (i+2) = S (i+1) + 2`. -/
def HasTieTwo (S : ℕ → ℕ) (i : ℕ) : Prop :=
  S (i + 1) = S i + 2 ∧ S (i + 2) = S (i + 1) + 2

/-- (MultiPeakVDeath, three-peak certificate) a tie of two gaps of value 2 has
    its three surrounding offsets `{c, c+2, c+4} = Z/3Z` — the same
    `zmod3_three_cover` mechanism as `centralTieValley_cover_mod3`.  The
    three-peak mountain range always contains such a tie (the last descending
    gap of value 2 followed by the central valley gap `V = 2`). -/
theorem tieTwo_cover_mod3 (S : ℕ → ℕ) (n i : ℕ) (hfit : i + 2 < n)
    (hT : HasTieTwo S i) : CoversMod S n 3 := by
  rcases hT with ⟨hg1, hg2⟩
  let c : ZMod 3 := S i
  have hc1 : (S (i + 1) : ZMod 3) = c + 2 := by
    rw [hg1]
    push_cast
    rfl
  have hc2 : (S (i + 2) : ZMod 3) = c + 4 := by
    rw [hg2]
    push_cast
    rw [hc1]
    ring
  intro r
  rcases zmod3_three_cover c r with h | h | h
  · refine ⟨i, by omega, ?_⟩
    simpa [c] using h.symm
  · refine ⟨i + 1, by omega, ?_⟩
    simpa [hc1] using h.symm
  · refine ⟨i + 2, by omega, ?_⟩
    simpa [hc2] using h.symm

/-- (MultiPeakVDeath, three-peak) a template containing a tie of two gaps of
    value 2 is not locally admissible at `q = 3`. -/
theorem tieTwo_notLocallyAdmissible (S : ℕ → ℕ) (n i : ℕ) (hfit : i + 2 < n)
    (hT : HasTieTwo S i) : ¬ LocallyAdmissibleAt S n 3 := by
  intro hcov
  exact hcov (tieTwo_cover_mod3 S n i hfit hT)

end KnapsackVCert
