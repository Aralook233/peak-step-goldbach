import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_15502_16001_decide :
    (∀ a : Fin 500, ¬ inR2 (15502 + a.val) → coveredByWitness20 (15502 + a.val)) := by
  decide

theorem InR2_chunk_15502_16001 (a : ℕ) (hlo : 15502 ≤ a) (hhi : a ≤ 16001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 15502 < 500 := by omega
  have hsum : 15502 + (a - 15502) = a := by omega
  have hnot' : ¬ inR2 (15502 + (a - 15502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (15502 + (a - 15502)) :=
    InR2_chunk_15502_16001_decide ⟨a - 15502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
