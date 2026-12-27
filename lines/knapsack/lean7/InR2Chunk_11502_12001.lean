import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_11502_12001_decide :
    (∀ a : Fin 500, ¬ inR2 (11502 + a.val) → coveredByWitness20 (11502 + a.val)) := by
  decide

theorem InR2_chunk_11502_12001 (a : ℕ) (hlo : 11502 ≤ a) (hhi : a ≤ 12001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 11502 < 500 := by omega
  have hsum : 11502 + (a - 11502) = a := by omega
  have hnot' : ¬ inR2 (11502 + (a - 11502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (11502 + (a - 11502)) :=
    InR2_chunk_11502_12001_decide ⟨a - 11502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
