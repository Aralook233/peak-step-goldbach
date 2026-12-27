import InR2Common

set_option autoImplicit false

namespace KnapsackSymV

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem InR2_chunk_2002_2501_decide :
    (∀ a : Fin 500, ¬ inR2 (2002 + a.val) → coveredByWitness20 (2002 + a.val)) := by
  decide

theorem InR2_chunk_2002_2501 (a : ℕ) (hlo : 2002 ≤ a) (hhi : a ≤ 2501) (hnot : ¬ inR2 a) :
    coveredByWitness20 a := by
  have hsub : a - 2002 < 500 := by omega
  have hsum : 2002 + (a - 2002) = a := by omega
  have hnot' : ¬ inR2 (2002 + (a - 2002)) := by
    simpa [hsum] using hnot
  have hcov : coveredByWitness20 (2002 + (a - 2002)) :=
    InR2_chunk_2002_2501_decide ⟨a - 2002, hsub⟩ hnot'
  simpa [hsum] using hcov

end KnapsackSymV
