import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_12002_12501_decide :
    (∀ a : Fin 500, ¬ inR2 (12002 + a.val) → coveredByWitness20 (12002 + a.val)) := by
  decide

theorem InR2_chunk_12002_12501 (a : ℕ) (hlo : 12002 ≤ a) (hhi : a ≤ 12501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 12002 < 500 := by omega
  have hsum : 12002 + (a - 12002) = a := by omega
  have hnot' : ¬ inR2 (12002 + (a - 12002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (12002 + (a - 12002)) :=
    InR2_chunk_12002_12501_decide ⟨a - 12002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
