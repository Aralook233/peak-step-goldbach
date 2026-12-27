import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_9002_9501_decide :
    (∀ a : Fin 500, ¬ inR2 (9002 + a.val) → coveredByWitness20 (9002 + a.val)) := by
  decide

theorem InR2_chunk_9002_9501 (a : ℕ) (hlo : 9002 ≤ a) (hhi : a ≤ 9501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 9002 < 500 := by omega
  have hsum : 9002 + (a - 9002) = a := by omega
  have hnot' : ¬ inR2 (9002 + (a - 9002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (9002 + (a - 9002)) :=
    InR2_chunk_9002_9501_decide ⟨a - 9002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
