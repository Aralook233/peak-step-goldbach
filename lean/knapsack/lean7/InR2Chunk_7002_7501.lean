import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_7002_7501_decide :
    (∀ a : Fin 500, ¬ inR2 (7002 + a.val) → coveredByWitness20 (7002 + a.val)) := by
  decide

theorem InR2_chunk_7002_7501 (a : ℕ) (hlo : 7002 ≤ a) (hhi : a ≤ 7501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 7002 < 500 := by omega
  have hsum : 7002 + (a - 7002) = a := by omega
  have hnot' : ¬ inR2 (7002 + (a - 7002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (7002 + (a - 7002)) :=
    InR2_chunk_7002_7501_decide ⟨a - 7002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
