import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_5002_5501_decide :
    (∀ a : Fin 500, ¬ inR2 (5002 + a.val) → coveredByWitness20 (5002 + a.val)) := by
  decide

theorem InR2_chunk_5002_5501 (a : ℕ) (hlo : 5002 ≤ a) (hhi : a ≤ 5501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 5002 < 500 := by omega
  have hsum : 5002 + (a - 5002) = a := by omega
  have hnot' : ¬ inR2 (5002 + (a - 5002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (5002 + (a - 5002)) :=
    InR2_chunk_5002_5501_decide ⟨a - 5002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
