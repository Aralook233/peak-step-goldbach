import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_8002_8501_decide :
    (∀ a : Fin 500, ¬ inR2 (8002 + a.val) → coveredByWitness20 (8002 + a.val)) := by
  decide

theorem InR2_chunk_8002_8501 (a : ℕ) (hlo : 8002 ≤ a) (hhi : a ≤ 8501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 8002 < 500 := by omega
  have hsum : 8002 + (a - 8002) = a := by omega
  have hnot' : ¬ inR2 (8002 + (a - 8002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (8002 + (a - 8002)) :=
    InR2_chunk_8002_8501_decide ⟨a - 8002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
