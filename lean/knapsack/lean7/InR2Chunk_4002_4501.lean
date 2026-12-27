import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_4002_4501_decide :
    (∀ a : Fin 500, ¬ inR2 (4002 + a.val) → coveredByWitness20 (4002 + a.val)) := by
  decide

theorem InR2_chunk_4002_4501 (a : ℕ) (hlo : 4002 ≤ a) (hhi : a ≤ 4501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 4002 < 500 := by omega
  have hsum : 4002 + (a - 4002) = a := by omega
  have hnot' : ¬ inR2 (4002 + (a - 4002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (4002 + (a - 4002)) :=
    InR2_chunk_4002_4501_decide ⟨a - 4002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
