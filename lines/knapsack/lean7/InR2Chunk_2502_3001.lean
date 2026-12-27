import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_2502_3001_decide :
    (∀ a : Fin 500, ¬ inR2 (2502 + a.val) → coveredByWitness20 (2502 + a.val)) := by
  decide

theorem InR2_chunk_2502_3001 (a : ℕ) (hlo : 2502 ≤ a) (hhi : a ≤ 3001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 2502 < 500 := by omega
  have hsum : 2502 + (a - 2502) = a := by omega
  have hnot' : ¬ inR2 (2502 + (a - 2502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (2502 + (a - 2502)) :=
    InR2_chunk_2502_3001_decide ⟨a - 2502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
