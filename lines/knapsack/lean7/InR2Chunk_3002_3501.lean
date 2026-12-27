import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_3002_3501_decide :
    (∀ a : Fin 500, ¬ inR2 (3002 + a.val) → coveredByWitness20 (3002 + a.val)) := by
  decide

theorem InR2_chunk_3002_3501 (a : ℕ) (hlo : 3002 ≤ a) (hhi : a ≤ 3501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 3002 < 500 := by omega
  have hsum : 3002 + (a - 3002) = a := by omega
  have hnot' : ¬ inR2 (3002 + (a - 3002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (3002 + (a - 3002)) :=
    InR2_chunk_3002_3501_decide ⟨a - 3002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
