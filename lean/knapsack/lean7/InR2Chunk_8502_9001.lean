import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_8502_9001_decide :
    (∀ a : Fin 500, ¬ inR2 (8502 + a.val) → coveredByWitness20 (8502 + a.val)) := by
  decide

theorem InR2_chunk_8502_9001 (a : ℕ) (hlo : 8502 ≤ a) (hhi : a ≤ 9001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 8502 < 500 := by omega
  have hsum : 8502 + (a - 8502) = a := by omega
  have hnot' : ¬ inR2 (8502 + (a - 8502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (8502 + (a - 8502)) :=
    InR2_chunk_8502_9001_decide ⟨a - 8502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
