import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_10002_10501_decide :
    (∀ a : Fin 500, ¬ inR2 (10002 + a.val) → coveredByWitness20 (10002 + a.val)) := by
  decide

theorem InR2_chunk_10002_10501 (a : ℕ) (hlo : 10002 ≤ a) (hhi : a ≤ 10501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 10002 < 500 := by omega
  have hsum : 10002 + (a - 10002) = a := by omega
  have hnot' : ¬ inR2 (10002 + (a - 10002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (10002 + (a - 10002)) :=
    InR2_chunk_10002_10501_decide ⟨a - 10002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
