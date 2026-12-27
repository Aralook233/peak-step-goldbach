import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_6002_6501_decide :
    (∀ a : Fin 500, ¬ inR2 (6002 + a.val) → coveredByWitness20 (6002 + a.val)) := by
  decide

theorem InR2_chunk_6002_6501 (a : ℕ) (hlo : 6002 ≤ a) (hhi : a ≤ 6501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 6002 < 500 := by omega
  have hsum : 6002 + (a - 6002) = a := by omega
  have hnot' : ¬ inR2 (6002 + (a - 6002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (6002 + (a - 6002)) :=
    InR2_chunk_6002_6501_decide ⟨a - 6002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
