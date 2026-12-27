import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_5502_6001_decide :
    (∀ a : Fin 500, ¬ inR2 (5502 + a.val) → coveredByWitness20 (5502 + a.val)) := by
  decide

theorem InR2_chunk_5502_6001 (a : ℕ) (hlo : 5502 ≤ a) (hhi : a ≤ 6001) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 5502 < 500 := by omega
  have hsum : 5502 + (a - 5502) = a := by omega
  have hnot' : ¬ inR2 (5502 + (a - 5502)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (5502 + (a - 5502)) :=
    InR2_chunk_5502_6001_decide ⟨a - 5502, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
