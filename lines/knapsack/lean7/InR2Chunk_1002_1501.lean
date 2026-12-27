import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_1002_1501_decide :
    (∀ a : Fin 500, ¬ inR2 (1002 + a.val) → coveredByWitness20 (1002 + a.val)) := by
  decide

theorem InR2_chunk_1002_1501 (a : ℕ) (hlo : 1002 ≤ a) (hhi : a ≤ 1501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 1002 < 500 := by omega
  have hsum : 1002 + (a - 1002) = a := by omega
  have hnot' : ¬ inR2 (1002 + (a - 1002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (1002 + (a - 1002)) :=
    InR2_chunk_1002_1501_decide ⟨a - 1002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
