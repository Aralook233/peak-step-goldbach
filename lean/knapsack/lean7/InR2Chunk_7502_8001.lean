import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_7502_8001_decide :
    (∀ a : Fin 500, ¬ inR2 (7502 + a.val) → coveredByWitness20 (7502 + a.val)) := by
  decide

theorem InR2_chunk_7502_8001 (a : ℕ) (hlo : 7502 ≤ a) (hhi : a ≤ 8001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 7502 < 500 := by omega
  have hsum : 7502 + (a - 7502) = a := by omega
  have hnot' : ¬ inR2 (7502 + (a - 7502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (7502 + (a - 7502)) :=
    InR2_chunk_7502_8001_decide ⟨a - 7502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
