import Mathlib

/-!
# prove_c: exact one-round reductions for L-goldbach-hpe18v-peaks (U/L)

Matches REPORT.md (F:\GoldBach\hpe_work\prove_b) with exact constants.

Convention (n = number of elements, as in the report):
  gaps g_0 .. g_{n-2}  (a `List ℕ` of length n-1);
  interior gap positions p ∈ [1, n-3] (1-based), so there are n-3 of them;
  a *strict peak* at p iff g(p-1) < g(p) ∧ g(p+1) < g(p).
  m = # peaks; b = # pairs of peaks at distance 2 (= alternating 5-gap windows);
  c = # components of the peak set under adjacency i ~ i+2;
  R, E, lam from maximal runs of consecutive non-peak interior positions:
    R = # runs, E = Σ (ℓ-3)₊, lam = Σ_{ℓ≤2} (3-ℓ).

Theorems (exact, no sorry/admit/axiom):
  U1 m = c + b
  U2 c ≤ (n-4)/3 + 1          (also 3·c ≤ n-1)
  U3 5m > 2n ↔ 5b > 2n - 5c   (ℤ; this is exactly b > 2n/5 - c)
  U3q the ℚ rendering (2n/5 - c < b)
  U4 15b ≤ n → 5m ≤ 2n        (sufficient b ≤ n/15)
  U5 2n < 5m → n/15 + 1 ≤ b   (failure, integer floor)
  U6 2n < 5m → 1 ≤ b          (CorU)
  L1 n - 3 - m = 3R + E - lam
  L2 5m < n ↔ 4n - 15 < 5(3R + E - lam)   (ℤ; exactly 3R+E-lam > 4n/5 - 3)
  L2q the ℚ rendering
  L3 5E + 30 ≤ n → n ≤ 5m    (sufficient E ≤ n/5 - 6)
  L4 5m < n → n < 5E + 30    (failure E > n/5 - 6)

All statements are pure combinatorics over an arbitrary gap list
`g : List ℕ`; no arithmetic hypotheses on the gaps are needed.  The interface
to an index-parametrized strictly increasing S : ℕ → ℕ is in the last section.

Compile with
  lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false PeakReductions.lean
(or the bundled run_compile.ps1).  Then `#print axioms` on the main theorems:
expected none for the ℕ/ℤ statements; the ℚ statements may transitively list
`Quot.sound` / `propext` from Mathlib's rational field (Rat is a quotient).
-/

set_option autoImplicit false

namespace PeakReduce

/-! ## Part A: components of a set of peak positions -/

/-- Component partition of a strictly increasing list of peak positions
(0-based): peaks at distance exactly 2 are linked; the output is the list of
components `(start position, size)`. -/
def comps : List ℕ → List (ℕ × ℕ)
  | [] => []
  | [p] => [(p, 1)]
  | p :: q :: rest =>
      if q = p + 2 then
        match comps (q :: rest) with
        | (_, s) :: t => (p, s + 1) :: t
        | [] => [(p, 2)]
      else
        match comps (q :: rest) with
        | (r, s) :: t => (p, 1) :: (r, s) :: t
        | [] => [(p, 1)]

/-- number of peak components -/
def cOf (P : List ℕ) : ℕ := (comps P).length

/-- Σ s over components (number of peaks) -/
def sumSizes : List (ℕ × ℕ) → ℕ
  | [] => 0
  | (_, s) :: t => s + sumSizes t

/-- Σ (s - 1) over components (number of pairs of peaks at distance 2) -/
def sumPred : List (ℕ × ℕ) → ℕ
  | [] => 0
  | (_, s) :: t => (s - 1) + sumPred t

/-- number of alternating 5-gap windows -/
def bOf (P : List ℕ) : ℕ := sumPred (comps P)

/-- the head of `comps (q :: rest)` always starts at `q` -/
lemma comps_head_start {q : ℕ} {rest : List ℕ} :
    ∃ s t, comps (q :: rest) = (q, s) :: t := by
  cases rest with
  | nil => refine ⟨1, [], rfl⟩
  | cons r rs =>
      by_cases h : r = q + 2
      · cases hc : comps (r :: rs) with
        | nil =>
            subst r
            refine ⟨2, [], ?_⟩
            simp [comps, hc]
        | cons pr t =>
            subst r
            refine ⟨pr.2 + 1, t, ?_⟩
            simp [comps, hc]
      · cases hc : comps (r :: rs) with
        | nil => refine ⟨1, [], ?_⟩; simp [comps, h, hc]
        | cons pr t => refine ⟨1, pr :: t, ?_⟩; simp [comps, h, hc]

/-- merging case of `comps`: p linked to p+2 -/
lemma comps_eq_merge {p s : ℕ} {t : List (ℕ × ℕ)} {rest : List ℕ}
    (hc : comps ((p + 2) :: rest) = (p + 2, s) :: t) :
    comps (p :: (p + 2) :: rest) = (p, s + 1) :: t := by
  change (if (p + 2) = p + 2 then
      (match comps ((p + 2) :: rest) with
      | (r, s) :: t => (p, s + 1) :: t
      | [] => [(p, 2)])
    else
      (match comps ((p + 2) :: rest) with
      | (r, s) :: t => (p, 1) :: (r, s) :: t
      | [] => [(p, 1)]))
    = (p, s + 1) :: t
  simp [hc]

/-- separating case of `comps`: p not linked to q -/
lemma comps_eq_sep {p q s : ℕ} {t : List (ℕ × ℕ)} {rest : List ℕ}
    (h : q ≠ p + 2) (hc : comps (q :: rest) = (q, s) :: t) :
    comps (p :: q :: rest) = (p, 1) :: (q, s) :: t := by
  change (if q = p + 2 then
      (match comps (q :: rest) with
      | (r, s) :: t => (p, s + 1) :: t
      | [] => [(p, 2)])
    else
      (match comps (q :: rest) with
      | (r, s) :: t => (p, 1) :: (r, s) :: t
      | [] => [(p, 1)]))
    = (p, 1) :: (q, s) :: t
  simp [h, hc]

/-- every component has size at least 1 -/
lemma comps_sizes_pos (P : List ℕ) : ∀ pr, pr ∈ comps P → 1 ≤ pr.2 := by
  induction P with
  | nil => intro pr h; simp [comps] at h
  | cons p Ps ih =>
      cases Ps with
      | nil => intro pr h; simp [comps] at h; simp [h]
      | cons q rest =>
          intro pr h
          by_cases hq : q = p + 2
          · subst q
            rcases comps_head_start (q := p + 2) (rest := rest) with ⟨s, t, hc⟩
            have hc' : comps (p :: (p + 2) :: rest) = (p, s + 1) :: t := comps_eq_merge hc
            rw [hc'] at h
            cases h with
            | head _ => simp
            | tail _ h2 =>
                exact ih pr (by simpa only [hc] using List.mem_cons_of_mem (p + 2, s) h2)
          · rcases comps_head_start (q := q) (rest := rest) with ⟨s, t, hc⟩
            have hc' : comps (p :: q :: rest) = (p, 1) :: (q, s) :: t :=
              comps_eq_sep (by omega : q ≠ p + 2) hc
            rw [hc'] at h
            cases h with
            | head _ => simp
            | tail _ h2 =>
                exact ih pr (by rw [hc]; exact h2)

/-- Σ s over the component list equals the number of peaks -/
lemma sumSizes_comps (P : List ℕ) : sumSizes (comps P) = P.length := by
  induction P with
  | nil => rfl
  | cons p Ps ih =>
      cases Ps with
      | nil => simp [comps, sumSizes]
      | cons q rest =>
          by_cases h : q = p + 2
          · subst q
            rcases comps_head_start (q := p + 2) (rest := rest) with ⟨s, t, hc⟩
            have hc' : comps (p :: (p + 2) :: rest) = (p, s + 1) :: t := comps_eq_merge hc
            rw [hc']
            simp only [sumSizes, List.length_cons]
            rw [hc] at ih
            simp [sumSizes, List.length_cons] at ih
            omega
          · rcases comps_head_start (q := q) (rest := rest) with ⟨s, t, hc⟩
            have hc' : comps (p :: q :: rest) = (p, 1) :: (q, s) :: t :=
              comps_eq_sep (by omega : q ≠ p + 2) hc
            rw [hc']
            simp only [sumSizes, List.length_cons]
            rw [hc] at ih
            simp [sumSizes, List.length_cons] at ih
            omega

/-- Σ s = length + Σ(s-1) when all sizes are ≥ 1 -/
lemma sumSizes_eq_length_add_sumPred (L : List (ℕ × ℕ)) (h : ∀ pr, pr ∈ L → 1 ≤ pr.2) :
    sumSizes L = L.length + sumPred L := by
  induction L with
  | nil => rfl
  | cons pr t ih =>
      have ht : ∀ pr', pr' ∈ t → 1 ≤ pr'.2 := by
        intro pr' hp
        exact h pr' (List.mem_cons_of_mem pr hp)
      rw [sumSizes, sumPred, List.length_cons, ih ht]
      have hpr : 1 ≤ pr.2 := h pr (by simp)
      omega

/-- U1: m = c + b -/
theorem m_eq_c_add_b (P : List ℕ) : P.length = cOf P + bOf P := by
  unfold cOf bOf
  have hsum : sumSizes (comps P) = P.length := sumSizes_comps P
  have hsplit : sumSizes (comps P) = (comps P).length + sumPred (comps P) :=
    sumSizes_eq_length_add_sumPred (comps P) (comps_sizes_pos P)
  rw [← hsum, hsplit]

/-- consecutive peak positions are at distance ≥ 2 (strict peaks never adjacent) -/
def gapsAtLeast2 : List ℕ → Prop
  | [] => True
  | [_] => True
  | p :: q :: rest => p + 2 ≤ q ∧ gapsAtLeast2 (q :: rest)

/-- 3·c ≤ N - p + 3 for a nonempty peak list starting at p with all peaks ≤ N -/
lemma cOf_bound_pos (p : ℕ) (rest : List ℕ) (N : ℕ)
    (hgap : gapsAtLeast2 (p :: rest)) (hb : ∀ q, q ∈ p :: rest → q ≤ N) :
    3 * cOf (p :: rest) ≤ N - p + 3 := by
  induction rest generalizing p N with
  | nil =>
      simp [cOf, comps]
  | cons q r ih =>
      have hgap1 : p + 2 ≤ q := by
        unfold gapsAtLeast2 at hgap
        exact hgap.1
      by_cases h : q = p + 2
      · have hc : cOf (p :: q :: r) = cOf (q :: r) := by
          rcases comps_head_start (q := q) (rest := r) with ⟨s, t, hh⟩
          rw [h] at hh
          simp [cOf, comps, h, hh, List.length_cons]
        rw [hc]
        have hpN : p ≤ N := hb p (by simp)
        have hqN : q ≤ N := hb q (by simp)
        exact le_trans
          (ih q N hgap.2 (by intro s hs; exact hb s (List.mem_cons_of_mem p hs)))
          (by omega)
      · have hc : cOf (p :: q :: r) = 1 + cOf (q :: r) := by
          rcases comps_head_start (q := q) (rest := r) with ⟨s, t, hh⟩
          simp [cOf, comps, h, hh, List.length_cons]
          omega
        rw [hc]
        have hpN : p ≤ N := hb p (by simp)
        have hqN : q ≤ N := hb q (by simp)
        have ih' : 3 * cOf (q :: r) ≤ N - q + 3 :=
          ih q N hgap.2 (by intro s hs; exact hb s (List.mem_cons_of_mem p hs))
        omega

/-- U2 (ℕ form): 3·c ≤ N + 3, i.e. with N = n-4: 3·c ≤ n - 1 -/
lemma c_bound {P : List ℕ} {N : ℕ} (hgap : gapsAtLeast2 P) (hb : ∀ q, q ∈ P → q ≤ N) :
    3 * cOf P ≤ N + 3 := by
  cases P with
  | nil => simp [cOf, comps]
  | cons p rest =>
      exact le_trans (cOf_bound_pos p rest N hgap hb) (by omega)

/-- U2: c ≤ (n-4)/3 + 1 (integer floor) -/
lemma c_bound_div {P : List ℕ} {n : ℕ} (hgap : gapsAtLeast2 P) (hb : ∀ q, q ∈ P → q ≤ n - 4) :
    cOf P ≤ (n - 4) / 3 + 1 := by
  have h3 : 3 * cOf P ≤ n - 4 + 3 := c_bound hgap hb
  by_cases hc : cOf P = 0
  · simp [hc]
  · have hcm : cOf P - 1 < cOf P := Nat.sub_one_lt hc
    have hd : 3 * (cOf P - 1) ≤ n - 4 := by omega
    have hq0 : 3 * (cOf P - 1) / 3 ≤ (n - 4) / 3 := Nat.div_le_div_right hd
    have hdiv : 3 * (cOf P - 1) / 3 = cOf P - 1 := by
      simp
    have hq : cOf P - 1 ≤ (n - 4) / 3 := by
      simpa [hdiv] using hq0
    omega

/-! ## Part B: non-peak runs -/

/-- number of true entries -/
def countTrue : List Bool → ℕ
  | [] => 0
  | b :: bs => (if b then 1 else 0) + countTrue bs

/-- number of false entries -/
def countFalse : List Bool → ℕ
  | [] => 0
  | b :: bs => (if b then 0 else 1) + countFalse bs

/-- state of the run scanner: completed runs (R,E,lam) plus the open run `cur` -/
structure RunState where
  R : ℕ
  E : ℕ
  L : ℕ
  cur : ℕ

/-- closing a run of length ℓ: R + 1; E + (ℓ-3)₊ ; lam + (3-ℓ) for ℓ ≤ 2 -/
def closeRun (R E L : ℕ) (ℓ : ℕ) : ℕ × ℕ × ℕ :=
  if ℓ = 0 then (R, E, L)
  else if ℓ ≤ 2 then (R + 1, E, L + (3 - ℓ))
  else if ℓ = 3 then (R + 1, E, L)
  else (R + 1, E + (ℓ - 3), L)

/-- one scan step -/
def runStep (x : Bool) (s : RunState) : RunState :=
  if x then
    let (R', E', L') := closeRun s.R s.E s.L s.cur
    { R := R', E := E', L := L', cur := 0 }
  else
    { s with cur := s.cur + 1 }

/-- full scan, closing the final run at the end -/
def runsAux : RunState → List Bool → RunState
  | s, [] =>
      let (R', E', L') := closeRun s.R s.E s.L s.cur
      { R := R', E := E', L := L', cur := 0 }
  | s, x :: xs => runsAux (runStep x s) xs

def runInit : RunState := { R := 0, E := 0, L := 0, cur := 0 }

def ROf (l : List Bool) : ℕ := (runsAux runInit l).R
def EOf (l : List Bool) : ℕ := (runsAux runInit l).E
def lamOf (l : List Bool) : ℕ := (runsAux runInit l).L

/-- closing a run of length ℓ adds exactly ℓ to the weighted sum 3R + E - L -/
lemma closeRun_weight (R E L ℓ : ℕ) (h : L ≤ 3 * R + E) :
    (let (R', E', L') := closeRun R E L ℓ; 3 * R' + E' - L') = 3 * R + E - L + ℓ := by
  by_cases h0 : ℓ = 0
  · subst ℓ
    norm_num [closeRun]
  · by_cases h2 : ℓ ≤ 2
    · have hℓ : ℓ = 1 ∨ ℓ = 2 := by omega
      rcases hℓ with hl1 | hl2
      · subst ℓ
        norm_num [closeRun]
        rw [Nat.mul_add, Nat.mul_one]
        omega
      · subst ℓ
        norm_num [closeRun]
        rw [Nat.mul_add, Nat.mul_one]
        omega
    · by_cases h3 : ℓ = 3
      · subst ℓ
        norm_num [closeRun]
        rw [Nat.mul_add, Nat.mul_one]
        omega
      · have hsub : (ℓ - 3) + 3 = ℓ := Nat.sub_add_cancel (by omega : 3 ≤ ℓ)
        norm_num [closeRun, h0, h2, h3]
        rw [Nat.mul_add, Nat.mul_one]
        rw [← hsub]
        omega

/-- closing a run preserves L ≤ 3R -/
lemma closeRun_lam_le {R E L ℓ : ℕ} (h : L ≤ 3 * R) :
    (let (R', _E', L') := closeRun R E L ℓ; L' ≤ 3 * R') := by
  by_cases h0 : ℓ = 0
  · subst ℓ
    norm_num [closeRun, h]
  · by_cases h2 : ℓ ≤ 2
    · have hℓ : ℓ = 1 ∨ ℓ = 2 := by omega
      rcases hℓ with hc1 | hc2
      · subst ℓ
        norm_num [closeRun]
        rw [Nat.mul_add, Nat.mul_one]
        omega
      · subst ℓ
        norm_num [closeRun]
        rw [Nat.mul_add, Nat.mul_one]
        omega
    · by_cases h3 : ℓ = 3
      · subst ℓ
        norm_num [closeRun]
        rw [Nat.mul_add, Nat.mul_one]
        omega
      · norm_num [closeRun, h0, h2, h3]
        rw [Nat.mul_add, Nat.mul_one]
        omega

/-- closing a run raises R by at most 1 -/
lemma closeRun_R_le (R E L ℓ : ℕ) : (closeRun R E L ℓ).1 ≤ R + 1 := by
  by_cases h0 : ℓ = 0
  · subst ℓ
    norm_num [closeRun]
  · by_cases h2 : ℓ ≤ 2
    · have hℓ : ℓ = 1 ∨ ℓ = 2 := by omega
      rcases hℓ with hc1 | hc2
      · subst ℓ
        norm_num [closeRun]
      · subst ℓ
        norm_num [closeRun]
    · by_cases h3 : ℓ = 3
      · subst ℓ
        norm_num [closeRun]
      · norm_num [closeRun, h0, h2, h3]

/-- closing a run preserves the invariant L ≤ 3R + E -/
lemma closeRun_le_inv (R E L ℓ : ℕ) (h : L ≤ 3 * R + E) :
    (closeRun R E L ℓ).2.2 ≤ 3 * (closeRun R E L ℓ).1 + (closeRun R E L ℓ).2.1 := by
  by_cases h0 : ℓ = 0
  · subst ℓ
    norm_num [closeRun]
    omega
  · by_cases h2 : ℓ ≤ 2
    · have hℓ : ℓ = 1 ∨ ℓ = 2 := by omega
      rcases hℓ with hc1 | hc2
      · subst ℓ
        norm_num [closeRun]
        rw [Nat.mul_add, Nat.mul_one]
        omega
      · subst ℓ
        norm_num [closeRun]
        rw [Nat.mul_add, Nat.mul_one]
        omega
    · by_cases h3 : ℓ = 3
      · subst ℓ
        norm_num [closeRun]
        rw [Nat.mul_add, Nat.mul_one]
        omega
      · norm_num [closeRun, h0, h2, h3]
        rw [Nat.mul_add, Nat.mul_one]
        omega

lemma runStep_lam_le {x : Bool} {s : RunState} (h : s.L ≤ 3 * s.R) :
    (runStep x s).L ≤ 3 * (runStep x s).R := by
  by_cases hx : x
  · simp [runStep, hx]
    simpa using closeRun_lam_le h
  · simp [runStep, hx]
    exact h

/-- a scan step preserves the invariant L ≤ 3R + E -/
lemma runStep_le_inv {x : Bool} {s : RunState} (h : s.L ≤ 3 * s.R + s.E) :
    (runStep x s).L ≤ 3 * (runStep x s).R + (runStep x s).E := by
  by_cases hx : x
  · simp [runStep, hx]
    simpa using closeRun_le_inv s.R s.E s.L s.cur h
  · simp [runStep, hx]
    exact h

/-- L ≤ 3R for all reachable states -/
lemma runsAux_lam_le (s : RunState) (l : List Bool) (h : s.L ≤ 3 * s.R) :
    (runsAux s l).L ≤ 3 * (runsAux s l).R := by
  induction l generalizing s with
  | nil => unfold runsAux; simpa using closeRun_lam_le h
  | cons x xs ih => unfold runsAux; exact ih (runStep x s) (runStep_lam_le h)

/-- a step at a peak raises R by at most 1 -/
lemma runStep_true_R_le (s : RunState) : (runStep true s).R ≤ s.R + 1 := by
  simpa [runStep] using closeRun_R_le s.R s.E s.L s.cur

/-- number of completed runs grows by at most one per peak -/
lemma runsAux_R_le (s : RunState) (l : List Bool) {K : ℕ} (h : s.R ≤ K) :
    (runsAux s l).R ≤ K + countTrue l + 1 := by
  induction l generalizing s K with
  | nil =>
      unfold runsAux
      exact le_trans (by simpa using closeRun_R_le s.R s.E s.L s.cur) (by omega)
  | cons x xs ih =>
      unfold runsAux
      by_cases hx : x
      · have hs : (runStep true s).R ≤ K + 1 := by
          exact le_trans (runStep_true_R_le s) (by omega)
        have hi := ih (s := runStep true s) (K := K + 1) hs
        simpa [countTrue, hx, Nat.add_assoc, Nat.add_left_comm, Nat.add_comm] using hi
      · have hs : (runStep false s).R ≤ K := by
          simpa [runStep, hx] using h
        have hi := ih (s := runStep false s) (K := K) hs
        simpa [countTrue, hx, Nat.add_assoc, Nat.add_left_comm, Nat.add_comm] using hi

/-- the exact invariant: 3R + E - L + cur = number of non-peaks processed -/
lemma runsAux_weight (s : RunState) (l : List Bool) (h : s.L ≤ 3 * s.R + s.E) :
    3 * (runsAux s l).R + (runsAux s l).E - (runsAux s l).L =
      3 * s.R + s.E - s.L + s.cur + countFalse l := by
  induction l generalizing s with
  | nil =>
      unfold runsAux
      have hc := closeRun_weight s.R s.E s.L s.cur h
      simpa [countFalse] using hc
  | cons x xs ih =>
      unfold runsAux
      have hs : (runStep x s).L ≤ 3 * (runStep x s).R + (runStep x s).E := runStep_le_inv h
      have hi := ih (s := runStep x s) hs
      rw [hi]
      by_cases hx : x
      · have hc := closeRun_weight s.R s.E s.L s.cur h
        simp [runStep, hx, countFalse, hc]
      · simp [runStep, hx, countFalse]
        omega

/-- countTrue l ≤ l.length -/
lemma countTrue_le_length (l : List Bool) : countTrue l ≤ l.length := by
  induction l with
  | nil => simp [countTrue]
  | cons b bs ih =>
      by_cases hb : b
      · simp [countTrue, hb, List.length_cons]
        omega
      · simp [countTrue, hb, List.length_cons]
        omega

/-- countFalse l = l.length - countTrue l -/
lemma countFalse_eq_length_sub_countTrue (l : List Bool) :
    countFalse l = l.length - countTrue l := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
      rw [countFalse, countTrue, List.length_cons, ih]
      by_cases hx : x = true
      · simp [hx]
        have hle : countTrue xs ≤ xs.length := countTrue_le_length xs
        omega
      · simp [hx]
        have hle : countTrue xs ≤ xs.length := countTrue_le_length xs
        rw [Nat.succ_sub hle]
        omega

/-- L1 (on the peak indicator list): len - m = 3R + E - lam -/
theorem run_identity_bool (l : List Bool) :
    l.length - countTrue l = 3 * ROf l + EOf l - lamOf l := by
  have hw := runsAux_weight runInit l (by decide)
  have hcf : countFalse l = l.length - countTrue l := countFalse_eq_length_sub_countTrue l
  rw [← hcf]
  simpa [ROf, EOf, lamOf, runInit] using hw.symm

/-! ## Part C: peaks derived from a gap list -/

/-- `noAdj l`: no two consecutive entries of a boolean list are both true -/
def noAdj : List Bool → Prop
  | [] => True
  | [_] => True
  | x :: y :: xs => (¬ x ∨ ¬ y) ∧ noAdj (y :: xs)

/-- the peak indicator list (length = g.length - 2 = n - 3):
    position j is a strict peak iff g(j) < g(j+1) ∧ g(j+2) < g(j+1) -/
def peaksBool : List ℕ → List Bool
  | _ :: _ :: [] | _ :: [] | [] => []
  | a :: b :: c :: rest => decide (a < b ∧ c < b) :: peaksBool (b :: c :: rest)

lemma peaksBool_length (g : List ℕ) : (peaksBool g).length = g.length - 2 := by
  induction g with
  | nil => rfl
  | cons a gs ih =>
      cases gs with
      | nil => rfl
      | cons b gs' =>
          cases gs' with
          | nil => rfl
          | cons c rest =>
              simp only [peaksBool, List.length_cons]
              have hi : (peaksBool (b :: c :: rest)).length = rest.length := by
                have h := ih
                simp only [List.length_cons] at h
                omega
              omega

lemma peaksBool_eq_nil_of_lt (g : List ℕ) (h : g.length < 3) : peaksBool g = [] := by
  match g with
  | [] => rfl
  | a :: gs =>
      match gs with
      | [] => rfl
      | b :: gs' =>
          match gs' with
          | [] => rfl
          | c :: rest =>
              simp [List.length_cons] at h
              omega

/-- no two adjacent entries of the peak indicator list are both true -/
lemma peaksBool_noAdj (g : List ℕ) : noAdj (peaksBool g) := by
  induction g with
  | nil => trivial
  | cons a gs ih =>
      cases gs with
      | nil => trivial
      | cons b gs' =>
          cases gs' with
          | nil => trivial
          | cons c rest =>
              cases rest with
              | nil => trivial
              | cons d more =>
                  unfold noAdj
                  constructor
                  · by_cases h1 : a < b ∧ c < b
                    · right
                      intro hs
                      have hbc : b < c ∧ d < c := by
                        simpa [peaksBool, decide_eq_true_eq] using hs
                      omega
                    · left
                      intro hh
                      have hh' : a < b ∧ c < b := by
                        simpa [peaksBool, decide_eq_true_eq] using hh
                      exact h1 hh'
                  · simpa [peaksBool] using ih

/-- 0-based peak positions of a boolean list (positions where the entry is true) -/
def peakPositionsAux (pos : ℕ) : List Bool → List ℕ
  | [] => []
  | b :: bs => if b then pos :: peakPositionsAux (pos + 1) bs else peakPositionsAux (pos + 1) bs

def peakPositions (l : List Bool) : List ℕ := peakPositionsAux 0 l

lemma peakPositionsAux_ge (pos : ℕ) (l : List Bool) :
    ∀ q, q ∈ peakPositionsAux pos l → pos ≤ q := by
  induction l generalizing pos with
  | nil => intro q h; simp [peakPositionsAux] at h
  | cons b bs ih =>
      intro q h
      by_cases hb : b <;> simp [peakPositionsAux, hb] at h
      · rcases h with h1 | h2
        · omega
        · have := ih (pos + 1) q h2
          omega
      · have := ih (pos + 1) q h
        omega

lemma peakPositionsAux_le (pos : ℕ) (l : List Bool) :
    ∀ q, q ∈ peakPositionsAux pos l → q < pos + l.length := by
  induction l generalizing pos with
  | nil => intro q h; simp [peakPositionsAux] at h
  | cons b bs ih =>
      intro q h
      by_cases hb : b <;> simp [peakPositionsAux, hb, List.length_cons] at h ⊢
      · rcases h with h1 | h2
        · omega
        · have := ih (pos + 1) q h2
          omega
      · have := ih (pos + 1) q h
        omega

/-- consecutive extracted peak positions are at distance ≥ 2 -/
lemma peakPositionsAux_gap (pos : ℕ) (l : List Bool) (h : noAdj l) :
    gapsAtLeast2 (peakPositionsAux pos l) := by
  induction l generalizing pos with
  | nil => simp [peakPositionsAux, gapsAtLeast2]
  | cons x xs ih =>
      cases xs with
      | nil => by_cases hx : x = true <;> simp [peakPositionsAux, gapsAtLeast2, hx]
      | cons y ys =>
          unfold noAdj at h
          by_cases hx : x
          · have hy : y = false := by
              cases h.1 with
              | inl hnx => exact False.elim (hnx hx)
              | inr hny => exact Bool.eq_false_iff.2 hny
            simp [peakPositionsAux, hx, hy]
            cases hc : peakPositionsAux (pos + 2) ys with
            | nil => simp [gapsAtLeast2]
            | cons q t =>
                simp [gapsAtLeast2]
                constructor
                · have hge := peakPositionsAux_ge (pos + 2) ys q
                    (by simp [hc])
                  omega
                · simpa [peakPositionsAux, hy, hc] using ih (pos + 1) h.2
          · simp [peakPositionsAux, hx]
            exact ih (pos + 1) h.2

/-- countTrue l = number of extracted peak positions -/
lemma countTrue_eq_len_peakPositionsAux (pos : ℕ) (l : List Bool) :
    countTrue l = (peakPositionsAux pos l).length := by
  induction l generalizing pos with
  | nil => rfl
  | cons b bs ih =>
      by_cases hb : b
      · simp [countTrue, peakPositionsAux, hb, ih (pos + 1)]
        omega
      · simp [countTrue, peakPositionsAux, hb, ih (pos + 1)]

lemma countTrue_eq_len_peakPositions (l : List Bool) :
    countTrue l = (peakPositions l).length := by
  unfold peakPositions
  exact countTrue_eq_len_peakPositionsAux 0 l

/-! ## Part D: the gaps-level theorems -/

def peakPositionsOf (g : List ℕ) : List ℕ := peakPositions (peaksBool g)

/-- number of elements n = g.length + 1 -/
def nOf (g : List ℕ) : ℕ := g.length + 1

def mOfGaps (g : List ℕ) : ℕ := (peakPositionsOf g).length
def cOfGaps (g : List ℕ) : ℕ := cOf (peakPositionsOf g)
def bOfGaps (g : List ℕ) : ℕ := bOf (peakPositionsOf g)
def ROfGaps (g : List ℕ) : ℕ := ROf (peaksBool g)
def EOfGaps (g : List ℕ) : ℕ := EOf (peaksBool g)
def lamOfGaps (g : List ℕ) : ℕ := lamOf (peaksBool g)

/-- U1: m = c + b -/
theorem upper_m_eq_c_add_b (g : List ℕ) : mOfGaps g = cOfGaps g + bOfGaps g := by
  simpa [mOfGaps, cOfGaps, bOfGaps] using m_eq_c_add_b (peakPositionsOf g)

/-- U2 (ℕ form): 3·c ≤ n - 1 -/
lemma cOfGaps_le3 (g : List ℕ) : 3 * cOfGaps g ≤ nOf g - 1 := by
  unfold cOfGaps nOf peakPositionsOf
  have hgap : gapsAtLeast2 (peakPositions (peaksBool g)) :=
    peakPositionsAux_gap 0 (peaksBool g) (peaksBool_noAdj g)
  have hle : ∀ q, q ∈ peakPositions (peaksBool g) → q ≤ g.length + 1 - 4 := by
    intro q hq
    have hqlt := peakPositionsAux_le 0 (peaksBool g) q hq
    have hlen := peaksBool_length g
    omega
  have hb := c_bound (P := peakPositions (peaksBool g)) (N := g.length + 1 - 4) hgap hle
  by_cases hlen : 3 ≤ g.length
  · omega
  · have hnil : peaksBool g = [] := peaksBool_eq_nil_of_lt g (by omega)
    simp [hnil, peakPositions, peakPositionsAux, cOf, comps]

/-- U2: c ≤ (n-4)/3 + 1 -/
theorem upper_c_bound (g : List ℕ) : cOfGaps g ≤ (nOf g - 4) / 3 + 1 := by
  unfold cOfGaps nOf
  refine c_bound_div (P := peakPositions (peaksBool g)) (n := g.length + 1) ?hgap ?hb
  · exact peakPositionsAux_gap 0 (peaksBool g) (peaksBool_noAdj g)
  · intro q hq
    have hlt := peakPositionsAux_le 0 (peaksBool g) q hq
    have hlen := peaksBool_length g
    omega

/-- U3 (exact ℤ form of 5m > 2n ↔ b > 2n/5 - c) -/
theorem upper_equiv_z (g : List ℕ) :
    (2 * nOf g < 5 * mOfGaps g) ↔
      (2 * (nOf g : ℤ) - 5 * (cOfGaps g : ℤ) < 5 * (bOfGaps g : ℤ)) := by
  have hm : mOfGaps g = cOfGaps g + bOfGaps g := upper_m_eq_c_add_b g
  constructor <;> intro h <;> omega

/-- U3q: the ℚ rendering 2n/5 - c < b -/
theorem upper_equiv_rat (g : List ℕ) :
    (2 * nOf g < 5 * mOfGaps g) ↔
      (2 * (nOf g : ℚ) / 5 - (cOfGaps g : ℚ) < (bOfGaps g : ℚ)) := by
  have hz := upper_equiv_z g
  rw [hz]
  constructor
  · intro h
    have hq : ((2 * (nOf g : ℤ) - 5 * (cOfGaps g : ℤ) : ℤ) : ℚ) <
        ((5 * (bOfGaps g : ℤ) : ℤ) : ℚ) := (Int.cast_lt).2 h
    rw [Int.cast_sub, Int.cast_mul] at hq
    norm_num at hq
    field_simp
    exact hq
  · intro h
    field_simp at h
    exact (Int.cast_lt).1 (by exact_mod_cast h)

/-- U4: b ≤ n/15 → 5m ≤ 2n (15·b ≤ n is the exact ℕ form of b ≤ n/15) -/
theorem upper_sufficient (g : List ℕ) :
    15 * bOfGaps g ≤ nOf g → 5 * mOfGaps g ≤ 2 * nOf g := by
  intro hb
  have hm : mOfGaps g = cOfGaps g + bOfGaps g := upper_m_eq_c_add_b g
  have hc : 3 * cOfGaps g ≤ nOf g - 1 := cOfGaps_le3 g
  have h15 : 15 * mOfGaps g ≤ 6 * nOf g := by omega
  have h3 : 3 * (5 * mOfGaps g) ≤ 3 * (2 * nOf g) := by omega
  exact Nat.le_of_mul_le_mul_left h3 (by norm_num : 0 < 3)

/-- U5 (integer form): 5m > 2n → n < 15b -/
theorem upper_failure_lt (g : List ℕ) :
    2 * nOf g < 5 * mOfGaps g → nOf g < 15 * bOfGaps g := by
  intro hf
  have hm : mOfGaps g = cOfGaps g + bOfGaps g := upper_m_eq_c_add_b g
  have hc : 3 * cOfGaps g ≤ nOf g - 1 := cOfGaps_le3 g
  omega

/-- U5 (failure form, integer floor): 5m > 2n → b ≥ n/15 + 1 -/
theorem upper_failure (g : List ℕ) :
    2 * nOf g < 5 * mOfGaps g → nOf g / 15 + 1 ≤ bOfGaps g := by
  intro hf
  have hlt : nOf g < 15 * bOfGaps g := upper_failure_lt g hf
  have hd : nOf g / 15 < bOfGaps g :=
    (Nat.div_lt_iff_lt_mul (by decide : 0 < 15)).mpr (by simpa [Nat.mul_comm] using hlt)
  omega

/-- U6 (CorU): 5m > 2n → b ≥ 1 -/
theorem corU (g : List ℕ) : 2 * nOf g < 5 * mOfGaps g → 1 ≤ bOfGaps g := by
  intro hf
  have hlt : nOf g < 15 * bOfGaps g := upper_failure_lt g hf
  omega

/-- L1: n - 3 - m = 3R + E - lam -/
theorem lower_identity (g : List ℕ) :
    nOf g - 3 - mOfGaps g = 3 * ROfGaps g + EOfGaps g - lamOfGaps g := by
  have hid := run_identity_bool (peaksBool g)
  have hlen := peaksBool_length g
  have hct : countTrue (peaksBool g) = mOfGaps g := by
    simpa [mOfGaps, peakPositionsOf, peakPositions] using
      countTrue_eq_len_peakPositions (peaksBool g)
  unfold nOf
  have hshift : g.length + 1 - 3 = g.length - 2 := by omega
  rw [hshift, ← hlen, ← hct]
  simpa [ROfGaps, EOfGaps, lamOfGaps] using hid

/-- lam ≤ 3R -/
lemma lamOfGaps_le (g : List ℕ) : lamOfGaps g ≤ 3 * ROfGaps g := by
  unfold lamOfGaps ROfGaps
  exact runsAux_lam_le runInit (peaksBool g) (by decide)

/-- R ≤ m + 1 -/
lemma ROfGaps_le_m (g : List ℕ) : ROfGaps g ≤ mOfGaps g + 1 := by
  have h := runsAux_R_le (s := runInit) (l := peaksBool g) (K := 0) (by decide)
  have hct : countTrue (peaksBool g) = (peakPositions (peaksBool g)).length :=
    countTrue_eq_len_peakPositions (peaksBool g)
  simpa [ROfGaps, ROf, mOfGaps, peakPositionsOf, hct] using h

/-- m ≤ n - 3 (number of peaks is at most the number of interior positions) -/
lemma mOfGaps_le_n_sub3 (g : List ℕ) : mOfGaps g ≤ nOf g - 3 := by
  have h1 := countTrue_le_length (peaksBool g)
  have h2 := countTrue_eq_len_peakPositions (peaksBool g)
  have h3 := peaksBool_length g
  unfold mOfGaps nOf peakPositionsOf
  omega

/-- either the exact ℤ bridge holds, or n is so small that n ≤ m + 2 -/
lemma lower_bridge (g : List ℕ) :
    (((3 * ROfGaps g + EOfGaps g - lamOfGaps g : ℕ) : ℤ) = (nOf g : ℤ) - 3 - (mOfGaps g : ℤ))
      ∨ (nOf g ≤ mOfGaps g + 2) := by
  have hid : nOf g - 3 - mOfGaps g = 3 * ROfGaps g + EOfGaps g - lamOfGaps g := lower_identity g
  have hm : mOfGaps g ≤ nOf g - 3 := mOfGaps_le_n_sub3 g
  by_cases hmle : 3 + mOfGaps g ≤ nOf g
  · left
    omega
  · right
    omega

/-- I7: E ≥ n - 4m - 6 -/
lemma lower_E_bound (g : List ℕ) : nOf g - 4 * mOfGaps g - 6 ≤ EOfGaps g := by
  have hid := lower_identity g
  have hlam : lamOfGaps g ≤ 3 * ROfGaps g := lamOfGaps_le g
  have hR : ROfGaps g ≤ mOfGaps g + 1 := ROfGaps_le_m g
  rcases lower_bridge g with hw | hsmall
  · omega
  · omega

/-- I7 in ℤ form -/
lemma lower_E_bound_z (g : List ℕ) :
    (nOf g : ℤ) - 4 * (mOfGaps g : ℤ) - 6 ≤ (EOfGaps g : ℤ) := by
  have hid := lower_identity g
  have hlam : lamOfGaps g ≤ 3 * ROfGaps g := lamOfGaps_le g
  have hR : ROfGaps g ≤ mOfGaps g + 1 := ROfGaps_le_m g
  rcases lower_bridge g with hw | hsmall
  · omega
  · omega

/-- L2 (exact ℤ form of 5m < n ↔ 3R + E - lam > 4n/5 - 3) -/
theorem lower_equiv_z (g : List ℕ) :
    (5 * mOfGaps g < nOf g) ↔
      (4 * (nOf g : ℤ) - 15 < 5 * ((3 * ROfGaps g + EOfGaps g - lamOfGaps g : ℕ) : ℤ)) := by
  have hid : nOf g - 3 - mOfGaps g = 3 * ROfGaps g + EOfGaps g - lamOfGaps g := lower_identity g
  rcases lower_bridge g with hw | hsmall
  · constructor <;> intro h <;> omega
  · have hn1 : 1 ≤ nOf g := by unfold nOf; omega
    have hm : mOfGaps g ≤ nOf g - 3 := mOfGaps_le_n_sub3 g
    constructor <;> intro h <;> omega

/-- L2q: the ℚ rendering 4n/5 - 3 < 3R + E - lam -/
theorem lower_equiv_rat (g : List ℕ) :
    (5 * mOfGaps g < nOf g) ↔
      (4 * (nOf g : ℚ) / 5 - 3 < ((3 * ROfGaps g + EOfGaps g - lamOfGaps g : ℕ) : ℚ)) := by
  have hz := lower_equiv_z g
  rw [hz]
  constructor
  · intro h
    have hq : ((4 * (nOf g : ℤ) - 15 : ℤ) : ℚ) <
        ((5 * (3 * ROfGaps g + EOfGaps g - lamOfGaps g : ℕ) : ℤ) : ℚ) := (Int.cast_lt).2 h
    rw [Int.cast_sub, Int.cast_mul] at hq
    norm_num at hq
    field_simp
    ring_nf at hq ⊢
    exact hq
  · intro h
    field_simp at h
    exact (Int.cast_lt).1 (by exact_mod_cast h)

/-- L3 (sufficient, exact form of E ≤ n/5 - 6 → 5m ≥ n): 5E + 30 ≤ n → n ≤ 5m -/
theorem lower_sufficient (g : List ℕ) :
    5 * EOfGaps g + 30 ≤ nOf g → nOf g ≤ 5 * mOfGaps g := by
  intro hE
  have hid := lower_identity g
  have hlam : lamOfGaps g ≤ 3 * ROfGaps g := lamOfGaps_le g
  have hR : ROfGaps g ≤ mOfGaps g + 1 := ROfGaps_le_m g
  rcases lower_bridge g with hw | hsmall
  · have hE7 : (nOf g : ℤ) - 4 * (mOfGaps g : ℤ) - 6 ≤ (EOfGaps g : ℤ) := by omega
    have hEz : 5 * (EOfGaps g : ℤ) + 30 ≤ (nOf g : ℤ) := by exact_mod_cast hE
    have h5 : (nOf g : ℤ) ≤ 5 * (mOfGaps g : ℤ) := by omega
    exact_mod_cast h5
  · omega

/-- L4 (failure, exact form of 5m < n → E > n/5 - 6): 5m < n → n < 5E + 30 -/
theorem lower_failure (g : List ℕ) :
    5 * mOfGaps g < nOf g → nOf g < 5 * EOfGaps g + 30 := by
  intro hf
  have hid := lower_identity g
  have hlam : lamOfGaps g ≤ 3 * ROfGaps g := lamOfGaps_le g
  have hR : ROfGaps g ≤ mOfGaps g + 1 := ROfGaps_le_m g
  rcases lower_bridge g with hw | hsmall
  · have hE7 : (nOf g : ℤ) - 4 * (mOfGaps g : ℤ) - 6 ≤ (EOfGaps g : ℤ) := by omega
    have hfz : 5 * (mOfGaps g : ℤ) < (nOf g : ℤ) := by exact_mod_cast hf
    have hres : (nOf g : ℤ) < 5 * (EOfGaps g : ℤ) + 30 := by omega
    exact_mod_cast hres
  · omega

/-! ## Part E: the S-interface (index-parametrized strictly increasing S) -/

/-- gaps derived from S : ℕ → ℕ on indices 0..n-1: S(i+1) - S i -/
def gapListAux (S : ℕ → ℕ) (i : ℕ) : ℕ → List ℕ
  | 0 | 1 => []
  | k + 2 => (S (i + 1) - S i) :: gapListAux S (i + 1) (k + 1)

/-- the gap list of length n - 1 -/
def gapList (S : ℕ → ℕ) (n : ℕ) : List ℕ := gapListAux S 0 n

lemma gapList_length (S : ℕ → ℕ) (n : ℕ) : (gapList S n).length = n - 1 := by
  unfold gapList
  have h : ∀ i k, (gapListAux S i k).length = k - 1 := by
    intro i k
    induction k generalizing i with
    | zero => rfl
    | succ k ih =>
        cases k with
        | zero => rfl
        | succ k' => simp [gapListAux, ih (i + 1)]
  simpa using h 0 n

lemma mem_gapListAux {S : ℕ → ℕ} {i k : ℕ} {a : ℕ} :
    a ∈ gapListAux S i k ↔ ∃ t, t + 1 < k ∧ a = S (i + t + 1) - S (i + t) := by
  induction k generalizing i with
  | zero => simp [gapListAux]
  | succ k ih =>
      cases k with
      | zero => simp [gapListAux]
      | succ k' =>
          simp [gapListAux, ih]
          constructor
          · intro h
            rcases h with h1 | h2
            · refine ⟨0, by omega, by simpa using h1⟩
            · rcases h2 with ⟨t, ht, ha⟩
              refine ⟨t + 1, by omega, ?_⟩
              simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using ha
          · intro h
            rcases h with ⟨t, ht, ha⟩
            cases t with
            | zero => left; simpa using ha
            | succ t =>
                right
                refine ⟨t, by omega, ?_⟩
                simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using ha

/-- strict monotonicity of S makes every gap positive -/
lemma gapList_all_pos (S : ℕ → ℕ) (n : ℕ) (hS : ∀ i, i + 1 < n → S i < S (i + 1)) :
    ∀ a, a ∈ gapList S n → 0 < a := by
  intro a ha
  rw [gapList] at ha
  rcases (mem_gapListAux (S := S) (i := 0) (k := n)).1 ha with ⟨t, ht, ha'⟩
  rw [ha']
  have hS' : S (0 + t) < S (0 + t + 1) := by
    apply hS
    omega
  omega

section SInterface

variable (S : ℕ → ℕ) (n : ℕ)

/-- U1 over S -/
theorem upper_m_eq_c_add_b_S (_hS : ∀ i, i + 1 < n → S i < S (i + 1)) (_hn : 4 ≤ n) :
    mOfGaps (gapList S n) = cOfGaps (gapList S n) + bOfGaps (gapList S n) :=
  upper_m_eq_c_add_b (gapList S n)

/-- U2 over S -/
theorem upper_c_bound_S (_hS : ∀ i, i + 1 < n → S i < S (i + 1)) (hn : 4 ≤ n) :
    cOfGaps (gapList S n) ≤ (n - 4) / 3 + 1 := by
  have hn' : nOf (gapList S n) = n := by
    unfold nOf
    rw [gapList_length S n]
    omega
  simpa [hn'] using upper_c_bound (gapList S n)

/-- U3 over S (ℤ form) -/
theorem upper_equiv_z_S (_hS : ∀ i, i + 1 < n → S i < S (i + 1)) (hn : 4 ≤ n) :
    (2 * n < 5 * mOfGaps (gapList S n)) ↔
      (2 * (n : ℤ) - 5 * (cOfGaps (gapList S n) : ℤ) < 5 * (bOfGaps (gapList S n) : ℤ)) := by
  have hn' : nOf (gapList S n) = n := by
    unfold nOf
    rw [gapList_length S n]
    omega
  simpa [hn'] using upper_equiv_z (gapList S n)

/-- U4 over S -/
theorem upper_sufficient_S (_hS : ∀ i, i + 1 < n → S i < S (i + 1)) (hn : 4 ≤ n) :
    15 * bOfGaps (gapList S n) ≤ n → 5 * mOfGaps (gapList S n) ≤ 2 * n := by
  intro hb
  have hn' : nOf (gapList S n) = n := by
    unfold nOf
    rw [gapList_length S n]
    omega
  have h := upper_sufficient (gapList S n)
  simpa [hn'] using h (by omega)

/-- U5 over S (failure, integer floor) -/
theorem upper_failure_S (_hS : ∀ i, i + 1 < n → S i < S (i + 1)) (hn : 4 ≤ n) :
    2 * n < 5 * mOfGaps (gapList S n) → n / 15 + 1 ≤ bOfGaps (gapList S n) := by
  intro hf
  have hn' : nOf (gapList S n) = n := by
    unfold nOf
    rw [gapList_length S n]
    omega
  have h := upper_failure (gapList S n)
  simpa [hn'] using h (by omega)

/-- L1 over S -/
theorem lower_identity_S (_hS : ∀ i, i + 1 < n → S i < S (i + 1)) (hn : 4 ≤ n) :
    n - 3 - mOfGaps (gapList S n) =
      3 * ROfGaps (gapList S n) + EOfGaps (gapList S n) - lamOfGaps (gapList S n) := by
  have hn' : nOf (gapList S n) = n := by
    unfold nOf
    rw [gapList_length S n]
    omega
  simpa [hn'] using lower_identity (gapList S n)

/-- L2 over S (ℤ form) -/
theorem lower_equiv_z_S (_hS : ∀ i, i + 1 < n → S i < S (i + 1)) (hn : 4 ≤ n) :
    (5 * mOfGaps (gapList S n) < n) ↔
      (4 * (n : ℤ) - 15 <
        5 * ((3 * ROfGaps (gapList S n) + EOfGaps (gapList S n) - lamOfGaps (gapList S n) : ℕ) : ℤ)) := by
  have hn' : nOf (gapList S n) = n := by
    unfold nOf
    rw [gapList_length S n]
    omega
  simpa [hn'] using lower_equiv_z (gapList S n)

/-- L3 over S (sufficient E ≤ n/5 - 6 ⇒ 5m ≥ n) -/
theorem lower_sufficient_S (_hS : ∀ i, i + 1 < n → S i < S (i + 1)) (hn : 4 ≤ n) :
    5 * EOfGaps (gapList S n) + 30 ≤ n → n ≤ 5 * mOfGaps (gapList S n) := by
  intro hE
  have hn' : nOf (gapList S n) = n := by
    unfold nOf
    rw [gapList_length S n]
    omega
  have h := lower_sufficient (gapList S n)
  simpa [hn'] using h (by omega)

/-- L4 over S (failure 5m < n ⇒ E > n/5 - 6) -/
theorem lower_failure_S (_hS : ∀ i, i + 1 < n → S i < S (i + 1)) (hn : 4 ≤ n) :
    5 * mOfGaps (gapList S n) < n → n < 5 * EOfGaps (gapList S n) + 30 := by
  intro hf
  have hn' : nOf (gapList S n) = n := by
    unfold nOf
    rw [gapList_length S n]
    omega
  have h := lower_failure (gapList S n)
  simpa [hn'] using h (by omega)

end SInterface

end PeakReduce

/-! Axioms probe: appended #print axioms for the main theorems. -/

#print axioms PeakReduce.upper_m_eq_c_add_b
#print axioms PeakReduce.upper_c_bound
#print axioms PeakReduce.upper_equiv_z
#print axioms PeakReduce.upper_equiv_rat
#print axioms PeakReduce.upper_sufficient
#print axioms PeakReduce.upper_failure
#print axioms PeakReduce.corU
#print axioms PeakReduce.lower_identity
#print axioms PeakReduce.lower_equiv_z
#print axioms PeakReduce.lower_equiv_rat
#print axioms PeakReduce.lower_sufficient
#print axioms PeakReduce.lower_failure
#print axioms PeakReduce.upper_m_eq_c_add_b_S
#print axioms PeakReduce.upper_c_bound_S
#print axioms PeakReduce.lower_identity_S
#print axioms PeakReduce.lower_sufficient_S
