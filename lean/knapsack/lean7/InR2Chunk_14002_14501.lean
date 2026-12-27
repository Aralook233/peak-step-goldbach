import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_14002_14501_decide :
    (∀ a : Fin 500, ¬ inR2 (14002 + a.val) → coveredByWitness20 (14002 + a.val)) := by
  decide

theorem InR2_chunk_14002_14501 (a : ℕ) (hlo : 14002 ≤ a) (hhi : a ≤ 14501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 14002 < 500 := by omega
  have hsum : 14002 + (a - 14002) = a := by omega
  have hnot' : ¬ inR2 (14002 + (a - 14002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (14002 + (a - 14002)) :=
    InR2_chunk_14002_14501_decide ⟨a - 14002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
