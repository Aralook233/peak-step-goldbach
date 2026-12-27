import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_18002_18501_decide :
    (∀ a : Fin 500, ¬ inR2 (18002 + a.val) → coveredByWitness20 (18002 + a.val)) := by
  decide

theorem InR2_chunk_18002_18501 (a : ℕ) (hlo : 18002 ≤ a) (hhi : a ≤ 18501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 18002 < 500 := by omega
  have hsum : 18002 + (a - 18002) = a := by omega
  have hnot' : ¬ inR2 (18002 + (a - 18002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (18002 + (a - 18002)) :=
    InR2_chunk_18002_18501_decide ⟨a - 18002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
