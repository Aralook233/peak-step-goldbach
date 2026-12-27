import SymVReverse
set_option autoImplicit false
namespace KnapsackSymV

-- A tiny witness function: q(2)=3, q(3)=11, q(4)=5, q(5)=3, default 3.
def witnessQtest (a : ℕ) : ℕ :=
  match a with
  | 2 => 3
  | 3 => 11
  | 4 => 5
  | 5 => 3
  | _ => 3

-- Literal-modulus witness cover via match on witnessQtest.
def witnessCovertest (a : ℕ) : Prop :=
  match witnessQtest a with
  | 3 => coversVmod 3 (a : ZMod 3)
  | 5 => coversVmod 5 (a : ZMod 5)
  | 7 => coversVmod 7 (a : ZMod 7)
  | 11 => coversVmod 11 (a : ZMod 11)
  | _ => True

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 0 in
theorem test_decide :
    (∀ a : Fin 20001, 2 ≤ a.val → a.val ≤ 5 → ¬ inR2 a.val → witnessCovertest a.val) := by
  decide

theorem test_extract (a : ℕ) (hlo : 2 ≤ a) (hhi : a ≤ 5) (hnot : ¬ inR2 a) :
    ∃ q : ℕ, q ≤ 887 ∧ Nat.Prime q ∧ coversVmod q (a : ZMod q) := by
  have ha' : a < 20001 := by omega
  have hc : witnessCovertest a := test_decide ⟨a, ha'⟩ hlo hhi hnot
  interval_cases a
  · exact ⟨3, by norm_num, by norm_num, by simpa [witnessCovertest, witnessQtest] using hc⟩
  · exact ⟨11, by norm_num, by norm_num, by simpa [witnessCovertest, witnessQtest] using hc⟩
  · exact ⟨5, by norm_num, by norm_num, by simpa [witnessCovertest, witnessQtest] using hc⟩
  · exact ⟨3, by norm_num, by norm_num, by simpa [witnessCovertest, witnessQtest] using hc⟩

end KnapsackSymV
