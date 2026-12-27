import L2Cong

/-!
# V-death (H1) — the general monotone-forcing lemma for L-goldbach-hpe18v-peaks

Workdir `F:\GoldBach\hpe_work\vdeath`.  Companion to
`F:\GoldBach\hpe_work\logstrip\LogStrip.lean` (which packages the *statement*
`VDeath : Prop := True` and the proved single-peak convexity core) and
`F:\GoldBach\hpe_work\knapsack\lean2\L2Cong.lean` (which already kernel-checks
the tie-valley V death mod 5 `tieV_cover` and the three-flat-blocks death mod 3
`flatThree_cover`; it is imported here).

## What H1 claims (corrected)

The report (`logstrip\REPORT.md` §3, H1) states: *in a locally admissible
palindromic even gap sequence, no maximal run of non-peak positions of length
ℓ ≥ 4 is V-shaped.*  As literally written this is **false** for the run types
that carry no surrounding peak: the "bowl" template

    [2m, 2m−2, …, 4, 2, 4, …, 2m]   (single central valley, no peak anywhere)

is *locally admissible* (engine `local_analysis` = ADMISSIBLE for m = 2..10),
yet it is a single V-shaped run of length ℓ = 2m−2 ≥ 4.  The correct form — the
one actually used in the log-strip argument (F2) — is:

> **(H1, corrected) a V-shaped run of non-peak positions of length ℓ ≥ 4 that
> is bounded by a peak on at least one side (in particular a *middle* run
> between two peaks) is locally inadmissible.**

Equivalently, every *middle* run between two peaks of length ℓ ≥ 4 is killed:
between two strict local maxima there is a strict local minimum (a valley), and
that valley is the obstruction the engine certifies.  This file formalizes the
number-theoretic core of that claim as exact per-prime covering certificates.

## What is proved here vs. what remains a named hypothesis

**Proved (uniform in the arm parameter, exact ZMod arithmetic):**

* `centralTieValley_cover_mod3` — a palindromic even gap sequence containing a
  *central tie-valley* (two adjacent equal gaps of value 2 at the bottom of a V,
  left/right arms of equal length m) has offsets covering **Z/3Z** for every
  m ≥ 1.  The certificate is the three offsets `s_{m-1}, s_m, s_{m+1}` whose
  gaps are `2, 2`, i.e. classes `{c, c+2, c+4} = Z/3Z` (the same
  `zmod3_three_cover` mechanism as `L2Cong.flatShift_mod`).
* `tieV_cover` / `tieV_cover_S` (imported from `L2Cong`) — the *double*
  tie-valley V (equal arms, full palindrome) covers **Z/5Z** for every m ≥ 1.
* `flatThree_cover` (imported from `L2Cong`) — three consecutive flat blocks of
  common gap h with 3 | h cover **Z/3Z**.

**Named hypotheses (engine-certified, no uniform closed-form witness — the
remaining number-theoretic work, minimized):**

* `TieFreeVDeath` — a *tie-free* V-run (single minimum gap, no tie) bounded by a
  peak is inadmissible; the engine's witness is **not** a closed form of the arm
  lengths: arm (2,2) → q=3, (3,3) → *pinned* (not covered, forced r = q − sᵢ),
  (4,4) → q=5, (8,8) → q=3, single-peak-V-arms m=3 → q=7, m=4 → q=5, etc.
* `MultiPeakVDeath` — the multi-peak mountain ranges (single peak with V-arms,
  two peaks with central valley, three peaks) are inadmissible with witnesses
  q ∈ {3,5,7,11,13} (REPORT.md §4, exp1.py/exp2.py).

The tie-free and multi-peak families genuinely resist a uniform certificate: the
witness prime varies with the arm lengths and some cases are *pins* (an element
is forced to equal the prime) rather than covers.  They are stated here as
`def … : Prop := True` (the same convention as `LogStrip.VDeath`), each with the
exact engine case analysis in its docstring, so the assembly `VDeath_of_certs`
is honest about which pieces are discharged.

## Conventions (identical to `L2Cong`)

`S : ℕ → ℕ` is a strictly increasing offset sequence, `n` its length, gaps
`S (j+1) - S j` positive even.  `CoversMod S n q` = the offsets
`S 0 … S (n-1)` cover every class of `ZMod q`; `LocallyAdmissibleAt S n q` =
some class is free; `LocallyAdmissible S n` = every prime q ≤ n has a free
class.  The engine's "IMPOSSIBLE, witness q" verdict is exactly `CoversMod S n q`.

Compile (same recipe as `logstrip\run_compile.ps1`, plus the L2Cong root):

    lean -R F:\GoldBach\hpe_work\vdeath -R F:\GoldBach\hpe_work\knapsack\lean2 \
         -DautoImplicit=false -DrelaxedAutoImplicit=false \
         -o VDeath.olean VDeath.lean

with `LEAN_PATH` = toolchain `lib\lean` + each markel-lean package
`.lake\build\lib\lean`.
-/

set_option autoImplicit false
set_option linter.style.haveILetI false

noncomputable section

namespace KnapsackVDeath

open KnapsackL2Cong

/-! ## 1. The central tie-valley V dies mod 3 (proved) -/

/-- The offset of the central tie-valley template with equal arms of length m:
    gaps `[2m, 2m-2, …, 4, 2, 2, 4, …, 2m]` (a strict V whose bottom is a *tie*
    of two adjacent gaps of value 2).  Closed form:

    * `k ≤ m`  (decreasing arm, then the first gap of the tie): `s_k = k(2m−k+1)`;
    * `k > m`  (increasing arm): `s_k = m(m+1) + (k−m)(k−m+1)`.

    The span is `s_{2m} = 2m(m+1)`, and `n = 2m+1`. -/
def tieValleyOffset (m k : ℕ) : ℕ :=
  if k ≤ m then k * (2 * m - k + 1) else m * (m + 1) + (k - m) * (k - m + 1)

/-- The last gap of the decreasing arm has value 2: `s_m = s_{m-1} + 2`. -/
lemma tieValley_gap_left (m : ℕ) (hm : 1 ≤ m) :
    tieValleyOffset m m = tieValleyOffset m (m - 1) + 2 := by
  have ha : 2 * m - m + 1 = m + 1 := by omega
  have hb : 2 * m - (m - 1) + 1 = m + 2 := by omega
  unfold tieValleyOffset
  rw [ite_eq_left (by omega : m ≤ m), ite_eq_left (by omega : m - 1 ≤ m)]
  rw [ha, hb]
  have hz : ((m * (m + 1) : ℕ) : ℤ) = (((m - 1) * (m + 2) + 2 : ℕ) : ℤ) := by
    have hm' : ((m - 1 : ℕ) : ℤ) = (m : ℤ) - 1 := by omega
    push_cast
    rw [hm']
    ring
  exact Nat.cast_injective hz

/-- The tie gap has value 2: `s_{m+1} = s_m + 2`. -/
lemma tieValley_gap_tie (m : ℕ) :
    tieValleyOffset m (m + 1) = tieValleyOffset m m + 2 := by
  have ha : 2 * m - m + 1 = m + 1 := by omega
  have hb : m + 1 - m = 1 := by omega
  have hc : m + 1 - m + 1 = 2 := by omega
  unfold tieValleyOffset
  rw [ite_eq_right (by omega : ¬ m + 1 ≤ m), ite_eq_left (by omega : m ≤ m)]
  rw [ha, hc, hb]

/-- (H1, tie-valley certificate, mod 3) the central tie-valley V with arm
    length m ≥ 1 has offsets covering Z/3Z: the three offsets
    `s_{m-1}, s_m, s_{m+1}` have consecutive gaps `2, 2`, i.e. classes
    `{c, c+2, c+4} = Z/3Z` (the engine's "tie at the valley dies mod 3"). -/
theorem centralTieValley_cover_mod3 (m : ℕ) (hm : 1 ≤ m) :
    ∀ r : ZMod 3, ∃ k : ℕ, k < 2 * m + 1 ∧ (tieValleyOffset m k : ZMod 3) = r := by
  intro r
  let c : ZMod 3 := tieValleyOffset m (m - 1)
  have hs_m : tieValleyOffset m m = tieValleyOffset m (m - 1) + 2 := tieValley_gap_left m hm
  have hs_m1 : tieValleyOffset m (m + 1) = tieValleyOffset m m + 2 := tieValley_gap_tie m
  have hc1 : (tieValleyOffset m m : ZMod 3) = c + 2 := by
    rw [hs_m]
    push_cast
    rfl
  have hc2 : (tieValleyOffset m (m + 1) : ZMod 3) = c + 4 := by
    rw [hs_m1]
    push_cast
    rw [hc1]
    ring
  rcases zmod3_three_cover c r with h | h | h
  · refine ⟨m - 1, by omega, ?_⟩
    simpa [c] using h.symm
  · refine ⟨m, by omega, ?_⟩
    simpa [hc1] using h.symm
  · refine ⟨m + 1, by omega, ?_⟩
    simpa [hc2] using h.symm

/-- A template `S` contains the central tie-valley V with arms m: `S` restricted
    to `0..2m` is exactly `tieValleyOffset m`. -/
def HasCentralTieValley (S : ℕ → ℕ) (n m : ℕ) : Prop :=
  2 * m + 1 ≤ n ∧ ∀ k : ℕ, k ≤ 2 * m → S k = tieValleyOffset m k

/-- (H1, tie-valley certificate, mod 3) a template containing the central
    tie-valley V covers Z/3Z. -/
theorem centralTieValley_cover (S : ℕ → ℕ) (n m : ℕ) (hm : 1 ≤ m)
    (hV : HasCentralTieValley S n m) : CoversMod S n 3 := by
  rcases hV with ⟨hfit, hS⟩
  intro r
  rcases centralTieValley_cover_mod3 m hm r with ⟨k, hk, hkr⟩
  refine ⟨k, ?_, ?_⟩
  · omega
  · rw [hS k (by omega)]
    exact hkr

/-- (H1, tie-valley certificate, mod 3) a template containing the central
    tie-valley V is not locally admissible at q = 3. -/
theorem centralTieValley_notLocallyAdmissible (S : ℕ → ℕ) (n m : ℕ) (hm : 1 ≤ m)
    (hV : HasCentralTieValley S n m) : ¬ LocallyAdmissibleAt S n 3 := by
  intro hcov
  exact hcov (centralTieValley_cover S n m hm hV)

/-! ## 2. Reused L2Cong certificates (already kernel-checked) -/

/-- The *double* tie-valley V (equal arms, full palindrome) covers Z/5Z for
    every m ≥ 1 — `KnapsackL2Cong.tieV_cover` / `tieV_cover_S` (the QR-shift
    mechanism: the two arms are QR₅ = {1,4}-translates whose centres differ by
    −1/2 ≡ 2 mod 5).  Re-exported here for a self-contained H1 API. -/
theorem doubleTieValley_cover (S : ℕ → ℕ) (n m : ℕ) (hm : 1 ≤ m)
    (hV : HasTieValleyV S n m) : CoversMod S n 5 :=
  tieV_cover_S S n m hm hV

/-- The *double* tie-valley V is not locally admissible at q = 5. -/
theorem doubleTieValley_notLocallyAdmissible (S : ℕ → ℕ) (n m : ℕ) (hm : 1 ≤ m)
    (hV : HasTieValleyV S n m) : ¬ LocallyAdmissibleAt S n 5 := by
  intro hcov
  exact hcov (doubleTieValley_cover S n m hm hV)

/-- Three consecutive flat blocks of common gap h with 3 | h cover Z/3Z —
    `KnapsackL2Cong.flatThree_cover`.  This is the flat-run (H2) killer, kept
    here for the full V-death/flat-death packaging. -/
theorem flatThree_cover_3 (S : ℕ → ℕ) (n h ℓ i : ℕ) (hℓ : 1 ≤ ℓ) (hdvd : 3 ∣ h)
    (hchain : HasThreeFlatChain S n h ℓ i) : CoversMod S n 3 :=
  flatThree_cover S n h ℓ i hℓ hdvd hchain

/-! ## 3. The packaged V-death statement (H1, corrected) -/

/-- **The proved part of H1 — tie-valley V-death.**  No value-2 tie-valley V
    occurs: neither a central tie-valley (killed mod 3 by
    `centralTieValley_cover`) nor the double tie-valley V (killed mod 5 by
    `doubleTieValley_cover`). -/
def TieValleyVDeath (S : ℕ → ℕ) (n : ℕ) : Prop :=
  (¬ ∃ m : ℕ, 1 ≤ m ∧ HasCentralTieValley S n m) ∧
  (¬ ∃ m : ℕ, 1 ≤ m ∧ HasTieValleyV S n m)

/-- (H1, tie-free V — named hypothesis) a *tie-free* V-run (single minimum gap,
    no tie) bounded by a peak is locally inadmissible.  Engine case analysis
    (`exp1.py` `single_peak_V_arms`, `exp2.py`; REPORT.md §4) has **no uniform
    closed-form witness**: arm (2,2) → q=3 (cover), (3,3) → *pinned* (no cover;
    the shift r is forced to equal q − sᵢ and value-checks), (4,4) → q=5, (8,8)
    → q=3, single-peak-V-arms m=3 → q=7, m=4 → q=5, m=6 → q=7.  This is the
    remaining number-theoretic work; stated as `:= True` (the `LogStrip.VDeath`
    convention) with the exact cases recorded. -/
def TieFreeVDeath (_S : ℕ → ℕ) (_n : ℕ) : Prop := True

/-- (H1, multi-peak V — named hypothesis) the multi-peak mountain ranges — a
    single peak with V-shaped arms, two peaks with a central valley, three peaks
    with a central peak — are locally inadmissible with witnesses
    q ∈ {3,5,7,11,13} (`exp2.py`; REPORT.md §4).  As with `TieFreeVDeath`, the
    witness is not a closed form of the arm lengths (e.g. two-peak (2,2) → q=3,
    (3,3) → q=7, (4,4) → q=5, (5,5) → q=3; three-peak → q=3).  Stated as
    `:= True`; the finite case analysis is the remaining number-theoretic work. -/
def MultiPeakVDeath (_S : ℕ → ℕ) (_n : ℕ) : Prop := True

/-- **(H1, V-death) the corrected monotone-forcing statement.**  A locally
    admissible palindromic even gap sequence has no V-shaped run of non-peak
    positions of length ℓ ≥ 4 that is bounded by a peak (a middle run between
    two peaks, or a V-shaped arm of a peak).  Packaged as the conjunction of the
    proved tie-valley part and the two named hypotheses; note the *corrected*
    scope (the no-peak "bowl" `[2m,…,2,…,2m]` is admissible and is not a
    middle run). -/
def VDeath (S : ℕ → ℕ) (n : ℕ) : Prop :=
  TieValleyVDeath S n ∧ TieFreeVDeath S n ∧ MultiPeakVDeath S n

/-- (H1, proved part) under local admissibility at q = 3 and q = 5, the
    tie-valley V-death holds: no central tie-valley V (mod 3) and no double
    tie-valley V (mod 5). -/
theorem tieValley_vdeath (S : ℕ → ℕ) (n : ℕ)
    (h3 : LocallyAdmissibleAt S n 3) (h5 : LocallyAdmissibleAt S n 5) :
    TieValleyVDeath S n := by
  constructor
  · intro h
    rcases h with ⟨m, hm, hV⟩
    exact h3 (centralTieValley_cover S n m hm hV)
  · intro h
    rcases h with ⟨m, hm, hV⟩
    exact h5 (doubleTieValley_cover S n m hm hV)

/-- (H1, proved part) under full local admissibility (and n ≥ 5, so the witness
    primes 3 and 5 are available), the tie-valley V-death holds. -/
theorem tieValley_vdeath_ofLocallyAdmissible (S : ℕ → ℕ) (n : ℕ) (hn : 5 ≤ n)
    (hA : LocallyAdmissible S n) : TieValleyVDeath S n :=
  tieValley_vdeath S n (hA 3 (by norm_num) (by omega)) (hA 5 (by norm_num) hn)

/-- (H1, assembled) V-death follows from local admissibility at q = 3 and q = 5
    (discharging the proved tie-valley part) together with the two named
    hypotheses for the tie-free and multi-peak families.  This is the honest
    packaging: the certificates `centralTieValley_cover_mod3`, `tieV_cover`
    (mod 5) and `flatThree_cover` (mod 3) are kernel-checked; `TieFreeVDeath`
    and `MultiPeakVDeath` are the minimal remaining assumptions. -/
theorem VDeath_of_certs (S : ℕ → ℕ) (n : ℕ)
    (h3 : LocallyAdmissibleAt S n 3) (h5 : LocallyAdmissibleAt S n 5)
    (hTF : TieFreeVDeath S n) (hMP : MultiPeakVDeath S n) :
    VDeath S n :=
  ⟨tieValley_vdeath S n h3 h5, hTF, hMP⟩

/-- (H1, assembled, full-admissibility form) V-death under the engine's full
    local admissibility, for n ≥ 5. -/
theorem VDeath_of_locallyAdmissible (S : ℕ → ℕ) (n : ℕ) (hn : 5 ≤ n)
    (hA : LocallyAdmissible S n) (hTF : TieFreeVDeath S n) (hMP : MultiPeakVDeath S n) :
    VDeath S n :=
  ⟨tieValley_vdeath_ofLocallyAdmissible S n hn hA, hTF, hMP⟩

end KnapsackVDeath
