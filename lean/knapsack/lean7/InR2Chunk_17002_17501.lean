import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_17002_17501_decide :
    (∀ a : Fin 500, ¬ inR2 (17002 + a.val) → coveredByWitness20 (17002 + a.val)) := by
  decide

theorem InR2_chunk_17002_17501 (a : ℕ) (hlo : 17002 ≤ a) (hhi : a ≤ 17501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 17002 < 500 := by omega
  have hsum : 17002 + (a - 17002) = a := by omega
  have hnot' : ¬ inR2 (17002 + (a - 17002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (17002 + (a - 17002)) :=
    InR2_chunk_17002_17501_decide ⟨a - 17002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
