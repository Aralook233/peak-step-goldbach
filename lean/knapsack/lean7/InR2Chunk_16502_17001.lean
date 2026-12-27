import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_16502_17001_decide :
    (∀ a : Fin 500, ¬ inR2 (16502 + a.val) → coveredByWitness20 (16502 + a.val)) := by
  decide

theorem InR2_chunk_16502_17001 (a : ℕ) (hlo : 16502 ≤ a) (hhi : a ≤ 17001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 16502 < 500 := by omega
  have hsum : 16502 + (a - 16502) = a := by omega
  have hnot' : ¬ inR2 (16502 + (a - 16502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (16502 + (a - 16502)) :=
    InR2_chunk_16502_17001_decide ⟨a - 16502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
